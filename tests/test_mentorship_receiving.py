"""Check the E08-05 records against the issue readback and dated mentorship memo."""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from scripts.check_source_freshness import build_report


DATA = Path(__file__).resolve().parents[1] / "data"
GSOC = "GSOC-MENTOR-ORG"
LFX = "LFX-MENTORSHIP-HOST"


def load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


class MentorshipReceivingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = {r["opportunity_id"]: r for r in load("opportunities.json")["records"]}
        cls.pipeline = {r["opportunity_id"]: r for r in load("funding-pipeline.json")["records"]}
        cls.freshness = load("research-freshness.json")
        cls.sources = {r["url"]: r for r in cls.freshness["sources"]}

    def test_issue_66_remains_blocked_pending_project_reconciliation(self):
        issue = "https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/66"
        for key in (GSOC, LFX):
            with self.subTest(program=key):
                record, row = self.records[key], self.pipeline[key]
                self.assertEqual(record["owning_research_key"], "E08-05")
                self.assertEqual(record["linked_github_research_issue"], issue)
                self.assertEqual(row["owning_research_issue"], issue)
                self.assertEqual(record["work_status"], "Blocked")
                self.assertEqual(row["research_status"], "Blocked")
                self.assertEqual(record["opportunity_stage"], "Discovered")
                self.assertEqual(row["opportunity_stage"], "Discovered")

    def test_gsoc_closure_is_historical(self):
        record = self.records[GSOC]
        for status in (record["eligibility_status"], record["applicant_qualification_status"],
                       self.pipeline[GSOC]["eligibility"]):
            self.assertIn("Unknown eligibility and current intake", status)
        self.assertIn("Unknown", record["gate"])
        self.assertIn("current intake", record["gate"])
        self.assertNotIn("closed", record["gate"])
        self.assertIn("2026-10-19", record["current_disposition"])
        self.assertIn("2026-10-19", self.pipeline[GSOC]["eligibility"])
        for evidence in (record["application_status"], *record["eligibility_conditions"],
                         *record["published_qualification_requirements"], *record["source_evidence"]):
            if "closed" in evidence:
                self.assertIn("2026-10-19", evidence)
        self.assertIn("closed", record["application_status"])

    def test_unread_rules_and_portal_remain_in_plan(self):
        plan = build_report(self.freshness, {}, datetime.now(timezone.utc), None)
        planned = {r["url"]: r["opportunity_ids"] for r in plan["sources"]}
        for key, url in (
            (GSOC, "https://developers.google.com/open-source/gsoc/rules"),
            (GSOC, "https://summerofcode.withgoogle.com/rules/"),
            (LFX, "https://mentorship.lfx.linuxfoundation.org/"),
        ):
            with self.subTest(url=url):
                self.assertIn(key, planned[url])
                row = self.sources[url]
                self.assertIsNone(row["last_verified"])
                self.assertEqual(row["last_attempted"], "2026-10-19")
                self.assertIn("unverified_research_endpoint", row["source_roles"])
                self.assertIn(self.records[LFX]["evidence_provenance"]["standalone_note"],
                              row["provenance"])

    def test_lfx_receiving_metadata_and_roles(self):
        record = self.records[LFX]
        self.assertEqual(record["schema_version"], "sustainability-opportunity/v1")
        self.assertEqual(record["duplicate_search"]["canonical_match"], LFX)
        self.assertEqual(record["review"]["decision"], "Receiving findings acceptance pending")
        for url in record["source_urls"]:
            for kind in ("program", "application"):
                self.assertEqual(f"{kind}_endpoint" in self.sources[url]["source_roles"],
                                 url == record[f"official_{kind}_url"])

    def test_rules_and_successor_hubs_have_one_row_each(self):
        urls = [row["url"] for row in self.freshness["sources"]]
        for key, url in (
            (GSOC, "https://developers.google.com/open-source/gsoc/rules"),
            (GSOC, "https://summerofcode.withgoogle.com/rules/"),
            (LFX, "https://mentorship.linuxfoundation.org/docs"),
            (LFX, "https://app.lfx.dev/docs/mentorship"),
        ):
            with self.subTest(url=url):
                self.assertEqual(urls.count(url), 1)
                self.assertIn(url, self.records[key]["source_urls"])
                self.assertIn(url, self.records[key]["source_refs"])
                self.assertIsNone(self.sources[url]["last_verified"])

    def test_lfx_redirects_update_attempts_without_verifying_content(self):
        stub = "https://docs.linuxfoundation.org/lfx/mentorship"
        for path in (
            "administrators/enroll-your-program",
            "administrators/open-close-mentorship-applications",
            "administrators",
            "mentors",
            "mentee-guide/am-i-eligible",
            "mentor-guide/mentorship-faqs",
            "standards-of-excellence",
            "mentee-guide/code-of-conduct",
        ):
            with self.subTest(path=path):
                url = f"{stub}/{path}"
                row = self.sources[url]
                redirect = next(obs for obs in row["freshness_review_observations"]
                                if obs["access_date"] == "2026-12-21")
                self.assertEqual(redirect["url"], url)
                self.assertEqual(redirect["final_url"], stub)
                self.assertIsNone(redirect["successful_check_date"])
                self.assertFalse(redirect["claim_verified"])
                self.assertEqual(row["last_attempted"], redirect["access_date"])
                self.assertEqual(row["last_verified"], "2026-10-19")
                self.assertIn("2026-10-19", [obs["last_attempted"] for obs in row["history"]])
