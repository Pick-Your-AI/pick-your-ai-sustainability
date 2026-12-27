import json
import unittest
from pathlib import Path


DATA = Path(__file__).resolve().parents[1] / "data"


class SupportReceivingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        register = json.loads((DATA / "opportunities.json").read_text(encoding="utf-8"))
        freshness = json.loads((DATA / "research-freshness.json").read_text(encoding="utf-8"))
        cls.records = {row["opportunity_id"]: row for row in register["records"]}
        cls.sources = {row["url"]: row for row in freshness["sources"]}
        cls.claude = cls.records["ANTHROPIC-CLAUDE-OSS"]

    def test_claude_offer_dates(self):
        history = self.claude["benefit_history"][0]
        self.assertEqual(history["observed_on"], "2026-10-19")
        self.assertIn("Max 20x", history["benefit"])
        for evidence in self.claude["source_evidence"]:
            if "Max 20x" in evidence:
                self.assertIn(history["observed_on"], evidence)
                self.assertNotIn("Current page", evidence)
        review = self.claude["receiving_public_source_review"]
        self.assertEqual(review["observed_on"], "2026-11-17")
        self.assertIn("six months of Claude Ultra", " ".join(review["facts"]))
        self.assertIn("Claude Ultra", self.claude["benefit"])

    def test_claude_billing_at_expiry(self):
        facts = self.claude["receiving_public_source_review"]["facts"]
        for summary in (facts, self.claude["restrictions_and_obligations"]):
            with self.subTest(summary=summary):
                text = " ".join(summary)
                self.assertIn("paid plan paused for the offer resumes unless canceled", text)
                self.assertIn("Free accounts return to free", text)
        self.assertIn("at least 30 days’ notice before paused paid billing resumes", " ".join(facts))

    def test_support_source_roles(self):
        for key in ("OSTIF-SECURITY", "OPENAI-CODEX-OSS", "ANTHROPIC-CLAUDE-OSS",
                    "SENTRY-OSS-SPONSORSHIP", "CROWDIN-OSS"):
            record = self.records[key]
            for kind in ("program", "application"):
                url = record[f"official_{kind}_url"]
                with self.subTest(program=key, kind=kind):
                    source = self.sources[url]
                    self.assertIn(key, source["opportunity_ids"])
                    self.assertIn(f"{kind}_endpoint", source["source_roles"])
                    if url in record["source_urls"]:
                        self.assertIn("governing_source_evidence", source["source_roles"])

    def test_merge_preserves_support_sources_and_later_main_evidence(self):
        sentry = self.sources["https://sentry.io/pricing/"]
        self.assertEqual(sentry["last_verified"], "2026-10-19")
        self.assertIn("related_product_endpoint", sentry["source_roles"])
        claude = self.sources["https://claude.com/open-source-max"]
        self.assertIsNone(claude["last_verified"])
        self.assertIn(claude["url"], self.claude["source_refs"])
        aws = self.records["AWS-CLOUD-CREDIT-RESEARCH"]
        billing = "https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/useconsolidatedbilling-credits.html"
        self.assertIn(billing, aws["source_urls"])
        self.assertEqual(aws["source_refs"], aws["source_urls"])
        self.assertEqual(self.sources[billing]["last_verified"], "2026-12-27")
        self.assertIn("2026-12-27", aws["public_source_recheck_2026_12_27"]["provenance"][0])
        self.assertIn("CATALYST-EXPLORATORY-FUND", self.records)
