"""The frozen v3-s2 split is published unchanged and agrees with the public catalog."""
import unittest

from dbt_bench.io import digest, file_hash, read_json

from tests.helpers import REPO

FROZEN = REPO / 'catalog/splits-v3-s2-frozen-2026-11-17.json'
FROZEN_SHA256 = '535584b60d5fd6a8cce5906bf648425952887ba2b73067b6a843f30408b98245'


class FrozenSplit(unittest.TestCase):
    def setUp(self):
        self.split = read_json(FROZEN)

    def test_bytes_and_self_hash(self):
        self.assertEqual(file_hash(FROZEN), FROZEN_SHA256)
        self.assertEqual(self.split['version'], 'v3-s2-frozen-2026-11-17')
        self.assertEqual(self.split['status'], 'reviewed_frozen')
        self.assertEqual(digest({k: v for k, v in self.split.items() if k != 'hash'}), self.split['hash'])

    def test_published_citations_match_local_bytes(self):
        # The private repository moved the v2 split and catalog under catalog/history/;
        # here the same bytes are still at their original paths.
        self.assertEqual(self.split['previous_split']['sha256'], file_hash(REPO / 'catalog/splits.json'))
        self.assertEqual(self.split['previous_catalog']['sha256'], file_hash(REPO / 'catalog/tasks.jsonl'))
        rules = self.split['rules']
        self.assertEqual(rules['sha256'], file_hash(REPO / rules['path']))

    def test_test_tasks_are_the_measurement_tasks_assigned_to_test(self):
        tasks = read_json(REPO / 'catalog/measurement-tasks.json')['tasks']
        assigned = self.split['assignments']
        test = sorted(t['task_key'] for t in tasks if assigned[t['task_key']] == 'test')
        train = sorted(t['task_key'] for t in tasks if assigned[t['task_key']] == 'train')
        self.assertEqual(len(test), self.split['candidate_split_counts']['test'])
        self.assertEqual(len(test), 17)
        # 49 train candidates; one more catalog task is assigned train but is no candidate.
        self.assertEqual(len(train), self.split['candidate_split_counts']['train'] + 1)
        self.assertIn('deb__dbt-retail-task-01-channel-revenue', train)

    def test_superseded_split_is_unchanged(self):
        old = read_json(REPO / 'catalog/splits.json')
        self.assertEqual(old['version'], 'v2-family-reviewed-2026-11-05')
        self.assertEqual(old['groups'], self.split['groups'])


if __name__ == '__main__':
    unittest.main()
