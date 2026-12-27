"""Receiving evidence for the AIR and Lawyers Alliance assessments."""
import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
AIR = "KNOWBILITY-AIR"
LAWYERS = "LAWYERS-ALLIANCE-NYC"
RULES = "https://knowbility.org/programs/air/rally-rules"


def load(name):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


class AssistanceReceivingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = {r["opportunity_id"]: r for r in load("opportunities.json")["records"]}
        cls.pipeline = {r["opportunity_id"]: r for r in load("funding-pipeline.json")["records"]}
        cls.sources = {r["url"]: r for r in load("research-freshness.json")["sources"]}

    def test_alias_search_identifies_the_reviewed_parent(self):
        # CI uses a shallow checkout. Pin the reviewed register without requiring its history.
        for key in (AIR, LAWYERS):
            with self.subTest(key=key):
                search = self.records[key]["duplicate_search"]
                self.assertIn(key, search["aliases_checked"])
                self.assertIsNone(search["canonical_match"])
                for term in ("2f253ffe30fa870418809bdc2fa0a57d02dc7acb", "63 records",
                             "data/opportunities.json", "case-insensitive", "word boundaries"):
                    self.assertIn(term, search["scope"])

    def test_air_requires_a_site_project(self):
        fit = self.records[AIR]["fit_with_pick_your_ai"]
        for term in ("one-page", "expected", "at least six pages", "home navigation",
                     "search", "contact page", "web form", "handoff", "training"):
            self.assertIn(term, fit)

    def test_air_supplement_is_limited_to_rally_rules(self):
        air = self.records[AIR]
        sources = {s["url"]: s for s in air["sources"]}
        program = air["official_program_url"]
        for row in (sources[program], self.sources[program]):
            self.assertEqual(row["last_verified"], "2026-11-17")
        for row, field in ((sources[RULES], "scope"), (self.sources[RULES], "verification_scope")):
            prior = row["observation_history"][0]
            self.assertEqual(prior["last_verified"], "2026-11-17")
            self.assertIn("orientation", prior["scope"])
            self.assertIn("logo", prior["scope"])
            self.assertEqual(row["last_verified"], "2026-11-18")
            for term in ("2026-11-18 UTC", "maintainable", "six pages", "search",
                         "web form", "logo", "migration", "handoff", "training"):
                self.assertIn(term, row[field])
        scoped = self.sources[RULES]["program_scope_observations"]
        rules_read = next(row for row in scoped if AIR in row["opportunity_ids"]
                          and row["last_verified"] == "2026-11-18")
        self.assertIn("fee approval", rules_read["verification_scope"])
        note = air["evidence_provenance"]["rules_supplement"]
        self.assertIn("21764438247149391afa2e213f3e3afbf3b75af9", note)
        self.assertIn(note, self.sources[RULES]["provenance"])
        self.assertIn("2026-11-18 UTC", self.pipeline[AIR]["source_review_status"])

    def test_air_supplement_cites_dated_s8_revision(self):
        air = self.records[AIR]
        note = air["public_source_supplement_2026_11_18"]["standalone_note"]
        self.assertIn("/21764438247149391afa2e213f3e3afbf3b75af9/", note)
        self.assertEqual(note, air["evidence_provenance"]["rules_supplement"])

    def test_endpoint_roles_and_dispositions(self):
        for key in (AIR, LAWYERS):
            with self.subTest(key=key):
                record = self.records[key]
                for url in record["source_urls"]:
                    roles = self.sources[url]["source_roles"]
                    self.assertIn("governing_source_evidence", roles)
                    self.assertEqual("program_endpoint" in roles, url == record["official_program_url"])
                self.assertTrue(record["score_reason"])
                self.assertEqual(record["recommended_disposition"], self.pipeline[key]["disposition"])
