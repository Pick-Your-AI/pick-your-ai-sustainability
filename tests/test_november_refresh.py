"""Cross-check the November source refresh against its dated evidence."""

import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


def load(name):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


class NovemberRefreshTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = {r["opportunity_id"]: r for r in load("opportunities.json")["records"]}
        cls.pipeline = {r["opportunity_id"]: r for r in load("funding-pipeline.json")["records"]}
        cls.sources = {r["url"]: r for r in load("research-freshness.json")["sources"]}
        cls.nl = load("opportunities/nlnet-programs.json")
        cls.guide = (ROOT / "docs/funding-pipeline.md").read_text(encoding="utf-8")

    def test_calendar_keeps_air_before_second_calls(self):
        self.assertIn("verified December 14", self.guide)
        rows = [line for line in self.guide.splitlines()
                if line.startswith(("| [Knowbility AIR]", "| [NLnet Restack]", "| [NLnet CodeSupply]"))]
        self.assertEqual(len(rows), 3)
        for line, key in zip(rows, ("KNOWBILITY-AIR", "NLNET-RESTACK", "NLNET-CODESUPPLY")):
            self.assertIn(self.records[key]["official_program_url"], line)
            self.assertIn(self.pipeline[key]["verified_deadline"], line)
        self.assertIn("2026-12-21, date only", rows[0])
        self.assertIn("timezone Unknown", rows[0])
        fee = self.records["KNOWBILITY-AIR"]["published_fees"][0]
        self.assertIn(fee["source_display"], rows[0])
        self.assertIn("Payment approval, applicant authority and participation remain unknown", rows[0])
        for line in rows[1:]:
            self.assertIn("2027-01-03 at 12:00 CET (11:00 UTC)", line)

    def test_lfx_and_catalyst_evidence_survives_merge(self):
        for url in ("https://mentorship.linuxfoundation.org/docs", "https://app.lfx.dev/docs/mentorship"):
            self.assertIn("LFX-MENTORSHIP-HOST", self.sources[url]["opportunity_ids"])
            self.assertIsNone(self.sources[url]["last_verified"])
        key = "CATALYST-EXPLORATORY-FUND"
        self.assertIn(key, self.pipeline)
        for url in ("https://researchsoftwarecatalyst.fund/", "https://researchsoftwarecatalyst.fund/apply/",
                    "https://researchsoftwarecatalyst.fund/faq/", self.records[key]["official_application_url"]):
            self.assertIn(key, self.sources[url]["opportunity_ids"])

    def test_partial_reads_preserve_october_checks(self):
        for key in ("NLNET-RESTACK", "NLNET-CODESUPPLY", "OPENAI-RESEARCHER"):
            with self.subTest(key=key):
                record = self.records[key]
                url = record["refresh_review"]["source"] if key == "OPENAI-RESEARCHER" else record["official_program_url"]
                row = self.sources[url]
                self.assertEqual(row["last_verified"], "2026-10-19")
                self.assertNotIn("2026-11-18", row["verification_scope"])
                scopes = {s["last_verified"]: s for s in row["program_scope_observations"]}
                november = scopes["2026-11-18"]
                self.assertEqual(november["opportunity_ids"], [key])
                self.assertIn("pending", november["state"])
                if key == "OPENAI-RESEARCHER":
                    self.assertIn("Japan", november["verification_scope"])
                else:
                    self.assertEqual(row["last_attempted"], "2026-10-19")
                    self.assertIn("2027-01-03", november["verification_scope"])
                    self.assertIn("deadline", scopes["2026-12-14"]["verification_scope"])

    def test_first_call_acceptance(self):
        self.assertIn("first-call assessment", self.guide)
        self.assertIn("full second-call intake review remain pending", self.guide)
        for program in self.nl["programs"][:2]:
            key = program["opportunity_id"]
            record = self.records[key]
            for status in (record["confidence"], self.pipeline[key]["source_review_status"]):
                for term in ("2026-10-19 first-call", "2026-11-18", "2026-12-14", "v2.0", "pending"):
                    self.assertIn(term, status)

    def test_application_and_funded_work_rules_are_separate(self):
        for program in self.nl["programs"][:2]:
            record = self.records[program["opportunity_id"]]
            policy = program["policy_for_second_call"]
            self.assertIn(policy, record["restrictions_and_obligations"])
            self.assertIn("accessibility assistance disclosed in the application", policy)
            self.assertIn("Funded artifacts must be human-authored.", policy)
            self.assertIn("read-only GenAI review is allowed only for funded work", policy)

    def test_deadline_sources_and_access_audit(self):
        ledger = {s["id"]: s for s in self.nl["sources"]}
        self.assertEqual(len(ledger), len(self.nl["sources"]))
        for number in range(1, 21):
            row = ledger[f"N{number:02}"]
            date = "2026-10-19" if number <= 14 else "2026-11-18" if number <= 18 else "2026-12-14"
            self.assertEqual(row["checked_on"], date)
            self.assertTrue(row["kind"] and row["access"])
        self.assertIn("20261103-call.html", ledger["N15"]["url"])
        self.assertEqual(set(self.nl["current_intake"]["source_ids"]), {"N15", "N19", "N20"})
        for program, source in zip(self.nl["programs"], ("N19", "N20")):
            self.assertIn(source, program["source_ids"])
            self.assertEqual(ledger[source]["url"], self.records[program["opportunity_id"]]["official_program_url"])
        self.assertTrue(self.nl["freshness"]["access_failures"])
        audit = next(item for item in self.nl["acceptance_map"] if item["criterion"] == 5)
        for field in (self.nl["freshness"]["limitations"], audit["evidence"]):
            for term in ("N01", "N14", "N15", "N18", "indexed", "failed", "2026-12-14"):
                self.assertIn(term, field)
