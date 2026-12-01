"""bench.py eval: run any OpenAI-compatible model on a task manifest and report native scores.

For each task of a manifest in release/manifests/ (or a subset given with --tasks):
  1. download the task archive, check its SHA256 and the tree hash of the extracted task;
  2. copy the task and point task.toml at the local SIF, exactly as `bench.py prepare` does
     (release_tools.relocate_task: only environment.docker_image may change);
  3. render one Harbor config per attempt from the task's own template (release_tools.config_for),
     changing only the endpoint, the model name, the API key variable, the attempt count and paths;
     with --agent oracle the agent is Harbor's oracle (the task's reference solution);
  4. --dry-run stops here, after Harbor validates every config and GHCR confirms every image tag;
  5. otherwise pull each SIF anonymously and check its SHA256, then run `harbor run -c` once per
     task and attempt, one at a time, without Slurm or the ledger;
  6. write summary.json with the native reward of every attempt, per-task means and the total.

The native reward is the task's own verifier result (Harbor's verifier_result.rewards). The
published experiment's audit and joint scores need private material and are not computed here.
Completed attempts are kept when the same command runs again; an attempt without a finished
trial (for example after Ctrl-C) is moved aside and run again.
"""
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tarfile
import tempfile
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / 'src'), str(ROOT / 'scripts')]
from dbt_bench import io
from release_tools import config_for, relocate_task, task_index
import worker

MANIFESTS = ROOT / 'release/manifests'
ARCHES = ('linux-arm64', 'linux-amd64')
AGENTS = ('qwen-coder', 'oracle')
IDENTITY_FIELDS = ('manifest', 'manifest_sha256', 'task_versions', 'arch', 'agent', 'model', 'base_url', 'api_key_env')


def host_arch():
    return worker.host_arch()


def load_manifest(name):
    """A manifest name in release/manifests/ (test-v1, eval-test-v1, train-v1) or a JSON path."""
    path = Path(name)
    if path.suffix != '.json':
        path = MANIFESTS / f'{name}.json'
    if not path.is_file():
        known = sorted(p.stem for p in MANIFESTS.glob('*.json'))
        raise ValueError(f'No manifest {name!r}; known manifests: {", ".join(known)}')
    return io.read_json(path), path


def parse_tasks(value):
    """--tasks: comma-separated keys (key or key@version), or @FILE with one per line."""
    if not value:
        return None
    lines = Path(value[1:]).read_text().splitlines() if value.startswith('@') else [value]
    items = [x for line in lines for x in line.split('#', 1)[0].replace(',', ' ').split()]
    return items or None


def select(manifest, wanted):
    tasks = manifest['tasks']
    if wanted is None:
        return tasks
    index = {t['task_key']: t for t in tasks}
    chosen = []
    for item in wanted:
        key, _, version = item.partition('@')
        if key not in index:
            raise ValueError(f'{key} is not in manifest {manifest["name"]}')
        if version and version != index[key]['task_version']:
            raise ValueError(f'{key}: manifest {manifest["name"]} has version {index[key]["task_version"]}, not {version}')
        if index[key] not in chosen:
            chosen.append(index[key])
    return chosen


def slug(task):
    return f'{task["task_key"]}--{task["task_version"]}'


def template_for(task):
    """The task's own Harbor config template, checked against the manifest."""
    ref = task['config_template']
    if 'path' in ref:
        path = ROOT / ref['path']
        if io.file_hash(path) != ref['sha256']:
            raise ValueError('Config template changed: ' + ref['path'])
        return io.read_json(path)
    row = task_index()[task['task_key']]
    if row['task_version'] != task['task_version'] or io.digest(row['config_template']) != ref['digest']:
        raise ValueError('Measurement catalog template differs from the manifest: ' + task['task_key'])
    return row['config_template']


def fetch_tree(task, assets):
    """Download (if needed) and extract one task archive; return the verified tree."""
    a = task['archive']
    tree = assets / 'tasks' / slug(task)
    if tree.is_dir() and io.tree_hash(tree) == a['tree_sha256']:
        return tree
    archive = assets / 'archives' / a['filename']
    if not (archive.is_file() and io.file_hash(archive) == a['sha256']):
        worker.download(a['url'], archive, a['bytes'], a['sha256'])
    tree.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.extract-', dir=tree.parent) as tmp:
        with tarfile.open(archive) as t:
            for member in t.getmembers():
                parts = Path(member.name).parts
                if not parts or parts[0] != a['extract_subdir'] or Path(member.name).is_absolute() or '..' in parts:
                    raise ValueError(f'Unexpected entry {member.name!r} in {a["filename"]}')
            t.extractall(tmp, filter='tar')
        extracted = Path(tmp) / a['extract_subdir']
        if io.tree_hash(extracted) != a['tree_sha256']:
            raise ValueError(f'{a["filename"]}: extracted task tree hash differs from the manifest')
        if tree.exists():
            shutil.rmtree(tree)
        extracted.rename(tree)
    return tree


def image_path(task, arch, assets):
    return assets / 'images' / arch / (task['images'][arch]['sif_sha256'] + '.sif')


def fetch_image(task, arch, assets):
    image = task['images'][arch]
    path = image_path(task, arch, assets)
    if not (path.is_file() and io.file_hash(path) == image['sif_sha256']):
        worker.pull_sif(image['tag'], path, image['bytes'], image['sif_sha256'])
    return path


def check_registry(task, arch):
    """The tag still resolves to one SIF layer with the manifest's SHA256 and size."""
    image = task['images'][arch]
    _, digest, layers = worker.sif_manifest(image['tag'])
    if len(layers) != 1 or layers[0]['digest'] != 'sha256:' + image['sif_sha256'] or layers[0]['size'] != image['bytes']:
        raise ValueError(f'{image["tag"]}: the registry does not hold the expected SIF')
    return {'tag': image['tag'], 'registry_digest': digest, 'same_digest_as_manifest': digest == image['registry_digest']}


def harbor_model_name(model):
    """Harbor's qwen-coder hands everything after `openai/` to Qwen Code as --model, unchanged.

    A bare name would go through LiteLLM's provider parsing, which can strip a prefix such as
    `hosted_vllm/`; `openai/` + the served name always reaches the endpoint as served.
    """
    return 'openai/' + model


def render(template, run, task_dir, attempt, args):
    bind = args.agent == 'qwen-coder' and args.qwen_bundle is not None
    settings = {'platform': args.arch, 'qwen_bundle': str(args.qwen_bundle) if args.qwen_bundle else None}
    config = config_for(template, run, task_dir, settings, bind=bind)
    config.update(job_name=f'attempt-{attempt:02d}', n_attempts=1, n_concurrent_trials=1)
    if args.agent == 'oracle':
        config['agents'] = [{'name': 'oracle'}]
    else:
        agents = config['agents']
        if len(agents) != 1 or agents[0]['name'] != 'qwen-coder':
            raise ValueError('Template does not have exactly one qwen-coder agent')
        agents[0].update(base_url=args.base_url, model_name=harbor_model_name(args.model),
                         model_api_key_name=args.api_key_env)
        if not bind:
            agents[0]['kwargs'].update(installation_bundle=None, installation_bundle_sha256=None)
    if '${' in json.dumps(config):
        raise ValueError('Unresolved template placeholder in ' + task_dir.name)
    from harbor.models.job.config import JobConfig
    JobConfig.model_validate(config)
    return config


def primary_reward(rewards):
    """Harbor's primary reward: rewards['reward'], or the only value."""
    if not rewards:
        return None
    if 'reward' in rewards:
        return float(rewards['reward'])
    return float(next(iter(rewards.values()))) if len(rewards) == 1 else None


def attempt_record(job):
    """Outcome of one attempt from its Harbor job directory."""
    trials = []
    for path in sorted(Path(job).glob('*/result.json')):
        value = io.read_json(path)
        if 'trial_name' in value:
            trials.append((path, value))
    finished = [(p, v) for p, v in trials if v.get('finished_at')]
    if not finished:
        return {'status': 'missing' if not trials else 'incomplete', 'reward': None}
    if len(finished) != 1:
        raise ValueError(f'{job}: more than one finished trial in one attempt')
    path, value = finished[0]
    rewards = (value.get('verifier_result') or {}).get('rewards')
    reward = primary_reward(rewards)
    exception = value.get('exception_info') or {}
    return {'status': 'scored' if reward is not None else 'no_reward', 'reward': reward, 'rewards': rewards,
            'exception': exception.get('exception_type'), 'trial': value['trial_name'],
            'result': str(path.relative_to(Path(job).parents[3]))}


def summarize(plan, out):
    rows, total, planned, finished = [], 0.0, 0, 0
    for task in plan['tasks']:
        run = out / 'runs' / task['slug']
        attempts = []
        for n in range(1, plan['attempts'] + 1):
            record = attempt_record(run / 'jobs' / f'attempt-{n:02d}')
            attempts.append({'attempt': n, **record})
        score = sum(a['reward'] or 0.0 for a in attempts)
        done = sum(a['status'] in ('scored', 'no_reward') for a in attempts)
        rows.append({'task_key': task['task_key'], 'task_version': task['task_version'],
                     'attempts': attempts, 'finished': done, 'reward_sum': score,
                     'mean_reward': score / plan['attempts']})
        total, planned, finished = total + score, planned + plan['attempts'], finished + done
    return {'schema_version': 1, 'kind': 'dbt-bench native evaluation summary',
            **{k: plan[k] for k in ('manifest', 'manifest_sha256', 'arch', 'agent', 'model', 'base_url', 'attempts')},
            'score': {'mean_reward': total / planned if planned else None,
                      'task_mean_reward': sum(r['mean_reward'] for r in rows) / len(rows) if rows else None,
                      'reward_sum': total, 'trials_planned': planned, 'trials_finished': finished,
                      'complete': finished == planned,
                      'definition': 'native reward (the task verifier, Harbor verifier_result.rewards); '
                                    'attempts without a reward count as 0; mean_reward is over all planned '
                                    'trials, task_mean_reward is the mean of per-task means'},
            'audit_and_joint_scores': 'not computed: they need the private audit material',
            'tasks': rows, 'written_at': datetime.now(timezone.utc).isoformat()}


def table(summary):
    lines = [f'{"task":48} {"version":36} {"rewards":24} mean']
    for row in summary['tasks']:
        marks = ' '.join('-' if a['reward'] is None else f'{a["reward"]:g}' for a in row['attempts'])
        lines.append(f'{row["task_key"]:48} {row["task_version"]:36} {marks:24} {row["mean_reward"]:.3f}')
    s = summary['score']
    lines.append(f'TOTAL {len(summary["tasks"])} tasks x {summary["attempts"]} attempts: mean native reward '
                 f'{s["mean_reward"]:.3f} (task mean {s["task_mean_reward"]:.3f}); '
                 f'{s["trials_finished"]}/{s["trials_planned"]} trials finished')
    return '\n'.join(lines)


def endpoint_models(base_url, key):
    request = urllib.request.Request(base_url.rstrip('/') + '/models')
    if key:
        request.add_header('Authorization', 'Bearer ' + key)
    with urllib.request.urlopen(request, timeout=30) as response:
        return [m.get('id') for m in json.load(response).get('data', [])]


def harbor_environment(args):
    env = {**os.environ, 'PYTHONDONTWRITEBYTECODE': '1'}
    env.pop('LD_PRELOAD', None)
    # Without an /etc/subuid entry, Apptainer's --fakeroot also uses the host's `fakeroot` command
    # when one is installed. Its daemon remembers file types by inode; Harbor deletes staging files
    # on the host while the container runs, so a later upload whose files reuse those inodes fails
    # inside the container (Harbor reports AddTestsDirError). The root-mapped namespace alone runs
    # every step. Set APPTAINER_IGNORE_FAKEROOT_COMMAND=false to keep the fakeroot command.
    env.setdefault('APPTAINER_IGNORE_FAKEROOT_COMMAND', '1')
    paths = [str(Path(sys.executable).parent)] + ([str(args.apptainer_bin)] if args.apptainer_bin else [])
    env['PATH'] = os.pathsep.join(paths + [env.get('PATH', '')])
    return env


def run_checks(args, env):
    """Problems that would stop a real run; the dry run reports them as warnings."""
    problems = []
    machine = {'linux-arm64': 'aarch64', 'linux-amd64': 'x86_64'}[args.arch]
    if platform.system() != 'Linux' or platform.machine() != machine:
        problems.append(f'this host is {platform.system()} {platform.machine()}, not {args.arch}')
    try:
        from release_tools import runtime_check
        runtime_check({'platform': args.arch, 'runtime_python': sys.executable})
    except Exception as exc:
        problems.append(f'Harbor runtime: {exc} (use the patched Harbor 0.25.0 runtime built as in the README)')
    if not shutil.which('singularity', path=env['PATH']):
        problems.append('no `singularity` command on PATH (install Apptainer, or pass --apptainer-bin)')
    if not Path(sys.executable).with_name('harbor').is_file():
        problems.append('no harbor executable next to this Python')
    if args.agent == 'qwen-coder':
        if args.qwen_bundle is None:
            problems.append('--qwen-bundle is required to run Qwen Code (see runtime/qwen-code/README.md)')
        if not os.environ.get(args.api_key_env):
            problems.append(f'environment variable {args.api_key_env} is not set (any non-empty value works '
                            'for a server without authentication)')
    return problems


def check_endpoint(args):
    try:
        models = endpoint_models(args.base_url, os.environ.get(args.api_key_env))
    except (urllib.error.URLError, OSError, ValueError) as exc:
        return f'cannot list models at {args.base_url}/models: {exc} (or pass --skip-endpoint-check)'
    if args.model not in models:
        return f'{args.base_url} serves {models}, not {args.model!r}; pass --model exactly as listed'
    return None


def prepare_plan(args, manifest, path, tasks, out):
    identity = {'manifest': manifest['name'], 'manifest_sha256': io.file_hash(path),
                'task_versions': [slug(t) for t in tasks], 'arch': args.arch, 'agent': args.agent,
                'model': args.model, 'base_url': args.base_url, 'api_key_env': args.api_key_env}
    previous = out / 'plan.json'
    if previous.is_file():
        old = io.read_json(previous)
        if {k: old.get(k) for k in IDENTITY_FIELDS} != identity:
            raise ValueError(f'{out} holds a different evaluation; use a new --output')
    return identity


def evaluate(args):
    manifest, path = load_manifest(args.manifest)
    tasks = select(manifest, parse_tasks(args.tasks))
    if args.attempts is None:
        args.attempts = manifest.get('protocol', {}).get('attempts', 4)
    if args.attempts < 1:
        raise ValueError('--attempts must be at least 1')
    missing = [t['task_key'] for t in tasks if not t['images'][args.arch]['available']]
    if missing:
        raise ValueError(f'No {args.arch} image for: {", ".join(missing)}. Use --arch linux-arm64 or drop them with --tasks.')
    if args.agent == 'qwen-coder' and not (args.base_url and args.model):
        raise ValueError('--base-url and --model are required for the qwen-coder agent')
    if args.agent == 'oracle':
        args.base_url = args.model = None
    out = args.output.resolve()
    assets = (args.assets or out / 'assets').resolve()
    identity = prepare_plan(args, manifest, path, tasks, out)
    env = harbor_environment(args)
    problems = run_checks(args, env)
    if not args.dry_run and problems:
        raise ValueError('Cannot run:\n  - ' + '\n  - '.join(problems))
    if not args.dry_run and args.agent == 'qwen-coder' and not args.skip_endpoint_check:
        problem = check_endpoint(args)
        if problem:
            raise ValueError(problem)
    out.mkdir(parents=True, exist_ok=True)

    entries = []
    for task in tasks:
        tree = fetch_tree(task, assets)
        task_dir = out / 'tasks' / slug(task)
        if task_dir.exists():
            shutil.rmtree(task_dir)
        task_dir.parent.mkdir(parents=True, exist_ok=True)
        relocation = relocate_task(tree, task_dir, image_path(task, args.arch, assets))
        if io.tree_hash(task_dir / 'tests') != task['archive']['tests_tree_sha256']:
            raise ValueError('Native tests changed: ' + task['task_key'])
        template = template_for(task)
        run = out / 'runs' / slug(task)
        configs = []
        for n in range(1, args.attempts + 1):
            config = render(template, run, task_dir, n, args)
            target = run / f'attempt-{n:02d}.config.json'
            io.write_json(target, config)
            configs.append(str(target.relative_to(out)))
        entry = {'task_key': task['task_key'], 'task_version': task['task_version'], 'slug': slug(task),
                 'task_dir': str(task_dir.relative_to(out)), 'relocation': relocation, 'configs': configs,
                 'image': {**task['images'][args.arch], 'path': str(image_path(task, args.arch, assets))}}
        if args.dry_run:
            entry['registry'] = check_registry(task, args.arch)
        entries.append(entry)

    plan = {**identity, 'schema_version': 1, 'attempts': args.attempts, 'dry_run': args.dry_run,
            'assets': str(assets), 'tasks': entries, 'warnings': problems if args.dry_run else [],
            'qwen_bundle': ({'path': str(args.qwen_bundle), 'sha256': io.file_hash(args.qwen_bundle)}
                            if args.qwen_bundle else None),
            'written_at': datetime.now(timezone.utc).isoformat()}
    io.write_json(out / 'plan.json', plan)
    if args.dry_run:
        return {'dry_run': True, 'output': str(out), 'manifest': manifest['name'], 'arch': args.arch,
                'agent': args.agent, 'tasks': len(entries), 'attempts': args.attempts,
                'configs_validated': sum(len(e['configs']) for e in entries),
                'images_confirmed_on_registry': sum(1 for e in entries if e['registry']),
                'warnings_for_a_real_run': problems}

    harbor = Path(sys.executable).with_name('harbor')
    for entry in entries:
        task = next(t for t in tasks if slug(t) == entry['slug'])
        if not image_path(task, args.arch, assets).is_file():
            print(f'pulling {task["images"][args.arch]["tag"]} ({task["images"][args.arch]["bytes"] >> 20} MiB)', flush=True)
        fetch_image(task, args.arch, assets)
        run = out / 'runs' / entry['slug']
        for n in range(1, args.attempts + 1):
            job = run / 'jobs' / f'attempt-{n:02d}'
            if attempt_record(job)['status'] in ('scored', 'no_reward'):
                continue
            if job.exists():
                k = 1
                while job.with_name(f'{job.name}.incomplete-{k}').exists():
                    k += 1
                job.rename(job.with_name(f'{job.name}.incomplete-{k}'))
            print(f'[{datetime.now():%H:%M:%S}] {entry["slug"]} attempt {n}/{args.attempts}', flush=True)
            with (run / f'attempt-{n:02d}.harbor.log').open('a') as log:
                process = subprocess.Popen([str(harbor), 'run', '-c', str(out / entry['configs'][n - 1])],
                                           cwd=ROOT, env=env, stdin=subprocess.DEVNULL, stdout=log,
                                           stderr=subprocess.STDOUT, start_new_session=True)
                try:
                    process.wait()
                except BaseException:
                    from run_gh_smoke import stop
                    stop(process)
                    io.write_json(out / 'summary.json', summarize(plan, out))
                    raise
            io.write_json(out / 'summary.json', summarize(plan, out))
    summary = summarize(plan, out)
    io.write_json(out / 'summary.json', summary)
    print(table(summary))
    return {'dry_run': False, 'output': str(out), 'summary': str(out / 'summary.json'), 'score': summary['score']}


def add_arguments(parser):
    parser.add_argument('--manifest', default='test-v1',
                        help='test-v1 (default), eval-test-v1, train-v1, or a manifest JSON path')
    parser.add_argument('--tasks', help='subset: KEY[,KEY...] (KEY or KEY@VERSION), or @FILE with one per line')
    parser.add_argument('--arch', choices=ARCHES, default=host_arch() if host_arch() in ARCHES else 'linux-amd64',
                        help='image architecture (default: this host)')
    parser.add_argument('--attempts', type=int, help="attempts per task (default: the manifest's protocol)")
    parser.add_argument('--agent', choices=AGENTS, default='qwen-coder',
                        help='qwen-coder (the measured agent) or oracle (reference solution; plumbing check)')
    parser.add_argument('--base-url', help='OpenAI-compatible endpoint reachable from inside the containers, '
                                           'e.g. http://127.0.0.1:8000/v1')
    parser.add_argument('--model', help='served model name exactly as GET <base-url>/models lists it')
    parser.add_argument('--api-key-env', default='OPENAI_API_KEY',
                        help='name of the environment variable holding the API key (default OPENAI_API_KEY)')
    parser.add_argument('--qwen-bundle', type=Path, help='bundle.json of the locally built Qwen Code bundle')
    parser.add_argument('--apptainer-bin', type=Path, help='directory with the singularity command, if not on PATH')
    parser.add_argument('--output', type=Path, required=True, help='evaluation directory (reused to resume)')
    parser.add_argument('--assets', type=Path, help='download cache for archives and SIFs (default OUTPUT/assets)')
    parser.add_argument('--dry-run', action='store_true',
                        help='stop before pulling images and running Harbor')
    parser.add_argument('--skip-endpoint-check', action='store_true',
                        help='do not check that the endpoint lists --model before running')
