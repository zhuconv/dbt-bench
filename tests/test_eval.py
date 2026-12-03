"""bench.py eval against local stand-ins for the Release, GHCR, the model endpoint and Harbor."""
import argparse
from copy import deepcopy
import hashlib
import http.server
import io as stdio
import json
import os
from pathlib import Path
import shutil
import sys
import tarfile
import tempfile
import threading
import unittest
from unittest.mock import patch

from dbt_bench import io

from tests.helpers import REPO, fixture_root, qwen_bundle_fixture

import eval_tools
import worker

TEMPLATE = 'release/manifests/templates/spider2__marketo001--next-v1-ed06c75894452733.template.json'
TASK_TOML = 'version = "1.0"\n[agent]\ntimeout_sec = 60\n[verifier]\ntimeout_sec = 30\n' \
            '[environment]\ndocker_image = "images/fixture.sif"\ncpus = 1\n'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def args_for(output, **changes):
    parser = argparse.ArgumentParser()
    eval_tools.add_arguments(parser)
    a = parser.parse_args(['--output', str(output)])
    for key, value in changes.items():
        setattr(a, key, value)
    return a


class Units(unittest.TestCase):
    def test_task_lists(self):
        manifest = eval_tools.load_manifest('test-v1')[0]
        self.assertEqual(len(eval_tools.select(manifest, None)), 17)
        picked = eval_tools.select(manifest, eval_tools.parse_tasks('spider2__tickit001,ade__ade-bench-ana-eng003'))
        self.assertEqual([t['task_key'] for t in picked], ['spider2__tickit001', 'ade__ade-bench-ana-eng003'])
        with self.assertRaisesRegex(ValueError, 'version'):
            eval_tools.select(manifest, ['spider2__tickit001@next-v1-0688c568c564c858'])
        with self.assertRaisesRegex(ValueError, 'not in manifest'):
            eval_tools.select(manifest, ['spider2__nope'])
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'list.txt'
            p.write_text('# two tasks\nspider2__tickit001  # Spider\n\nade__ade-bench-ana-eng003@original-ac261daddd681974\n')
            self.assertEqual(eval_tools.parse_tasks('@' + str(p)),
                             ['spider2__tickit001', 'ade__ade-bench-ana-eng003@original-ac261daddd681974'])
        with self.assertRaisesRegex(ValueError, 'known manifests: eval-test-v1, test-v1, test-v2, train-v1, train-v2'):
            eval_tools.load_manifest('nope')

    def test_served_name_reaches_qwen_code_unchanged(self):
        from harbor.agents.agent_auth_resolution import parse_model_name
        for served in ('qwen3.6-35b-a3b', 'Qwen/Qwen3.6-35B-A3B', 'hosted_vllm/my-lora', 'gpt-4o'):
            self.assertEqual(parse_model_name(eval_tools.harbor_model_name(served)), ('openai', served))

    def test_harbor_environment(self):
        a = args_for(Path('out'), apptainer_bin=Path('/opt/apptainer/bin'))
        with patch.dict(os.environ, {'LD_PRELOAD': 'libx.so'}):
            os.environ.pop('APPTAINER_IGNORE_FAKEROOT_COMMAND', None)
            env = eval_tools.harbor_environment(a)
            self.assertNotIn('LD_PRELOAD', env)
            self.assertEqual(env['PATH'].split(os.pathsep)[:2], [str(Path(sys.executable).parent), '/opt/apptainer/bin'])
            # The host fakeroot command is left out unless the caller asks for it.
            self.assertEqual(env['APPTAINER_IGNORE_FAKEROOT_COMMAND'], '1')
            os.environ['APPTAINER_IGNORE_FAKEROOT_COMMAND'] = 'false'
            self.assertEqual(eval_tools.harbor_environment(a)['APPTAINER_IGNORE_FAKEROOT_COMMAND'], 'false')

    def test_measurement_and_kit_templates_render_with_only_deployment_changes(self):
        test = eval_tools.load_manifest('test-v1')[0]['tasks'][0]
        kit = eval_tools.load_manifest('eval-test-v1')[0]['tasks'][0]
        with tempfile.TemporaryDirectory() as d:
            a = args_for(Path(d), arch='linux-arm64', base_url='http://10.0.0.5:9000/v1', model='my-model',
                         api_key_env='MY_KEY', qwen_bundle=None)
            for task in (test, kit):
                template = eval_tools.template_for(task)
                c = eval_tools.render(template, Path(d) / 'run', Path(d) / 'task', 3, a)
                agent = c['agents'][0]
                self.assertEqual((agent['base_url'], agent['model_name'], agent['model_api_key_name']),
                                 ('http://10.0.0.5:9000/v1', 'openai/my-model', 'MY_KEY'))
                self.assertEqual((c['job_name'], c['n_attempts'], c['n_concurrent_trials']), ('attempt-03', 1, 1))
                self.assertEqual(c['jobs_dir'], str(Path(d) / 'run/jobs'))
                self.assertEqual(c['tasks'][0]['path'], str(Path(d) / 'task'))
                # Everything else, including sampling, budgets and retries, is the template's.
                same = deepcopy(c)
                for key in ('job_name', 'jobs_dir', 'n_attempts', 'n_concurrent_trials'):
                    same[key] = template[key]
                same['tasks'][0]['path'] = template['tasks'][0]['path']
                for key in ('base_url', 'model_name', 'model_api_key_name'):
                    same['agents'][0][key] = template['agents'][0][key]
                for key in ('installation_bundle', 'installation_bundle_sha256'):
                    same['agents'][0]['kwargs'][key] = template['agents'][0]['kwargs'][key]
                self.assertEqual(same, template)
            oracle = eval_tools.render(eval_tools.template_for(test), Path(d) / 'run', Path(d) / 'task', 1,
                                       args_for(Path(d), agent='oracle'))
            self.assertEqual(oracle['agents'], [{'name': 'oracle'}])

    def test_bundle_is_verified_and_bound(self):
        template = eval_tools.template_for(eval_tools.load_manifest('test-v1')[0]['tasks'][0])
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            fixture_root(root)
            bundle = qwen_bundle_fixture(root)
            a = args_for(root, arch='linux-arm64', base_url='http://127.0.0.1:8000/v1', model='m', qwen_bundle=bundle)
            with patch('release_tools.ROOT', root):
                c = eval_tools.render(template, root / 'run', root / 'task', 1, a)
                self.assertEqual(c['agents'][0]['kwargs']['installation_bundle_sha256'], io.file_hash(bundle))
                (bundle.parent / 'archive').write_text('tampered')
                with self.assertRaisesRegex(ValueError, 'checksum mismatch'):
                    eval_tools.render(template, root / 'run', root / 'task', 1, a)

    def test_attempt_records_and_summary(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)
            run = out / 'runs' / 'k--v'

            def trial(n, **value):
                path = run / 'jobs' / f'attempt-{n:02d}' / f'k__{n}' / 'result.json'
                io.write_json(path, {'trial_name': f'k__{n}', 'id': str(n), **value})

            trial(1, finished_at='t', verifier_result={'rewards': {'reward': 1.0}})
            trial(2, finished_at='t', verifier_result={'rewards': {'reward': 0.0}})
            trial(3, finished_at='t', verifier_result=None, exception_info={'exception_type': 'AgentTimeoutError'})
            trial(4, finished_at=None)
            io.write_json(run / 'jobs/attempt-01/result.json', {'stats': {}})   # job-level file is ignored
            plan = {'manifest': 'm', 'manifest_sha256': 'x', 'arch': 'linux-amd64', 'agent': 'qwen-coder',
                    'model': 'm', 'base_url': 'u', 'attempts': 5,
                    'tasks': [{'task_key': 'k', 'task_version': 'v', 'slug': 'k--v'}]}
            s = eval_tools.summarize(plan, out)
            statuses = [a['status'] for a in s['tasks'][0]['attempts']]
            self.assertEqual(statuses, ['scored', 'scored', 'no_reward', 'incomplete', 'missing'])
            self.assertEqual(s['tasks'][0]['attempts'][2]['exception'], 'AgentTimeoutError')
            self.assertEqual(s['score']['reward_sum'], 1.0)
            self.assertEqual(s['score']['mean_reward'], 0.2)
            self.assertEqual((s['score']['trials_finished'], s['score']['trials_planned']), (3, 5))
            self.assertFalse(s['score']['complete'])
            self.assertIn('TOTAL 1 tasks x 5 attempts: mean native reward 0.200', eval_tools.table(s))


class EndToEnd(unittest.TestCase):
    """Dry run, then a run with a stand-in for `harbor run`, through one synthetic manifest."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        tree = self.tmp / 'src' / 'k1'
        (tree / 'tests').mkdir(parents=True)
        (tree / 'task.toml').write_text(TASK_TOML)
        (tree / 'instruction.md').write_text('Do the fixture task.\n')
        (tree / 'tests' / 'test.sh').write_text('#!/bin/sh\necho 1 > /logs/verifier/reward.txt\n')
        (tree / 'tests' / 'test.sh').chmod(0o755)
        buf = stdio.BytesIO()
        with tarfile.open(fileobj=buf, mode='w:gz') as t:
            t.add(tree, arcname='k1')
        self.archive = buf.getvalue()
        self.sif = b'fixture sif bytes'
        self.blobs = {sha(self.sif): self.sif}
        self.served = ['served-model']
        test = self

        class Handler(http.server.BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def send(self, body, ctype='application/octet-stream'):
                self.send_response(200)
                self.send_header('Content-Type', ctype)
                self.send_header('Content-Length', str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def do_GET(self):
                if self.path == '/release/k1.tar.gz':
                    return self.send(test.archive)
                if self.path.startswith('/token'):
                    return self.send(b'{"token": "t"}', 'application/json')
                if '/manifests/' in self.path:
                    layer = {'mediaType': worker.SIF_LAYER, 'digest': 'sha256:' + sha(test.sif), 'size': len(test.sif)}
                    return self.send(json.dumps({'layers': [layer]}).encode(), 'application/vnd.oci.image.manifest.v1+json')
                if '/blobs/sha256:' in self.path:
                    return self.send(test.blobs[self.path.rsplit(':', 1)[1]])
                if self.path == '/v1/models':
                    test.auth = self.headers.get('Authorization')
                    return self.send(json.dumps({'data': [{'id': m} for m in test.served]}).encode(), 'application/json')
                self.send_error(404)

        server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        self.base = f'http://127.0.0.1:{server.server_address[1]}'
        saved = worker.REGISTRY
        self.addCleanup(setattr, worker, 'REGISTRY', saved)
        worker.REGISTRY = self.base
        image = {'available': True, 'tag': 'fixture-tag', 'sif_sha256': sha(self.sif), 'bytes': len(self.sif),
                 'registry_digest': 'sha256:' + '1' * 64, 'uri': 'oras://x'}
        self.manifest = self.tmp / 'fixture.json'
        io.write_json(self.manifest, {'name': 'fixture', 'protocol': {'attempts': 2}, 'tasks': [{
            'task_key': 'k1', 'task_version': 'v1', 'source': 'spider2', 'split': 'test',
            'archive': {'url': self.base + '/release/k1.tar.gz', 'filename': 'k1.tar.gz', 'bytes': len(self.archive),
                        'sha256': sha(self.archive), 'extract_subdir': 'k1', 'tree_sha256': io.tree_hash(tree),
                        'tests_tree_sha256': io.tree_hash(tree / 'tests')},
            'config_template': {'path': TEMPLATE, 'sha256': io.file_hash(REPO / TEMPLATE)},
            'images': {'linux-amd64': image, 'linux-arm64': {'available': False, 'reason': 'none'}}}]})

    def args(self, **changes):
        values = dict(manifest=str(self.manifest), arch='linux-amd64', base_url=self.base + '/v1',
                      model='served-model', api_key_env='FIXTURE_KEY')
        values.update(changes)
        return args_for(self.tmp / 'out', **values)

    def test_dry_run_verifies_without_pulling(self):
        result = eval_tools.evaluate(self.args(dry_run=True))
        self.assertEqual((result['tasks'], result['attempts'], result['configs_validated']), (1, 2, 2))
        out = self.tmp / 'out'
        toml = (out / 'tasks/k1--v1/task.toml').read_text()
        image = out / 'assets/images/linux-amd64' / (sha(self.sif) + '.sif')
        self.assertIn('docker_image = ' + json.dumps(str(image)), toml)
        self.assertFalse(image.exists())                     # not pulled
        plan = io.read_json(out / 'plan.json')
        self.assertTrue(plan['tasks'][0]['registry'])
        self.assertFalse(plan['tasks'][0]['registry']['same_digest_as_manifest'])
        self.assertTrue(any('FIXTURE_KEY' in w for w in result['warnings_for_a_real_run']))

    def test_arch_without_image_and_reused_output_are_refused(self):
        with self.assertRaisesRegex(ValueError, 'No linux-arm64 image for: k1'):
            eval_tools.evaluate(self.args(arch='linux-arm64', dry_run=True))
        eval_tools.evaluate(self.args(dry_run=True))
        with self.assertRaisesRegex(ValueError, 'different evaluation'):
            eval_tools.evaluate(self.args(dry_run=True, model='another-model'))

    def test_tampered_archive_is_rejected(self):
        self.archive = self.archive[:-1] + bytes([self.archive[-1] ^ 1])
        with self.assertRaises(RuntimeError):
            eval_tools.evaluate(self.args(dry_run=True))

    def test_run_scores_resumes_and_checks_the_endpoint(self):
        calls = []

        class FakeHarbor:
            """Stands in for `harbor run -c`: one finished trial per attempt, reward 1 then 0."""
            def __init__(self, argv, **kwargs):
                config = io.read_json(argv[-1])
                calls.append((config['job_name'], kwargs['env'].get('FIXTURE_KEY')))
                job = Path(config['jobs_dir']) / config['job_name']
                reward = 1.0 if config['job_name'] == 'attempt-01' else 0.0
                io.write_json(job / 'k1__abc' / 'result.json', {'trial_name': 'k1__abc', 'id': config['job_name'],
                              'finished_at': 'now', 'verifier_result': {'rewards': {'reward': reward}}})
                self.returncode = 0

            def wait(self):
                return 0

        with patch.dict(os.environ, {'FIXTURE_KEY': 'not-a-real-key'}), \
                patch('eval_tools.run_checks', return_value=[]), \
                patch('eval_tools.subprocess.Popen', FakeHarbor):
            self.served = ['other-model']
            with self.assertRaisesRegex(ValueError, 'not .served-model.'):
                eval_tools.evaluate(self.args())
            self.served = ['served-model']
            stale = self.tmp / 'out/runs/k1--v1/jobs/attempt-02/k1__old'
            io.write_json(stale / 'result.json', {'trial_name': 'k1__old', 'finished_at': None})
            result = eval_tools.evaluate(self.args())
            self.assertEqual(self.auth, 'Bearer not-a-real-key')
            self.assertEqual(result['score']['mean_reward'], 0.5)
            self.assertTrue(result['score']['complete'])
            self.assertEqual(calls, [('attempt-01', 'not-a-real-key'), ('attempt-02', 'not-a-real-key')])
            self.assertTrue((self.tmp / 'out/runs/k1--v1/jobs/attempt-02.incomplete-1').is_dir())
            image = self.tmp / 'out/assets/images/linux-amd64' / (sha(self.sif) + '.sif')
            self.assertEqual(image.read_bytes(), self.sif)
            # Same command again: nothing left to run; more attempts run only the new ones.
            eval_tools.evaluate(self.args())
            self.assertEqual(len(calls), 2)
            result = eval_tools.evaluate(self.args(attempts=3))
            self.assertEqual(calls[-1][0], 'attempt-03')
            self.assertAlmostEqual(result['score']['mean_reward'], 1 / 3)
        summary = io.read_json(self.tmp / 'out/summary.json')
        self.assertEqual([a['reward'] for a in summary['tasks'][0]['attempts']], [1.0, 0.0, 0.0])
        self.assertNotIn('not-a-real-key', json.dumps(summary) + (self.tmp / 'out/plan.json').read_text())


if __name__ == '__main__':
    unittest.main()
