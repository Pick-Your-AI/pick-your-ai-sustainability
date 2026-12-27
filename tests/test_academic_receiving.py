"""Check the three E08-02 courses against the academic comparison."""
import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
COURSES = {
    "GATECH-CS-JUNIOR-DESIGN": ("G1", "G4", "G5"),
    "UW-ISCHOOL-MSIM-CAPSTONE": ("U1", "U2", "U3", "U12"),
    "CMU-MSE-SS-PRACTICUM": ("C1", "C2", "C3", "C4"),
}


def load(name):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


class AcademicReceivingTests(unittest.TestCase):
    def test_register_and_pipeline_keep_both_batches(self):
        records = {r["opportunity_id"]: r for r in load("opportunities.json")["records"]}
        pipeline = {r["opportunity_id"]: r for r in load("funding-pipeline.json")["records"]}
        self.assertEqual(records.keys(), pipeline.keys())
        self.assertIn("CATALYST-EXPLORATORY-FUND", records)
        for course in COURSES:
            with self.subTest(course=course):
                record = records[course]
                self.assertEqual(record["schema_version"], "sustainability-opportunity/v1")
                self.assertEqual(record["duplicate_search"]["canonical_match"], course)
                self.assertEqual(record["owning_research_key"], "E08-02")
                self.assertEqual(pipeline[course]["opportunity_stage"], record["opportunity_stage"])
                if record["source_review_status"].endswith("receiving acceptance pending."):
                    self.assertIsNone(record["review"]["reviewer"])
                    self.assertIsNone(record["review"]["reviewed_revision"])

    def test_course_sources_and_endpoint_roles(self):
        note = (ROOT / "research/partnerships/academic-partners.md").read_text(encoding="utf-8")
        urls = dict(re.findall(r"^\[([GUC]\d+)\]: (\S+)", note, re.MULTILINE))
        records = {r["opportunity_id"]: r for r in load("opportunities.json")["records"]}
        sources = {r["url"]: r for r in load("research-freshness.json")["sources"]}
        for course, keys in COURSES.items():
            record = records[course]
            self.assertLessEqual({urls[k] for k in keys}, set(record["source_urls"]))
            for key in keys:
                with self.subTest(course=course, source=key):
                    row = sources[urls[key]]
                    self.assertIn(course, row["opportunity_ids"])
                    for kind in ("program", "application"):
                        self.assertEqual(f"{kind}_endpoint" in row["source_roles"],
                                         urls[key] == record[f"official_{kind}_url"])
                    if row["last_attempted"] == "2026-10-19":
                        if key in {"G4", "G5", "U12"}:
                            self.assertIsNone(row["last_verified"])
                            self.assertIn("unverified_research_endpoint", row["source_roles"])
                        else:
                            self.assertEqual(row["last_verified"], "2026-10-19")
                        if key == "C4":
                            self.assertIn("first page", row["verification_scope"])

    def test_related_uw_sources_keep_their_limited_observations(self):
        sources = {row['url']: row for row in load('research-freshness.json')['sources']}
        expected = {
            'https://ischool.uw.edu/capstone/students/informatics': 'related_program_endpoint',
            'https://ischool.uw.edu/capstone/students/mlis': 'related_program_endpoint',
            'https://www.washington.edu/online/privacy/': 'related_policy_endpoint',
        }
        records = {r['opportunity_id']: r for r in load('opportunities.json')['records']}
        for url, role in expected.items():
            with self.subTest(url=url):
                row = sources[url]
                self.assertEqual(row['source_roles'], [role])
                self.assertIn('UW-ISCHOOL-MSIM-CAPSTONE', row['opportunity_ids'])
                self.assertIn(url, records['UW-ISCHOOL-MSIM-CAPSTONE']['source_urls'])
                self.assertIn(url, records['UW-ISCHOOL-MSIM-CAPSTONE']['source_refs'])
                self.assertEqual(row['last_verified'], '2026-10-19')
                self.assertEqual(row['last_attempted'], '2026-10-19')
        self.assertIn('website', sources['https://www.washington.edu/online/privacy/']['verification_scope'].lower())

    def test_academic_batch_documents_receiving_snapshot(self):
        guide = (ROOT / 'docs/research-freshness-register.md').read_text(encoding='utf-8')
        section = guide.split('## Source-ledger completion: Academic partnership sources and unread application endpoints', 1)[1]
        self.assertIn('all 505 freshness observations from `d7e351a`', section)
        self.assertIn('adds 12 URLs', section)
