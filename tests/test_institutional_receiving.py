"""Check E08-01 against the source index in the standalone comparison."""
import json
import re
import unittest
from datetime import datetime, timezone
from pathlib import Path

from scripts.check_source_freshness import build_report


ROOT = Path(__file__).resolve().parents[1]
PROGRAMS = {
    "E": ("ECLIPSE-PROJECT-HOSTING", 10),
    "A": ("ASF-INCUBATOR", 19),
    "F": ("FFWD-NONPROFIT-ACCELERATOR", 6),
    "G": ("ECHOING-GREEN-FELLOWSHIP", 10),
}


class InstitutionalReceivingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        note = (ROOT / "research/partnerships/institutional-homes.md").read_text(encoding="utf-8")
        cls.urls = dict(re.findall(r"^\[([EAFG]\d+)\]: (\S+)", note, re.MULTILINE))
        data = ROOT / "data"
        register = json.loads((data / "opportunities.json").read_text(encoding="utf-8"))
        cls.records = {row["opportunity_id"]: row for row in register["records"]}
        freshness = json.loads((data / "research-freshness.json").read_text(encoding="utf-8"))
        cls.sources = {row["url"]: row for row in freshness["sources"]}
        plan = build_report(freshness, {}, datetime.now(timezone.utc), check=None)
        cls.planned = {row["url"]: row["opportunity_ids"] for row in plan["sources"]}

    def test_source_membership(self):
        for prefix, (program, count) in PROGRAMS.items():
            with self.subTest(program=program):
                record = self.records[program]
                urls = {self.urls[f"{prefix}{i}"] for i in range(1, count + 1)}
                self.assertEqual(len(urls), count)
                for field in ("source_urls", "source_refs"):
                    self.assertLessEqual(urls, set(record[field]))
                for url in urls:
                    self.assertIn(program, self.planned[url])
                for kind in ("program", "application"):
                    endpoints = {
                        url for url, source in self.sources.items()
                        if program in source["opportunity_ids"]
                        and f"{kind}_endpoint" in source["source_roles"]
                    }
                    self.assertEqual(endpoints, {record[f"official_{kind}_url"]})

    def test_original_access_scopes(self):
        for key, url in self.urls.items():
            with self.subTest(source=key):
                row = self.sources[url]
                self.assertIn(self.records[PROGRAMS[key[0]][0]]["evidence_provenance"]["standalone_note"],
                              row["provenance"])
                self.assertEqual(row["last_attempted"], "2026-10-19")
                if key in ("E10", "F3"):
                    self.assertIsNone(row["last_verified"])
                    self.assertIn("unverified_research_endpoint", row["source_roles"])
                else:
                    self.assertEqual(row["last_verified"], "2026-10-19")
                    self.assertIn("governing_source_evidence", row["source_roles"])
        for key, limit in {"E10": "redirect", "F3": "password", "A3": "template failed",
                           "G3": "no complete individual grant agreement", "G9": "fellow-only",
                           "G10": "only notes 10 and 14"}.items():
            self.assertIn(limit, self.sources[self.urls[key]]["verification_scope"].lower())

    def test_receiving_metadata(self):
        for program, _ in PROGRAMS.values():
            with self.subTest(program=program):
                record = self.records[program]
                self.assertEqual(record["schema_version"], "sustainability-opportunity/v1")
                search = record["duplicate_search"]
                self.assertEqual(search["canonical_match"], program)
                self.assertEqual(search["searched_at"], "2026-11-17")
                for term in ("name", "alias", "domain", "issue", "PR"):
                    self.assertIn(term, search["scope"])
                if record["source_review_status"].endswith("receiving acceptance pending."):
                    self.assertEqual(record["review"], {
                        "decision": "Receiving findings acceptance pending",
                        "reviewer": None,
                        "reviewed_revision": None,
                        "review_url": None,
                    })

    def test_governing_policy_snapshot_date_and_counts(self):
        doc = (ROOT / "docs/research-freshness-register.md").read_text(encoding="utf-8")
        section = doc.split("## Source-ledger completion: Institutional home governing policies", 1)[1]
        section = section.split("\n## ", 1)[0]
        self.assertIn("2026-12-15 receiving snapshot (`3d2695b`)", section)
        additions = {self.urls[f"E{i}"] for i in range(3, 10)}
        additions.update(self.urls[f"A{i}"] for i in range(4, 20))
        self.assertIn("464 previous freshness observations", section)
        self.assertIn(f"{len(additions)} URLs", section)
        self.assertIn(f"{464 + len(additions)} observations", section)

    def test_accelerator_snapshot_counts(self):
        doc = (ROOT / "docs/research-freshness-register.md").read_text(encoding="utf-8")
        section = doc.split("## Source-ledger completion: Nonprofit accelerator and fellowship governing sources", 1)[1]
        section = section.split("\n## ", 1)[0]
        self.assertIn("snapshot `943e47b`", section)
        self.assertIn("487 previous freshness observations from `3d2695b`", section)
        additions = {self.urls[f"F{i}"] for i in range(5, 7)}
        additions.update(self.urls[f"G{i}"] for i in range(3, 11))
        self.assertEqual(len(additions), 10)
        self.assertIn(f"added {len(additions)} URLs", section)
