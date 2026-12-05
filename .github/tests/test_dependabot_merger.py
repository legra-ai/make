import unittest
from pathlib import Path


GITHUB = Path(__file__).resolve().parents[1]


class DependabotMergerTest(unittest.TestCase):
    def test_merge_is_bound_to_successful_pr_grapharch_build(self):
        workflow = (GITHUB / "workflows/dependabot-merge.yml").read_text()
        self.assertIn("workflow_run:", workflow)
        self.assertIn("workflows: [GraphArch documentation]", workflow)
        self.assertIn("types: [completed]", workflow)
        self.assertIn("workflow_run.conclusion == 'success'", workflow)
        self.assertIn("workflow_run.event == 'pull_request'", workflow)
        self.assertNotIn("pull_request_target:", workflow)
        self.assertNotIn("actions/checkout@", workflow)
        self.assertRegex(workflow, r"merge-tested-dependabot@[0-9a-f]{40}\b")
        self.assertIn("secrets.RELEASE_MERGER_APP_ID", workflow)
        self.assertIn("secrets.RELEASE_MERGER_APP_KEY", workflow)

    def test_dependabot_titles_satisfy_scoped_merge_contract(self):
        policy = (GITHUB / "dependabot.yml").read_text()
        self.assertRegex(policy, r'(?m)^\s+prefix: "ci\(deps\)"\s*$')


if __name__ == "__main__":
    unittest.main()
