"""Offline unit tests for .github/scripts/pullfrog_final.py URL normalization handling."""
import importlib.util
import json
import os
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = ROOT / ".github" / "scripts"


def load_pullfrog_final():
    spec = importlib.util.spec_from_file_location("pullfrog_final", SCRIPTS_DIR / "pullfrog_final.py")
    module = importlib.util.module_from_spec(spec)
    env = {
        "REPO": "Pick-Your-AI/pick-your-ai-sustainability",
        "GITHUB_RUN_ID": "50975328317",
        "GITHUB_RUN_ATTEMPT": "1",
    }
    with patch.dict(os.environ, env):
        spec.loader.exec_module(module)
    return module


class PullfrogFinalTests(unittest.TestCase):
    def setUp(self):
        self.mod = load_pullfrog_final()
        if str(SCRIPTS_DIR) not in sys.path:
            sys.path.insert(0, str(SCRIPTS_DIR))

    def test_producer_run_accepts_direct_actions_run_url(self):
        record = {
            "id": 999,
            "details_url": "https://github.com/Pick-Your-AI/pick-your-ai-sustainability/actions/runs/50975328317",
            "output": {"text": ""},
        }
        self.assertEqual(self.mod.producer_run(record), "50975328317")

    def test_producer_run_accepts_canonical_check_url_with_workflow_locator(self):
        record = {
            "id": 999,
            "details_url": "https://github.com/Pick-Your-AI/pick-your-ai-sustainability/runs/999",
            "output": {
                "text": "Workflow run: https://github.com/Pick-Your-AI/pick-your-ai-sustainability/actions/runs/50975328317"
            },
        }
        self.assertEqual(self.mod.producer_run(record), "50975328317")

    def test_producer_run_rejects_mismatched_text_on_direct_url(self):
        record = {
            "id": 999,
            "details_url": "https://github.com/Pick-Your-AI/pick-your-ai-sustainability/actions/runs/50975328317",
            "output": {
                "text": "Workflow run: https://github.com/Pick-Your-AI/pick-your-ai-sustainability/actions/runs/11111111111"
            },
        }
        self.assertIsNone(self.mod.producer_run(record))

    def test_finish_requires_attestation_when_details_url_is_canonicalized(self):
        check_id = 4242
        base_sha = "1" * 40
        head_sha = "2" * 40
        ext = f"pf-final-v1:241:{base_sha}:{head_sha}"
        check_record = {
            "id": check_id,
            "app": {"id": self.mod.ACTIONS_APP_ID},
            "name": self.mod.CHECK_NAME,
            "head_sha": head_sha,
            "external_id": ext,
            "details_url": f"https://github.com/Pick-Your-AI/pick-your-ai-sustainability/runs/{check_id}",
            "output": {
                "text": "Workflow run: https://github.com/Pick-Your-AI/pick-your-ai-sustainability/actions/runs/50975328317"
            },
        }
        env = {
            "CHECK_ID": str(check_id),
            "PR": "241",
            "EXPECTED_HEAD": head_sha,
            "EXPECTED_BASE": base_sha,
            "PULLFROG_REVIEW_FOCUS": "focus",
        }
        with patch.dict(os.environ, env), \
                patch.object(self.mod, "request", return_value=check_record), \
                patch.object(self.mod, "verified_previous_check", return_value=False) as mock_verify:
            with self.assertRaisesRegex(ValueError, "Unverified check registration"):
                self.mod.finish()
            mock_verify.assert_called_once()
            called_candidate = mock_verify.call_args[0][2]
            self.assertEqual(called_candidate["repository_review_focus"], "focus")

    def test_finish_rejects_foreign_run_url(self):
        check_id = 4242
        base_sha = "1" * 40
        head_sha = "2" * 40
        ext = f"pf-final-v1:241:{base_sha}:{head_sha}"
        check_record = {
            "id": check_id,
            "app": {"id": self.mod.ACTIONS_APP_ID},
            "name": self.mod.CHECK_NAME,
            "head_sha": head_sha,
            "external_id": ext,
            "details_url": "https://github.com/Pick-Your-AI/pick-your-ai-sustainability/actions/runs/99999999999",
            "output": {"text": ""},
        }
        env = {
            "CHECK_ID": str(check_id),
            "PR": "241",
            "EXPECTED_HEAD": head_sha,
            "EXPECTED_BASE": base_sha,
        }
        with patch.dict(os.environ, env), patch.object(self.mod, "request", return_value=check_record):
            with self.assertRaisesRegex(ValueError, "Check belongs to another workflow run"):
                self.mod.finish()

    def test_publish_step_passes_pullfrog_review_focus(self):
        workflow = (ROOT / ".github" / "workflows" / "pullfrog-final.yml").read_text(encoding="utf-8")
        publish_section = workflow.split("Publish the verdict for the exact candidate", 1)[1]
        self.assertIn("PULLFROG_REVIEW_FOCUS: ${{ vars.PULLFROG_REVIEW_FOCUS }}", publish_section)


if __name__ == "__main__":
    unittest.main()
