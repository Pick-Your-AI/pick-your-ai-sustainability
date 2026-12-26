"""Regression checks for the GPU and research-credit receiving batch."""
import json
import re
import unittest
from collections import Counter
from copy import deepcopy
from datetime import date, timedelta
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
AMD = "AMD-DEVCLOUD"
AMD_GENERAL = "https://www.amd.com/en/developer/resources/cloud-access.html"
AMD_RESOURCES = "https://developer.amd.com/resources/"
GOOGLE_RESEARCH = "GOOGLE-CLOUD-RESEARCH-CREDITS"
GOOGLE_APPLICATION = "https://edu.google.com/programs/credits/research/"
AWS_RESEARCH = "AWS-CLOUD-CREDIT-RESEARCH"
AWS_PROGRAM = (
    "https://aws.amazon.com/government-education/research-and-technical-computing/"
    "cloud-credit-for-research/"
)
AWS_FAQ = AWS_PROGRAM + "faqs/"
AWS_TERMS = "https://aws.amazon.com/awscredits/"
AWS_APPLICATION = "https://pages.awscloud.com/aws-cloud-credit-for-research.html"
RECHECK_DATE = "2026-11-18"
CREDIT_TERMS_RECHECK_DATE = "2026-12-26"
AMD_GENERAL_OFFER = ("25 hours (about US$50)", "10 days from deposit")
AWS_RESEARCH_ROLES = ("full-time faculty or full-time research staff", "graduate, postgraduate or PhD students enrolled")
MERGED_RECORDS = ("CATALYST-EXPLORATORY-FUND", "NLNET-RESTACK", "NLNET-CODESUPPLY")


def read_json(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def observation(row, record_id, attempted_on):
    return next(item for item in row["program_scope_observations"]
                if record_id in item["opportunity_ids"] and item["last_attempted"] == attempted_on)


class ReceivingRegisterChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.opportunities = read_json("data/opportunities.json")
        cls.pipeline = read_json("data/funding-pipeline.json")
        cls.freshness = read_json("data/research-freshness.json")
        cls.records = {row["opportunity_id"]: row for row in cls.opportunities["records"]}
        cls.pipeline_rows = {row["opportunity_id"]: row for row in cls.pipeline["records"]}
        cls.sources = {row["url"]: row for row in cls.freshness["sources"]}

    def assert_current_register_consistency(self, records, pipeline_rows, sources):
        for record_id in (*MERGED_RECORDS, AMD, AWS_RESEARCH):
            with self.subTest(record=record_id):
                record = records[record_id]
                self.assertEqual(record["schema_version"], "sustainability-opportunity/v1")
                self.assertEqual(pipeline_rows[record_id]["verified_deadline"], record["verified_deadline"])
                urls = set(record["source_urls"]) | {record["application_url"], record["deadline_source_url"]}
                for url in urls - {None}:
                    self.assertIn(record_id, sources[url]["opportunity_ids"])

        for url, record_id in ((AMD_RESOURCES, AMD), (AWS_FAQ, AWS_RESEARCH)):
            row = sources[url]
            historical = observation(row, record_id, RECHECK_DATE)
            self.assertGreaterEqual(row["last_verified"], historical["last_verified"])
            self.assertGreaterEqual(row["last_attempted"], row["last_verified"])
        aws_recheck = observation(sources[AWS_FAQ], AWS_RESEARCH, RECHECK_DATE)
        self.assertGreaterEqual(records[AWS_RESEARCH]["last_verified"], aws_recheck["last_verified"])

    def test_current_register_membership_deadline_projection_and_faq_summaries(self):
        self.assert_current_register_consistency(self.records, self.pipeline_rows, self.sources)

    def test_later_reviews_and_deadlines_keep_current_registers_consistent(self):
        baseline = read_json("tests/fixtures/receiving-review-baseline.json")
        records = deepcopy(self.records)
        pipeline_rows = deepcopy(self.pipeline_rows)
        sources = deepcopy(self.sources)
        for record_id, deadline in baseline["verified_deadlines"].items():
            records[record_id]["verified_deadline"] = deadline
            pipeline_rows[record_id]["verified_deadline"] = deadline
        for url, date in baseline["source_verification_dates"].items():
            # A historical endpoint can outlive its current register entry.
            row = sources.setdefault(url, {})
            row["last_verified"] = date
            row["last_attempted"] = date
        records[AWS_RESEARCH]["last_verified"] = baseline["aws_record_verification_date"]
        self.assert_current_register_consistency(records, pipeline_rows, sources)

        # A successful recheck can leave a call unchanged or find a new deadline.
        for record_id in ("CATALYST-EXPLORATORY-FUND", "NLNET-CODESUPPLY"):
            records[record_id]["verified_deadline"] = "2027-02-01"
            pipeline_rows[record_id]["verified_deadline"] = "2027-02-01"
        for url in baseline["source_verification_dates"]:
            sources[url]["last_verified"] = "2027-01-04"
            sources[url]["last_attempted"] = "2027-01-04"
            sources[url]["verification_scope"] = "Later public recheck"
        records[AWS_RESEARCH]["last_verified"] = "2027-01-04"
        self.assert_current_register_consistency(records, pipeline_rows, sources)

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

    def test_amd_november_faq_read_is_separate_from_navigation_attempt(self):
        row = self.sources[AMD_RESOURCES]
        original = observation(row, AMD, "2026-11-17")
        self.assertIsNone(original["last_verified"])
        self.assertIn("resources/navigation", original["verification_scope"])
        recheck = observation(row, AMD, RECHECK_DATE)
        self.assertEqual(recheck["last_verified"], RECHECK_DATE)
        self.assertEqual(recheck["opportunity_ids"], [AMD])
        self.assertIn("governing_source_evidence", recheck["source_roles"])
        self.assertIn("Fireworks AI", recheck["verification_scope"])
        self.assertIn("emailed redemption link", recheck["verification_scope"])

    def test_amd_canonical_offer_carries_the_distinct_expiry_triggers(self):
        record = self.records[AMD]
        benefit = record["benefit_amount_or_capacity"]
        self.assertEqual(record["benefit"], benefit)
        self.assertIn("30 days from deposit", benefit)
        self.assertIn("30 days from account creation or login through the emailed redemption link", benefit)
        self.assertIn("25 hours (about US$50), expiring 10 days from deposit", benefit)
        self.assertIn("Unknown", benefit)
        self.assertIn(AMD_RESOURCES, record["public_source_recheck_2026_11_18"]["sources"])
        self.assertIsNone(record["estimated_usable_value"])

    def test_amd_general_offer_requires_a_valid_credit_card(self):
        restrictions = self.records[AMD]["restrictions_and_obligations"]
        self.assertTrue(any("general cloud page" in item and "requires a valid credit card" in item
                            for item in restrictions), restrictions)

    def test_aws_november_faq_read_is_separate_from_child_redirects(self):
        row = self.sources[AWS_FAQ]
        original = observation(row, AWS_RESEARCH, "2026-11-17")
        self.assertIsNone(original["last_verified"])
        self.assertIn("child pages redirected", original["verification_scope"])
        recheck = observation(row, AWS_RESEARCH, RECHECK_DATE)
        self.assertEqual(recheck["last_verified"], RECHECK_DATE)
        self.assertEqual(recheck["opportunity_ids"], [AWS_RESEARCH])
        for detail in ("institution-issued email", "Greater China", "AWS account number", "No child FAQ"):
            self.assertIn(detail, recheck["verification_scope"])

    def test_aws_role_eligibility_requires_full_time_employment_or_student_enrollment(self):
        record = self.records[AWS_RESEARCH]
        for field, text in (("legal_entity_requirements", record["legal_entity_requirements"]),
                            ("eligibility_conditions", " ".join(record["eligibility_conditions"]))):
            with self.subTest(field=field):
                self.assertIn("full-time faculty or full-time research staff", text)
                self.assertIn("graduate, postgraduate or PhD students enrolled at", text)
                self.assertIn("accredited research institution", text)
        self.assertEqual(record["applicant_qualification_status"], "Unknown")

    def test_november_credit_observations_preserve_original_wording(self):
        baseline = read_json("tests/fixtures/receiving-review-baseline.json")["november_credit_observations"]
        for record_id, url, observed_on in (
            (AMD, AMD_GENERAL, "2026-11-17"),
            (AWS_RESEARCH, AWS_PROGRAM, "2026-11-17"),
            (AWS_RESEARCH, AWS_FAQ, RECHECK_DATE),
        ):
            with self.subTest(url=url):
                scope = baseline["source_scopes"][url]
                record = self.records[record_id]
                self.assertTrue(any(source["url"] == url and source["last_verified"] == observed_on
                                    and source["review_scope"] == scope for source in record["sources"]))
                original = observation(self.sources[url], record_id, observed_on)
                self.assertEqual(original["last_verified"], observed_on)
                self.assertEqual(original["verification_scope"], scope)

        amd = self.records[AMD]
        self.assertIn(baseline["amd_source_evidence"], amd["source_evidence"])
        self.assertIn(baseline["amd_general_page_fact"], amd["receiving_public_source_review"]["facts"])
        aws = self.records[AWS_RESEARCH]
        faq_scope = baseline["source_scopes"][AWS_FAQ]
        self.assertIn(faq_scope, aws["source_evidence"])
        terms_scope = next(source["review_scope"] for source in aws["sources"] if source["url"] == AWS_TERMS)
        self.assertEqual(aws["public_source_recheck_2026_11_18"]["scope"], f"{faq_scope} {terms_scope}")

    def test_december_credit_terms_have_separate_source_observations(self):
        for record_id, url, details in (
            (AMD, AMD_GENERAL, (*AMD_GENERAL_OFFER, "valid credit card")),
            (AWS_RESEARCH, AWS_PROGRAM, AWS_RESEARCH_ROLES),
            (AWS_RESEARCH, AWS_FAQ, (*AWS_RESEARCH_ROLES, "institution-issued email", "AWS account number")),
        ):
            with self.subTest(url=url):
                row = self.sources[url]
                recheck = observation(row, record_id, CREDIT_TERMS_RECHECK_DATE)
                self.assertEqual(recheck["last_verified"], CREDIT_TERMS_RECHECK_DATE)
                self.assertEqual(recheck["opportunity_ids"], [record_id])
                self.assertEqual(recheck["final_url"], url)
                self.assertEqual(recheck["http_status"], 200)
                self.assertGreaterEqual(row["last_attempted"], row["last_verified"])
                self.assertGreaterEqual(row["last_verified"], recheck["last_verified"])
                if row["last_attempted"] == CREDIT_TERMS_RECHECK_DATE:
                    self.assertEqual(row["verification_scope"], recheck["verification_scope"])
                dated_read = self.records[record_id]["public_source_recheck_2026_12_26"]
                self.assertIn(url, dated_read["sources"])
                for detail in details:
                    self.assertIn(detail, recheck["verification_scope"])
                    self.assertIn(detail, dated_read["scope"])

        self.assertGreaterEqual(self.records[AWS_RESEARCH]["last_verified"], CREDIT_TERMS_RECHECK_DATE)

    def assert_terms_cite_scoped_observations(self, summary, record_id, attributions, terms, sources):
        citations = [(sentence, url) for sentence in summary.split(". ")
                     for label, url in attributions if label in sentence.lower()]
        self.assertTrue(citations, f"Missing source attribution in {record_id}: {summary}")
        for sentence, url in citations:
            citation = re.search(r"\b\d{4}-\d{2}-\d{2}\b", sentence)
            self.assertIsNotNone(citation, f"Missing date for {url}: {sentence}")
            cited_on = citation.group()
            with self.subTest(source=url, date=cited_on):
                row = sources[url]
                self.assertTrue(any(record_id in item["opportunity_ids"]
                                    and cited_on == item["last_verified"]
                                    and all(term in item["verification_scope"] for term in terms)
                                    for item in row["program_scope_observations"]),
                                f"No supported {record_id} observation at {url} on {cited_on}")

    def assert_current_credit_term_citations(self, records, sources):
        amd = records[AMD]
        amd_sources = (("general cloud page", AMD_GENERAL),)
        for field in ("benefit", "benefit_amount_or_capacity"):
            self.assert_terms_cite_scoped_observations(
                amd[field], AMD, amd_sources, AMD_GENERAL_OFFER, sources,
            )
        self.assert_terms_cite_scoped_observations(
            " ".join(amd["restrictions_and_obligations"]), AMD, amd_sources, ("valid credit card",), sources,
        )
        aws = records[AWS_RESEARCH]
        aws_sources = (("program page", AWS_PROGRAM), ("parent faq", AWS_FAQ))
        for summary in (aws["legal_entity_requirements"], " ".join(aws["eligibility_conditions"])):
            self.assert_terms_cite_scoped_observations(
                summary, AWS_RESEARCH, aws_sources, AWS_RESEARCH_ROLES, sources,
            )

    def test_current_credit_term_citations_match_scoped_observations(self):
        self.assert_current_credit_term_citations(self.records, self.sources)

    def test_current_credit_term_citations_accept_later_rechecks(self):
        records = deepcopy(self.records)
        sources = deepcopy(self.sources)
        urls = (AMD_GENERAL, AWS_PROGRAM, AWS_FAQ)
        later_on = (date.fromisoformat(max(sources[url]["last_attempted"] for url in urls))
                    + timedelta(days=9)).isoformat()
        for url, record_id in ((AMD_GENERAL, AMD), (AWS_PROGRAM, AWS_RESEARCH)):
            row = sources[url]
            original = observation(row, record_id, CREDIT_TERMS_RECHECK_DATE)
            row["program_scope_observations"].append(
                {**original, "last_verified": later_on, "last_attempted": later_on}
            )
            row.update(last_verified=later_on, last_attempted=later_on,
                       verification_scope=original["verification_scope"])
        amd = records[AMD]
        for field in ("benefit", "benefit_amount_or_capacity"):
            amd[field] = (
                f"The general cloud page, rechecked on {later_on}, describes 25 hours (about US$50), "
                "expiring 10 days from deposit."
            )
        aws = records[AWS_RESEARCH]
        aws["legal_entity_requirements"] = (
            "Applicants must be full-time faculty or full-time research staff at an accredited research "
            "institution, or graduate, postgraduate or PhD students enrolled at an accredited research "
            f"institution. The AWS program page confirmed the role and enrollment criteria on {later_on}."
        )
        aws["last_verified"] = later_on
        self.assert_current_credit_term_citations(records, sources)

    def test_aws_credit_only_account_restriction_is_scoped_to_research(self):
        record = self.records[AWS_RESEARCH]
        self.assertEqual(record["eligibility_status"], "Unknown")
        for field in ("eligibility_conditions", "restrictions_and_obligations", "source_evidence"):
            with self.subTest(field=field):
                self.assertTrue(any("§4" in item and "voids" in item and "solely" in item
                                    for item in record[field]), record[field])
        self.assertIn("Actual account purpose Unknown", " ".join(record["eligibility_conditions"]))
        self.assertIn(AWS_TERMS, record["public_source_recheck_2026_11_18"]["sources"])
        row = self.sources[AWS_TERMS]
        research_recheck = observation(row, AWS_RESEARCH, RECHECK_DATE)
        self.assertEqual(research_recheck["last_verified"], RECHECK_DATE)
        self.assertEqual(research_recheck["opportunity_ids"], [AWS_RESEARCH])
        self.assertIn("§4", research_recheck["verification_scope"])
        self.assertTrue(any(item["opportunity_ids"] == ["AWS-OSS-CREDITS"]
                            and item["last_verified"] == "2026-10-19"
                            for item in row["program_scope_observations"]))

    def test_google_research_credits_require_institutional_use(self):
        record = self.records[GOOGLE_RESEARCH]
        terms = (
            "Faculty must accept and use credits on behalf of their educational institution",
            "PhD students may use credits only in their institutional student role",
            "Personal use is prohibited for both",
        )
        for field in ("eligibility_conditions", "restrictions_and_obligations"):
            with self.subTest(field=field):
                for term in terms:
                    self.assertIn(term, " ".join(record[field]))
        self.assertIn("Actual affiliation and institutional authority remain Unknown",
                      " ".join(record["eligibility_conditions"]))
        self.assertEqual(record["applicant_qualification_status"], "Unknown")
        self.assert_application_recheck(GOOGLE_RESEARCH, GOOGLE_APPLICATION, terms)

    def test_aws_application_excludes_upfront_fees_even_for_eligible_services(self):
        record = self.records[AWS_RESEARCH]
        billing_limits = " ".join(record["restrictions_and_obligations"])
        exclusion = "upfront fees for any service, including otherwise eligible services"
        self.assertIn(exclusion, billing_limits)
        self.assertIn("Actual costs and usable value remain Unknown", billing_limits)
        self.assertIsNone(record["estimated_usable_value"])
        self.assert_application_recheck(AWS_RESEARCH, AWS_APPLICATION, (exclusion,))

    def assert_application_recheck(self, record_id, url, terms):
        record = self.records[record_id]
        self.assertEqual(record["application_url"], url)
        dated_read = record["public_source_recheck_2026_12_26"]
        self.assertIn(url, dated_read["sources"])
        row = self.sources[url]
        recheck = observation(row, record_id, CREDIT_TERMS_RECHECK_DATE)
        self.assertEqual(recheck["last_verified"], CREDIT_TERMS_RECHECK_DATE)
        self.assertEqual(recheck["final_url"], url)
        self.assertEqual(recheck["http_status"], 200)
        self.assertGreaterEqual(row["last_verified"], recheck["last_verified"])
        original = observation(row, record_id, "2026-11-17")
        self.assertEqual(original["last_verified"], "2026-11-17")
        original_source = next(source for source in record["sources"] if source["url"] == url)
        self.assertEqual(original_source["review_scope"], original["verification_scope"])
        for term in terms:
            self.assertIn(term, dated_read["scope"])
            self.assertIn(term, recheck["verification_scope"])

    def test_new_cloud_credit_records_complete_the_template(self):
        template = read_json("templates/opportunity-record.json")
        for record_id in (GOOGLE_RESEARCH, AWS_RESEARCH):
            with self.subTest(record=record_id):
                record = self.records[record_id]
                self.assertEqual(template.keys() - {"template_only"} - record.keys(), set())
                for key in ("review", "scoring", "duplicate_search"):
                    self.assertLessEqual(template[key].keys(), record[key].keys())
                self.assertEqual(record["support_type"], "cloud_credit")
                self.assertEqual(record["category"], "software")
                self.assertEqual({source["url"] for source in record["sources"]}, set(record["source_urls"]))
