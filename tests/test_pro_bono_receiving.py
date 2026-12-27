"""Check the E08-04 receiving batch alongside the other funding records."""
import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PROGRAMS = ("TAPROOT-PROBONO", "SFLC-LEGAL", "CATCHAFIRE-NONPROFIT-ACCESS")


def load(name):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


class ProBonoReceivingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.register = load("opportunities.json")
        cls.records = {r["opportunity_id"]: r for r in cls.register["records"]}
        cls.freshness = load("research-freshness.json")
        cls.sources = {r["url"]: r for r in cls.freshness["sources"]}

    def test_combined_register_and_pipeline(self):
        pipeline = load("funding-pipeline.json")
        ids = [r["opportunity_id"] for r in pipeline["records"]]
        self.assertEqual(ids, list(self.records))
        self.assertEqual(len(ids), self.register["records_count"])
        self.assertEqual(len(ids), pipeline["record_count"])
        self.assertEqual(len(ids), self.freshness["records_count"])
        self.assertIn("CATALYST-EXPLORATORY-FUND", ids)
        for key in PROGRAMS:
            with self.subTest(program=key):
                record = self.records[key]
                self.assertEqual(record["owning_research_key"], "E08-04")
                self.assertEqual(record["schema_version"], "sustainability-opportunity/v1")
                self.assertEqual(record["duplicate_search"]["canonical_match"], key)
                if record["review"]["decision"] == "Receiving findings acceptance pending":
                    self.assertIsNone(record["review"]["reviewer"])
                    self.assertIsNone(record["review"]["reviewed_revision"])

    def test_initial_memo_sources_and_endpoint_roles(self):
        memo = (ROOT / "research/partnerships/pro-bono-support.md").read_text(encoding="utf-8")
        for key, labels in zip(PROGRAMS, ("T[1-4]", "S1", "C1")):
            lines = re.findall(rf"^- \*\*{labels}\*\* .*", memo, re.MULTILINE)
            urls = re.findall(r"\]\((https://[^)]+)\)", " ".join(lines))
            self.assertTrue(urls, key)
            record = self.records[key]
            self.assertLessEqual(set(urls), set(record["source_urls"]))
            for url in record["source_urls"]:
                with self.subTest(program=key, url=url):
                    row = self.sources[url]
                    self.assertIn(key, row["opportunity_ids"])
                    self.assertIn("governing_source_evidence", row["source_roles"])
                    for kind in ("program", "application"):
                        self.assertEqual(f"{kind}_endpoint" in row["source_roles"],
                                         url == record[f"official_{kind}_url"])

    def test_sflc_contact_history_keeps_reachability_separate(self):
        row = self.sources["https://softwarefreedom.org/about/contact/"]
        prior, memo, *_ = row["program_scope_observations"]
        self.assertIsNone(prior["last_verified"])
        self.assertEqual(prior["last_attempted"], "2026-10-20")
        self.assertEqual(memo["last_verified"], "2026-11-17")
        self.assertIn("pro-bono-support.md", memo["provenance"][0])

    def test_freshness_membership_totals(self):
        cited = {url for r in self.records.values() for url in r["source_urls"]}
        cited.update(url for url, r in self.sources.items()
                     if "formal_support_discovery_endpoint" in r["source_roles"])
        self.assertLessEqual(cited, self.sources.keys())
        self.assertEqual(len(self.sources), self.freshness["source_count"])
        self.assertEqual(len(cited), self.freshness["source_evidence_url_count"])
        self.assertEqual(len(self.sources.keys() - cited),
                         self.freshness["additional_unverified_endpoint_count"])
