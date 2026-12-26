"""Offline unit tests for .github/scripts/pullfrog_final.py URL normalization handling."""
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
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


class StartCacheTests(unittest.TestCase):
    REPO = "Pick-Your-AI/pick-your-ai-sustainability"
    BASE = "1" * 40
    HEAD = "2" * 40

    def setUp(self):
        self.mod = load_pullfrog_final()
        if str(SCRIPTS_DIR) not in sys.path:
            sys.path.insert(0, str(SCRIPTS_DIR))
        self.context = {"pr": 241, "base_ref": "main", "base_sha": self.BASE, "head_sha": self.HEAD,
                        "repository_review_focus": ""}
        self.prior = {
            "id": 4242, "app": {"id": self.mod.ACTIONS_APP_ID}, "conclusion": "success",
            "external_id": f"pf-final-v1:241:{self.BASE}:{self.HEAD}",
            "details_url": f"https://github.com/{self.REPO}/runs/4242",
            "output": {"text": f"Workflow run: https://github.com/{self.REPO}/actions/runs/777"},
        }
        self.run = {"path": ".github/workflows/pullfrog-final.yml", "event": "workflow_dispatch",
                    "head_branch": "main", "head_sha": self.BASE, "conclusion": "success"}
        self.posted = []

    def start(self, answers, verified=True):
        def request(method, path, body=None):
            if method == "POST":
                self.posted.append(body)
                return {"id": 5000}
            for prefix, answer in answers.items():
                if path.startswith(prefix):
                    if isinstance(answer, Exception):
                        raise answer
                    return answer
            raise AssertionError(path)

        keep = ({"wraps": self.mod.verified_previous_check} if verified is None
                else {"return_value": verified})
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "out"
            env = {"DEFAULT_BRANCH": "main", "GITHUB_SHA": self.BASE, "GITHUB_OUTPUT": str(out)}
            with patch.dict(os.environ, env), \
                    patch.object(self.mod, "capture_context", return_value=self.context), \
                    patch.object(self.mod, "packet_digest", return_value="digest"), \
                    patch.object(self.mod, "request", side_effect=request), \
                    patch.object(self.mod, "verified_previous_check", **keep):
                self.mod.start()
            return out.read_text()

    def listing(self):
        return {"total_count": 1, "check_runs": [self.prior]}

    def test_unavailable_prior_run_registers_fresh_check(self):
        out = self.start({"commits/": self.listing(),
                          "actions/runs/777": ValueError("GitHub could not verify or update the final review")})
        self.assertEqual(len(self.posted), 1)
        self.assertIn("cached=false", out)
        self.assertIn("check_id=5000", out)

    def test_unavailable_registration_record_registers_fresh_check(self):
        out = self.start({"commits/": self.listing(), "actions/runs/777": self.run}, verified=False)
        self.assertEqual(len(self.posted), 1)
        self.assertIn("cached=false", out)

    def test_missing_registration_job_registers_fresh_check(self):
        out = self.start({"commits/": self.listing(), "actions/runs/777": self.run,
                          "actions/runs/777/jobs": ValueError("404")}, verified=None)
        self.assertEqual(len(self.posted), 1)
        self.assertIn("cached=false", out)

    def test_failures_reading_registration_record_are_cache_misses(self):
        for error in (ValueError("404"), KeyError("jobs"), subprocess.TimeoutExpired("gh", 45)):
            with self.subTest(error=type(error).__name__), \
                    patch.object(self.mod, "request", return_value=self.run), \
                    patch.object(self.mod, "verified_previous_check", side_effect=error):
                self.assertFalse(self.mod.reusable_check(self.prior, self.context))

    def test_verified_prior_check_is_still_a_cache_hit(self):
        out = self.start({"commits/": self.listing(), "actions/runs/777": self.run})
        self.assertEqual(self.posted, [])
        self.assertIn("cached=true", out)

    def test_prior_run_of_another_commit_is_not_a_cache_hit(self):
        out = self.start({"commits/": self.listing(), "actions/runs/777": self.run | {"head_sha": "3" * 40}})
        self.assertEqual(len(self.posted), 1)
        self.assertIn("cached=false", out)


if __name__ == "__main__":
    unittest.main()
