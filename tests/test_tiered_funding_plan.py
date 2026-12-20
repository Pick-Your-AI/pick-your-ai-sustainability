"""Independent arithmetic and failure controls for the three-year tiered funding plan."""

import contextlib
import copy
import csv
import importlib.util
import io
import json
import os
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("tiered_funding_plan", ROOT / "scripts/tiered_funding_plan.py")
PLAN = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(PLAN)
PLAN_PATH = ROOT / "data/budget/tiered-funding-plan.json"
SHARED_PATH = ROOT / "data/budget/operating-budget.json"
REGISTER_PATH = ROOT / "data/opportunities.json"
CSV_PATH = ROOT / "data/budget/tiered-funding-plan-summary.csv"
LINES_CSV_PATH = ROOT / "data/budget/tiered-funding-plan-lines.csv"
DOC_PATH = ROOT / "docs/funding/tiered-funding-plan.md"


def rounded(numerator, denominator=10000):
    return (2 * numerator + denominator) // (2 * denominator)


class TieredFundingPlanTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.shared = PLAN.load_json(SHARED_PATH, integers_only=False)
        cls.register = PLAN.load_json(REGISTER_PATH, integers_only=False)
        cls.committed = PLAN.load_json(PLAN_PATH)
        cls.result = PLAN.calculate(copy.deepcopy(cls.committed), cls.shared, cls.register)

    def setUp(self):
        self.plan = copy.deepcopy(self.committed)

    def calculate(self, plan=None, shared=None):
        return PLAN.calculate(plan if plan is not None else self.plan,
                              shared if shared is not None else self.shared, self.register)

    def line(self, line_id, plan=None):
        return next(line for line in (plan or self.plan)["lines"] if line["id"] == line_id)

    def entry(self, result, tier, scenario, line_id):
        return next(item for item in PLAN.find(result, tier, scenario)["lines"] if item["id"] == line_id)

    def routes(self, result=None):
        for tier in PLAN.TIERS:
            for scenario in PLAN.SCENARIOS:
                for route in PLAN.ROUTES:
                    yield tier, scenario, route, PLAN.find(result or self.result, tier, scenario, route)

    def assertRejected(self, plan, fragment):
        with self.assertRaises(ValueError) as caught:
            self.calculate(plan)
        self.assertIn(fragment, str(caught.exception))

    def test_committed_outputs_reproduce_without_mutating_inputs(self):
        original = copy.deepcopy(self.plan)
        result = self.calculate()
        self.assertEqual(self.plan, original)
        self.assertEqual(json.dumps(result, sort_keys=True),
                         json.dumps(self.committed["calculated"], sort_keys=True))
        self.assertEqual(len(result["tiers"]), 5)
        for tier in result["tiers"]:
            self.assertEqual([item["scenario"] for item in tier["scenarios"]], list(PLAN.SCENARIOS))
            for scenario in tier["scenarios"]:
                self.assertEqual([item["route"] for item in scenario["routes"]], list(PLAN.ROUTES))
                for route in scenario["routes"]:
                    self.assertEqual(len(route["net"]["b"]["y1_months"]), 12)

    def test_check_mode_reproduces_json_csv_and_doc_tables(self):
        stdout, stderr = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            self.assertEqual(PLAN.main(["--check"]), 0, stderr.getvalue())
        self.assertEqual(CSV_PATH.read_text(encoding="utf-8"), PLAN.csv_text(self.result))
        self.assertEqual(LINES_CSV_PATH.read_text(encoding="utf-8"), PLAN.line_csv_text(self.plan, self.result))
        document = DOC_PATH.read_text(encoding="utf-8")
        self.assertEqual(PLAN.apply_blocks(document, PLAN.doc_blocks(self.plan, self.result)), document)

    def test_write_is_idempotent_and_never_touches_the_accepted_20_files(self):
        protected = {path: path.read_bytes() for path in (
            SHARED_PATH, ROOT / "scripts/operating_budget.py", ROOT / "docs/funding/operating-budget.md")}
        with tempfile.TemporaryDirectory() as temp:
            temp = Path(temp)
            for source in (PLAN_PATH, CSV_PATH, LINES_CSV_PATH, DOC_PATH):
                shutil.copy(source, temp / source.name)
            arguments = ["--write", "--input", str(temp / PLAN_PATH.name), "--csv", str(temp / CSV_PATH.name),
                         "--lines-csv", str(temp / LINES_CSV_PATH.name), "--doc", str(temp / DOC_PATH.name)]
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(PLAN.main(arguments), 0)
            for source in (PLAN_PATH, CSV_PATH, LINES_CSV_PATH, DOC_PATH):
                self.assertEqual((temp / source.name).read_bytes(), source.read_bytes(), source.name)
        for path, content in protected.items():
            self.assertEqual(path.read_bytes(), content, path.name)

    def write_fixture(self, temp):
        """Copy every input and output of --write into one temporary directory."""
        paths = {}
        for key, source in (("input", PLAN_PATH), ("csv", CSV_PATH), ("lines_csv", LINES_CSV_PATH),
                            ("doc", DOC_PATH), ("shared", SHARED_PATH), ("register", REGISTER_PATH)):
            paths[key] = temp / source.name
            shutil.copy(source, paths[key])
        return paths

    def run_write(self, paths, **overrides):
        chosen = {**paths, **overrides}
        arguments = ["--write"]
        for key in ("input", "shared", "register", "csv", "lines_csv", "doc"):
            arguments += [f"--{key.replace('_', '-')}", str(chosen[key])]
        stderr = io.StringIO()
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(stderr):
            status = PLAN.main(arguments)
        return status, stderr.getvalue()

    def snapshot(self, directory):
        return {path.name: path.read_bytes() for path in sorted(directory.iterdir())
                if path.is_file() and not path.is_symlink()}

    def test_write_refuses_aliased_paths_and_changes_nothing(self):
        with tempfile.TemporaryDirectory() as temp:
            temp = Path(temp)
            paths = self.write_fixture(temp)
            (temp / "shared-symlink.json").symlink_to(paths["shared"])
            os.link(paths["shared"], temp / "shared-hardlink.json")
            (temp / "sub").mkdir()
            cases = {
                "CSV onto the shared #20 input": {"csv": paths["shared"]},
                "CSV onto the register": {"csv": paths["register"]},
                "doc onto the shared #20 input": {"doc": paths["shared"]},
                "CSV onto the plan": {"csv": paths["input"]},
                "doc onto the CSV": {"doc": paths["csv"]},
                "line-item CSV onto the summary CSV": {"lines_csv": paths["csv"]},
                "line-item CSV onto the shared #20 input": {"lines_csv": paths["shared"]},
                "CSV through a symlink": {"csv": temp / "shared-symlink.json"},
                "CSV through a hard link": {"csv": temp / "shared-hardlink.json"},
                "CSV through a dot-dot segment": {"csv": temp / "sub" / ".." / paths["shared"].name},
            }
            before = self.snapshot(temp)
            for name, override in cases.items():
                status, stderr = self.run_write(paths, **override)
                self.assertEqual(status, 1, name)
                self.assertTrue("refusing to write" in stderr or "name the same file" in stderr, (name, stderr))
                self.assertEqual(self.snapshot(temp), before, name)

    def test_write_never_targets_the_accepted_files(self):
        protected = [path.resolve() for path in PLAN.PROTECTED_PATHS]
        for path in (SHARED_PATH, REGISTER_PATH, ROOT / "scripts/operating_budget.py",
                     ROOT / "docs/funding/operating-budget.md"):
            self.assertIn(path.resolve(), protected)
        with tempfile.TemporaryDirectory() as temp:
            temp = Path(temp)
            paths = self.write_fixture(temp)
            guarded = temp / "guarded.json"
            guarded.write_text("{}", encoding="utf-8")
            with mock.patch.object(PLAN, "PROTECTED_PATHS", (guarded,)):
                status, stderr = self.run_write(paths, csv=guarded)
            self.assertEqual(status, 1)
            self.assertIn("an accepted file", stderr)
            self.assertEqual(guarded.read_text(encoding="utf-8"), "{}")

    def test_write_preflight_failure_leaves_every_output_unchanged(self):
        with tempfile.TemporaryDirectory() as temp:
            temp = Path(temp)
            paths = self.write_fixture(temp)
            stale = json.loads(paths["input"].read_text(encoding="utf-8"))
            stale["calculated"] = None
            paths["input"].write_text(json.dumps(stale), encoding="utf-8")
            paths["csv"].write_text("stale\n", encoding="utf-8")
            document = paths["doc"].read_text(encoding="utf-8")
            paths["doc"].write_text(document.replace("<!-- generated:sources:end -->", ""), encoding="utf-8")
            before = self.snapshot(temp)
            status, stderr = self.run_write(paths)
            self.assertEqual(status, 1)
            self.assertIn("documentation markers", stderr)
            self.assertNotIn("already replaced", stderr)
            self.assertEqual(self.snapshot(temp), before)
            self.assertFalse([path for path in temp.iterdir() if path.name.endswith(".tmp")])

    def test_marker_inventory_rejects_stray_unknown_nested_and_repeated_markers(self):
        document = DOC_PATH.read_text(encoding="utf-8")
        blocks = PLAN.doc_blocks(self.plan, self.result)
        self.assertEqual(PLAN.apply_blocks(document, blocks), document)
        summary = document[document.index("<!-- generated:summary:start -->"):
                           document.index("<!-- generated:summary:end -->") + len("<!-- generated:summary:end -->")]
        broken = {
            "stray start": document + "\n<!-- generated:summary:start -->\n",
            "stray end": document + "\n<!-- generated:summary:end -->\n",
            "unknown block": document + "\n<!-- generated:other:start -->\n",
            "repeated block": document + "\n" + summary + "\n",
            "malformed marker": document + "\n<!-- generated:summary:begin -->\n",
            "missing end": document.replace("<!-- generated:sources:end -->", "", 1),
        }
        for name, text in broken.items():
            with self.assertRaises(ValueError, msg=name) as caught:
                PLAN.apply_blocks(text, blocks)
            self.assertIn("documentation markers", str(caught.exception), name)
        nested = ("<!-- generated:a:start -->\n<!-- generated:b:start -->\nold\n<!-- generated:b:end -->\n"
                  "<!-- generated:a:end -->\n")
        with self.assertRaises(ValueError) as caught:
            PLAN.apply_blocks(nested, {"a": "x", "b": "y"})
        self.assertIn("starts inside a", str(caught.exception))
        self.assertEqual(PLAN.apply_blocks("A\n<!-- generated:a:start -->\nold\n<!-- generated:a:end -->\nB\n", {"a": "new"}),
                         "A\n<!-- generated:a:start -->\nnew\n<!-- generated:a:end -->\nB\n")
        with tempfile.TemporaryDirectory() as temp:
            temp = Path(temp)
            paths = self.write_fixture(temp)
            paths["doc"].write_text(document + "\n<!-- generated:summary:start -->\n", encoding="utf-8")
            before = self.snapshot(temp)
            status, stderr = self.run_write(paths)
            self.assertEqual(status, 1)
            self.assertIn("documentation markers", stderr)
            self.assertEqual(self.snapshot(temp), before)

    def test_check_mode_rejects_stale_outputs(self):
        with tempfile.TemporaryDirectory() as temp:
            temp = Path(temp)
            stale = copy.deepcopy(self.committed)
            stale["calculated"]["tiers"][1]["scenarios"][1]["routes"][1]["gross"]["y1"]["gross"] += 1
            (temp / "plan.json").write_text(json.dumps(stale), encoding="utf-8")
            stderr = io.StringIO()
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(stderr):
                self.assertEqual(PLAN.main(["--check", "--input", str(temp / "plan.json")]), 1)
            self.assertIn("stale", stderr.getvalue())

    def test_shared_hosting_and_route_fees_are_read_not_copied(self):
        inputs = {key: value for key, value in self.plan.items() if key not in {"calculated", "sources"}}
        flat = json.dumps(inputs)
        for key in ("host_fee_bps", "federal_application_fee_cents", "vm_unit_monthly_cents",
                    "same_scope_ceiling_monthly_cents", "workload_multiplier_bps"):
            self.assertNotIn(key, flat)
        hosting = self.shared["hosting"]
        vm = hosting["vm_count"] * hosting["vm_unit_monthly_cents"]
        planned = (vm + hosting["database_count"] * hosting["database_unit_monthly_cents"] +
                   rounded(vm * hosting["backup_bps_of_vm_cost"]) + hosting["export_monthly_cents"])
        self.assertEqual(planned, 11270)
        self.assertEqual(self.result["shared_inputs"]["n01_planned_monthly_cents"], planned)
        changed = copy.deepcopy(self.shared)
        changed["hosting"]["vm_unit_monthly_cents"] = 2500
        next(path for path in changed["legal_paths"] if path["id"] == "osc")["host_fee_bps"] = 1200
        result = self.calculate(shared=changed)
        self.assertEqual(self.entry(result, "light", "expected", "n01_leaderboard_hosting")["y1_months"][0],
                         5000 + 3030 + 1500 + 2000)
        self.assertEqual(PLAN.find(result, "light", "expected", "osc")["host_fee_bps"], 1200)

    def test_shared_budget_needs_usd_and_a_twelve_month_horizon(self):
        for key, value in (("currency", "EUR"), ("months", 6), ("months", 12.0)):
            with self.subTest(key=key, value=value):
                shared = copy.deepcopy(self.shared)
                shared["parameters"][key] = value
                with self.assertRaisesRegex(ValueError, "operating-budget"):
                    self.calculate(shared=shared)

    def test_duplicate_shared_ids_cannot_override_fees_or_workload(self):
        for rows, identity, field in (("legal_paths", "spi", "host_fee_bps"),
                                      ("scenarios", "expected", "workload_multiplier_bps")):
            for position in (0, len(self.shared[rows])):
                with self.subTest(rows=rows, position=position):
                    shared = copy.deepcopy(self.shared)
                    duplicate = next(item.copy() for item in shared[rows] if item["id"] == identity)
                    duplicate[field] = 0
                    shared[rows].insert(position, duplicate)
                    with self.assertRaisesRegex(ValueError, f"duplicate.*{identity}"):
                        self.calculate(shared=shared)

    def test_ceiling_replaces_the_allocation_and_is_never_added(self):
        for tier in ("light", "moderate", "substantial", "full"):
            for scenario in ("lean", "expected"):
                hosting = self.entry(self.result, tier, scenario, "n01_leaderboard_hosting")
                extras = self.entry(self.result, tier, scenario, "n01_hosting_extras")
                self.assertEqual(hosting["y1_months"], [11270] * 12)
                self.assertEqual(extras["y1_months"], [None] * 12)
                self.assertEqual(extras["class"], "unknown")
            hosting = self.entry(self.result, tier, "stress", "n01_leaderboard_hosting")
            extras = self.entry(self.result, tier, "stress", "n01_hosting_extras")
            self.assertEqual(hosting["y1_months"], [20000] * 12)
            self.assertEqual(extras["y1_months"], [0] * 12)
            self.assertNotIn(11270 + 20000, hosting["y1_months"])
        duplicate = copy.deepcopy(self.plan)
        clone = copy.deepcopy(self.line("n01_leaderboard_hosting", duplicate))
        clone["id"] = "n01_second_hosting"
        duplicate["lines"].append(clone)
        self.assertRejected(duplicate, "N01 hosting is priced exactly once")

    def test_contingency_excludes_the_stress_ceiling(self):
        route = PLAN.find(self.result, "light", "stress", "osc")
        hosting = self.entry(self.result, "light", "stress", "n01_leaderboard_hosting")
        for period in PLAN.PERIODS:
            base = route["net"]["b"][period] - hosting[period]
            self.assertEqual(route["contingency"]["1000"][period]["net"], rounded(base * 1000))

    def test_unknown_lines_stay_null_and_are_never_counted_as_zero(self):
        for _, _, _, route in self.routes():
            self.assertTrue(route["unknown_line_ids"])
            self.assertIn("n09_purchase_taxes", route["unknown_line_ids"])
            self.assertIsNone(route["complete_total"])
        taxes = self.entry(self.result, "bootstrap", "expected", "n09_purchase_taxes")
        self.assertEqual(taxes["y1_months"], [None] * 12)
        for period in PLAN.PERIODS:
            self.assertIsNone(taxes[period])
        plan = copy.deepcopy(self.plan)
        domain = self.line("n02_domain_renewal", plan)
        domain.update(formula="unknown", price_basis="unknown", unknown_reason="Actual registrar invoice pending")
        domain["tiers"] = {tier: {} for tier in domain["tiers"]}
        result = self.calculate(plan)
        before = PLAN.find(self.result, "bootstrap", "expected", "community")
        after = PLAN.find(result, "bootstrap", "expected", "community")
        self.assertIn("n02_domain_renewal", after["unknown_line_ids"])
        # The domain is prepaid in Year 1; its two-year term lands in Year 2 and leaves the total when Unknown.
        self.assertEqual(before["net"]["b"]["y1"] - after["net"]["b"]["y1"], 0)
        self.assertEqual(before["net"]["b"]["y2"] - after["net"]["b"]["y2"], 20998)
        self.assertIsNone(self.entry(result, "bootstrap", "expected", "n02_domain_renewal")["y2"])

    def test_domain_is_prepaid_and_renews_every_two_years(self):
        # pickyour.ai is prepaid through 2028-10-16: no cash in Year 1, one two-year term in Year 2, none in Year 3.
        for tier in PLAN.TIERS:
            entry = self.entry(self.result, tier, "expected", "n02_domain_renewal")
            self.assertEqual((entry["y1"], entry["y2"], entry["y3"], entry["ongoing"]), (0, 20998, 0, 10499), tier)
            self.assertEqual(entry["kind"], "recurring")
        self.assertIn("DOMAIN-PREPAID", self.line("n02_domain_renewal")["source_refs"])
        line = self.line("n02_domain_renewal")
        for spec in line["tiers"].values():
            self.assertEqual((spec["renews_by"], spec["assumes_month_one"]), ("2028-10-16", "2026-12"))
            self.assertEqual(PLAN.timing(line, spec),
                             "Every two years; next in Year 2 month 11, if month 1 is December 2026")

    def test_domain_renewal_moves_with_the_assumed_month_one(self):
        # The plan has no calendar start, so the domain line states the month 1 it assumes and its payments are
        # derived from that and the paid-through date (review of #194 at 978f3dd).
        line = self.line("n02_domain_renewal")
        spec = dict(line["tiers"]["bootstrap"])
        for month_one, first, paid in (("2026-12", (2, 11), [22]), ("2027-03", (2, 8), [19]),
                                       ("2027-10", (2, 1), [12]), ("2027-11", (1, 12), [11, 35]),
                                       ("2028-10", (1, 1), [0, 24])):
            spec["assumes_month_one"] = month_one
            self.assertEqual((PLAN.first_renewal(spec), PLAN.renewal_months(spec)), (first, paid), month_one)
        spec["assumes_month_one"] = "2027-11"
        self.assertEqual(PLAN.build_up(self.plan, self.result, "bootstrap", line, spec, "expected"),
                         "$209.98 for a two-year term, paid in Years 1 and 3; ongoing shows $104.99 a year")
        self.assertEqual(PLAN.timing(line, spec),
                         "Every two years; next in Year 1 month 12, if month 1 is November 2027")
        # A start after October 2027 puts a term in Year 1, so Bootstrap's Year 1 net rises by the whole term.
        plan = copy.deepcopy(self.plan)
        for tier_spec in self.line("n02_domain_renewal", plan)["tiers"].values():
            tier_spec["assumes_month_one"] = "2027-11"
        result = self.calculate(plan)
        entry = self.entry(result, "bootstrap", "expected", "n02_domain_renewal")
        self.assertEqual((entry["y1"], entry["y2"], entry["y3"], entry["ongoing"]), (20998, 0, 20998, 10499))
        self.assertEqual(entry["y1_months"][11], 20998)
        before = PLAN.find(self.result, "bootstrap", "expected", "community")
        after = PLAN.find(result, "bootstrap", "expected", "community")
        self.assertEqual(after["net"]["b"]["y1"] - before["net"]["b"]["y1"], 20998)
        for mutate, fragment in (
            (lambda tier_spec: tier_spec.update(assumes_month_one="2028-11"), "after the paid term ends"),
            (lambda tier_spec: tier_spec.update(assumes_month_one="2027-13"), "must be YYYY-MM"),
            (lambda tier_spec: tier_spec.update(renews_by="2028-02-30"), "not a real calendar date"),
            (lambda tier_spec: tier_spec.update(year=2), "expected keys"),
        ):
            plan = copy.deepcopy(self.plan)
            mutate(self.line("n02_domain_renewal", plan)["tiers"]["light"])
            self.assertRejected(plan, fragment)

    def test_migration_and_exit_stay_an_unknown_line_in_every_tier(self):
        line = self.line("n01_migration_exit")
        self.assertEqual((line["formula"], line["price_basis"]), ("unknown", "unknown"))
        self.assertEqual(set(line["tiers"]), set(PLAN.TIERS))
        for tier, scenario, route_id, route in self.routes():
            self.assertIn("n01_migration_exit", route["unknown_line_ids"], (tier, scenario, route_id))

    def test_headlines_render_only_the_expected_scenario(self):
        self.plan["parameters"]["headline_scenario"] = "lean"
        self.assertRejected(self.plan, "headline_scenario must be expected")

    def test_tier_order_is_its_place_in_the_list(self):
        # Moderate at order 2 would let a non-charitable host pass as its headline route.
        self.plan["tiers"][2]["order"] = 2
        self.assertRejected(self.plan, "moderate: order must be 3")

    def test_rate_point_ids_must_be_unique(self):
        points = self.plan["compute"]["eval_49"]["rate_points"]
        points[1]["id"] = points[0]["id"]
        self.assertRejected(self.plan, "duplicate eval_49 rate point ID")

    def test_line_ids_cannot_reuse_generated_route_cost_ids(self):
        clone = copy.deepcopy(self.line("n09_bookkeeping_software"))
        clone["id"] = "n09_federal_application_fee"
        self.plan["lines"].append(clone)
        self.assertRejected(self.plan, "reuse generated route-cost IDs")

    def test_generated_route_costs_keep_exactly_their_routes_and_kind(self):
        cases = [("n09_federal_application_fee", "kind", "recurring", "kind must be one_time"),
                 ("n09_irs_return_preparation", "routes", [], "routes must be exactly"),
                 ("n09_federal_application_fee", "routes", ["independent_oh"], "routes must be exactly"),
                 ("n09_ohio_charitable_registration", "routes", ["independent_oh", "independent_nv"],
                  "routes must be exactly"),
                 ("n09_ohio_charitable_registration", "kind", "one_time", "kind must be recurring")]
        for line_id, key, value, message in cases:
            with self.subTest(line_id=line_id, key=key, value=value):
                plan = copy.deepcopy(self.committed)
                definition = next(item for item in plan["route_cost_lines"] if item["id"] == line_id)
                definition[key] = value
                self.assertRejected(plan, message)

    def test_independent_routes_are_bound_to_their_state(self):
        cases = [("independent_nv", "OH"), ("independent_oh", "NV"), ("independent_oh", None), ("spi", "OH")]
        for route_id, state in cases:
            with self.subTest(route=route_id, state=state):
                plan = copy.deepcopy(self.committed)
                next(route for route in plan["routes"] if route["id"] == route_id)["state"] = state
                self.assertRejected(plan, f"{route_id}: state must be")

    def test_stipend_installments_conserve_every_cent(self):
        line = next(line for line in self.plan["lines"] if line["formula"] == "stipends")
        tier = next(iter(line["tiers"]))
        spec = line["tiers"][tier]
        context = {"shared": {"scenarios": {"expected": {"workload_multiplier_bps": 10000,
                                                          "hosting_profile": "planned"}}},
                   "loaded_rates": {}, "units": {}}
        cases = [(1, 100010, [(1, 4500), (7, 5500)]), (1, 10001, [(1, 3333), (4, 3333), (7, 3334)]),
                 (3, 333, [(2, 5000), (2, 2500), (9, 2500)]), (1, 10000, [(1, 3333), (2, 3333), (3, 3334)])]
        for count, amount, installments in cases:
            with self.subTest(count=count, amount=amount, installments=installments):
                spec = dict(spec, count=count, amount_cents=amount,
                            installments=[{"month": month, "share_bps": share} for month, share in installments])
                function = PLAN.month_function(line, spec, context, "expected")
                self.assertEqual(sum(function(1, month) for month in range(1, 13)), count * amount)
        broken = copy.deepcopy(self.committed)
        stipends = next(item for item in broken["lines"] if item["formula"] == "stipends")
        stipends["tiers"][tier]["installments"][0]["share_bps"] -= 1
        self.assertRejected(broken, "shares must total 100%")

    def test_cheaper_irs_forms_are_labelled_as_assumptions(self):
        text = DOC_PATH.read_text(encoding="utf-8")
        self.assertIn("Forms are chosen from receipts alone, so the cheaper ones are assumptions.", text)
        route = PLAN.find(self.result, "light", "expected", "independent_oh")
        self.assertEqual(route["irs"]["form_choice_basis"],
                         "receipts only; assets and the 1023-EZ eligibility worksheet are Unknown")
        if route["irs"]["federal_application_form"] == "1023-EZ":
            self.assertIn("Form 1023 would cost USD 325 more", text)

    def test_host_included_accounting_is_never_charged_twice(self):
        for tier in ("light", "moderate", "substantial", "full"):
            hosts = {route: PLAN.find(self.result, tier, "expected", route)["net"]["b"]["ongoing"]
                     for route in PLAN.HOST_ROUTES}
            self.assertEqual(len(set(hosts.values())), 1, tier)
            for line_id in PLAN.HOST_INCLUDED_LINES:
                line = self.line(line_id)
                self.assertFalse(set(line["routes"]) & set(PLAN.HOST_ROUTES))
        light = PLAN.find(self.result, "light", "expected", "community")["net"]["b"]["ongoing"]
        light_host = PLAN.find(self.result, "light", "expected", "osc")["net"]["b"]["ongoing"]
        self.assertEqual(light - light_host, 12 * 3800)
        plan = copy.deepcopy(self.plan)
        self.line("n09_bookkeeping_software", plan)["routes"].append("spi")
        self.assertRejected(plan, "a host fee already includes ordinary accounting")

    def test_route_variants_are_exclusive(self):
        oh_only = {"n09_state_formation_oh"}
        nv_only = {"n09_state_formation_nv", "n09_nv_annual_list", "n09_nv_charitable_registration"}
        hosts_only = {"n09_sponsor_agreement_review", "n09_outgoing_payment_costs"}
        own_only = {"n09_formation_legal_review", "n09_insurance_general_liability",
                    "n09_insurance_directors_officers", "n09_registered_agent", "n09_payroll_service_independent"}
        for line_id in oh_only:
            self.assertEqual(self.line(line_id)["routes"], ["independent_oh"])
        for line_id in nv_only:
            self.assertEqual(self.line(line_id)["routes"], ["independent_nv"])
        for line_id in hosts_only:
            self.assertEqual(set(self.line(line_id)["routes"]), set(PLAN.HOST_ROUTES))
        for line_id in own_only:
            self.assertEqual(set(self.line(line_id)["routes"]), set(PLAN.INDEPENDENT_ROUTES))
        for _, _, route_id, route in self.routes():
            route_lines = {line["id"] for line in route["route_lines"]}
            if route_id in PLAN.INDEPENDENT_ROUTES:
                self.assertIn("n09_federal_application_fee", route_lines)
                self.assertEqual("n09_ohio_charitable_registration" in route_lines, route_id == "independent_oh")
            else:
                self.assertFalse(route_lines)
                self.assertIsNone(route["irs"])

    def test_net_totals_are_exact_sums_with_no_reserve_or_contingency_added(self):
        for tier, scenario, route_id, route in self.routes():
            known = [item for item in PLAN.find(self.result, tier, scenario)["lines"]
                     if item["class"] != "unknown" and (item["routes"] == "all" or route_id in item["routes"])]
            known += route["route_lines"]
            for period in ("y1", "y2", "y3", "ongoing"):
                self.assertEqual(route["net"]["b"][period], sum(item[period] for item in known))
            self.assertEqual(route["net"]["b"]["y1_months"],
                             [sum(item["y1_months"][i] for item in known) for i in range(12)])
            priced = [item for item in known if item["class"] == "a"]
            self.assertEqual(route["net"]["a"]["y1"], sum(item["y1"] for item in priced))

    def test_reserve_is_cash_on_hand_built_from_ongoing_recurring_cost(self):
        for _, _, _, route in self.routes():
            ongoing = route["net"]["b_recurring"]["ongoing"]
            self.assertEqual(route["net"]["b_one_time"]["ongoing"], 0)
            for months in ("3", "6"):
                self.assertEqual(route["reserve"][months]["net"], rounded(ongoing * int(months), 12))
                self.assertGreaterEqual(route["reserve"][months]["gross_to_raise"], route["reserve"][months]["net"])

    def test_gross_up_is_the_smallest_amount_that_covers_net_need(self):
        processing = self.plan["processing"]
        self.assertEqual(PLAN.gross_up(100000, 1000, 0, processing),
                         {"gross": 111111, "host_fee": 11111, "processing": 0})
        self.assertEqual(PLAN.gross_up(0, 1000, 10000, processing)["gross"], 0)

        def fees(gross, host_bps, share):
            average = processing["average_gift_cents"]
            rate = share * (processing["card_percent_bps"] * average + processing["card_fixed_cents"] * 10000)
            return rounded(gross * host_bps) + rounded(gross * rate, 10000 * 10000 * average)

        for net in list(range(1, 400, 7)) + [99999, 100000, 2500000, 85000003]:
            for host_bps in (0, 500, 1000):
                for share in (0, 2000, 10000):
                    result = PLAN.gross_up(net, host_bps, share, processing)
                    gross = result["gross"]
                    self.assertGreaterEqual(gross - fees(gross, host_bps, share), net)
                    self.assertTrue(all(candidate - fees(candidate, host_bps, share) < net
                                        for candidate in range(max(0, gross - 25), gross)))
        tiers = {tier["id"]: tier["online_gift_share_bps"] for tier in self.plan["tiers"]}
        for tier, _, route_id, route in self.routes():
            for period in PLAN.PERIODS:
                gross = route["gross"][period]
                self.assertEqual(gross["host_fee"] + gross["processing"],
                                 fees(gross["gross"], route["host_fee_bps"], tiers[tier]))
                self.assertGreaterEqual(gross["gross"] - gross["host_fee"] - gross["processing"],
                                        route["net"]["b"][period])
            expected_bps = 0 if route_id in PLAN.INDEPENDENT_ROUTES or route_id == "community" else \
                next(path for path in self.shared["legal_paths"] if path["id"] == route_id)["host_fee_bps"]
            self.assertEqual(route["host_fee_bps"], expected_bps)

    def test_fee_base_caveats_are_kept(self):
        paths = self.result["shared_inputs"]["legal_paths"]
        self.assertIn("ExhibitA", paths["osc"]["host_fee_basis"])
        self.assertIn("gross revenue", paths["sfc"]["host_fee_basis"])
        gates = {route["id"]: route["gate"] for route in self.plan["routes"]}
        self.assertIn("Exhibit A", gates["osc"])
        self.assertIn("gross revenue", gates["sfc"])
        document = DOC_PATH.read_text(encoding="utf-8")
        self.assertIn("Exhibit A", document)
        self.assertIn("project gross revenue", document)

    def test_irs_forms_follow_receipts(self):
        for tier in ("bootstrap", "light"):
            for route in PLAN.INDEPENDENT_ROUTES:
                irs = PLAN.find(self.result, tier, "expected", route)["irs"]
                self.assertEqual((irs["federal_application_form"], irs["federal_application_fee_cents"]),
                                 ("1023-EZ", 27500))
                self.assertEqual(set(irs["annual_return_forms"].values()), {"990-N"})
        for tier in ("moderate", "substantial", "full"):
            for route in PLAN.INDEPENDENT_ROUTES:
                result = PLAN.find(self.result, tier, "expected", route)
                self.assertEqual(result["irs"]["federal_application_form"], "1023")
                self.assertEqual(result["irs"]["federal_application_fee_cents"], 60000)
                self.assertFalse(result["irs"]["form_1023_ez_eligible_by_receipts"])
                self.assertTrue(result["irs_thresholds"]["over_1023_ez_receipts_limit_in_any_year"])
                preparation = next(line for line in result["route_lines"] if line["id"] == "n09_irs_return_preparation")
                self.assertEqual(preparation["y1"], 0)
        plan = self.plan
        self.assertEqual(PLAN.return_form(plan, [7500000]), "990-N")
        self.assertEqual(PLAN.return_form(plan, [7500001]), "990-EZ")
        self.assertEqual(PLAN.return_form(plan, [19999999]), "990-EZ")
        self.assertEqual(PLAN.return_form(plan, [20000000]), "990")
        self.assertEqual(PLAN.return_form(plan, [6000000, 6000000]), "990-N")
        self.assertEqual(PLAN.return_form(plan, [6000000, 6000001]), "990-EZ")
        self.assertEqual(PLAN.return_form(plan, [5000000, 5000000, 5000000]), "990-N")
        self.assertEqual(PLAN.return_form(plan, [5000000, 5000000, 5000001]), "990-EZ")
        self.assertEqual(PLAN.return_form(plan, [5000000], steady=True), "990-N")
        self.assertEqual(PLAN.return_form(plan, [5000001], steady=True), "990-EZ")
        self.assertEqual([PLAN.ohio_fee(plan, value) for value in (499999, 500000, 2499999, 2500000, 4999999,
                                                                   5000000)], [0, 5000, 5000, 10000, 10000, 20000])

    def test_one_time_costs_land_once_and_stay_out_of_ongoing(self):
        play = self.entry(self.result, "light", "expected", "n05_google_play_registration")
        self.assertEqual(play["y1_months"], [2500] + [0] * 11)
        self.assertEqual((play["y2"], play["y3"], play["ongoing"], play["kind"]), (0, 0, 0, "one_time"))
        lab = self.entry(self.result, "substantial", "expected", "n04_n05_device_lab")
        self.assertEqual(lab["y1_months"][1], 284500)
        self.assertEqual(sum(lab["y1_months"]), 284500)
        labels = [item["label"] for item in self.line("n04_n05_device_lab")["components"]]
        self.assertEqual(len(labels), len(set(labels)))
        self.assertEqual(self.line("n04_n05_device_lab")["need_ids"], ["N04", "N05"])

    def test_only_usage_lines_scale_and_ranges_show_both_ends(self):
        minutes = {scenario: self.entry(self.result, "light", scenario, "n05_cloud_device_minutes")["y1"]
                   for scenario in PLAN.SCENARIOS}
        self.assertEqual(minutes["expected"], 12 * (300 * 20 + 600 * 6))
        self.assertEqual(minutes["lean"] * 2, minutes["expected"])
        self.assertEqual(minutes["stress"], 2 * minutes["expected"])
        for line_id in ("n02_domain_renewal", "n15_program_coordinator", "n15_contributor_stipends"):
            values = {self.entry(self.result, "moderate", scenario, line_id)["y1"] for scenario in PLAN.SCENARIOS}
            self.assertEqual(len(values), 1, line_id)
        render = {scenario: self.entry(self.result, "light", scenario, "n10_planner_api_hosting")["y1_months"][0]
                  for scenario in PLAN.SCENARIOS}
        self.assertEqual(render, {"lean": 10000, "expected": 15000, "stress": 20000})

    def test_research_compute_uses_assumptions_not_synthetic_controls(self):
        units = self.result["unit_costs"]
        self.assertEqual(units["eval_49_per_rate_point_cents"], {"rate_point_mid": 605, "rate_point_high": 1728})
        self.assertEqual(units["eval_49_study_cents"], 2333)
        # Five single-GPU cells #61 names and the two-GPU G1 cell, three runs each (21 GPU-hours), plus a
        # 6-hour planning allowance for two assumed single-GPU cases: 27 GPU-hours, plus storage.
        self.assertEqual(units["gpu_61_campaign_cents"], (5 * 3 * 1 + 1 * 3 * 2 + 2 * 3 * 1) * 209 + 50 * 7)
        self.assertEqual(units["gpu_61_hours_by_basis"], {"research_61_cells": 21, "planning_allowance": 6})
        for value in (units["eval_49_study_cents"], units["gpu_61_campaign_cents"]):
            self.assertNotIn(value, {470, 940, 1880})
        self.assertEqual(self.plan["compute"]["eval_49"]["attempts_per_route"], 288)

    def test_gpu_hours_keep_the_planning_allowance_apart_from_research_61_cells(self):
        gpu = self.plan["compute"]["gpu_61"]
        parts = {part["id"]: part for part in gpu["gpu_hour_parts"]}
        self.assertEqual(sum(part["gpu_hours"] for part in parts.values()), gpu["gpu_hours"])
        self.assertEqual({part_id: (part["basis"], part["gpu_hours"]) for part_id, part in parts.items()},
                         {"research_61_single_gpu_cells": ("research_61_cells", 15),
                          "research_61_g1_cell": ("research_61_cells", 6),
                          "single_gpu_planning_allowance": ("planning_allowance", 6)})
        self.assertIn("not cells specified by #61", parts["single_gpu_planning_allowance"]["label"])
        rows = PLAN.bundle_rows(self.plan, self.result, "moderate", "expected")
        gpu_rows = [row for row in rows if row[1].startswith("A100-80GB GPU hours")]
        self.assertEqual([row[3] for row in gpu_rows], ["15 h", "6 h", "6 h"])
        self.assertIn("planning allowance", gpu_rows[2][1].lower())
        broken = copy.deepcopy(self.plan)
        broken["compute"]["gpu_61"]["gpu_hour_parts"][2]["gpu_hours"] = 5
        with self.assertRaisesRegex(ValueError, "add up to gpu_hours"):
            PLAN.validate(broken)
        broken = copy.deepcopy(self.plan)
        broken["compute"]["gpu_61"]["gpu_hour_parts"][2]["basis"] = "research_61"
        with self.assertRaisesRegex(ValueError, "unknown basis"):
            PLAN.validate(broken)

    def test_roles_use_published_rates_and_carry_no_names(self):
        employer = self.plan["rates"]["employer_cost"]
        for wage in self.plan["rates"]["wages"]:
            for ratio in PLAN.RATIOS:
                self.assertEqual(self.result["loaded_hourly_rates_cents"][wage["id"]][ratio],
                                 rounded(wage["median_hourly_cents"] * employer[ratio]["total_compensation_cents"],
                                         employer[ratio]["wages_cents"]))
        allowed = {"id", "title", "need_ids", "category", "function", "formula", "price_basis", "quantity_basis",
                   "routes", "charter_role", "source_refs", "note", "tiers"}
        for line in self.plan["lines"]:
            if line["formula"] == "role":
                self.assertLessEqual(set(line), allowed, line["id"])
                self.assertEqual(line["price_basis"], "published_benchmark")
        coordinator = self.entry(self.result, "moderate", "expected", "n15_program_coordinator")
        rate = self.result["loaded_hourly_rates_cents"]["project_management_specialists"]["part_time"]
        self.assertEqual(coordinator["y1_months"][2], rounded(rate * 20 * 52, 12))
        self.assertEqual(coordinator["y1_months"][:2], [0, 0])
        plan = copy.deepcopy(self.plan)
        self.line("n15_program_coordinator", plan)["tiers"]["full"]["ratio"] = "part_time"
        self.assertRejected(plan, "uses the full_time cost ratio")

    def test_candidates_come_from_the_register_and_are_never_income(self):
        records = {record["opportunity_id"]: record for record in self.register["records"]}
        for candidate in self.result["funding_candidates"]:
            self.assertIn(candidate["opportunity_id"], records)
            self.assertFalse(candidate["counted_as_income_or_offset"])
            self.assertEqual(candidate["currency"], records[candidate["opportunity_id"]].get("currency"))
        euro = next(item for item in self.result["funding_candidates"] if item["opportunity_id"] == "NLNET-CODESUPPLY")
        self.assertEqual(euro["currency"], "EUR")
        plan = copy.deepcopy(self.plan)
        plan["funding_candidates"] = []
        stripped = self.calculate(plan)
        for tier, scenario, route_id, route in self.routes():
            self.assertEqual(PLAN.find(stripped, tier, scenario, route_id)["net"], route["net"])
        plan = copy.deepcopy(self.plan)
        plan["funding_candidates"][0]["opportunity_id"] = "NOT-A-RECORD"
        self.assertRejected(plan, "not in data/opportunities.json")

    def test_candidates_refuse_records_the_register_does_not_pursue(self):
        identity = self.plan["funding_candidates"][0]["opportunity_id"]
        for field in ("current_disposition", "recommended_disposition"):
            register = copy.deepcopy(self.register)
            record = next(item for item in register["records"] if item["opportunity_id"] == identity)
            record["current_disposition"] = None
            record["recommended_disposition"] = None
            record[field] = "Not Pursuing: synthetic control"
            with self.assertRaises(ValueError) as caught:
                PLAN.calculate(copy.deepcopy(self.plan), self.shared, register)
            self.assertIn(f"register says Not Pursuing ({field})", str(caught.exception))

    def test_community_route_flags_tax_on_money_received(self):
        line = self.line("n09_personal_income_tax")
        self.assertEqual((line["routes"], line["formula"]), (["community"], "unknown"))
        for _, _, route_id, route in self.routes():
            self.assertEqual("n09_personal_income_tax" in route["unknown_line_ids"], route_id == "community")
        labels = {route["id"]: route.get("gross_label", route["short_label"]) for route in self.plan["routes"]}
        self.assertIn("before income tax", labels["community"])
        self.assertIn("Community (before income tax) $", PLAN.summary_block(self.plan, self.result))

    def test_headline_routes_follow_the_posted_tier_definitions(self):
        headline = {tier["id"]: tier["headline_route"] for tier in self.plan["tiers"]}
        self.assertEqual(headline["bootstrap"], "community")
        self.assertIn(headline["light"], {"osc", "spi"})
        for tier in ("moderate", "substantial", "full"):
            self.assertIn(headline[tier], {"sfc", "spi", "independent_oh", "independent_nv"})
        plan = copy.deepcopy(self.plan)
        next(tier for tier in plan["tiers"] if tier["id"] == "moderate")["headline_route"] = "osc"
        self.assertRejected(plan, "able to take charitable gifts")

    def test_document_shows_every_route_gate(self):
        routes = PLAN.routes_block(self.plan, self.result)
        for route in self.plan["routes"]:
            self.assertIn(route["gate"], routes)
        self.assertIn("aren't charitable deductions", routes)
        self.assertIn(routes, DOC_PATH.read_text(encoding="utf-8"))

    def test_risks_follow_the_method_and_stay_unknown_without_records(self):
        method = (ROOT / "docs/risk-indicators.md").read_text(encoding="utf-8")
        definitions = method[method.index("| Indicator | Definition |"):].split("\n\n", 1)[0].splitlines()[2:]
        self.assertEqual(tuple(row.split("|")[1].strip() for row in definitions), PLAN.RISK_INDICATORS)
        self.assertEqual({item["result"] for item in self.plan["risk_indicators"]}, {"unknown"})
        results = PLAN.risks_block(self.plan)
        for name in PLAN.RISK_INDICATORS:
            self.assertIn(f"| {name} | Unknown |", results)
        plan = copy.deepcopy(self.plan)
        plan["risk_indicators"][0]["result"] = "calculated"
        self.assertRejected(plan, "no measured value without actual records")
        plan = copy.deepcopy(self.plan)
        plan["risk_indicators"].reverse()
        self.assertRejected(plan, "eight indicators of docs/risk-indicators.md")

    def test_risk_subtotals_come_from_the_plan(self):
        subtotals = PLAN.risk_subtotals_block(self.plan, self.result)
        rows = {row.split(" | ")[0].lstrip("| "): row.split(" | ")[1:] for row in subtotals.splitlines()[2:]}
        self.assertTrue(all(len(cells) == 5 for cells in rows.values()))
        providers, ending, stress, positions, charter = rows.values()
        self.assertEqual(providers[0], "GoDaddy (1)")
        expected = PLAN.find(self.result, "light", "expected", "osc")["net"]["b"]["ongoing"]
        uplift = PLAN.find(self.result, "light", "stress", "osc")["net"]["b"]["ongoing"] - expected
        self.assertTrue(stress[1].startswith(f"{PLAN.percent_text(uplift, expected)} ({PLAN.usd(uplift)} a year)"))
        self.assertEqual(stress[0], "None")
        self.assertEqual([cell.endswith("ends 2027-09-30") for cell in ending], [True, True, False, False, False])
        people = sum(line["tiers"]["full"]["people"] for line in self.plan["lines"]
                     if line["formula"] == "role" and "full" in line["tiers"])
        self.assertEqual(positions[4].rstrip(" |"), f"{people} funded, 0 filled")
        self.assertEqual(charter[4].rstrip(" |"), "5 of 5")
        self.assertIn(subtotals, DOC_PATH.read_text(encoding="utf-8"))
        plan = copy.deepcopy(self.plan)
        self.line("n01_leaderboard_hosting", plan)["providers"] = ["DigitalOcean", "DigitalOcean"]
        self.assertRejected(plan, "list each priced provider once")
        plan = copy.deepcopy(self.plan)
        del self.line("n15_operating_owner", plan)["charter_role"]
        self.assertRejected(plan, "five required roles")

    def line_rows(self):
        with LINES_CSV_PATH.open(encoding="utf-8", newline="") as handle:
            return list(csv.DictReader(handle))

    def test_line_item_csv_adds_up_to_every_route_net(self):
        rows = self.line_rows()
        months = [f"y1_m{month}_cents" for month in range(1, 13)]
        years = ["year1_cents", "year2_cents", "year3_cents", "ongoing_cents"]
        for tier, scenario, route_id, route in self.routes():
            mine = [row for row in rows if row["tier"] == tier and row["scenario"] == scenario and
                    (row["routes"] == "all" or route_id in row["routes"].split(";"))]
            priced = [row for row in mine if row["class"] in {"a", "b"}]
            sums = {key: sum(int(row[key]) for row in priced) for key in months + years}
            where = (tier, scenario, route_id)
            self.assertEqual([sums[key] for key in months], route["net"]["b"]["y1_months"], where)
            self.assertEqual([sums[key] for key in years],
                             [route["net"]["b"][period] for period in ("y1", "y2", "y3", "ongoing")], where)
            unknown = sorted(row["line_id"] for row in mine if row["class"] == "unknown")
            self.assertEqual(unknown, sorted(route["unknown_line_ids"]), where)
            for row in mine:
                if row["class"] == "unknown":
                    self.assertEqual({row[key] for key in months + years}, {""}, row["line_id"])
                else:
                    self.assertEqual(sum(int(row[key]) for key in months), int(row["year1_cents"]), row["line_id"])

    def test_build_up_shows_checkable_arithmetic(self):
        rows = {(row["tier"], row["scenario"], row["line_id"], row["routes"]): row for row in self.line_rows()}
        rates = self.result["loaded_hourly_rates_cents"]
        coordinator = rows[("moderate", "expected", "n15_program_coordinator", "all")]
        monthly = rounded(rates["project_management_specialists"]["part_time"] * 20 * 52, 12)
        self.assertIn(f"= {PLAN.price(monthly)} a month", coordinator["build_up"])
        self.assertEqual(int(coordinator["year1_cents"]), monthly * 10)
        for (tier, scenario, line_id, _), row in rows.items():
            line = next((item for item in self.plan["lines"] if item["id"] == line_id), None)
            if line is None or row["class"] == "unknown":
                continue
            spec = line["tiers"][tier]
            if line["formula"] == "fixed_monthly":
                unit = PLAN.components_total(line) if "components" in line else spec["unit_cents"]
                self.assertTrue(row["build_up"].endswith(f"{PLAN.price(unit * spec['quantity'])} a month"), row)
                self.assertEqual(int(row["year1_cents"]), unit * spec["quantity"] * (13 - spec["start_month"]))
            if line["formula"] == "fixed_annual" and 1 in spec["years"]:
                each = spec["unit_cents"] * spec["quantity"]
                self.assertIn(PLAN.price(each), row["build_up"], row)
                self.assertEqual(int(row["year1_cents"]), each * len(spec["months"]))
            if line["formula"] == "meetup":
                group = PLAN.envelope(spec["group_low_cents"], spec["group_high_cents"], scenario)
                total = group + spec["attendees"] * self.plan["rates"]["airfare_round_trip_cents"]
                self.assertTrue(row["build_up"].endswith(f"= {PLAN.price(total)}"), row)
                self.assertEqual(int(row["year1_cents"]), total)
        self.assertIn("× 0.5 in lean", rows[("light", "lean", "n05_cloud_device_minutes", "all")]["build_up"])
        self.assertIn("× 2 in stress", rows[("full", "stress", "n06_eval_49_studies", "all")]["build_up"])
        self.assertIn("uses the midpoint, $150", rows[("light", "expected", "n10_planner_api_hosting", "all")]["build_up"])
        self.assertIn("all-in ceiling, $200 a month", rows[("light", "stress", "n01_leaderboard_hosting", "all")]["build_up"])
        self.assertNotIn("itemized below", LINES_CSV_PATH.read_text(encoding="utf-8"))

    def test_nevada_route_carries_no_state_business_license(self):
        # NRS 76.020(2)(e) puts a chapter 82 nonprofit corporation outside the state business license.
        line = self.line("n09_state_formation_nv")
        self.assertEqual([item["label"] for item in line["components"]], ["Articles of incorporation", "Initial list of officers"])
        self.assertIn("NEVADA-NRS-76", line["source_refs"])
        text = DOC_PATH.read_text(encoding="utf-8").lower()
        self.assertNotIn("business license, first year", text)
        self.assertNotIn("first-year state business license", text)

    def test_bundled_items_add_up_to_their_lines(self):
        shared = self.result["shared_inputs"]
        self.assertEqual(sum(shared["n01_components_monthly_cents"].values()), shared["n01_planned_monthly_cents"])
        units = self.result["unit_costs"]
        self.assertEqual(sum(units["eval_49_per_rate_point_cents"].values()), units["eval_49_study_cents"])
        expected = {"n04_n05_device_lab": 284500, "n09_state_formation_nv": 10000, "n11_catalog_runtime_storage": 1200}
        for line_id, total in expected.items():
            line = self.line(line_id)
            self.assertEqual(sum(item["unit_cents"] * item["quantity"] for item in line["components"]), total)
        device_lab = self.entry(self.result, "full", "expected", "n04_n05_device_lab")
        self.assertEqual(device_lab["y1_months"][1], 284500)
        rows = PLAN.bundle_rows(self.plan, self.result, "substantial", "expected")
        items = [row[1] for row in rows if row[0].startswith("Shared device lab")]
        self.assertEqual(items[:5], [item["label"] for item in self.line("n04_n05_device_lab")["components"]])
        self.assertIn("**$2,845**", [row[4] for row in rows])
        self.assertFalse([row for row in PLAN.bundle_rows(self.plan, self.result, "bootstrap", "expected")
                          if not row[0].startswith("Nevada")])
        document = DOC_PATH.read_text(encoding="utf-8")
        self.assertEqual(document.count("#### Inside the bundled lines"), 5)

    def test_every_tier_shows_its_line_items_month_by_month(self):
        document = DOC_PATH.read_text(encoding="utf-8")
        labels = {route["id"]: route["short_label"] for route in self.plan["routes"]}
        for tier in self.plan["tiers"]:
            block = document.split(f"<!-- generated:tier:{tier['id']}:start -->")[1].split("#### Totals")[0]
            months = block.split("#### Year 1 by month")[1]
            route = tier["headline_route"]
            self.assertIn(f"| Net cash, {labels[route]} |", months)
            for entry in PLAN.find(self.result, tier["id"], "expected")["lines"]:
                applies = entry["routes"] == "all" or route in entry["routes"]
                title = self.line(entry["id"])["title"]
                if entry["class"] in {"a", "b"} and applies and entry["y1"]:
                    self.assertIn(f"| {title} |", months, (tier["id"], title))
                elif not applies:
                    self.assertNotIn(f"| {title} |", months, (tier["id"], title))
            net = PLAN.find(self.result, tier["id"], "expected", route)["net"]["b"]
            total = "| **Total (b)** | " + " | ".join(PLAN.usd(value) for value in net["y1_months"])
            self.assertIn(total + f" | {PLAN.usd(net['y1'])} |", months)
        glance = PLAN.line_items_block(self.plan, self.result)
        for line in self.plan["lines"]:
            row = next(item for item in glance.splitlines() if item.startswith(f"| {line['title']} |"))
            self.assertEqual([cell.strip() == "—" for cell in row.split("|")[4:9]],
                             [tier not in line["tiers"] for tier in PLAN.TIERS], line["id"])
        self.assertIn("$53,317 (then $63,981 a year)", glance)
        self.assertIn(glance, document)

    def test_check_mode_rejects_a_stale_line_item_csv(self):
        with tempfile.TemporaryDirectory() as temp:
            temp = Path(temp)
            paths = self.write_fixture(temp)
            content = paths["lines_csv"].read_text(encoding="utf-8")
            paths["lines_csv"].write_text(content.replace("20998", "21098", 1), encoding="utf-8")
            arguments = ["--check"]
            for key in ("input", "shared", "register", "csv", "lines_csv", "doc"):
                arguments += [f"--{key.replace('_', '-')}", str(paths[key])]
            stderr = io.StringIO()
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(stderr):
                self.assertEqual(PLAN.main(arguments), 1)
            self.assertIn("line-item CSV is stale", stderr.getvalue())

    def test_category_and_function_budgets_add_up_on_every_route(self):
        for tier, scenario, route_id, route in self.routes():
            net = route["net"]["b"]
            categories = PLAN.category_budget(self.plan, self.result, tier, scenario, route_id)
            functions = PLAN.function_budget(self.plan, self.result, tier, scenario, route_id)
            for period in PLAN.PERIODS:
                where = (tier, scenario, route_id, period)
                self.assertEqual(sum(row["periods"][period] for _, row in categories), net[period], where)
                self.assertEqual(sum(functions[name][period] for name in PLAN.FUNCTIONS), net[period], where)
            months = [sum(row["months"][index] for _, row in categories) for index in range(12)]
            self.assertEqual(months, net["y1_months"], (tier, scenario, route_id))
            unknown = sum(row["unknown"] for _, row in categories)
            self.assertEqual(unknown, len(route["unknown_line_ids"]), (tier, scenario, route_id))
        coordinator = self.entry(self.result, "moderate", "expected", "n15_program_coordinator")
        self.assertEqual(PLAN.split_cents(coordinator["ongoing"], PLAN.function_split(self.line("n15_program_coordinator"))),
                         {"program": coordinator["ongoing"] - coordinator["ongoing"] // 2,
                          "management": coordinator["ongoing"] // 2, "fundraising": 0})
        plan = copy.deepcopy(self.plan)
        self.line("n13_meetup", plan)["category"] = "parties"
        self.assertRejected(plan, "unknown budget category")
        plan = copy.deepcopy(self.plan)
        self.line("n13_meetup", plan)["function"] = {"program": 6000, "fundraising": 3000}
        self.assertRejected(plan, "split of 10000 bps")

    def test_funding_plan_cash_flow_and_escalation_reconcile(self):
        processing = self.plan["processing"]
        for tier in self.plan["tiers"]:
            for route_id in PLAN.ROUTES:
                route = PLAN.find(self.result, tier["id"], "expected", route_id)
                funding = PLAN.funding_plan(self.plan, self.result, tier["id"], "expected", route_id)
                for period in PLAN.PERIODS:
                    item = funding["periods"][period]
                    self.assertEqual(item["gifts"] + item["grants"], route["gross"][period]["gross"])
                    self.assertEqual(item["gifts"], rounded(item["total"] * tier["online_gift_share_bps"]))
                gifts = funding["periods"]["ongoing"]["gifts"]
                self.assertEqual(funding["gifts_a_month"], -(-gifts // (12 * processing["average_gift_cents"])))
                flow = PLAN.cash_flow(self.result, tier["id"], "expected", route_id)
                self.assertEqual(sum(flow["in"]), route["net"]["b"]["y1"])
                self.assertEqual(max(flow["in"]) - min(flow["in"]), 0 if route["net"]["b"]["y1"] % 12 == 0 else 1)
                running, positions = 0, []
                for incoming, outgoing in zip(flow["in"], route["net"]["b"]["y1_months"]):
                    running += incoming - outgoing
                    positions.append(running)
                self.assertEqual(flow["positions"], positions)
                self.assertEqual((positions[-1], flow["low"]), (0, min(positions + [0])))
                grown = PLAN.escalated(self.plan, self.result, tier["id"], "expected", route_id)
                self.assertEqual((grown["net"]["y2"], grown["net"]["y3"]), (route["net"]["b"]["y2"], route["net"]["b"]["y3"]))
                self.assertEqual(grown["gross"]["y2"], route["gross"]["y2"]["gross"], (tier["id"], route_id))
                # Costs don't fall from Year 2 to Year 3, except a two-year term paid in Year 2 (the domain).
                biennial = sum(
                    rounded(self.entry(self.result, tier["id"], "expected", line["id"])["y2"] *
                            (10000 + self.plan["budget"]["escalation_bps"][PLAN.escalation_class(self.plan, line)]))
                    for line in self.plan["lines"]
                    if line["formula"] == "biennial_renewal" and tier["id"] in line["tiers"]
                    and (line["routes"] == "all" or route_id in line["routes"]))
                self.assertGreaterEqual(grown["net"]["y3_grown"], grown["net"]["y2_grown"] - biennial)
        bootstrap = PLAN.cash_flow(self.result, "bootstrap", "expected", "community")
        self.assertEqual(bootstrap["low_month"], 1)
        self.assertEqual(bootstrap["low"], bootstrap["in"][0] - bootstrap["out"][0])
        coordinator = self.entry(self.result, "moderate", "expected", "n15_program_coordinator")
        wages = self.plan["budget"]["escalation_bps"]["wages"]
        grown = PLAN.escalated(self.plan, self.result, "moderate", "expected", "spi")["classes"]["wages"]
        self.assertIn(rounded(coordinator["y3"] * (10000 + wages) ** 2, 10000 ** 2),
                      range(0, grown["y3_grown"] + 1))
        self.assertEqual(self.plan["budget"]["escalation_bps"], {"wages": 340, "prices": 370, "none": 0})

    def test_business_view_reports_the_measures(self):
        measures = {tier: PLAN.business_measures(self.plan, self.result, tier) for tier in PLAN.TIERS}
        hours = {tier: sum(line["tiers"][tier]["people"] * line["tiers"][tier]["weekly_hours"]
                           for line in self.plan["lines"] if line["formula"] == "role" and tier in line["tiers"])
                 for tier in PLAN.TIERS}
        for tier in PLAN.TIERS:
            self.assertEqual(measures[tier]["fte"], rounded(hours[tier] * 100, 40))
        self.assertEqual(PLAN.fte_text(measures["substantial"]["fte"]), "2.00")
        self.assertEqual(PLAN.fte_text(measures["full"]["fte"]), "13.30")
        self.assertEqual(measures["full"]["people"], self.plan["team"]["github_people"])
        self.assertEqual(measures["moderate"]["burn"], rounded(measures["moderate"]["ongoing"], 12))
        self.assertEqual(measures["bootstrap"]["start_cash"],
                         -PLAN.cash_flow(self.result, "bootstrap", "expected", "community")["low"])
        block = PLAN.business_summary_block(self.plan, self.result)
        for label in ("Monthly burn", "Paid staff, full-time equivalents", "Cash to hold at the start of Year 1",
                      "Program share of operating cost", "Year 3 funding to raise with raises and inflation"):
            self.assertIn(f"| {label}", block)
        document = DOC_PATH.read_text(encoding="utf-8")
        self.assertIn(block, document)
        for heading in ("Operating budget by category", "Budget by function", "Funding plan", "Cash flow, Year 1",
                        "Years 2 and 3 with raises and inflation"):
            self.assertEqual(document.count(f"#### {heading}\n"), 5, heading)
        rows = {(row["tier"], row["scenario"], row["line_id"], row["routes"]): row for row in self.line_rows()}
        self.assertEqual(rows[("moderate", "expected", "n15_program_coordinator", "all")]["function"],
                         "program 50%; management 50%")
        self.assertEqual(rows[("full", "expected", "n16_fundraising_grant_writing", "all")]["category"], "staff")

    def test_reviews_and_research_runs_follow_the_posted_definitions(self):
        self.assertEqual(self.line("n06_eval_49_studies")["tiers"]["light"]["months"], [4])
        yearly = self.line("n08_yearly_review")
        self.assertEqual(set(yearly["tiers"]), {"light", "moderate"})
        self.assertIn("alternating", yearly["title"])
        for tier in ("light", "moderate"):
            self.assertEqual(yearly["tiers"][tier]["hours"], 40)
        security, accessibility = self.line("n08_security_review"), self.line("n08_accessibility_review")
        self.assertEqual(set(security["tiers"]), set(accessibility["tiers"]))
        self.assertEqual(set(security["tiers"]), {"substantial", "full"})
        rates = self.result["loaded_hourly_rates_cents"]
        extra = (rates["software_developers"]["full_time"] - rates["information_security_analysts"]["full_time"]) * 40
        self.assertIn(f"about USD {round(extra / 100)} more", yearly["note"])

    def test_provenance_dates_must_be_real_calendar_dates(self):
        for value in ("2026-00-00", "2026-19-39", "2026-02-30", "2026-12-01\n", "20261201", "2026-12-1", None):
            plan = copy.deepcopy(self.plan)
            plan["sources"][0]["checked_on"] = value
            with self.assertRaises(ValueError, msg=repr(value)):
                PLAN.validate(plan)
        plan = copy.deepcopy(self.plan)
        plan["research"]["prepared_on"] = "2026-02-29"
        with self.assertRaises(ValueError):
            PLAN.validate(plan)
        plan["research"]["prepared_on"] = "2028-02-29"
        plan["sources"][0]["checked_on"] = "2026-12-01"
        PLAN.validate(plan)

    def test_validation_rejects_unsafe_inputs(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "plan.json"
            path.write_text('{"amount": 112.7}', encoding="utf-8")
            with self.assertRaises(ValueError):
                PLAN.load_json(path)
            path.write_text('{"a": 1, "a": 2}', encoding="utf-8")
            with self.assertRaises(ValueError):
                PLAN.load_json(path)
        cases = [
            (lambda plan: plan["parameters"].update(start_month="2027-01"), "no calendar start date"),
            (lambda plan: plan["parameters"].update(currency="EUR"), "never mix currencies"),
            (lambda plan: plan["parameters"].update(selected_route="osc"), "doesn't select"),
            (lambda plan: self.line("n02_domain_renewal", plan).update(routes=["moon"]), "routes must be"),
            (lambda plan: self.line("n02_domain_renewal", plan).update(source_refs=["NOPE"]), "provenance"),
            (lambda plan: self.line("n02_domain_renewal", plan)["tiers"]["light"].update(unit_cents=True),
             "not a boolean"),
            (lambda plan: self.line("n09_purchase_taxes", plan)["need_ids"].append("N01"), "N01 taxes"),
            (lambda plan: plan["lines"].append(copy.deepcopy(self.line("n02_domain_renewal", plan))),
             "duplicate line ID"),
            (lambda plan: self.line("n07_evidence_licensing", plan).update(price_basis="published_price"),
             "only unknown lines"),
        ]
        for mutate, fragment in cases:
            plan = copy.deepcopy(self.plan)
            mutate(plan)
            self.assertRejected(plan, fragment)

    def test_gross_figures_name_the_host_they_assume(self):
        expected = {"bootstrap": [["community"]], "light": [["osc", "sfc"], ["spi"]],
                    "moderate": [["spi"], ["sfc"]], "substantial": [["spi"], ["sfc"]], "full": [["spi"], ["sfc"]]}

        def figures(tier_id, route, key):
            return json.dumps([PLAN.find(self.result, tier_id, scenario, route)[key] for scenario in PLAN.SCENARIOS],
                              sort_keys=True)

        for tier in self.plan["tiers"]:
            groups = PLAN.gross_groups(self.result, tier)
            self.assertEqual(groups, expected[tier["id"]], tier["id"])
            self.assertEqual(len({figures(tier["id"], route, "net") for route in tier["net_routes"]}), 1, tier["id"])
            for routes in groups:
                self.assertEqual(len({figures(tier["id"], route, "gross") for route in routes}), 1, (tier["id"], routes))
            if len(groups) > 1:
                # The hosts a headline label names share the net but not the gross, so no one label covers both.
                self.assertNotEqual(figures(tier["id"], groups[0][0], "gross"),
                                    figures(tier["id"], groups[1][0], "gross"))
        spi = PLAN.usd(PLAN.find(self.result, "light", "expected", "spi")["gross"]["ongoing"]["gross"])
        sfc = PLAN.usd(PLAN.find(self.result, "full", "expected", "sfc")["gross"]["ongoing"]["gross"])
        block = PLAN.business_summary_block(self.plan, self.result)
        self.assertIn("| Host and fee behind the gross figures | Community, no host fee | OSC or SFC, 10% host fee | "
                      "SPI, 5% host fee |", block)
        self.assertIn(f"| — | {spi} at SPI, 5% host fee |", block)
        self.assertIn(f"{sfc} at SFC, 10% host fee |", block)
        self.assertIn(block, DOC_PATH.read_text(encoding="utf-8"))
        light = PLAN.business_sections(self.plan, self.result, "light")
        for text in ("| **Funding to raise (gross), OSC or SFC** |", "| Funding to raise (gross), SPI (5%) |",
                     "| **Total to raise (gross), OSC or SFC** |",
                     f"Through SPI (5% host fee), a full year needs {spi} instead."):
            self.assertIn(text, light)
        for tier in self.plan["tiers"]:
            if tier["headline_route"] not in PLAN.HOST_ROUTES:
                continue
            for row in PLAN.business_sections(self.plan, self.result, tier["id"]).splitlines():
                label = row.split("|")[1].strip(" *") if row.startswith("| ") else ""
                if label.startswith(("Host fee", "Card processing", "Funding to raise", "Total to raise")):
                    self.assertTrue(any(name in label for name in ("OSC", "SFC", "SPI")), (tier["id"], label))

    def test_a_host_label_never_covers_differing_gross_or_net(self):
        tiers = {tier["id"]: tier for tier in self.plan["tiers"]}
        tampered = copy.deepcopy(self.result)
        PLAN.find(tampered, "light", "stress", "sfc")["gross"]["y2"]["gross"] += 1
        with self.assertRaises(ValueError) as caught:
            PLAN.gross_groups(tampered, tiers["light"])
        self.assertIn("label them apart", str(caught.exception))
        for render in (lambda: PLAN.business_summary_block(self.plan, tampered),
                       lambda: PLAN.business_sections(self.plan, tampered, "light")):
            with self.assertRaises(ValueError):
                render()
        tampered = copy.deepcopy(self.result)
        PLAN.find(tampered, "moderate", "lean", "sfc")["net"]["b"]["y3"] += 1
        with self.assertRaises(ValueError) as caught:
            PLAN.gross_groups(tampered, tiers["moderate"])
        self.assertIn("no longer share one net", str(caught.exception))
        with self.assertRaises(ValueError):
            PLAN.summary_block(self.plan, tampered)
        cases = [
            ("light", ["osc", "sfc"], "must name exactly the hosts in net_routes"),
            ("light", ["sfc", "osc", "spi"], "must start with the headline route"),
            ("moderate", ["spi", "sfc", "osc"], "able to take charitable gifts"),
            ("full", ["spi", "spi"], "distinct known routes"),
        ]
        for tier_id, routes, fragment in cases:
            plan = copy.deepcopy(self.plan)
            next(tier for tier in plan["tiers"] if tier["id"] == tier_id)["net_routes"] = routes
            self.assertRejected(plan, fragment)

    def test_cash_flow_and_gift_wording_follow_the_figures(self):
        document = DOC_PATH.read_text(encoding="utf-8")
        self.assertNotIn("closes most of the gap", document)
        self.assertNotIn("gap", self.plan["budget"]["cash_flow_assumption"])
        for tier in self.plan["tiers"]:
            section = PLAN.business_sections(self.plan, self.result, tier["id"])
            prose = section[section.index("#### Cash flow, Year 1"):].split("\n\n")[1]
            flow = PLAN.cash_flow(self.result, tier["id"], "expected", tier["headline_route"])
            if flow["low"] < 0:
                self.assertIn(f"needs {PLAN.usd(-flow['low'])} in the bank at the start", prose)
                self.assertNotIn("never goes below zero", prose)
            else:
                self.assertIn("Cash never goes below zero", prose)
                self.assertNotIn("low point", prose)
            # A grant is offered for the low point only where cash goes negative and the funding plan has grants.
            self.assertEqual("grant" in prose, flow["low"] < 0 and tier["online_gift_share_bps"] < 10000, tier["id"])
            count = PLAN.funding_plan(self.plan, self.result, tier["id"], "expected", tier["headline_route"])["gifts_a_month"]
            self.assertIn(f"about {count:,} small {'gift' if count == 1 else 'gifts'} a month.", section)
        self.assertIn("about 1 small gift a month.", PLAN.business_sections(self.plan, self.result, "bootstrap"))
        self.assertNotRegex(document, r"\babout 1 small gifts\b")
        plan = copy.deepcopy(self.plan)
        next(tier for tier in plan["tiers"] if tier["id"] == "light")["online_gift_share_bps"] = 5000
        section = PLAN.business_sections(plan, self.calculate(plan), "light")
        self.assertIn("before any reserve, or a grant paid up front.", section)

    def test_headcounts_follow_the_meetup_and_todays_contributors(self):
        meetup, shirts = self.line("n13_meetup"), self.line("n14_apparel")
        self.assertEqual({tier: spec["attendees"] for tier, spec in meetup["tiers"].items()},
                         {"moderate": 6, "substantial": 10, "full": 14})
        self.assertEqual({tier: spec["quantity"] for tier, spec in shirts["tiers"].items()},
                         {tier: spec["attendees"] for tier, spec in meetup["tiers"].items()})
        roles = [line for line in self.plan["lines"] if line["formula"] == "role"]
        paid = {tier: sum(line["tiers"][tier]["people"] for line in roles if tier in line["tiers"]) for tier in PLAN.TIERS}
        self.assertEqual(paid, {"bootstrap": 0, "light": 0, "moderate": 1, "substantial": 5,
                                "full": self.plan["team"]["github_people"]})
        positions = self.line("n15_contributor_positions")
        self.assertEqual(set(positions["tiers"]), {"full"})
        maintainers = self.line("n15_core_maintainers")["tiers"]["full"]
        for key in ("wage", "ratio", "weekly_hours", "start_month"):
            self.assertEqual(positions["tiers"]["full"][key], maintainers[key], key)
        self.assertIn("no names", positions["note"])
        self.assertEqual(self.line("n17_ai_development_seats")["tiers"], {
            "substantial": {"unit_cents": 2500, "quantity": 4, "start_month": 4},
            "full": {"unit_cents": 2500, "quantity": 7 + positions["tiers"]["full"]["people"], "start_month": 3}})
        block = PLAN.business_summary_block(self.plan, self.result)
        self.assertIn("| Paid positions (sized from 28 assignable accounts on 2026-12-01) | 0 | 0 | 1 | 5 | 28 |", block)
        cases = [
            (lambda plan: self.line("n14_apparel", plan)["tiers"]["full"].update(quantity=75),
             "one shirt per meetup attendee"),
            (lambda plan: plan["team"].update(github_people=30), "Fully funded pays 28 people"),
            (lambda plan: self.line("n15_contributor_positions", plan)["tiers"]["full"].update(people=14),
             "but team.github_people is 28"),
            (lambda plan: self.line("n17_ai_development_seats", plan)["tiers"]["full"].update(quantity=7),
             "7 seats for 22 coordinator and developers"),
            (lambda plan: self.line("n17_ai_development_seats", plan)["tiers"].pop("full"),
             "seats belong in exactly the tiers with paid developers (substantial, full), not substantial"),
            (lambda plan: self.line("n17_ai_development_seats", plan)["tiers"].pop("substantial"),
             "seats belong in exactly the tiers with paid developers (substantial, full), not full"),
            (lambda plan: self.line("n17_ai_development_seats", plan)["tiers"].update(
                moderate={"unit_cents": 2500, "quantity": 1, "start_month": 3}),
             "not moderate, substantial, full"),
            (lambda plan: plan["team"].update(counted_on="2026-12-32"), "not a real calendar date"),
        ]
        for mutate, fragment in cases:
            plan = copy.deepcopy(self.plan)
            mutate(plan)
            self.assertRejected(plan, fragment)

    def run_check(self, paths):
        arguments = ["--check"]
        for key in ("input", "shared", "register", "csv", "lines_csv", "doc"):
            arguments += [f"--{key.replace('_', '-')}", str(paths[key])]
        stderr = io.StringIO()
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(stderr):
            status = PLAN.main(arguments)
        return status, stderr.getvalue()

    def test_generated_marker_text_in_rendered_data_is_refused_before_writing(self):
        document = "A\n<!-- generated:a:start -->\nold\n<!-- generated:a:end -->\nB\n"
        self.assertEqual(PLAN.apply_blocks(document, {"a": "x <!-- note --> y"}),
                         "A\n<!-- generated:a:start -->\nx <!-- note --> y\n<!-- generated:a:end -->\nB\n")
        with self.assertRaises(ValueError) as caught:
            PLAN.apply_blocks(document, {"a": "x <!-- generated:a:end --> y"})
        self.assertIn("reserved text", str(caught.exception))
        hostile = {
            "matching start marker": "<!-- generated:sources:start -->",
            "matching end marker": "<!-- generated:sources:end -->",
            "unknown start marker": "<!-- generated:other:start -->",
            "malformed reserved prefix": "<!-- generated:",
            "marker joined by a line break": "<!--\ngenerated:sources:start -->",
        }
        with tempfile.TemporaryDirectory() as temp:
            temp = Path(temp)
            paths = self.write_fixture(temp)
            original = json.loads(paths["input"].read_text(encoding="utf-8"))
            for name, marker in hostile.items():
                plan = copy.deepcopy(original)
                plan["sources"][0]["finding"] += " " + marker
                paths["input"].write_text(json.dumps(plan), encoding="utf-8")
                before = self.snapshot(temp)
                status, stderr = self.run_write(paths)
                self.assertEqual(status, 1, name)
                self.assertIn("reserved text", stderr, name)
                self.assertNotIn("already replaced", stderr, name)
                self.assertEqual(self.snapshot(temp), before, name)
                self.assertFalse([path for path in temp.iterdir() if path.name.endswith(".tmp")], name)
            # An ordinary HTML comment in the same field renders, a second write changes nothing and --check passes.
            plan = copy.deepcopy(original)
            plan["sources"][0]["finding"] += " <!-- rechecked before booking -->"
            paths["input"].write_text(json.dumps(plan), encoding="utf-8")
            self.assertEqual(self.run_write(paths), (0, ""))
            written = self.snapshot(temp)
            self.assertIn(b"<!-- rechecked before booking -->", written[paths["doc"].name])
            self.assertEqual(self.run_write(paths), (0, ""))
            self.assertEqual(self.snapshot(temp), written)
            self.assertEqual(self.run_check(paths), (0, ""))


if __name__ == "__main__":
    unittest.main()
