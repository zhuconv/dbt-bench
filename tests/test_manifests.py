"""release/manifests/ agrees with the frozen split and the recorded release files."""
import json
from pathlib import Path
import re
import shutil
import tempfile
import unittest

from dbt_bench.io import digest, file_hash, read_json, write_json

from tests.helpers import REPO

import build_manifests

MANIFESTS = REPO / 'release/manifests'
HEX = re.compile(r'[0-9a-f]{64}')


def load(name):
    return read_json(MANIFESTS / f'{name}.json')


class CommittedManifests(unittest.TestCase):
    def setUp(self):
        self.split = read_json(REPO / 'catalog/splits-v3-s2-frozen-2026-11-17.json')['assignments']
        self.rows = {r['task_key']: r for r in read_json(REPO / 'catalog/measurement-tasks.json')['tasks']}

    def test_test_v1_is_the_frozen_test_split_at_measured_versions(self):
        m = load('test-v1')
        keys = sorted(k for k in self.rows if self.split[k] == 'test')
        self.assertEqual([t['task_key'] for t in m['tasks']], keys)
        assets = {a['id']: a for a in read_json(REPO / 'release/assets.json')['assets']}
        for t in m['tasks']:
            row = self.rows[t['task_key']]
            self.assertEqual(t['task_version'], row['task_version'])
            self.assertEqual(t['archive']['tree_sha256'], row['task_tree_sha256'])
            self.assertEqual(t['archive']['sha256'], assets[row['task_asset']]['distribution']['download_sha256'])
            self.assertEqual(t['config_template'], {'source': 'catalog/measurement-tasks.json',
                                                    'digest': digest(row['config_template'])})
            self.assertEqual(t['images']['linux-arm64']['sif_sha256'], assets[row['image_asset']]['sha256'])
            self.assertTrue(t['images']['linux-amd64']['available'])

    def test_eval_test_v1_are_next_versions_of_test_tasks(self):
        test = {t['task_key']: t['task_version'] for t in load('test-v1')['tasks']}
        m = load('eval-test-v1')
        self.assertEqual({t['task_key']: t['task_version'] for t in m['tasks']}, build_manifests.EVAL_TEST_V1)
        for t in m['tasks']:
            self.assertEqual(self.split[t['task_key']], 'test')
            self.assertEqual(t['previous_task_version'], test[t['task_key']])
        self.assertEqual(m['protocol']['attempts'], 8)
        self.assertEqual(sorted(m['architectures']['linux-amd64']['tasks_without_image']),
                         ['spider2__marketo001', 'spider2__recharge002', 'spider2__shopify002', 'spider2__tickit001'])

    def test_train_v1_is_the_train_candidates(self):
        m = load('train-v1')
        self.assertEqual(m['task_count'], 49)
        keys = {t['task_key'] for t in m['tasks']}
        self.assertTrue(all(self.split[k] == 'train' for k in keys))
        measured_train = {k for k in self.rows if self.split[k] == 'train'}
        self.assertEqual(measured_train - keys, {'deb__dbt-retail-task-01-channel-revenue'})

    def test_every_entry_is_complete(self):
        for name in ('test-v1', 'eval-test-v1', 'train-v1'):
            m = load(name)
            self.assertEqual(m['task_count'], len(m['tasks']))
            for t in m['tasks']:
                a = t['archive']
                self.assertTrue(a['url'].startswith('https://github.com/zhuconv/dbt-bench/releases/download/'))
                self.assertTrue(a['url'].endswith('/' + a['filename']))
                for field in ('sha256', 'tree_sha256', 'tests_tree_sha256'):
                    self.assertRegex(a[field], HEX)
                self.assertGreater(a['bytes'], 0)
                ref = t['config_template']
                if 'path' in ref:
                    self.assertEqual(file_hash(REPO / ref['path']), ref['sha256'], ref['path'])
                for arch in build_manifests.ARCHES:
                    image = t['images'][arch]
                    if image['available']:
                        self.assertRegex(image['sif_sha256'], HEX)
                        self.assertRegex(image['registry_digest'], r'^sha256:[0-9a-f]{64}$')
                        self.assertEqual(image['uri'], 'oras://ghcr.io/zhuconv/dbt-bench-images:' + image['tag'])
                    else:
                        self.assertTrue(image['reason'])

    def test_templates_are_exactly_the_referenced_ones(self):
        used = {Path(t['config_template']['path']).name for name in ('eval-test-v1', 'train-v1')
                for t in load(name)['tasks']}
        self.assertEqual(used, {p.name for p in (MANIFESTS / 'templates').iterdir()})

    def test_no_personal_paths(self):
        pattern = re.compile(r'/scratch/|/work/|/home1/|jiajunzhu|zhiqluo')
        for path in MANIFESTS.rglob('*.json'):
            self.assertIsNone(pattern.search(path.read_text()), path)


class Builder(unittest.TestCase):
    """build() reproduces the committed manifests from a kit rebuilt out of them."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        self.digests = {}
        for name in ('test-v1', 'eval-test-v1', 'train-v1'):
            for t in load(name)['tasks']:
                for image in t['images'].values():
                    if image['available']:
                        self.digests[image['tag']] = (image['registry_digest'], 'sha256:' + image['sif_sha256'],
                                                      image['bytes'])
        kit = self.tmp / 'kit'
        (kit / 'campaigns/templates').mkdir(parents=True)
        images = {}

        def campaign_task(t, origin):
            name = Path(t['config_template']['path']).name
            shutil.copyfile(REPO / t['config_template']['path'], kit / 'campaigns/templates' / name)
            arm = t['images']['linux-arm64']
            tags = sorted({arm['tag'], arm['task_toml_tag'], *arm.get('same_bytes_tags', [])})
            images[arm['sif_sha256']] = {'sha256': arm['sif_sha256'], 'pull_tag': arm['tag'], 'tags': tags,
                                         'published_tags': sorted({arm['tag'], *arm.get('same_bytes_tags', [])}),
                                         'published': True, 'size': arm['bytes']}
            return {'task_key': t['task_key'], 'task_version': t['task_version'], 'source': t['source'],
                    'next_v1': t['origin'].startswith('next-v1'), 'origin_package': origin(t),
                    'archive': {'name': t['archive']['filename'], 'size': t['archive']['bytes'],
                                'sha256': t['archive']['sha256']},
                    'task_content_sha256': t['archive']['tree_sha256'],
                    'native_tests_sha256': t['archive']['tests_tree_sha256'],
                    'image': {'sha256': arm['sif_sha256'], 'archive_tag': arm['task_toml_tag']},
                    'template': {'path': 'campaigns/templates/' + name, 'sha256': t['config_template']['sha256']},
                    'agent_timeout_sec': t['native_budgets_sec']['agent'],
                    'verifier_timeout_sec': t['native_budgets_sec']['verifier'],
                    'previous_task_version': t.get('previous_task_version', t['task_version'])}

        package = lambda t: t['origin'].split('(')[1].rstrip(')')
        write_json(kit / 'campaigns/remeasure-next-v1/campaign.json',
                   {'tasks': [campaign_task(t, package) for t in load('eval-test-v1')['tasks']]})
        write_json(kit / 'campaigns/rollouts-train-v1/campaign.json',
                   {'tasks': [campaign_task(t, package) for t in load('train-v1')['tasks']]})
        write_json(kit / 'campaigns/assets.json', {'images': list(images.values())})
        self.kit = kit

    def lookup(self, tag):
        return self.digests[tag]

    def test_round_trip(self):
        out = self.tmp / 'out'
        built = build_manifests.build(REPO, self.kit, out, lookup=self.lookup)
        for name, value in built.items():
            committed = load(name)
            # The kit file hashes describe the real kit, not this reconstruction.
            self.assertEqual({k: v for k, v in value.items() if k != 'inputs'},
                             {k: v for k, v in committed.items() if k != 'inputs'}, name)
        self.assertEqual(build_manifests.stale_files(out / 'templates', MANIFESTS / 'templates'), [])

    def test_registry_layer_must_match_the_recorded_sif(self):
        tag = next(iter(self.digests))
        digest_, layer, size = self.digests[tag]
        self.digests[tag] = (digest_, layer, size + 1)
        with self.assertRaisesRegex(ValueError, 'SIF layer differs'):
            build_manifests.build(REPO, self.kit, self.tmp / 'out', lookup=self.lookup)

    def test_recorded_digest_must_not_change(self):
        tag = load('test-v1')['tasks'][0]['images']['linux-arm64']['tag']
        _, layer, size = self.digests[tag]
        self.digests[tag] = ('sha256:' + '0' * 64, layer, size)
        with self.assertRaisesRegex(ValueError, 'differs from'):
            build_manifests.build(REPO, self.kit, self.tmp / 'out', lookup=self.lookup)


if __name__ == '__main__':
    unittest.main()
