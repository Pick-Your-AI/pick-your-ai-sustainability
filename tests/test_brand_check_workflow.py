"""Check the concurrency settings of the brand-check caller workflow offline."""
import re
import unittest
from pathlib import Path

import yaml

WORKFLOW = Path(__file__).resolve().parents[1] / '.github/workflows/brand-check.yml'


def expression(text, context):
    """Evaluate the small subset of GitHub expressions the group and cancel setting use."""
    def one(match):
        source = match.group(1).strip()
        source = re.sub(r'github\.(\w+)', lambda m: repr(context[m.group(1)]), source)
        source = source.replace('&&', ' and ').replace('||', ' or ')
        if re.search(r'[^\w\s\'/.\-=!<>()]', source):
            raise AssertionError('Unsupported expression: ' + match.group(1))
        return str(eval(source, {'__builtins__': {}}))  # noqa: S307 - own workflow text
    return re.sub(r'\$\{\{(.*?)\}\}', one, str(text))


class BrandCheckConcurrency(unittest.TestCase):
    def setUp(self):
        self.concurrency = yaml.safe_load(WORKFLOW.read_text())['concurrency']

    def run_settings(self, event, ref, run_id):
        context = {'workflow': 'brand-check', 'event_name': event, 'ref': ref, 'run_id': run_id}
        return (expression(self.concurrency['group'], context),
                expression(self.concurrency['cancel-in-progress'], context))

    def test_pull_request_runs_share_a_group_and_are_cancelled(self):
        first = self.run_settings('pull_request', 'refs/pull/7/merge', 101)
        second = self.run_settings('pull_request', 'refs/pull/7/merge', 102)
        self.assertEqual(first[0], second[0])
        self.assertEqual(first[1], 'True')
        other = self.run_settings('pull_request', 'refs/pull/8/merge', 103)
        self.assertNotEqual(first[0], other[0])

    def test_each_push_to_main_has_its_own_group_and_is_not_cancelled(self):
        # A shared group lets a third push replace the second push's pending run.
        groups = {self.run_settings('push', 'refs/heads/main', run_id)[0] for run_id in (201, 202, 203)}
        self.assertEqual(len(groups), 3)
        self.assertEqual(self.run_settings('push', 'refs/heads/main', 201)[1], 'False')

    def test_push_and_pull_request_groups_never_meet(self):
        push = self.run_settings('push', 'refs/heads/main', 301)[0]
        pull = self.run_settings('pull_request', 'refs/pull/7/merge', 301)[0]
        self.assertNotEqual(push, pull)


if __name__ == '__main__':
    unittest.main()
