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
GOOGLE_FAQ = "https://support.google.com/google-cloud-higher-ed/answer/10723679?hl=en"
GOOGLE_ELIGIBILITY = "https://support.google.com/google-cloud-higher-ed/answer/10324705?hl=en"
GOOGLE_GUIDELINES = "https://support.google.com/google-cloud-higher-ed/answer/10724468?hl=en"
AWS_RESEARCH = "AWS-CLOUD-CREDIT-RESEARCH"
AWS_PROGRAM = (
    "https://aws.amazon.com/government-education/research-and-technical-computing/"
    "cloud-credit-for-research/"
)
AWS_FAQ = AWS_PROGRAM + "faqs/"
AWS_TERMS = "https://aws.amazon.com/awscredits/"
AWS_BILLING = "https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/useconsolidatedbilling-credits.html"
AWS_APPLICATION = "https://pages.awscloud.com/aws-cloud-credit-for-research.html"
RECHECK_DATE = "2026-11-18"
CREDIT_TERMS_RECHECK_DATE = "2026-12-26"
INTAKE_RECHECK_DATE = "2026-12-27"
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
        self.assertEqual(self.freshness["additional_endpoint_count"], other)
        self.assertEqual(self.freshness["additional_endpoint_unverified_count"],
                         sum(row["last_verified"] is None for url, row in self.sources.items()
                             if url not in referenced))

        without_success = sum(
            row["last_verified"] is None
            and not any(obs.get("last_verified") for obs in row.get("program_scope_observations", []))
            for url, row in self.sources.items() if url not in referenced
        )
        self.assertEqual(self.freshness["additional_endpoints_without_successful_observation_count"],
                         without_success)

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

    def assert_url_summary_matches_observations(self, row):
        scopes = row["program_scope_observations"]
        latest_success = max((item["last_verified"] for item in scopes if item["last_verified"]), default=None)
        self.assertEqual(row["last_verified"], latest_success)

        # Older successful observations may only record the verification date.
        attempts = [
            (item.get("last_attempted") or item["last_verified"], item["verification_scope"])
            for item in scopes if item.get("last_attempted") or item["last_verified"]
        ]
        latest_attempt = max((day for day, _ in attempts), default=None)
        self.assertEqual(row["last_attempted"], latest_attempt)
        if latest_attempt:
            self.assertIn(row["verification_scope"], [scope for day, scope in attempts if day == latest_attempt])

    def test_gpu_program_url_summaries_match_scoped_observations(self):
        for url, record_id in ((AMD_PRODUCT, AMD), (NVIDIA_PROGRAM, NVIDIA)):
            with self.subTest(url=url):
                row = self.sources[url]
                scopes = [item for item in row["program_scope_observations"]
                          if item["opportunity_ids"] == [record_id]]
                october = next(item for item in scopes if item["last_verified"] == "2026-10-19")
                self.assertEqual(october["verification_scope"], "Published facts recorded for linked opportunities")
                self.assert_url_summary_matches_observations(row)

    def test_gpu_program_url_summary_accepts_failed_recheck_after_success(self):
        row = deepcopy(self.sources[NVIDIA_PROGRAM])
        prior_scope = row["verification_scope"]
        failed_on = (date.fromisoformat(row["last_attempted"]) + timedelta(days=9)).isoformat()
        failed = {
            "opportunity_ids": [NVIDIA],
            "last_verified": None,
            "last_attempted": failed_on,
            "http_status": 403,
            "state": "Not Verified; program page access denied",
            "verification_scope": "HTTP 403 prevented a recheck of intake and eligibility.",
        }
        row["program_scope_observations"].append(failed)
        row.update(last_attempted=failed_on, state=failed["state"], verification_scope=failed["verification_scope"])
        self.assert_url_summary_matches_observations(row)

        with self.assertRaises(AssertionError):
            self.assert_url_summary_matches_observations(dict(row, verification_scope=prior_scope))
        with self.assertRaises(AssertionError):
            self.assert_url_summary_matches_observations(dict(row, last_verified=failed_on))

    def test_amd_offer_history_carries_the_distinct_expiry_triggers(self):
        record = self.records[AMD]
        product = observation(self.sources[AMD_PRODUCT], AMD, CREDIT_TERMS_RECHECK_DATE)
        self.assertIn("30 days from deposit", product["verification_scope"])
        resources = observation(self.sources[AMD_RESOURCES], AMD, RECHECK_DATE)
        self.assertIn("30 days from account creation or login through the emailed redemption link",
                      resources["verification_scope"])
        self.assertEqual(record["benefit"], record["benefit_amount_or_capacity"])
        self.assertIn(AMD_RESOURCES, record["public_source_recheck_2026_11_18"]["sources"])

    def test_december_amd_exhaustion_terms_distinguish_the_two_faqs(self):
        self.assert_december_recheck(AMD, AMD_PRODUCT, (
            "automatically charges the payment method on file", "expires without an active payment method",
        ))
        self.assert_december_recheck(AMD, AMD_GENERAL, (
            "access to the GPU, its data and AMD Developer Cloud ends", "even though a valid credit card is required",
        ))

    def test_december_amd_cloud_access_card_failure_could_cut_off_unused_hours(self):
        claim = "an expired or otherwise invalid credit card ends access to the GPU and its data even if credit hours remain"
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

    def test_december_aws_parent_faq_confirmed_email_and_regional_restrictions(self):
        self.assert_december_recheck(AWS_RESEARCH, AWS_FAQ, (
            "institution-issued email", "cannot process Greater China applications",
            "or accept non-institutional email domains",
        ))

    def test_december_aws_parent_faq_limited_credit_to_finite_research_projects(self):
        self.assert_december_recheck(AWS_RESEARCH, AWS_FAQ, (
            "finite projects", "administrative workloads", "operations",
            "ongoing or established research", "general lab projects", "general lab funding",
        ))

    def assert_terms_cite_scoped_observations(self, entries, record_id, attributions, sources):
        found = False
        for entry in entries:
            label, _, remainder = entry.removesuffix(".").partition(", ")
            if label not in attributions:
                continue
            found = True
            for url in attributions[label]:
                self.assert_dated_claim(record_id, url, remainder, sources)
        self.assertTrue(found, f"Missing source attribution in {record_id}: {entries}")

    def assert_dated_claim(self, record_id, url, citation, sources):
        verified = re.fullmatch(
            r"rechecked on (\d{4}-\d{2}-\d{2}), (?:describes?|says?|requires?) (.+)", citation,
        )
        unverified = re.fullmatch(r"attempted on (\d{4}-\d{2}-\d{2}), is Not Verified for (.+)", citation)
        dated_claim = verified or unverified
        self.assertIsNotNone(dated_claim, f"Missing date or claim for {url}: {citation}")
        cited_on, claim = dated_claim.groups()
        self.assert_scoped_claim(record_id, url, cited_on, claim, sources, verified=bool(verified))

    def assert_scoped_claim(self, record_id, url, cited_on, claim, sources, *, verified):
        row = sources[url]
        self.assertEqual(row["url"], url)
        self.assertIn(record_id, row["opportunity_ids"])
        observations = row["program_scope_observations"]
        applicable = []
        claim_text = claim.casefold()
        for index, item in enumerate(observations):
            if record_id not in item["opportunity_ids"]:
                continue
            status = item.get("http_status")
            if item["last_verified"] and (status is None or 200 <= status < 300):
                if claim_text in (term.casefold() for term in item.get("superseded_claims", [])):
                    applicable.append((item["last_verified"], index, "superseded"))
                elif claim_text in item["verification_scope"].casefold():
                    applicable.append((item["last_verified"], index, "confirmed"))
            elif (not item["last_verified"] and item.get("last_attempted")
                  and claim_text in (term.casefold() for term in item.get("unverified_claims", []))):
                applicable.append((item["last_attempted"], index, "unverified"))
        day, _, result = max(applicable, default=(None, -1, None))
        if verified:
            self.assertNotEqual(result, "superseded",
                                f"A later observation supersedes this {record_id} claim at {url}: {claim}")
            self.assertNotEqual(result, "unverified",
                                f"A later access failure leaves this {record_id} claim Not Verified: {claim}")
            self.assertEqual((day, result), (cited_on, "confirmed"),
                             f"No supported {record_id} observation at {url} on {cited_on} for {claim}")
        else:
            self.assertEqual((day, result), (cited_on, "unverified"),
                             f"No scoped access failure for {record_id} at {url} on {cited_on} for {claim}")
            self.assertGreaterEqual(row["last_attempted"], cited_on)
            latest_success = max((item["last_verified"] for item in observations if item["last_verified"]),
                                 default=None)
            self.assertEqual(row["last_verified"], latest_success)

    def assert_current_credit_term_citations(self, records, sources):
        amd = records[AMD]
        amd_sources = {
            "The product FAQ": (AMD_PRODUCT,),
            "The general cloud page": (AMD_GENERAL,),
            "The resources FAQ": (AMD_RESOURCES,),
        }
        for field in ("benefit", "benefit_amount_or_capacity"):
            self.assert_terms_cite_scoped_observations(amd[field].split(". "), AMD, amd_sources, sources)
        for label in ("The product FAQ", "The general cloud page"):
            self.assert_terms_cite_scoped_observations(
                amd["restrictions_and_obligations"], AMD, {label: amd_sources[label]}, sources,
            )
        aws = records[AWS_RESEARCH]
        aws_sources = {
            "The AWS program page": (AWS_PROGRAM,),
            "The AWS parent FAQ": (AWS_FAQ,),
            "The AWS program page and parent FAQ": (AWS_PROGRAM, AWS_FAQ),
        }
        for entries in (aws["legal_entity_requirements"].split(". "), aws["eligibility_conditions"]):
            self.assert_terms_cite_scoped_observations(entries, AWS_RESEARCH, aws_sources, sources)
        for field in ("eligibility_conditions", "restrictions_and_obligations"):
            for label, url in (("The AWS Promotional Credit Terms", AWS_TERMS), ("The AWS parent FAQ", AWS_FAQ)):
                self.assert_terms_cite_scoped_observations(aws[field], AWS_RESEARCH, {label: (url,)}, sources)
        self.assert_terms_cite_scoped_observations(
            aws["restrictions_and_obligations"], AWS_RESEARCH, {"The AWS Billing User Guide": (AWS_BILLING,)}, sources,
        )
        self.assert_terms_cite_scoped_observations(
            records[GOOGLE_RESEARCH]["eligibility_conditions"], GOOGLE_RESEARCH,
            {"The Google Application guidelines": (GOOGLE_GUIDELINES,)}, sources,
        )

    def test_current_credit_term_citations_match_scoped_observations(self):
        self.assert_current_credit_term_citations(self.records, self.sources)

    def test_aws_email_and_regional_citations_match_the_latest_applicable_faq_read(self):
        aws = self.records[AWS_RESEARCH]
        faq = {"The AWS parent FAQ": (AWS_FAQ,)}
        # A citation for project exclusions cannot stand in for either applicant restriction.
        for entry in aws["eligibility_conditions"]:
            if "email" in entry.casefold() or "greater china" in entry.casefold():
                with self.subTest(condition=entry):
                    self.assert_terms_cite_scoped_observations([entry], AWS_RESEARCH, faq, self.sources)
        with self.subTest(field="eligibility_jurisdiction"):
            self.assert_terms_cite_scoped_observations(
                aws["eligibility_jurisdiction"].split(". "), AWS_RESEARCH, faq, self.sources,
            )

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
        aws["eligibility_conditions"][0] = revised_eligibility
        aws["last_verified"] = later_on
        self.assert_current_credit_term_citations(records, sources)
        amd["benefit"] = amd["benefit"].replace("seven days", "nine days")
        with self.assertRaisesRegex(AssertionError, "No supported AMD-DEVCLOUD observation"):
            self.assert_current_credit_term_citations(records, sources)

    def test_current_restrictions_and_guidelines_accept_revised_terms(self):
        records = deepcopy(self.records)
        sources = deepcopy(self.sources)
        urls = (AMD_GENERAL, AWS_TERMS, GOOGLE_GUIDELINES)
        later_on = (date.fromisoformat(max(sources[url]["last_attempted"] for url in urls))
                    + timedelta(days=9)).isoformat()
        for url, record_id, field, label, claim in (
            (AMD_GENERAL, AMD, "restrictions_and_obligations", "The general cloud page",
             "an invalid card pauses access. Updating the card restores access if time remains."),
            (AWS_TERMS, AWS_RESEARCH, "restrictions_and_obligations", "The AWS Promotional Credit Terms",
             "under §4, AWS may ask for a summary of credit use. Under §6, recipients may combine credits "
             "with another offer unless the award terms prohibit it."),
            (GOOGLE_GUIDELINES, GOOGLE_RESEARCH, "eligibility_conditions", "The Google Application guidelines",
             "PhD students may submit up to two applications per year."),
        ):
            row = sources[url]
            row["program_scope_observations"].append({
                "opportunity_ids": [record_id],
                "last_verified": later_on,
                "last_attempted": later_on,
                "http_status": 200,
                "verification_scope": claim,
            })
            row.update(last_verified=later_on, last_attempted=later_on, verification_scope=claim)
            record = records[record_id]
            record[field] = [item for item in record[field] if not item.startswith(label + ",")]
            verb = "says" if record_id == AMD else "say"
            record[field].append(f"{label}, rechecked on {later_on}, {verb} {claim}")

        self.assert_current_credit_term_citations(records, sources)

        amd_restrictions = records[AMD]["restrictions_and_obligations"]
        revised = amd_restrictions[-1]
        amd_restrictions[-1] = revised + " AWS covers the new card."
        with self.assertRaisesRegex(AssertionError, "No supported AMD-DEVCLOUD observation"):
            self.assert_current_credit_term_citations(records, sources)
        amd_restrictions[-1] = revised

        sources[AWS_TERMS]["program_scope_observations"][-1]["opportunity_ids"] = ["AWS-OSS-CREDITS"]
        with self.assertRaisesRegex(AssertionError, "No supported AWS-CLOUD-CREDIT-RESEARCH observation"):
            self.assert_current_credit_term_citations(records, sources)

    def test_december_aws_credit_redemption_required_a_valid_payment_card(self):
        terms = ("valid credit card", "activate an AWS account", "redeem a promotional credit code")
        self.assert_december_recheck(AWS_RESEARCH, AWS_TERMS, terms)

    def test_december_aws_government_project_terms_required_disclosure_and_full_discount(self):
        terms = ("§10(d)(1)", "project agreed with AWS", "directly benefits or is directed by a government entity",
                 "part of a government", "substantially owned, funded, managed or controlled by one",
                 "government at any level",
                 "public educational institution", "disclose AWS support and the credit amount in writing",
                 "full credit value as a discount", "ethics and procurement rules", "cannot retain any of the credit")
        self.assert_december_recheck(AWS_RESEARCH, AWS_TERMS, terms)

    def test_december_aws_terms_limit_coverage_to_the_code_application_cycle_onward(self):
        self.assert_december_recheck(AWS_RESEARCH, AWS_TERMS, (
            "§1", "designated eligible fees and charges", "billing cycle in which the code is applied or later",
        ))

    def test_december_aws_terms_cover_the_expiry_cycle_and_allow_cancellation(self):
        terms = (
            "under §9", "Redeemed credit offsets eligible charges throughout the billing cycle in which it expires",
            "AWS may cancel credit at any time",
        )
        self.assert_december_recheck(AWS_RESEARCH, AWS_TERMS, terms)
        if self.sources[AWS_TERMS]["last_attempted"] == CREDIT_TERMS_RECHECK_DATE:
            restrictions = self.records[AWS_RESEARCH]["restrictions_and_obligations"]
            self.assertTrue(any(all(term in entry for term in terms) for entry in restrictions))
            next_action = self.pipeline_rows[AWS_RESEARCH]["next_action"]
            for detail in ("credit code application cycle", "expiry billing cycle", "actual credit status"):
                self.assertIn(detail, next_action)

    def test_december_aws_terms_distinguish_transfer_from_authorized_sharing(self):
        terms = (
            "under §3", "cannot transfer credit", "authorized sharing within AWS Organizations",
        )
        billing = (
            "unused credit can offset eligible charges on other accounts with sharing enabled",
            "With sharing disabled, credits apply only to the account that received them",
        )
        self.assert_december_recheck(AWS_RESEARCH, AWS_TERMS, terms)
        self.assert_december_recheck(AWS_RESEARCH, AWS_BILLING, billing)
        terms_scope = observation(self.sources[AWS_TERMS], AWS_RESEARCH, CREDIT_TERMS_RECHECK_DATE)
        self.assertNotIn(billing[0], terms_scope["verification_scope"])
        evidence = self.records[AWS_RESEARCH]["source_evidence"]
        self.assertTrue(any(entry.startswith("AWS Billing User Guide") and all(term in entry for term in billing)
                            for entry in evidence))
        self.assertFalse(any(entry.startswith("AWS Promotional Credit Terms") and billing[0] in entry
                             for entry in evidence))
        billing_row = self.sources[AWS_BILLING]
        oss = next(item for item in billing_row["program_scope_observations"]
                   if item["opportunity_ids"] == ["AWS-OSS-CREDITS"])
        self.assertEqual(oss["last_verified"], "2026-10-19")
        self.assertEqual(oss["verification_scope"], "Credit details and sharing documentation; no account or console observation")
        self.assert_url_summary_matches_observations(billing_row)
        self.assertIn(AWS_BILLING, self.records[AWS_RESEARCH]["source_refs"])
        if (self.sources[AWS_TERMS]["last_attempted"] == CREDIT_TERMS_RECHECK_DATE
                and billing_row["last_attempted"] == INTAKE_RECHECK_DATE):
            restrictions = self.records[AWS_RESEARCH]["restrictions_and_obligations"]
            for label, details in (("The AWS Promotional Credit Terms", terms), ("The AWS Billing User Guide", billing)):
                self.assertTrue(any(entry.startswith(label) and all(term in entry for term in details)
                                    for entry in restrictions))
            next_action = self.pipeline_rows[AWS_RESEARCH]["next_action"]
            for detail in ("organization's credit-sharing settings", "award's project scope"):
                self.assertIn(detail, next_action)

    def test_aws_shared_pool_requires_membership_from_the_first_day(self):
        terms = ("accounts that have belonged to the organization since the first day of the month",
                 "contribute credits to that month's shared pool", "mid-month", "following month",
                 "last day of the month")
        self.assert_intake_recheck(AWS_RESEARCH, AWS_BILLING, terms)
        record = self.records[AWS_RESEARCH]
        if self.sources[AWS_BILLING]["last_attempted"] == INTAKE_RECHECK_DATE:
            self.assertTrue(any(entry.startswith("The AWS Billing User Guide") and
                                all(term in entry for term in terms) for entry in record["restrictions_and_obligations"]))
            for check in ("organization join date", "first eligible sharing month"):
                self.assertIn(check, " ".join(record["required_contacts_or_decisions"]))
                self.assertIn(check, self.pipeline_rows[AWS_RESEARCH]["next_action"])

    def test_aws_student_cap_does_not_infer_currency_from_the_dollar_sign(self):
        for url in (AWS_PROGRAM, AWS_FAQ, AWS_APPLICATION):
            self.assert_intake_recheck(AWS_RESEARCH, url, ("$5,000.00", "without naming a currency"))
        record = self.records[AWS_RESEARCH]
        if record["last_verified"] == INTAKE_RECHECK_DATE:
            self.assertIsNone(record["currency"])
            for field in ("benefit", "benefit_amount_or_capacity"):
                self.assertIn("student maximum of $5,000", record[field])
                self.assertNotRegex(record[field], r"US\$|USD")

    def test_google_ongoing_intake_and_typical_decision_time(self):
        terms = ("accepts applications on an ongoing basis", "generally makes decisions within 6–8 weeks")
        self.assert_intake_recheck(GOOGLE_RESEARCH, GOOGLE_GUIDELINES, terms)
        record = self.records[GOOGLE_RESEARCH]
        if record["last_verified"] == INTAKE_RECHECK_DATE:
            for detail in (INTAKE_RECHECK_DATE, *terms):
                self.assertIn(detail, record["application_status"])

    def test_aws_rolling_intake_preserves_both_estimates_and_unopened_form(self):
        for url, estimate in ((AWS_PROGRAM, "90–120 days"), (AWS_APPLICATION, "30–60 days")):
            self.assert_intake_recheck(AWS_RESEARCH, url, ("rolling basis throughout the year", estimate))
        access = observation(self.sources[AWS_APPLICATION], AWS_RESEARCH, INTAKE_RECHECK_DATE)["submission_access"]
        self.assertEqual(access, {"status": "unattempted", "last_attempted": None, "last_verified": None})
        record = self.records[AWS_RESEARCH]
        if record["last_verified"] == INTAKE_RECHECK_DATE:
            for detail in (INTAKE_RECHECK_DATE, "rolling basis throughout the year", "90–120 days",
                           "30–60 days", "JavaScript form was not opened"):
                self.assertIn(detail, record["application_status"])

    def assert_intake_recheck(self, record_id, url, terms):
        record = self.records[record_id]
        self.assertGreaterEqual(record["last_verified"], INTAKE_RECHECK_DATE)
        review = record["public_source_recheck_2026_12_27"]
        self.assertIn(url, review["sources"])
        row = self.sources[url]
        item = observation(row, record_id, INTAKE_RECHECK_DATE)
        self.assertEqual(item["last_verified"], INTAKE_RECHECK_DATE)
        self.assertEqual(item["opportunity_ids"], [record_id])
        self.assertEqual(item["http_status"], 200)
        self.assertEqual(item["final_url"], url)
        self.assertIn(item["verification_scope"], review["scope"])
        self.assertTrue(any(item["verification_scope"] in entry for entry in record["source_evidence"]))
        self.assert_url_summary_matches_observations(row)
        for term in terms:
            self.assertIn(term, item["verification_scope"])

    def test_december_aws_terms_limit_each_code_to_one_redemption_on_one_account(self):
        terms = ("under §2", "each promotional credit code can be redeemed only once and only on one AWS account")
        self.assert_december_recheck(AWS_RESEARCH, AWS_TERMS, terms)
        if self.sources[AWS_TERMS]["last_attempted"] == CREDIT_TERMS_RECHECK_DATE:
            record = self.records[AWS_RESEARCH]
            self.assertTrue(any(all(term in entry for term in terms) for entry in record["restrictions_and_obligations"]))
            next_action = self.pipeline_rows[AWS_RESEARCH]["next_action"]
            self.assertIn("Confirm the intended AWS account before redeeming the code", next_action)
            self.assertIn("Separately, confirm the award permits organization sharing", next_action)

    def test_december_aws_terms_document_publicity_and_progress_use_permissions(self):
        publicity = (
            "under §10(b)", "use the recipient's name and likeness to further the research-credit program",
            "identify the recipient as a credit recipient and AWS customer",
        )
        progress = (
            "provide progress details on reasonable AWS request to the extent permitted by law",
            "consent to AWS and its affiliates using those details to administer AWS support for that project",
        )
        self.assert_december_recheck(AWS_RESEARCH, AWS_TERMS, (*publicity, *progress))
        if self.sources[AWS_TERMS]["last_attempted"] == CREDIT_TERMS_RECHECK_DATE:
            record = self.records[AWS_RESEARCH]
            for terms in (publicity, progress):
                self.assertTrue(any(all(term in entry for term in terms) for entry in record["restrictions_and_obligations"]))
            self.assertTrue(any(all(term in entry for term in progress) for entry in record["reporting_obligations"]))
            next_action = self.pipeline_rows[AWS_RESEARCH]["next_action"]
            for detail in ("with the institution before acceptance", "name and likeness",
                           "AWS and its affiliates may use requested progress details"):
                self.assertIn(detail, next_action)

    def test_december_aws_terms_require_authority_and_compliance_for_every_recipient(self):
        terms = (
            "under §5", "all recipients", "authority to bind the entity they represent",
            "receipt and use of credit", "laws, rules, regulations and binding orders",
            "ethics and procurement rules", "no conflict of interest for the AWS contracting entity",
        )
        self.assert_december_recheck(AWS_RESEARCH, AWS_TERMS, terms)
        if self.sources[AWS_TERMS]["last_attempted"] == CREDIT_TERMS_RECHECK_DATE:
            restrictions = self.records[AWS_RESEARCH]["restrictions_and_obligations"]
            self.assertTrue(any(all(term in restriction for term in terms) for restriction in restrictions))
            next_action = self.pipeline_rows[AWS_RESEARCH]["next_action"]
            for detail in ("Before accepting credit", "authority to bind the institution", "legal and ethics compliance",
                           "no conflict of interest for the AWS contracting entity"):
                self.assertIn(detail, next_action)

    def test_december_aws_terms_exclude_separately_billed_services_and_fees(self):
        terms = (
            "under §1", "unless AWS authorizes coverage", "Amazon Mechanical Turk", "AWS Managed Services",
            "AWS Enterprise Support", "AWS Unified Operations", "AWS Enterprise On-Ramp", "AWS Resold Support",
            "AWS Partner-Led Support", "AWS Marketplace", "AWS Professional Services", "AWS Training",
            "AWS Certification", "Amazon Route 53 domain name registration or transfer", "cryptocurrency mining",
            "other services designated by the AWS contracting entity", "upfront fees", "Savings Plans",
            "Reserved Instances",
        )
        self.assert_december_recheck(AWS_RESEARCH, AWS_TERMS, terms)
        if self.sources[AWS_TERMS]["last_attempted"] == CREDIT_TERMS_RECHECK_DATE:
            restrictions = self.records[AWS_RESEARCH]["restrictions_and_obligations"]
            self.assertTrue(any(all(term in restriction for term in terms) for restriction in restrictions))
            next_action = self.pipeline_rows[AWS_RESEARCH]["next_action"]
            for detail in ("coverage for each service and fee",
                           "Marketplace image fees billed separately from EC2 compute"):
                self.assertIn(detail, next_action)

    def test_december_aws_terms_cover_all_agreed_projects(self):
        self.assert_december_recheck(AWS_RESEARCH, AWS_TERMS, (
            "under §10(d),", "use credit only for that project",
            "Credit depends on completing any agreed milestones as confirmed by AWS unless AWS agrees otherwise",
            "provide progress details on reasonable AWS request to the extent permitted by law",
        ))

    def test_aws_credit_only_account_restriction_is_scoped_to_research(self):
        record = self.records[AWS_RESEARCH]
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

    def test_december_aws_terms_covered_repayment_records_and_offer_combinations(self):
        for section, terms in (
            ("§4", ("reimburse AWS for credits used in violation", "keep accurate and complete compliance records",
                    "promptly provide reasonable documentary evidence")),
            ("§6", ("AWS authorization before combining credits", "promotional or incentive offer from AWS or its affiliates")),
        ):
            with self.subTest(section=section):
                self.assert_december_recheck(AWS_RESEARCH, AWS_TERMS, (section, *terms))

    def test_aws_shared_terms_summary_matches_scoped_observations(self):
        row = self.sources[AWS_TERMS]
        scopes = row["program_scope_observations"]
        oss = next(item for item in scopes if item["opportunity_ids"] == ["AWS-OSS-CREDITS"]
                   and item["last_verified"] == "2026-10-19")
        self.assertIn("not an actual OSS award", oss["verification_scope"])
        research = observation(row, AWS_RESEARCH, CREDIT_TERMS_RECHECK_DATE)
        self.assertIn("Research-credit scope", research["verification_scope"])
        self.assert_url_summary_matches_observations(row)

    def test_google_eligibility_records_institutional_gates_and_country_source(self):
        record = self.records[GOOGLE_RESEARCH]
        gates = ("regionally accredited academic institution", "excludes for-profit institutions",
                 "advances academic research and open scientific knowledge for the public benefit")
        for entries in ([record["legal_entity_requirements"]], record["eligibility_conditions"]):
            self.assert_terms_cite_scoped_observations(
                entries, GOOGLE_RESEARCH, {"The Google Eligibility page": (GOOGLE_ELIGIBILITY,)}, self.sources,
            )
        self.assertIn(GOOGLE_ELIGIBILITY, record["eligibility_jurisdiction"])
        self.assertIn(GOOGLE_ELIGIBILITY, record["source_urls"])
        self.assertIn(GOOGLE_ELIGIBILITY, record["source_refs"])
        self.assertIn(GOOGLE_RESEARCH, self.sources[GOOGLE_ELIGIBILITY]["opportunity_ids"])
        self.assert_december_recheck(GOOGLE_RESEARCH, GOOGLE_ELIGIBILITY, (*gates, "approved-country list"))

    def test_december_google_guidelines_separated_application_award_and_referral_rules(self):
        terms = ("one applicant per proposal", "faculty and postdoctoral researchers may apply only once",
                 "separately limits them to one ordinary award", "one PhD application per year",
                 "two qualified faculty researchers", "confirm both have applied with their university email addresses",
                 "then share those matching addresses with Google", "Google decides whether to award additional credits")
        self.assert_december_recheck(GOOGLE_RESEARCH, GOOGLE_GUIDELINES, terms)

    def test_december_google_application_documented_institutional_use(self):
        terms = (
            "Faculty must accept and use credits on behalf of their educational institution",
            "PhD students may use credits only in their institutional student role",
            "Personal use is prohibited for both",
        )
        self.assert_application_recheck(GOOGLE_RESEARCH, GOOGLE_APPLICATION, terms, "proposal/billing fields")

    def test_december_google_application_documented_submission_representations(self):
        terms = (
            "submitting represents that the applicant has authority to accept the credit",
            "the credit complies with applicable laws and regulations, including relevant ethics rules",
            "providing the credit will not harm Google's current or future ability to do business with the educational entity",
        )
        self.assert_application_recheck(GOOGLE_RESEARCH, GOOGLE_APPLICATION, terms, "proposal/billing fields")

    def test_december_google_expiry_and_incremental_issuance(self):
        exhaustion = "or when the credit is fully used, whichever comes first"
        incremental = "Google may issue credit in increments as it is used during the validity period"
        application_terms = ("365 days from coupon redemption", exhaustion, incremental)
        faq_terms = ("365 days from issuance", exhaustion)
        self.assert_application_recheck(
            GOOGLE_RESEARCH, GOOGLE_APPLICATION, application_terms, "proposal/billing fields",
        )
        self.assert_december_recheck(GOOGLE_RESEARCH, GOOGLE_FAQ, faq_terms)
        original = observation(self.sources[GOOGLE_FAQ], GOOGLE_RESEARCH, "2026-11-17")
        self.assertIn("issuance-based expiry", original["verification_scope"])
        record = self.records[GOOGLE_RESEARCH]
        if (any(f"({GOOGLE_APPLICATION})" in entry for entry in record["restrictions_and_obligations"])
                and all(self.sources[url]["last_attempted"] == CREDIT_TERMS_RECHECK_DATE
                        for url in (GOOGLE_APPLICATION, GOOGLE_FAQ))):
            for terms in (application_terms, faq_terms):
                self.assertTrue(any(all(term in entry for term in terms) for entry in record["restrictions_and_obligations"]))
            next_action = self.pipeline_rows[GOOGLE_RESEARCH]["next_action"]
            self.assertIn("confirm the released balance in the credited billing account before starting the workload", next_action)

    def test_december_aws_application_excluded_upfront_fees_even_for_eligible_services(self):
        exclusion = "upfront fees for any service, including otherwise eligible services"
        self.assert_application_recheck(AWS_RESEARCH, AWS_APPLICATION, (exclusion,), "JS form not entered")

    def test_december_google_faq_reserves_revocation_after_award(self):
        terms = ("Google reserves the right to revoke credit awards",)
        self.assert_december_recheck(GOOGLE_RESEARCH, GOOGLE_FAQ, terms)
        record = self.records[GOOGLE_RESEARCH]
        if (GOOGLE_FAQ in record["source_urls"]
                and self.sources[GOOGLE_FAQ]["last_attempted"] == CREDIT_TERMS_RECHECK_DATE):
            self.assertTrue(any(entry.startswith(f"The Google program FAQ ({GOOGLE_FAQ})") and terms[0] in entry
                                for entry in record["restrictions_and_obligations"]))
            self.assertIn("confirm the credit is still active before relying on it for continued work",
                          self.pipeline_rows[GOOGLE_RESEARCH]["next_action"])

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
            found_citation = False
            for entry in (entry for field in fields for entry in record[field]):
                label, _, citation = entry.removesuffix(".").partition(", ")
                # Dated application claims name their evidence URL in parentheses after the source label.
                named_source = re.fullmatch(r".+ \((https?://[^ ()]+)\)", label)
                self.assertNotEqual(label, "The public application page", f"Missing source URL in {entry}")
                if named_source:
                    url = named_source[1]
                    self.assertIn(url, record["source_urls"])
                    self.assert_dated_claim(record_id, url, citation, sources)
                    found_citation = True
            self.assertTrue(found_citation, f"Missing dated application terms with a source URL for {record_id}")
            self.assert_scoped_submission_access(record_id, record["application_url"], sources)

    def assert_scoped_submission_access(self, record_id, url, sources):
        self.assertIn(url, sources)
        row = sources[url]
        self.assertEqual(row["url"], url)
        self.assertIn(record_id, row["opportunity_ids"])
        observations = [item for item in row.get("program_scope_observations", [])
                        if record_id in item["opportunity_ids"] and "submission_access" in item]
        self.assertTrue(observations, f"Missing scoped submission access for {record_id} at {url}")
        for item in observations:
            access = item["submission_access"]
            status = access["status"]
            attempted = access["last_attempted"]
            verified = access["last_verified"]
            self.assertIn(status, ("public_fields_observed", "unattempted", "gated", "failed"))
            if status == "unattempted":
                self.assertIsNone(attempted)
            else:
                self.assertIsNotNone(attempted)
                self.assertEqual(attempted, item["last_attempted"])
            if status == "public_fields_observed":
                self.assertEqual(verified, attempted)
                self.assertEqual(verified, item["last_verified"])
            else:
                self.assertIsNone(verified)
        self.assert_url_summary_matches_observations(row)

    def test_current_application_terms_match_current_endpoints_and_evidence(self):
        self.assert_current_application_evidence(self.records, self.sources)

    def december_application_case(self, records, sources, record_id, url, claim):
        # Reconstruct just the dated citation and its evidence, even if the live form has moved.
        original = observation(sources[url], record_id, CREDIT_TERMS_RECHECK_DATE)
        row = dict(original, url=url, program_scope_observations=[original])
        citation = f"The public application page ({url}), rechecked on {original['last_verified']}, says {claim}."
        record = {
            "application_url": url,
            "source_urls": [url],
            "eligibility_conditions": [],
            "restrictions_and_obligations": [citation],
        }
        return {**records, record_id: record}, {**sources, url: row}

    def test_later_policy_reversal_supersedes_the_prior_claim_at_the_same_url(self):
        self.assert_aws_policy_reversal(self.records, self.sources)

    def assert_aws_policy_reversal(self, current_records, current_sources):
        old_claim = "promotional credits exclude upfront fees for any service, including otherwise eligible services"
        records, sources = self.december_application_case(
            current_records, current_sources, AWS_RESEARCH, AWS_APPLICATION, old_claim,
        )
        row = sources[AWS_APPLICATION]
        new_claim = "promotional credits cover upfront fees for eligible services"
        later_on = (date.fromisoformat(row["last_attempted"]) + timedelta(days=9)).isoformat()
        latest = {
            "opportunity_ids": [AWS_RESEARCH],
            "last_verified": later_on,
            "last_attempted": later_on,
            "http_status": 200,
            "verification_scope": "The project contact must use an institutional email.",
        }
        row["program_scope_observations"].append(latest)
        row.update(last_verified=later_on, last_attempted=later_on, verification_scope=latest["verification_scope"])

        # A different scoped read does not replace the upfront-fee evidence.
        self.assert_current_application_evidence(records, sources)

        # A reversal can mention the former policy while retaining the original observation.
        latest["verification_scope"] = row["verification_scope"] = (
            f"The terms now say {new_claim}. They previously said {old_claim}."
        )
        latest["superseded_claims"] = [old_claim]
        with self.assertRaisesRegex(AssertionError, "A later observation supersedes"):
            self.assert_current_application_evidence(records, sources)

        records[AWS_RESEARCH]["restrictions_and_obligations"] = [
            f"The public application page ({AWS_APPLICATION}), rechecked on {later_on}, says {new_claim}."
        ]
        self.assert_current_application_evidence(records, sources)

        confirmed_on = (date.fromisoformat(later_on) + timedelta(days=1)).isoformat()
        confirmation = {
            "opportunity_ids": [AWS_RESEARCH],
            "last_verified": confirmed_on,
            "last_attempted": confirmed_on,
            "http_status": 200,
            "verification_scope": new_claim,
        }
        row["program_scope_observations"].append(confirmation)
        row.update(last_verified=confirmed_on, last_attempted=confirmed_on, verification_scope=new_claim)
        with self.assertRaisesRegex(AssertionError, "No supported AWS-CLOUD-CREDIT-RESEARCH observation"):
            self.assert_current_application_evidence(records, sources)
        return sources

    def test_landing_page_terms_alone_do_not_establish_form_access(self):
        replacement = "https://example.test/aws-research/apply"
        checked = {
            "opportunity_ids": [AWS_RESEARCH],
            "last_verified": "2027-01-04",
            "last_attempted": "2027-01-04",
            "http_status": 200,
            "verification_scope": "Public landing page terms. The form was not entered.",
        }
        sources = {replacement: dict(checked, url=replacement, program_scope_observations=[checked])}
        with self.assertRaisesRegex(AssertionError, "Missing scoped submission access"):
            self.assert_scoped_submission_access(AWS_RESEARCH, replacement, sources)
        checked["submission_access"] = {"status": "unattempted", "last_attempted": None, "last_verified": None}
        self.assert_scoped_submission_access(AWS_RESEARCH, replacement, sources)
        checked["submission_access"]["last_verified"] = checked["last_verified"]
        with self.assertRaises(AssertionError):
            self.assert_scoped_submission_access(AWS_RESEARCH, replacement, sources)

    def test_discovered_form_can_have_null_dates(self):
        form_url = "https://example.test/aws-research/form"
        unattempted = {
            "opportunity_ids": [AWS_RESEARCH],
            "last_verified": None,
            "last_attempted": None,
            "verification_scope": "Discovered official form.",
            "submission_access": {"status": "unattempted", "last_attempted": None, "last_verified": None},
        }
        sources = {form_url: dict(unattempted, url=form_url, program_scope_observations=[unattempted])}
        self.assert_scoped_submission_access(AWS_RESEARCH, form_url, sources)

    def test_current_application_terms_can_come_from_public_terms_for_a_gated_form(self):
        records = deepcopy(self.records)
        sources = deepcopy(self.sources)
        record = records[GOOGLE_RESEARCH]
        form_url = "https://example.test/google-research/apply"
        terms_url = "https://example.test/google-research/terms"
        checked_on = "2027-01-04"
        failed_on = "2027-01-05"
        claim = "faculty must accept and use credits on behalf of their educational institution"
        program = {"opportunity_ids": [GOOGLE_RESEARCH]}
        checked = dict(program, last_verified=checked_on, last_attempted=checked_on,
                       http_status=200, verification_scope=claim)
        failed = dict(program, last_verified=None, last_attempted=failed_on, http_status=403,
                      state="Not Verified; sign-in required", verification_scope="Public submission unavailable.",
                      submission_access={"status": "gated", "last_attempted": failed_on, "last_verified": None})
        sources[terms_url] = dict(checked, url=terms_url, program_scope_observations=[checked])
        sources[form_url] = dict(failed, url=form_url, program_scope_observations=[failed])
        record.update(application_url=form_url, official_application_url=form_url)
        record["source_urls"].extend([form_url, terms_url])
        for field in ("eligibility_conditions", "restrictions_and_obligations"):
            record[field] = [
                entry for entry in record[field]
                if not entry.startswith(("The public application page (", "The Google program FAQ ("))
            ]
        record["eligibility_conditions"].append(
            f"The public governing terms ({terms_url}), rechecked on {checked_on}, say {claim}."
        )
        self.assert_current_register_consistency(records, self.pipeline_rows, sources)
        self.assert_current_application_evidence(records, sources)

        checked["last_verified"] = failed_on
        with self.assertRaisesRegex(AssertionError, "No supported GOOGLE-CLOUD-RESEARCH-CREDITS observation"):
            self.assert_current_application_evidence(records, sources)
        checked["last_verified"] = checked_on
        checked["opportunity_ids"] = [AWS_RESEARCH]
        with self.assertRaisesRegex(AssertionError, "No supported GOOGLE-CLOUD-RESEARCH-CREDITS observation"):
            self.assert_current_application_evidence(records, sources)
        checked["opportunity_ids"] = [GOOGLE_RESEARCH]

        failed["opportunity_ids"] = [AWS_RESEARCH]
        with self.assertRaisesRegex(AssertionError, "Missing scoped submission access"):
            self.assert_current_application_evidence(records, sources)

    def test_current_application_claim_can_be_unverified_after_failed_access(self):
        claim = "faculty must accept and use credits on behalf of their educational institution"
        records, sources = self.december_application_case(
            self.records, self.sources, GOOGLE_RESEARCH, GOOGLE_APPLICATION, claim,
        )
        record = records[GOOGLE_RESEARCH]
        row = sources[GOOGLE_APPLICATION]
        failed_on = (date.fromisoformat(row["last_attempted"]) + timedelta(days=9)).isoformat()
        fields = ("eligibility_conditions", "restrictions_and_obligations")
        role_citation = record["restrictions_and_obligations"][0]
        record["eligibility_conditions"].append(role_citation)
        record["restrictions_and_obligations"].append(
            f"The public application page ({GOOGLE_APPLICATION}), rechecked on {row['last_verified']}, "
            "says submitting represents that the applicant has authority to accept the credit."
        )
        failed = {
            "opportunity_ids": [GOOGLE_RESEARCH],
            "last_verified": None,
            "last_attempted": failed_on,
            "final_url": row["url"],
            "http_status": 403,
            "state": "Not Verified; application page access denied",
            "verification_scope": f"HTTP 403 prevented rechecking whether {claim}.",
            "unverified_claims": [claim],
            "submission_access": {"status": "failed", "last_attempted": failed_on, "last_verified": None},
        }
        row["program_scope_observations"].append(failed)
        row.update(last_attempted=failed_on, state=failed["state"], verification_scope=failed["verification_scope"])
        with self.assertRaisesRegex(AssertionError, "A later access failure"):
            self.assert_current_application_evidence(records, sources)

        guide = (ROOT / "docs/research-freshness-register.md").read_text(encoding="utf-8")
        example = re.search(r"`(The public application page[^`]+is Not Verified for …)`", guide)
        self.assertIsNotNone(example)
        unavailable = example[1].replace("EVIDENCE_URL", GOOGLE_APPLICATION).replace("YYYY-MM-DD", failed_on)
        unavailable = unavailable.replace("…", claim + ".")
        for field in fields:
            record[field] = [unavailable if entry == role_citation else entry for entry in record[field]]
        self.assert_current_application_evidence(records, sources)

        failed["unverified_claims"] = ["the project end date"]
        with self.assertRaisesRegex(AssertionError, "No scoped access failure"):
            self.assert_current_application_evidence(records, sources)
        failed["unverified_claims"] = [claim]

        row["last_verified"] = failed_on
        with self.assertRaises(AssertionError):
            self.assert_current_application_evidence(records, sources)

    def test_current_application_claim_accepts_first_failed_access_to_replacement_url(self):
        records = deepcopy(self.records)
        sources = deepcopy(self.sources)
        record = records[GOOGLE_RESEARCH]
        new_url = "https://example.test/google-research/apply"
        checked_on = CREDIT_TERMS_RECHECK_DATE
        failed_on = (date.fromisoformat(checked_on) + timedelta(days=9)).isoformat()
        claim = "faculty must accept and use credits on behalf of their educational institution"
        failed = {
            "opportunity_ids": [GOOGLE_RESEARCH],
            "last_verified": None,
            "last_attempted": failed_on,
            "http_status": 403,
            "state": "Not Verified; application page access denied",
            "verification_scope": f"HTTP 403 prevented checking whether {claim}.",
            "unverified_claims": [claim],
            "submission_access": {"status": "failed", "last_attempted": failed_on, "last_verified": None},
        }
        sources[new_url] = dict(failed, url=new_url, program_scope_observations=[failed])
        record.update(application_url=new_url, official_application_url=new_url)
        record["source_urls"].append(new_url)
        for field in ("eligibility_conditions", "restrictions_and_obligations"):
            record[field] = [
                f"The public application page ({new_url}), attempted on {failed_on}, is Not Verified for {claim}."
            ]
        self.assert_current_register_consistency(records, self.pipeline_rows, sources)
        self.assert_current_application_evidence(records, sources)

        # The URL may have a prior success for a different claim.
        row = sources[new_url]
        row["program_scope_observations"].insert(0, {
            "opportunity_ids": [GOOGLE_RESEARCH],
            "last_verified": checked_on,
            "last_attempted": checked_on,
            "http_status": 200,
            "verification_scope": "Checked the proposal submission deadline.",
        })
        row["last_verified"] = checked_on
        self.assert_current_application_evidence(records, sources)
        row["last_verified"] = None
        with self.assertRaises(AssertionError):
            self.assert_current_application_evidence(records, sources)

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
                for item in record["eligibility_conditions"]
                if item != "Actual qualification remains Unknown."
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
                    f"The public application page ({new_url}), rechecked on {later_on}, says {claim}"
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
                    "submission_access": {
                        "status": "public_fields_observed", "last_attempted": later_on, "last_verified": later_on,
                    },
                }],
            }
        self.assert_current_register_consistency(records, self.pipeline_rows, sources)
        self.assert_current_application_evidence(records, sources)

        # Superseding the old claim at the old URL leaves the replacement citation valid.
        after_reversal = self.assert_aws_policy_reversal(records, sources)
        self.assert_current_application_evidence(records, after_reversal)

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
