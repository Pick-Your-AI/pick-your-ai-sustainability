"""Regression checks for the GPU and research-credit receiving batch."""
import json
import unittest
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
AMD_RESOURCES = "https://developer.amd.com/resources/"
AWS_RESEARCH = "AWS-CLOUD-CREDIT-RESEARCH"
AWS_FAQ = (
    "https://aws.amazon.com/government-education/research-and-technical-computing/"
    "cloud-credit-for-research/faqs/"
)
AWS_TERMS = "https://aws.amazon.com/awscredits/"
RECHECK_DATE = "2026-11-18"


def read_json(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class ReceivingRegisterChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.opportunities = read_json("data/opportunities.json")
        cls.pipeline = read_json("data/funding-pipeline.json")
        cls.freshness = read_json("data/research-freshness.json")
        cls.records = {row["opportunity_id"]: row for row in cls.opportunities["records"]}
        cls.pipeline_rows = {row["opportunity_id"]: row for row in cls.pipeline["records"]}
        cls.sources = {row["url"]: row for row in cls.freshness["sources"]}

    def test_catalyst_and_nlnet_evidence_survives_the_merge(self):
        catalyst_id = "CATALYST-EXPLORATORY-FUND"
        self.assertIn(catalyst_id, self.records)
        catalyst = self.records[catalyst_id]
        self.assertEqual(catalyst["schema_version"], "sustainability-opportunity/v1")
        self.assertIn(catalyst_id, self.pipeline_rows)
        self.assertEqual(len(catalyst["source_urls"]), 3)
        for url in catalyst["source_urls"]:
            self.assertIn(catalyst_id, self.sources[url]["opportunity_ids"])
            self.assertEqual(self.sources[url]["last_verified"], "2026-12-11")
        form = self.sources[catalyst["application_url"]]
        self.assertIn(catalyst_id, form["opportunity_ids"])
        self.assertIsNone(form["last_verified"])

        for program in ("RESTACK", "CODESUPPLY"):
            with self.subTest(program=program):
                record_id = f"NLNET-{program}"
                record = self.records[record_id]
                self.assertEqual(record["verified_deadline"], "2027-01-03")
                self.assertEqual(self.pipeline_rows[record_id]["verified_deadline"], "2027-01-03")
                self.assertEqual(self.sources[record["official_program_url"]]["last_verified"], "2026-12-14")

    def test_register_and_documentation_totals_match_the_merged_rows(self):
        record_count = len(self.records)
        self.assertEqual(self.records.keys(), self.pipeline_rows.keys())
        self.assertEqual(self.opportunities["records_count"], record_count)
        self.assertEqual(self.pipeline["record_count"], record_count)
        self.assertEqual(self.freshness["records_count"], record_count)
        self.assertEqual(self.freshness["source_count"], len(self.sources))

        canonical = {url for row in self.records.values() for url in row["source_urls"]}
        discovery = {source["url"] for row in self.records.values()
                     for source in row.get("discovery_sources", [])}
        referenced = canonical | discovery
        self.assertLessEqual(referenced, self.sources.keys())
        other = len(self.sources) - len(referenced)
        self.assertEqual(self.freshness["source_evidence_url_count"], len(referenced))
        self.assertEqual(self.freshness["additional_unverified_endpoint_count"], other)

        readme = (ROOT / "data/README.md").read_text(encoding="utf-8")
        self.assertIn(f"**{record_count} distinct program/channel records**", readme)
        manual = (ROOT / "docs/funding-pipeline.md").read_text(encoding="utf-8")
        stages = Counter(row["opportunity_stage"] for row in self.pipeline_rows.values())
        self.assertIn(f"The pipeline tracks {record_count} program/channel records", manual)
        self.assertRegex(manual, rf"(?m)^\| Discovered \|[^|]+\| {stages['Discovered']} records\b")
        self.assertRegex(manual, rf"(?m)^\| Verified \|[^|]+\| {stages['Verified']}:")
        guide = (ROOT / "docs/research-freshness-register.md").read_text(encoding="utf-8")
        self.assertIn(f"**{len(self.sources)} distinct source and endpoint URLs** for {record_count}", guide)
        self.assertIn(f"{len(referenced)} referenced URLs ({len(canonical)} canonical", guide)
        self.assertIn(f"{other} other endpoints", guide)

    def test_amd_latest_public_faq_is_separate_from_navigation_attempt(self):
        row = self.sources[AMD_RESOURCES]
        self.assertEqual(row["last_verified"], RECHECK_DATE)
        self.assertEqual(row["last_attempted"], RECHECK_DATE)
        self.assertIn("governing_source_evidence", row["source_roles"])
        history = {item["last_attempted"]: item for item in row["program_scope_observations"]}
        original = history["2026-11-17"]
        self.assertIsNone(original["last_verified"])
        self.assertIn("resources/navigation", original["verification_scope"])
        latest = history[RECHECK_DATE]
        self.assertEqual(latest["last_verified"], RECHECK_DATE)
        self.assertEqual(latest["opportunity_ids"], ["AMD-DEVCLOUD"])
        self.assertIn("Fireworks AI", latest["verification_scope"])
        self.assertIn("emailed redemption link", latest["verification_scope"])

    def test_amd_canonical_offer_carries_the_distinct_expiry_triggers(self):
        record = self.records["AMD-DEVCLOUD"]
        benefit = record["benefit_amount_or_capacity"]
        self.assertEqual(record["benefit"], benefit)
        self.assertIn("30 days from deposit", benefit)
        self.assertIn("30 days from account creation or login through the emailed redemption link", benefit)
        self.assertIn("25 hours/about US$50/10 days", benefit)
        self.assertIn("Unknown", benefit)
        self.assertIn(AMD_RESOURCES, record["public_source_recheck_2026_11_18"]["sources"])
        self.assertIsNone(record["estimated_usable_value"])

    def test_aws_date_reflects_the_parent_faq_read_only(self):
        record = self.records[AWS_RESEARCH]
        row = self.sources[AWS_FAQ]
        self.assertEqual(record["last_verified"], RECHECK_DATE)
        self.assertEqual(row["last_verified"], RECHECK_DATE)
        self.assertEqual(row["last_attempted"], RECHECK_DATE)
        history = {item["last_attempted"]: item for item in row["program_scope_observations"]}
        self.assertIsNone(history["2026-11-17"]["last_verified"])
        self.assertIn("child pages redirected", history["2026-11-17"]["verification_scope"])
        current = history[RECHECK_DATE]
        self.assertEqual(row["verification_scope"], current["verification_scope"])
        for detail in ("institution-issued email", "Greater China", "AWS account number", "No child FAQ"):
            self.assertIn(detail, current["verification_scope"])
        landing = self.sources[record["official_application_url"]]
        self.assertEqual(landing["last_verified"], "2026-11-17")
        self.assertIn("JS form not entered", landing["verification_scope"])

    def test_aws_credit_only_account_restriction_is_scoped_to_research(self):
        record = self.records[AWS_RESEARCH]
        self.assertEqual(record["eligibility_status"], "Unknown")
        for field in ("eligibility_conditions", "restrictions_and_obligations", "source_evidence"):
            with self.subTest(field=field):
                self.assertTrue(any("§4" in item and "voids" in item and "solely" in item
                                    for item in record[field]), record[field])
        self.assertIn("Actual account purpose Unknown", " ".join(record["eligibility_conditions"]))
        self.assertIn(AWS_TERMS, record["public_source_recheck_2026_11_18"]["sources"])
        history = self.sources[AWS_TERMS]["program_scope_observations"]
        research_recheck = next(
            item for item in history if item["last_verified"] == RECHECK_DATE
        )
        self.assertEqual(research_recheck["opportunity_ids"], [AWS_RESEARCH])
        self.assertIn("§4", research_recheck["verification_scope"])
        self.assertTrue(any(item["opportunity_ids"] == ["AWS-OSS-CREDITS"]
                            and item["last_verified"] == "2026-10-19" for item in history))

    def test_new_cloud_credit_records_complete_the_template(self):
        template = read_json("templates/opportunity-record.json")
        for record_id in ("GOOGLE-CLOUD-RESEARCH-CREDITS", AWS_RESEARCH):
            with self.subTest(record=record_id):
                record = self.records[record_id]
                self.assertEqual(template.keys() - {"template_only"} - record.keys(), set())
                for key in ("review", "scoring", "duplicate_search"):
                    self.assertLessEqual(template[key].keys(), record[key].keys())
                self.assertEqual(record["support_type"], "cloud_credit")
                self.assertEqual(record["category"], "software")
                self.assertEqual(record["application_status"], "Unknown")
                self.assertIsNone(record["score"])
                self.assertIsNone(record["estimated_usable_value"])
                self.assertEqual({source["url"] for source in record["sources"]}, set(record["source_urls"]))
