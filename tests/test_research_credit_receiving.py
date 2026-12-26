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
AMD_PRODUCT = "https://www.amd.com/en/developer/resources/cloud-access/amd-developer-cloud.html"
AMD_GENERAL = "https://www.amd.com/en/developer/resources/cloud-access.html"
AMD_RESOURCES = "https://developer.amd.com/resources/"
NVIDIA = "NVIDIA-ACADEMIC"
NVIDIA_PROGRAM = "https://www.nvidia.com/en-us/industries/higher-education-research/academic-grant-program/"
GOOGLE_RESEARCH = "GOOGLE-CLOUD-RESEARCH-CREDITS"
GOOGLE_APPLICATION = "https://edu.google.com/programs/credits/research/"
GOOGLE_ELIGIBILITY = "https://support.google.com/google-cloud-higher-ed/answer/10324705?hl=en"
GOOGLE_GUIDELINES = "https://support.google.com/google-cloud-higher-ed/answer/10724468?hl=en"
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
                if record_id in item["opportunity_ids"] and item.get("last_attempted") == attempted_on)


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
        for record_id in (*MERGED_RECORDS, AMD, GOOGLE_RESEARCH, AWS_RESEARCH):
            with self.subTest(record=record_id):
                record = records[record_id]
                self.assertEqual(record["schema_version"], "sustainability-opportunity/v1")
                pipeline = pipeline_rows[record_id]
                self.assertEqual(pipeline["verified_deadline"], record["verified_deadline"])
                self.assertEqual(pipeline["eligibility"], record["eligibility_status"])
                self.assertEqual(pipeline["next_action"], record["next_action"])
                urls = set(record["source_urls"]) | {
                    record["official_application_url"], record["application_url"], record["deadline_source_url"],
                }
                for url in urls - {None}:
                    self.assertIn(record_id, sources[url]["opportunity_ids"])

        for url, record_id in ((AMD_RESOURCES, AMD), (AWS_FAQ, AWS_RESEARCH)):
            row = sources[url]
            historical = observation(row, record_id, RECHECK_DATE)
            self.assertGreaterEqual(row["last_verified"], historical["last_verified"])
            self.assertGreaterEqual(row["last_attempted"], row["last_verified"])
        aws_recheck = observation(sources[AWS_FAQ], AWS_RESEARCH, RECHECK_DATE)
        self.assertGreaterEqual(records[AWS_RESEARCH]["last_verified"], aws_recheck["last_verified"])

    def test_current_register_membership_pipeline_projection_and_faq_summaries(self):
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

    def test_gpu_program_url_summaries_use_latest_successful_scope(self):
        for url, record_id in ((AMD_PRODUCT, AMD), (NVIDIA_PROGRAM, NVIDIA)):
            with self.subTest(url=url):
                row = self.sources[url]
                scopes = [item for item in row["program_scope_observations"]
                          if item["opportunity_ids"] == [record_id]]
                october = next(item for item in scopes if item["last_verified"] == "2026-10-19")
                self.assertEqual(october["verification_scope"], "Published facts recorded for linked opportunities")
                latest = max(item["last_verified"] for item in scopes if item["last_verified"])
                self.assertEqual(row["last_verified"], latest)
                self.assertIn(row["verification_scope"],
                              [item["verification_scope"] for item in scopes if item["last_verified"] == latest])
                self.assertGreaterEqual(row["last_attempted"], row["last_verified"])

    def test_amd_offer_history_carries_the_distinct_expiry_triggers(self):
        record = self.records[AMD]
        product = observation(self.sources[AMD_PRODUCT], AMD, CREDIT_TERMS_RECHECK_DATE)
        self.assertIn("30 days from deposit", product["verification_scope"])
        resources = observation(self.sources[AMD_RESOURCES], AMD, RECHECK_DATE)
        self.assertIn("30 days from account creation or login through the emailed redemption link",
                      resources["verification_scope"])
        self.assertEqual(record["benefit"], record["benefit_amount_or_capacity"])
        self.assertIn(AMD_RESOURCES, record["public_source_recheck_2026_11_18"]["sources"])

    def test_amd_exhaustion_terms_distinguish_the_two_faqs(self):
        record = self.records[AMD]
        restrictions = " ".join(record["restrictions_and_obligations"])
        for url, label, terms in (
            (AMD_PRODUCT, "The product FAQ", ("automatically charges the payment method on file",
                                               "expires without an active payment method")),
            (AMD_GENERAL, "The general cloud page", ("access to the GPU, its data and AMD Developer Cloud ends",
                                                     "even though a valid credit card is required")),
        ):
            with self.subTest(url=url):
                self.assert_terms_cite_scoped_observations(restrictions, AMD, {label: (url,)}, self.sources)
                self.assert_december_recheck(AMD, url, terms)

    def test_amd_cloud_access_card_failure_can_cut_off_unused_hours(self):
        record = self.records[AMD]
        claim = "an expired or otherwise invalid credit card ends access to the GPU and its data even if credit hours remain"
        restriction = f"The general cloud page, rechecked on {CREDIT_TERMS_RECHECK_DATE}, says {claim}."
        self.assertIn(restriction, record["restrictions_and_obligations"])
        self.assert_december_recheck(AMD, AMD_GENERAL, (claim,))
        self.assertNotIn(claim, observation(self.sources[AMD_PRODUCT], AMD,
                                            CREDIT_TERMS_RECHECK_DATE)["verification_scope"])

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

    def test_aws_parent_faq_limits_credit_to_finite_research_projects(self):
        self.assert_december_recheck(AWS_RESEARCH, AWS_FAQ, (
            "finite projects", "administrative workloads", "operations",
            "ongoing or established research", "general lab projects", "general lab funding",
        ))
        record = self.records[AWS_RESEARCH]
        for field in ("eligibility_conditions", "restrictions_and_obligations"):
            with self.subTest(field=field):
                self.assert_terms_cite_scoped_observations(
                    " ".join(record[field]), AWS_RESEARCH, {"The AWS parent FAQ": (AWS_FAQ,)}, self.sources,
                )
        self.assertIn("FAQ exclusions", record["next_action"])
        self.assertEqual(record["next_action"], self.pipeline_rows[AWS_RESEARCH]["next_action"])

    def assert_terms_cite_scoped_observations(self, summary, record_id, attributions, sources):
        citations = []
        for sentence in summary.removesuffix(".").split(". "):
            label, separator, remainder = sentence.partition(", rechecked on ")
            if separator and label in attributions:
                citation = re.fullmatch(r"(\d{4}-\d{2}-\d{2}), (?:describes?|says?|requires?) (.+)", remainder)
                self.assertIsNotNone(citation, f"Missing date or claim for {label}: {sentence}")
                cited_on, claim = citation.groups()
                citations.extend((url, cited_on, claim) for url in attributions[label])
        self.assertTrue(citations, f"Missing source attribution in {record_id}: {summary}")
        for url, cited_on, claim in citations:
            self.assert_scoped_claim(record_id, url, cited_on, claim, sources)

    def assert_scoped_claim(self, record_id, url, cited_on, claim, sources):
        scopes = sources[url]["program_scope_observations"]
        self.assertTrue(any(record_id in item["opportunity_ids"]
                            and cited_on == item["last_verified"]
                            and claim.casefold() in item["verification_scope"].casefold()
                            for item in scopes),
                        f"No supported {record_id} observation at {url} on {cited_on} for {claim}")

    def assert_current_credit_term_citations(self, records, sources):
        amd = records[AMD]
        amd_sources = {
            "The product FAQ": (AMD_PRODUCT,),
            "The general cloud page": (AMD_GENERAL,),
            "The resources FAQ": (AMD_RESOURCES,),
        }
        for field in ("benefit", "benefit_amount_or_capacity"):
            self.assert_terms_cite_scoped_observations(amd[field], AMD, amd_sources, sources)
        aws = records[AWS_RESEARCH]
        aws_sources = {
            "The AWS program page": (AWS_PROGRAM,),
            "The AWS parent FAQ": (AWS_FAQ,),
            "The AWS program page and parent FAQ": (AWS_PROGRAM, AWS_FAQ),
        }
        for summary in (aws["legal_entity_requirements"], " ".join(aws["eligibility_conditions"])):
            self.assert_terms_cite_scoped_observations(summary, AWS_RESEARCH, aws_sources, sources)

    def test_current_credit_term_citations_match_scoped_observations(self):
        self.assert_current_credit_term_citations(self.records, self.sources)

    def test_current_credit_term_citations_accept_later_rechecks(self):
        records = deepcopy(self.records)
        sources = deepcopy(self.sources)
        urls = (AMD_GENERAL, AWS_PROGRAM, AWS_FAQ)
        later_on = (date.fromisoformat(max(sources[url]["last_attempted"] for url in urls))
                    + timedelta(days=9)).isoformat()
        offer = "20 hours of credit expiring seven days from deposit"
        roles = "principal investigators employed at an accredited research institution"
        for url, record_id, claim in ((AMD_GENERAL, AMD, offer), (AWS_PROGRAM, AWS_RESEARCH, roles),
                                      (AWS_FAQ, AWS_RESEARCH, roles)):
            row = sources[url]
            row["program_scope_observations"].append({
                "opportunity_ids": [record_id],
                "last_verified": later_on,
                "last_attempted": later_on,
                "verification_scope": f"Later public review finds {claim}.",
            })
            row.update(last_verified=later_on, last_attempted=later_on,
                       verification_scope=f"Later public review finds {claim}.")
        amd = records[AMD]
        for field in ("benefit", "benefit_amount_or_capacity"):
            sentences = amd[field].removesuffix(".").split(". ")
            revised_offer = f"The general cloud page, rechecked on {later_on}, describes {offer}"
            amd[field] = ". ".join(revised_offer if sentence.startswith("The general cloud page,") else sentence
                                   for sentence in sentences) + "."
        aws = records[AWS_RESEARCH]
        revised_eligibility = f"The AWS program page and parent FAQ, rechecked on {later_on}, require {roles}."
        aws["legal_entity_requirements"] = (
            revised_eligibility + " An institution-issued email and an eligible AWS account are required."
        )
        aws["eligibility_conditions"][0] = revised_eligibility + " Actual qualification remains Unknown."
        aws["last_verified"] = later_on
        self.assert_current_credit_term_citations(records, sources)
        amd["benefit"] = amd["benefit"].replace("seven days", "nine days")
        with self.assertRaisesRegex(AssertionError, "No supported AMD-DEVCLOUD observation"):
            self.assert_current_credit_term_citations(records, sources)

    def test_aws_credit_redemption_requires_a_valid_payment_card(self):
        record = self.records[AWS_RESEARCH]
        eligibility = " ".join(record["eligibility_conditions"])
        terms = ("valid credit card", "activate an AWS account", "redeem a promotional credit code")
        self.assert_december_recheck(AWS_RESEARCH, AWS_TERMS, terms)
        self.assert_terms_cite_scoped_observations(
            eligibility, AWS_RESEARCH, {"The AWS Promotional Credit Terms": (AWS_TERMS,)}, self.sources,
        )

    def test_aws_government_project_terms_require_disclosure_and_full_discount(self):
        restrictions = " ".join(self.records[AWS_RESEARCH]["restrictions_and_obligations"])
        terms = ("§10(d)(1)", "project agreed with AWS", "directly benefits or is directed by a government entity",
                 "part of a government", "substantially owned, funded, managed or controlled by one",
                 "government at any level",
                 "public educational institution", "disclose AWS support and the credit amount in writing",
                 "full credit value as a discount", "ethics and procurement rules", "cannot retain any of the credit")
        self.assert_december_recheck(AWS_RESEARCH, AWS_TERMS, terms)
        self.assert_terms_cite_scoped_observations(
            restrictions, AWS_RESEARCH, {"The AWS Promotional Credit Terms": (AWS_TERMS,)}, self.sources,
        )

    def test_aws_credit_only_account_restriction_is_scoped_to_research(self):
        record = self.records[AWS_RESEARCH]
        terms_source = {"The AWS Promotional Credit Terms (§4)": (AWS_TERMS,)}
        for field in ("eligibility_conditions", "restrictions_and_obligations"):
            with self.subTest(field=field):
                self.assert_terms_cite_scoped_observations(
                    " ".join(record[field]), AWS_RESEARCH, terms_source, self.sources,
                )
        self.assertIn(AWS_TERMS, record["public_source_recheck_2026_11_18"]["sources"])
        row = self.sources[AWS_TERMS]
        research_recheck = observation(row, AWS_RESEARCH, RECHECK_DATE)
        self.assertEqual(research_recheck["last_verified"], RECHECK_DATE)
        self.assertEqual(research_recheck["opportunity_ids"], [AWS_RESEARCH])
        for detail in ("§4", "voids", "solely"):
            self.assertIn(detail, research_recheck["verification_scope"])
            self.assertIn(detail, record["public_source_recheck_2026_11_18"]["scope"])
        self.assertTrue(any(item["opportunity_ids"] == ["AWS-OSS-CREDITS"]
                            and item["last_verified"] == "2026-10-19"
                            for item in row["program_scope_observations"]))

    def test_aws_promotional_credit_terms_cover_repayment_records_and_offer_combinations(self):
        record = self.records[AWS_RESEARCH]
        for section, terms in (
            ("§4", ("reimburse AWS for credits used in violation", "keep accurate and complete compliance records",
                    "promptly provide reasonable documentary evidence")),
            ("§6", ("AWS authorization before combining credits", "promotional or incentive offer from AWS or its affiliates")),
        ):
            with self.subTest(section=section):
                self.assertTrue(any(item.startswith("The AWS Promotional Credit Terms,")
                                    and all(term in item for term in (section, *terms))
                                    for item in record["restrictions_and_obligations"]),
                                f"Missing {section} controls from the AWS research-credit restrictions")
                self.assert_december_recheck(AWS_RESEARCH, AWS_TERMS, (section, *terms))

    def test_aws_shared_terms_summary_uses_latest_successful_scope(self):
        row = self.sources[AWS_TERMS]
        scopes = row["program_scope_observations"]
        oss = next(item for item in scopes if item["opportunity_ids"] == ["AWS-OSS-CREDITS"]
                   and item["last_verified"] == "2026-10-19")
        self.assertIn("not an actual OSS award", oss["verification_scope"])
        latest = max(item["last_verified"] for item in scopes if item["last_verified"])
        self.assertEqual(row["last_verified"], latest)
        self.assertGreaterEqual(row["last_attempted"], latest)
        if row["last_attempted"] == CREDIT_TERMS_RECHECK_DATE:
            research = observation(row, AWS_RESEARCH, CREDIT_TERMS_RECHECK_DATE)
            self.assertIn("Research-credit scope", research["verification_scope"])
            self.assertEqual(row["verification_scope"], research["verification_scope"])

    def test_google_eligibility_records_institutional_gates_and_country_source(self):
        record = self.records[GOOGLE_RESEARCH]
        gates = ("regionally accredited academic institution", "excludes for-profit institutions",
                 "advances academic research and open scientific knowledge for the public benefit")
        canonical = record["legal_entity_requirements"]
        conditions = " ".join(record["eligibility_conditions"])
        for term in gates:
            self.assertIn(term, canonical)
            self.assertIn(term, conditions)
        self.assertIn(GOOGLE_ELIGIBILITY, record["eligibility_jurisdiction"])
        self.assertIn(GOOGLE_ELIGIBILITY, record["source_urls"])
        self.assertIn(GOOGLE_ELIGIBILITY, record["source_refs"])
        self.assertIn(GOOGLE_RESEARCH, self.sources[GOOGLE_ELIGIBILITY]["opportunity_ids"])
        self.assert_december_recheck(GOOGLE_RESEARCH, GOOGLE_ELIGIBILITY, (*gates, "approved-country list"))

    def test_google_guidelines_separate_application_award_and_referral_rules(self):
        record = self.records[GOOGLE_RESEARCH]
        terms = ("one applicant per proposal", "faculty and postdoctoral researchers may apply only once",
                 "separately limits them to one ordinary award", "one PhD application per year",
                 "two qualified faculty researchers", "confirm both have applied with their university email addresses",
                 "then share those matching addresses with Google", "Google decides whether to award additional credits")
        self.assert_december_recheck(GOOGLE_RESEARCH, GOOGLE_GUIDELINES, terms)
        self.assertIn(GOOGLE_GUIDELINES, record["source_urls"])
        eligibility = " ".join(record["eligibility_conditions"])
        for term in terms:
            self.assertIn(term, eligibility)
        self.assert_terms_cite_scoped_observations(
            eligibility, GOOGLE_RESEARCH,
            {"The Google Application guidelines": (GOOGLE_GUIDELINES,)}, self.sources,
        )
        for check in ("applicant count", "prior faculty and postdoc applications", "prior awards",
                      "annual application history", "referral route"):
            self.assertIn(check, record["next_action"])
        self.assertEqual(record["next_action"], self.pipeline_rows[GOOGLE_RESEARCH]["next_action"])

    def test_december_google_application_documented_institutional_use(self):
        terms = (
            "Faculty must accept and use credits on behalf of their educational institution",
            "PhD students may use credits only in their institutional student role",
            "Personal use is prohibited for both",
        )
        self.assert_application_recheck(GOOGLE_RESEARCH, GOOGLE_APPLICATION, terms, "proposal/billing fields")

    def test_december_aws_application_excluded_upfront_fees_even_for_eligible_services(self):
        exclusion = "upfront fees for any service, including otherwise eligible services"
        self.assert_application_recheck(AWS_RESEARCH, AWS_APPLICATION, (exclusion,), "JS form not entered")

    def assert_application_recheck(self, record_id, url, terms, november_detail):
        self.assert_december_recheck(record_id, url, terms)
        original = observation(self.sources[url], record_id, "2026-11-17")
        self.assertEqual(original["last_verified"], "2026-11-17")
        self.assertIn(november_detail, original["verification_scope"])

    def assert_current_application_evidence(self, records, sources):
        for record_id, fields in (
            (GOOGLE_RESEARCH, ("eligibility_conditions", "restrictions_and_obligations")),
            (AWS_RESEARCH, ("restrictions_and_obligations",)),
        ):
            record = records[record_id]
            url = record["application_url"]
            self.assertIn(record_id, sources[url]["opportunity_ids"])
            for field in fields:
                claims = [item for item in record[field] if item.startswith("The public application page,")]
                self.assertTrue(claims, f"Missing application evidence in {record_id}.{field}")
                for item in claims:
                    citation = re.fullmatch(r"The public application page, rechecked on (\d{4}-\d{2}-\d{2}), says (.+)", item)
                    self.assertIsNotNone(citation, item)
                    cited_on, claim = citation.groups()
                    self.assert_scoped_claim(record_id, url, cited_on, claim, sources)

    def test_current_application_terms_match_current_endpoints_and_evidence(self):
        self.assert_current_application_evidence(self.records, self.sources)

    def test_receiving_snapshot_left_applicant_qualification_and_value_unestablished(self):
        facts = read_json("tests/fixtures/receiving-review-baseline.json")["receiving_applicant_facts"]
        for record_id in (GOOGLE_RESEARCH, AWS_RESEARCH):
            self.assertEqual(facts[record_id]["eligibility_status"], "Unknown")
            self.assertEqual(facts[record_id]["applicant_qualification_status"], "Unknown")
        for record_id in (AMD, GOOGLE_RESEARCH, AWS_RESEARCH):
            self.assertIsNone(facts[record_id]["estimated_usable_value"])

    def test_later_applicant_evidence_can_update_qualification_and_value(self):
        records = deepcopy(self.records)
        pipeline_rows = deepcopy(self.pipeline_rows)
        for record_id, qualification, value, method in (
            (GOOGLE_RESEARCH, "Institutional review confirmed the faculty applicant's affiliation, authority and proposal.",
             250, "US$250 of covered research use supported by the project estimate and award terms."),
            (AWS_RESEARCH, "Institutional review confirmed the investigator, finite project and eligible AWS account.",
             150, "US$200 of covered research use less US$50 in uncovered costs."),
        ):
            record = records[record_id]
            record.update(eligibility_status="Eligible", applicant_qualification_status="Eligible",
                          estimated_usable_value=value, estimated_usable_value_method=method, valuation_method=method)
            record["eligibility_conditions"] = [
                item.removesuffix(" Actual affiliation and institutional authority remain Unknown.")
                .removesuffix(" Actual qualification remains Unknown.")
                for item in record["eligibility_conditions"]
            ]
            record["restrictions_and_obligations"] = [
                item.removesuffix(" Actual costs and usable value remain Unknown.")
                for item in record["restrictions_and_obligations"]
            ]
            record["source_evidence"].append(qualification)
            pipeline_rows[record_id]["eligibility"] = record["eligibility_status"]

        self.assert_current_register_consistency(records, pipeline_rows, self.sources)
        self.assert_current_credit_term_citations(records, self.sources)
        self.assert_current_application_evidence(records, self.sources)

    def test_current_application_evidence_accepts_replacement_urls_and_terms(self):
        records = deepcopy(self.records)
        sources = deepcopy(self.sources)
        later_on = (date.fromisoformat(max(records[key]["last_verified"] for key in (GOOGLE_RESEARCH, AWS_RESEARCH)))
                    + timedelta(days=9)).isoformat()
        for record_id, fields, claim in (
            (GOOGLE_RESEARCH, ("eligibility_conditions", "restrictions_and_obligations"),
             "Each participating institution must nominate its applicant."),
            (AWS_RESEARCH, ("restrictions_and_obligations",),
             "Promotional credits cover upfront fees for eligible services."),
        ):
            record = records[record_id]
            old_url = record["application_url"]
            new_url = f"https://example.test/{record_id.lower()}/apply"
            record.update(application_url=new_url, official_application_url=new_url, last_verified=later_on)
            if old_url != record["official_program_url"]:
                record["source_urls"] = [url for url in record["source_urls"] if url != old_url]
                record["source_refs"] = [url for url in record["source_refs"] if url != old_url]
                record["sources"] = [source for source in record["sources"] if source["url"] != old_url]
            record["source_urls"].append(new_url)
            record["source_refs"].append(new_url)
            record["sources"].append({
                "url": new_url, "source_kind": "official", "last_verified": later_on, "review_scope": claim,
            })
            for field in fields:
                record[field] = [
                    f"The public application page, rechecked on {later_on}, says {claim}"
                    if item.startswith("The public application page,") else item
                    for item in record[field]
                ]
            sources[new_url] = {
                "url": new_url,
                "opportunity_ids": [record_id],
                "last_verified": later_on,
                "last_attempted": later_on,
                "verification_scope": claim,
                "program_scope_observations": [{
                    "opportunity_ids": [record_id],
                    "last_verified": later_on,
                    "last_attempted": later_on,
                    "verification_scope": claim,
                }],
            }
        self.assert_current_register_consistency(records, self.pipeline_rows, sources)
        self.assert_current_application_evidence(records, sources)

        new_url = records[AWS_RESEARCH]["application_url"]
        replacement = sources[new_url]["program_scope_observations"][0]
        replacement["verification_scope"] = "Only usage after activation is covered."
        with self.assertRaisesRegex(AssertionError, "No supported AWS-CLOUD-CREDIT-RESEARCH observation"):
            self.assert_current_application_evidence(records, sources)

    def assert_december_recheck(self, record_id, url, terms):
        record = self.records[record_id]
        dated_read = record["public_source_recheck_2026_12_26"]
        self.assertIn(url, dated_read["sources"])
        row = self.sources[url]
        recheck = observation(row, record_id, CREDIT_TERMS_RECHECK_DATE)
        self.assertEqual(recheck["last_verified"], CREDIT_TERMS_RECHECK_DATE)
        self.assertEqual(recheck["opportunity_ids"], [record_id])
        self.assertEqual(recheck["final_url"], url)
        self.assertEqual(recheck["http_status"], 200)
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
