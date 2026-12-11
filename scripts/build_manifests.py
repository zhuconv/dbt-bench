#!/usr/bin/env python3
"""Regenerate the task manifests in release/manifests/ from recorded files and GHCR.

Sources, all public:
  catalog/splits-v3-s2-frozen-2026-11-17.json   which tasks are test and which are train
  catalog/measurement-tasks.json, release/assets.json, images/platform-images.json
                                                the 17 test tasks at their v1 measured versions
  gpu-kit-v1.tar of pre-release handoff-v1-20261117 (SHA256 pinned below)
                                                the next-v1 and train versions: archives, image
                                                tags, tree hashes and Harbor config templates
  ghcr.io/zhuconv/dbt-bench-images              anonymous manifest lookups: every tag must resolve
                                                to one SIF layer with the recorded SHA256 and size;
                                                its registry digest is recorded, and a digest that
                                                a repository file already records must not change

Writes release/manifests/{test-v1,eval-test-v1,train-v1}.json and copies the templates of the
next-v1 and train versions to release/manifests/templates/.

DBT Bench v2 adds release/manifests/{test-v2,train-v2}.json, built from committed v2 records:
  release/splits-v2.json                        each v2 task's label
  release/assets-v2.json                        the archives on Release assets-v2-<date> and the
                                                pushed images (written when they were published)
  release/jobs/, release/changes/               the Harbor job config per architecture and each
                                                task's CHANGES.md
  ghcr.io/zhuconv/dbt-bench-images              linux-arm64: as above; linux-amd64: a Docker image
                                                whose manifest's config digest must equal the
                                                recorded image id

It pulls no image, sends no model request and uploads nothing. --check regenerates into a
temporary directory and fails if the committed manifests differ.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import sys
import tarfile
import tempfile
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / 'src'), str(ROOT / 'scripts')]
from dbt_bench import io
import worker

SPLIT = 'catalog/splits-v3-s2-frozen-2026-11-17.json'
SPLIT_SHA256 = '535584b60d5fd6a8cce5906bf648425952887ba2b73067b6a843f30408b98245'
HANDOFF = 'https://github.com/zhuconv/dbt-bench/releases/download/handoff-v1-20261117/'
KIT = {'url': HANDOFF + 'gpu-kit-v1.tar', 'bytes': 5253120,
       'sha256': 'a9cf08cb7b52657f498830212e6e4166fd95adb7c87b28138d210e1083dd9d99'}
REGISTRY_URI = 'oras://ghcr.io/zhuconv/dbt-bench-images:'
OUTPUT = 'release/manifests'
ARCHES = ('linux-arm64', 'linux-amd64')

# The LoRA evaluation eval-test-v1: 7 test tasks at their next-v1 versions, 8 attempts each.
EVAL_TEST_V1 = {
    'deb__dbt-customer-risk-scoring': 'next-v1-d697558a8ed8882b',
    'deb__dbt-fix-email-attribution': 'next-v1-f9ab74980d47b105',
    'deb__dbt-fix-multi-touch-attribution': 'next-v1-1ded6e655b7068c3',
    'spider2__marketo001': 'next-v1-ed06c75894452733',
    'spider2__recharge002': 'next-v1-1dcbcc26ec938769',
    'spider2__shopify002': 'next-v1-8c8ec4480d49b92c',
    'spider2__tickit001': 'next-v1-0688c568c564c858',
}

MODEL = {'name': 'Qwen/Qwen3.6-35B-A3B', 'revision': '995ad96eacd98c81ed38be0c5b274b04031597b0',
         'serving': 'inference/qwen3.6-35b-a3b.json', 'vllm': '0.19.0'}
AGENT = {'harbor': '0.25.0 with the patches in release/runtime-patches.json', 'name': 'qwen-coder',
         'qwen_code': '0.26.5'}
NO_AMD64 = 'No linux-amd64 build of this image exists; only the linux-arm64 SIF is published.'

DESCRIPTIONS = {
    'test-v1': {
        'title': 'Frozen test split, v1 measured versions',
        'description': 'The 17 test tasks of split v3-s2-frozen-2026-11-17 at the versions measured in the '
                       'v1 release. Archives are on Release assets-v1-20261112.',
        'protocol': {'attempts': 4, 'harbor_concurrency': 1, 'model': MODEL, 'agent': AGENT,
                     'sampling': 'client temperature 0.6, top_p 0.95, max_tokens 32768, thinking on; '
                                 'server defaults in inference/qwen3.6-35b-a3b.json (top_k 20)'},
        'training_use': 'prohibited: test-split tasks and their trajectories must never be used for training',
    },
    'eval-test-v1': {
        'title': 'LoRA evaluation eval-test-v1 (next-v1 versions of 7 test tasks)',
        'description': 'The 7 test tasks that have a next-v1 version in pre-release handoff-v1-20261117, at '
                       'those versions. The LoRA evaluation ran 8 attempts per task, one trial at a time per '
                       'model server, for the base model and for the adapter. Archives are on pre-release '
                       'handoff-v1-20261117.',
        'protocol': {'attempts': 8, 'harbor_concurrency': 1, 'server_max_num_seqs': 1, 'model': MODEL,
                     'agent': AGENT,
                     'sampling': 'temperature 0.6, top_p 0.95, top_k 20 (server defaults); client max_tokens '
                                 '32768, thinking on',
                     'served_models': {'base': 'qwen3.6-35b-a3b-base', 'adapter': 'qwen3.6-35b-a3b'},
                     'adapter': 'Hugging Face lanczos/Qwen3.6-35B-A3B-dbt-bench-LoRA, served as a runtime '
                                'LoRA by vLLM 0.19.0 (scripts/serve_vllm.sh in that repository)'},
        'training_use': 'prohibited: test-split tasks and their trajectories must never be used for training',
    },
    'train-v1': {
        'title': 'Train split, train-rollout-package-v1 versions',
        'description': 'The 49 train candidates of split v3-s2-frozen-2026-11-17 at the versions of '
                       'train-rollout-package-v1 (23 next-v1 versions, 26 measured versions). Archives are '
                       'on pre-release handoff-v1-20261117.',
        'protocol': {'attempts': 4, 'harbor_concurrency': 1, 'model': MODEL, 'agent': AGENT,
                     'note': 'Templates keep the measured agent and sampling settings; rollout campaigns '
                             'chose their own attempt counts.'},
        'training_use': 'allowed: rollouts generated on these train tasks may be used as training data',
    },
}


def registry_lookup(tag):
    """(registry digest, SIF layer digest, SIF layer size) for one tag, anonymously."""
    _, digest, layers = worker.sif_manifest(tag)
    if len(layers) != 1:
        raise ValueError(f'{tag}: expected exactly one SIF layer')
    return digest, layers[0]['digest'], layers[0]['size']


def image(tag, sif_sha256, size, lookup, recorded=None, recorded_in=None, **extra):
    digest, layer, layer_size = lookup(tag)
    if layer != 'sha256:' + sif_sha256 or layer_size != size:
        raise ValueError(f'{tag}: the registry SIF layer differs from the recorded SHA256/size')
    if recorded and recorded != digest:
        raise ValueError(f'{tag}: registry digest {digest} differs from {recorded} in {recorded_in}')
    return {'available': True, 'tag': tag, 'uri': REGISTRY_URI + tag, 'sif_sha256': sif_sha256, 'bytes': size,
            'registry_digest': digest, 'registry_digest_source': recorded_in if recorded else 'GHCR lookup',
            **extra}


def amd64_image(canonical, platform_images, lookup, **extra):
    found = [e for e in platform_images if e['canonical_asset'] == canonical and e['platform'] == 'linux-amd64'
             and e.get('status') == 'published']
    if not found:
        return {'available': False, 'reason': NO_AMD64}
    if len(found) != 1:
        raise ValueError('Ambiguous amd64 image for ' + canonical)
    e = found[0]
    return image(e['tag'], e['sif_sha256'], e['bytes'], lookup, e['oci_digest'], 'images/platform-images.json',
                 **extra)


def frozen_task(row, split, assets, platform_images, lookup):
    task = assets[row['task_asset']]
    d = task['distribution']
    if task['sha256'] != row['task_tree_sha256'] or task['hash_algorithm'] != 'dbt_bench.io.tree_hash':
        raise ValueError('Task asset differs from the catalog: ' + row['task_key'])
    arm = assets[row['image_asset']]
    di = arm['distribution']
    return {
        'task_key': row['task_key'], 'task_version': row['task_version'], 'source': row['source'],
        'split': split, 'origin': 'v1 measured version (Release assets-v1-20261112)',
        'archive': {'url': d['uri'], 'filename': d['filename'], 'bytes': d['download_bytes'],
                    'sha256': d['download_sha256'], 'extract_subdir': d['extract_subdir'],
                    'tree_sha256': task['sha256'], 'tests_tree_sha256': row['native_tests_sha256']},
        'config_template': {'source': 'catalog/measurement-tasks.json', 'digest': io.digest(row['config_template'])},
        'native_budgets_sec': row['native_budgets'],
        'images': {
            'linux-arm64': image(di['tag'], arm['sha256'], di['download_bytes'], lookup,
                                 di['registry_manifest_digest'], 'release/assets.json'),
            'linux-amd64': amd64_image(row['image_asset'], platform_images, lookup),
        },
    }


def kit_task(t, split, kit, images, assets, platform_images, lookup, templates):
    key, version = t['task_key'], t['task_version']
    source = kit / t['template']['path']
    if io.file_hash(source) != t['template']['sha256']:
        raise ValueError('Kit template differs from its campaign record: ' + key)
    name = f'{key}--{version}.template.json'
    shutil.copyfile(source, templates / name)
    record = images[t['image']['sha256']]
    if t['image']['archive_tag'] not in record['tags'] or not record['published']:
        raise ValueError('Kit image record differs: ' + key)
    canonical = assets.get('image-' + record['sha256'])
    recorded = canonical and canonical['distribution']['tag'] == record['pull_tag']
    tags = sorted(set(record['published_tags']) - {record['pull_tag']})
    arm = image(record['pull_tag'], record['sha256'], record['size'], lookup,
                canonical['distribution']['registry_manifest_digest'] if recorded else None,
                'release/assets.json' if recorded else None,
                task_toml_tag=t['image']['archive_tag'], **({'same_bytes_tags': tags} if tags else {}))
    if canonical:
        amd = amd64_image(canonical['id'], platform_images, lookup,
                          basis='amd64 build registered for the same linux-arm64 image (images/platform-images.json)')
    else:
        amd = {'available': False, 'reason': NO_AMD64}
    entry = {
        'task_key': key, 'task_version': version, 'source': t['source'], 'split': split,
        'origin': ('next-v1 version' if t['next_v1'] else 'measured version, repackaged')
                  + f' ({t["origin_package"]})',
        'archive': {'url': HANDOFF + t['archive']['name'], 'filename': t['archive']['name'],
                    'bytes': t['archive']['size'], 'sha256': t['archive']['sha256'], 'extract_subdir': key,
                    'tree_sha256': t['task_content_sha256'], 'tests_tree_sha256': t['native_tests_sha256']},
        'config_template': {'path': f'{OUTPUT}/templates/{name}', 'sha256': t['template']['sha256']},
        'native_budgets_sec': {'agent': t['agent_timeout_sec'], 'verifier': t['verifier_timeout_sec']},
        'images': {'linux-arm64': arm, 'linux-amd64': amd},
    }
    if t.get('previous_task_version') and t['previous_task_version'] != version:
        entry['previous_task_version'] = t['previous_task_version']
    return entry


def manifest(name, tasks, inputs):
    counts = {arch: sum(1 for t in tasks if t['images'][arch]['available']) for arch in ARCHES}
    return {'schema_version': 1, 'name': name, **DESCRIPTIONS[name],
            'split': {'path': SPLIT, 'sha256': SPLIT_SHA256, 'version': 'v3-s2-frozen-2026-11-17'},
            'generated_by': 'scripts/build_manifests.py', 'inputs': inputs,
            'image_registry': 'ghcr.io/zhuconv/dbt-bench-images',
            'registry_check': 'Every tag resolved anonymously at generation time to this registry digest and '
                              'to one SIF layer with this sif_sha256 and size. The SIF SHA256 is the image '
                              'identity; verify it after every pull.',
            'architectures': {arch: {'tasks_with_image': counts[arch],
                                     'tasks_without_image': sorted(t['task_key'] for t in tasks
                                                                   if not t['images'][arch]['available'])}
                              for arch in ARCHES},
            'task_count': len(tasks), 'tasks': sorted(tasks, key=lambda t: t['task_key'])}


def build(root, kit, output, lookup=registry_lookup):
    """Write the three manifests and the copied templates into output; return the manifests."""
    root, kit, output = Path(root), Path(kit), Path(output)
    if io.file_hash(root / SPLIT) != SPLIT_SHA256:
        raise ValueError('Frozen split changed')
    split = io.read_json(root / SPLIT)['assignments']
    rows = io.read_json(root / 'catalog/measurement-tasks.json')['tasks']
    assets = {a['id']: a for a in io.read_json(root / 'release/assets.json')['assets']}
    platform_images = io.read_json(root / 'images/platform-images.json')['images']
    images = {r['sha256']: r for r in io.read_json(kit / 'campaigns/assets.json')['images']}
    remeasure = io.read_json(kit / 'campaigns/remeasure-next-v1/campaign.json')['tasks']
    rollouts = io.read_json(kit / 'campaigns/rollouts-train-v1/campaign.json')['tasks']
    templates = output / 'templates'
    if templates.exists():
        shutil.rmtree(templates)
    templates.mkdir(parents=True)
    repo_inputs = [io.evidence_ref(root / p, root) for p in
                   (SPLIT, 'catalog/measurement-tasks.json', 'release/assets.json', 'images/platform-images.json')]
    kit_input = {'url': KIT['url'], 'sha256': KIT['sha256'],
                 'files': [io.evidence_ref(kit / p, kit) for p in
                           ('campaigns/assets.json', 'campaigns/remeasure-next-v1/campaign.json',
                            'campaigns/rollouts-train-v1/campaign.json')]}

    test = [frozen_task(r, 'test', assets, platform_images, lookup) for r in rows if split[r['task_key']] == 'test']
    by_key = {t['task_key']: t for t in test}
    picked = [t for t in remeasure if EVAL_TEST_V1.get(t['task_key']) == t['task_version']]
    if len(picked) != len(EVAL_TEST_V1):
        raise ValueError('The kit does not hold every eval-test-v1 version')
    evals = []
    for t in picked:
        if split[t['task_key']] != 'test' or t.get('previous_task_version') != by_key[t['task_key']]['task_version']:
            raise ValueError('eval-test-v1 task is not a next version of a test task: ' + t['task_key'])
        evals.append(kit_task(t, 'test', kit, images, assets, platform_images, lookup, templates))
    train = []
    for t in rollouts:
        if split[t['task_key']] != 'train':
            raise ValueError('Rollout task is not assigned to train: ' + t['task_key'])
        train.append(kit_task(t, 'train', kit, images, assets, platform_images, lookup, templates))
    counts = io.read_json(root / SPLIT)['candidate_split_counts']
    if (len(test), len(train)) != (counts['test'], counts['train']):
        raise ValueError('Manifest sizes differ from the frozen split candidate counts')
    result = {'test-v1': manifest('test-v1', test, repo_inputs),
              'eval-test-v1': manifest('eval-test-v1', evals, repo_inputs + [kit_input]),
              'train-v1': manifest('train-v1', train, repo_inputs + [kit_input])}
    for name, value in result.items():
        io.write_json(output / f'{name}.json', value)
    return result


def open_kit(path, workdir):
    """Verify gpu-kit-v1.tar (downloading it when no path is given) and extract it."""
    if path is None:
        path = Path(workdir) / 'gpu-kit-v1.tar'
        worker.download(KIT['url'], path, KIT['bytes'], KIT['sha256'])
    if io.file_hash(path) != KIT['sha256']:
        raise ValueError('gpu-kit-v1.tar differs from the pinned SHA256')
    with tarfile.open(path) as t:
        t.extractall(workdir, filter='data')
    return Path(workdir) / 'gpu-kit-v1'


def stale_files(new, committed):
    """Relative paths that differ between two manifest directories."""
    def files(d):
        return {p.relative_to(d).as_posix(): p for p in Path(d).rglob('*') if p.is_file()} if Path(d).is_dir() else {}
    a, b = files(new), files(committed)
    return sorted(k for k in a.keys() | b.keys() if k not in a or k not in b or a[k].read_bytes() != b[k].read_bytes())


# DBT Bench v2: one manifest per split, from committed v2 records only.
V2_SPLIT = 'release/splits-v2.json'
V2_ASSETS = 'release/assets-v2.json'
V2_JOBS = {'linux-amd64': 'release/jobs/job-docker.json', 'linux-arm64': 'release/jobs/job-apptainer.json'}
V2_PATCHES = 'release/runtime-patches-v2.json'
V2_CHANGES = 'release/changes'
V2_RELEASE = 'https://github.com/zhuconv/dbt-bench/releases/download/'
DOCKER_REF = 'ghcr.io/zhuconv/dbt-bench-images:'
V2_PROTOCOL = {
    'harbor': '0.25.0 (runtime/uv.lock)',
    'checked_with': 'Harbor oracle and nop agents on every task, one attempt, timeout multiplier 1.0',
    'linux-amd64': 'Docker; scripts/deploy_task.py --backend docker --network no-network; release/jobs/job-docker.json',
    'linux-arm64': 'Apptainer with the patches in release/runtime-patches-v2.json; scripts/deploy_task.py --backend '
                   'apptainer --network keep; release/jobs/job-apptainer.json',
}
V2_LABEL = 'DBT Bench v2.2'   # the manifests' title, description and each task's origin
V2_DESCRIPTIONS = {
    'test-v2': {'title': V2_LABEL + ', test split',
                'description': 'The test tasks of ' + V2_LABEL + '. Archives are on Release {tag}.',
                'training_use': 'prohibited: test-split tasks and their trajectories must never be used for training'},
    'train-v2': {'title': V2_LABEL + ', train split',
                 'description': 'The train tasks of ' + V2_LABEL + '. Archives are on Release {tag}.',
                 'training_use': 'allowed: rollouts generated on these train tasks may be used as training data'},
}


def docker_lookup(tag):
    """(registry digest, config digest, image bytes) of ghcr.io/zhuconv/dbt-bench-images:<tag>, anonymously.

    The config digest is the image id that Docker reports for the pulled image.
    """
    with urllib.request.urlopen(f'{worker.REGISTRY}/token?scope=repository:{worker.IMAGE_REPO}:pull', timeout=60) as r:
        token = json.load(r)['token']
    accept = 'application/vnd.oci.image.manifest.v1+json, application/vnd.docker.distribution.manifest.v2+json'
    with urllib.request.urlopen(worker._registry_request(token, f'manifests/{tag}', accept), timeout=60) as r:
        body, header = r.read(), r.headers.get('Docker-Content-Digest')
    digest = 'sha256:' + hashlib.sha256(body).hexdigest()
    if header and header != digest:
        raise RuntimeError(f'{tag}: the registry digest header does not match the manifest bytes')
    m = json.loads(body)
    if 'config' not in m or 'layers' not in m:
        raise ValueError(f'{tag}: expected a single-platform image manifest')
    return digest, m['config']['digest'], m['config']['size'] + sum(x['size'] for x in m['layers'])


def v2_images(rec, sif_lookup, image_lookup):
    arm, amd = rec['linux-arm64'], rec['linux-amd64']
    digest, config, size = image_lookup(amd['tag'])
    if config != amd['image_id']:
        raise ValueError(f'{amd["tag"]}: the registry image id {config} differs from {amd["image_id"]}')
    if amd.get('registry_digest') and amd['registry_digest'] != digest:
        raise ValueError(f'{amd["tag"]}: registry digest {digest} differs from {amd["registry_digest"]} in {V2_ASSETS}')
    return {
        'linux-arm64': image(arm['tag'], arm['sif_sha256'], arm['bytes'], sif_lookup, arm.get('registry_digest'),
                             V2_ASSETS if arm.get('registry_digest') else None),
        'linux-amd64': {'available': True, 'tag': amd['tag'], 'ref': DOCKER_REF + amd['tag'], 'image_id': config,
                        'bytes': size, 'registry_digest': digest,
                        'registry_digest_source': V2_ASSETS if amd.get('registry_digest') else 'GHCR lookup'},
    }


def v2_task(root, key, label, a, tag, jobs):
    changes = f'{V2_CHANGES}/{key}/CHANGES.md'
    entry = {
        'task_key': key, 'task_version': a['task_version'], 'source': a['source'], 'split': label,
        'origin': f'{V2_LABEL} (Release {tag})',
        'archive': {'url': V2_RELEASE + f'{tag}/{a["filename"]}', 'filename': a['filename'], 'bytes': a['bytes'],
                    'sha256': a['sha256'], 'extract_subdir': key, 'tree_sha256': a['tree_sha256'],
                    'tests_tree_sha256': a['tests_tree_sha256']},
        'job_configs': jobs,
        'native_budgets_sec': {'agent': a['agent_timeout_sec'], 'verifier': a['verifier_timeout_sec']},
        'changes': io.evidence_ref(root / changes, root),
    }
    if 'license' in a:
        entry['license'] = a['license']
    return entry


def manifest_v2(name, tasks, inputs, split_ref, tag, with_images):
    m = {'schema_version': 1, 'name': name,
         **{k: v.format(tag=tag) for k, v in V2_DESCRIPTIONS[name].items()},
         'protocol': V2_PROTOCOL, 'split': split_ref, 'generated_by': 'scripts/build_manifests.py', 'inputs': inputs}
    if with_images:
        m['image_registry'] = 'ghcr.io/zhuconv/dbt-bench-images'
        m['registry_check'] = ('Every tag resolved anonymously at generation time to this registry digest: on '
                               'linux-arm64 to one SIF layer with this sif_sha256 and size, the image identity; on '
                               'linux-amd64 to an image manifest whose config digest is this image_id. Verify the '
                               'identity after every pull.')
        m['architectures'] = {arch: {'tasks_with_image': sum(1 for t in tasks if t['images'][arch]['available']),
                                     'tasks_without_image': sorted(t['task_key'] for t in tasks
                                                                   if not t['images'][arch]['available'])}
                              for arch in ARCHES}
    m['task_count'] = len(tasks)
    m['tasks'] = sorted(tasks, key=lambda t: t['task_key'])
    return m


def build_v2(root, output, sif_lookup=registry_lookup, image_lookup=docker_lookup, with_images=True):
    """Write test-v2.json and train-v2.json into output; return them. with_images=False is for staging
    before the images are pushed: the image entries are left out."""
    root, output = Path(root), Path(output)
    doc = io.read_json(root / V2_SPLIT)
    labels = {t['key']: t['split'] for t in doc['tasks']}
    rec = io.read_json(root / V2_ASSETS)
    if set(rec['archives']) != set(labels):
        raise ValueError(f'{V2_ASSETS} and {V2_SPLIT} name different tasks')
    tag = rec['release_tag']
    jobs = {arch: io.evidence_ref(root / p, root) for arch, p in V2_JOBS.items()}
    inputs = [io.evidence_ref(root / p, root) for p in (V2_SPLIT, V2_ASSETS, *V2_JOBS.values(), V2_PATCHES)]
    split_ref = {**io.evidence_ref(root / V2_SPLIT, root), 'source': doc['source']}
    by_split = {'test': [], 'train': []}
    for key in sorted(labels):
        a = rec['archives'][key]
        t = v2_task(root, key, labels[key], a, tag, jobs)
        if with_images:
            t['images'] = v2_images(rec['images'][a['env_id']], sif_lookup, image_lookup)
        by_split[labels[key]].append(t)
    if any(len(by_split[s]) != doc['counts'][s] for s in by_split):
        raise ValueError(f'Manifest sizes differ from the counts in {V2_SPLIT}')
    result = {f'{s}-v2': manifest_v2(f'{s}-v2', by_split[s], inputs, split_ref, tag, with_images)
              for s in ('test', 'train')}
    output.mkdir(parents=True, exist_ok=True)
    for name, value in result.items():
        io.write_json(output / f'{name}.json', value)
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--gpu-kit', type=Path, help='a downloaded gpu-kit-v1.tar (default: download it)')
    p.add_argument('--check', action='store_true', help='fail if the committed manifests are out of date')
    a = p.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        kit = open_kit(a.gpu_kit, tmp)
        target = Path(tmp) / 'out' if a.check else ROOT / OUTPUT
        result = build(ROOT, kit, target)
        result.update(build_v2(ROOT, target))
        stale = stale_files(target, ROOT / OUTPUT) if a.check else []
    summary = {name: {'tasks': m['task_count'], **{arch: m['architectures'][arch]['tasks_with_image'] for arch in ARCHES}}
               for name, m in result.items()}
    print(json.dumps({'manifests': summary, **({'up_to_date': not stale, 'differs': stale} if a.check else {})}, indent=1))
    return 1 if stale else 0


if __name__ == '__main__':
    raise SystemExit(main())
