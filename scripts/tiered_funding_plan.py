#!/usr/bin/env python3
"""Calculate the three-year tiered funding plan offline, in integer cents.

Shared #20 inputs (N01 hosting, legal-route fees and the lean/expected/stress
multipliers) are read from data/budget/operating-budget.json and never copied.
Unknown lines stay null and are listed; they are never counted as zero. A
reserve is a cash stock, not an expense. Nothing here approves spending,
selects a legal route or state, or assigns anyone to a role.

--write renders and checks every output before replacing any file. It refuses
to write over its own inputs, another output, the opportunity register or the
accepted #20 files, including through symlinks, ".." segments and hard links,
and it replaces each output atomically. The four outputs are not one
transaction: if the operating system fails partway, files already replaced
stay replaced, the error names them, rerunning --write converges, and --check
reports any mismatch.
"""

import argparse
import contextlib
import csv
from datetime import date
from decimal import Decimal
import io
import json
import os
from pathlib import Path
import re
import stat
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_INPUT = ROOT / "data/budget/tiered-funding-plan.json"
DEFAULT_SHARED = ROOT / "data/budget/operating-budget.json"
DEFAULT_REGISTER = ROOT / "data/opportunities.json"
DEFAULT_CSV = ROOT / "data/budget/tiered-funding-plan-summary.csv"
DEFAULT_LINES_CSV = ROOT / "data/budget/tiered-funding-plan-lines.csv"
DEFAULT_DOC = ROOT / "docs/funding/tiered-funding-plan.md"
# Never written by this calculator, whatever paths the command line names.
PROTECTED_PATHS = (DEFAULT_SHARED, ROOT / "scripts/operating_budget.py",
                   ROOT / "docs/funding/operating-budget.md", DEFAULT_REGISTER)
SCHEMA = "pya-tiered-funding-plan/v1"
SHARED_SCHEMA = "pya-operating-budget/v1"
MONTHS = 12
YEARS = (1, 2, 3)
ONGOING = "ongoing"
PERIODS = ("y1", "y2", "y3", "ongoing")
TIERS = ("bootstrap", "light", "moderate", "substantial", "full")
SCENARIOS = ("lean", "expected", "stress")
ROUTES = ("community", "osc", "sfc", "spi", "independent_oh", "independent_nv")
HOST_ROUTES = ("osc", "sfc", "spi")
# The eight indicators, in the order docs/risk-indicators.md defines them.
RISK_INDICATORS = ("Cash concentration", "Essential-resource dependence", "Expiring support",
                   "Restricted-fund exposure", "Exit cost", "Sponsor influence", "Overage and renewal",
                   "Ownership continuity")
# Budget functions, as a nonprofit's statement of functional expenses names them, and escalation classes.
FUNCTIONS = ("program", "management", "fundraising")
ESCALATIONS = ("wages", "prices", "none")
# The method's result states that carry no measured value; "Calculated" needs actual records.
RISK_RESULTS = {"unknown": "Unknown", "not_applicable": "Not applicable"}
INDEPENDENT_ROUTES = ("independent_oh", "independent_nv")
SHARED_PATHS = ("community", "osc", "sfc", "spi", "independent_1023", "independent_1023_ez")
EZ_PATH, FULL_PATH = "independent_1023_ez", "independent_1023"
RATIOS = ("full_time", "part_time")
PRICE_BASES = ("repository_estimate", "published_price", "published_benchmark", "unknown")
QUANTITY_BASES = ("structural", "planning_assumption")
# research_61_cells: cells RESEARCH-61 names; planning_allowance: hours that no #61 cell specifies.
GPU_HOUR_BASES = ("research_61_cells", "planning_allowance")
PRICED_BASES = ("repository_estimate", "published_price")
RETURN_FORMS = ("990-N", "990-EZ", "990")
PART_TIME_LIMIT_HOURS = 30
# Accounting a fiscal host already performs must never be charged twice (#20).
HOST_INCLUDED_LINES = ("n09_bookkeeping_software", "n09_bookkeeping_labor")
ROUTE_COST_LINES = ("n09_federal_application_fee", "n09_irs_return_preparation",
                    "n09_ohio_charitable_registration")
# Which own-nonprofit routes each generated cost applies to, and its kind. evaluate_route prices them this way,
# so the input definitions must say exactly the same.
ROUTE_COST_SCOPE = {
    "n09_federal_application_fee": (INDEPENDENT_ROUTES, "one_time"),
    "n09_irs_return_preparation": (INDEPENDENT_ROUTES, "recurring"),
    "n09_ohio_charitable_registration": (("independent_oh",), "recurring"),
}
# The state each own-nonprofit route forms in; every other route has none.
ROUTE_STATES = {"independent_oh": "OH", "independent_nv": "NV"}
FORMULA_KEYS = {
    "n01_hosting": {"start_month"},
    "n01_extras": set(),
    "fixed_monthly": {"unit_cents", "quantity", "start_month"},
    "fixed_annual": {"unit_cents", "quantity", "months", "years"},
    "fixed_one_time": {"unit_cents", "quantity", "year", "month"},
    # A cost billed for a two-year term that is paid up to `renews_by`. The plan has no calendar start, so the line
    # states the calendar month it assumes is month 1, and the payments' years and months are derived from the two
    # dates (see renewal_months). Each payment is the whole term; ongoing shows half of it.
    "biennial_renewal": {"unit_cents", "quantity", "renews_by", "assumes_month_one"},
    "bundle_one_time": {"year", "month"},
    "envelope_monthly": {"low_cents", "high_cents", "start_month"},
    "meetup": {"attendees", "group_low_cents", "group_high_cents", "month"},
    "eval_study": {"months"},
    "gpu_campaign": {"months"},
    "device_minutes": {"physical_minutes", "emulator_minutes", "start_month"},
    "role": {"wage", "ratio", "people", "weekly_hours", "start_month"},
    "labor_monthly": {"wage", "ratio", "hours_per_month", "start_month"},
    "labor_annual": {"wage", "ratio", "hours", "months"},
    "labor_one_time": {"wage", "ratio", "hours", "year", "month"},
    "stipends": {"count", "amount_cents", "installments"},
    "payroll": {"base_cents", "per_person_cents"},
    "known_zero": set(),
    "unknown": set(),
}
ONE_TIME_FORMULAS = {"fixed_one_time", "bundle_one_time", "labor_one_time"}
USAGE_FORMULAS = {"eval_study", "gpu_campaign", "device_minutes"}
ENVELOPE_FORMULAS = {"envelope_monthly", "meetup"}
COMPONENT_FORMULAS = {"fixed_monthly", "bundle_one_time"}
MONTHLY_FORMULAS = {"n01_hosting", "fixed_monthly", "envelope_monthly", "device_minutes",
                    "role", "labor_monthly"}
CSV_COLUMNS = (
    "tier", "scenario", "route", "headline_route", "net_a_year1_cents", "net_b_year1_cents",
    "net_b_year1_one_time_cents", "net_b_year1_recurring_cents", "net_b_year2_cents",
    "net_b_year3_cents", "net_b_ongoing_cents", "unknown_line_count", "unknown_line_ids",
    "gross_year1_cents", "host_fee_year1_cents", "processing_year1_cents", "gross_year2_cents",
    "gross_year3_cents", "gross_ongoing_cents", "contingency_500bps_year1_cents",
    "contingency_1000bps_year1_cents", "reserve_3_months_cents", "reserve_6_months_cents",
    "federal_application_form", "return_form_year1", "return_form_year2",
    "return_form_year3", "return_form_ongoing",
)
LINE_CSV_COLUMNS = (
    "tier", "scenario", "line_id", "title", "need_ids", "routes", "kind", "class", "category", "function", "timing",
    "build_up",
) + tuple(f"y1_m{month}_cents" for month in range(1, 13)) + (
    "year1_cents", "year2_cents", "year3_cents", "ongoing_cents", "source_refs",
)
MARKER_PREFIX = "<!-- generated:"
MARKER = re.compile(r"<!-- generated:([^>]*?):(start|end) -->")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def integer(value, location, *, minimum=0, maximum=None, nullable=False):
    if value is None and nullable:
        return
    require(type(value) is int and value >= minimum,
            f"{location}: expected an integer >= {minimum}, not a boolean, float or string")
    require(maximum is None or value <= maximum, f"{location}: exceeds {maximum}")


def text(value, location):
    require(isinstance(value, str) and value.strip(), f"{location}: expected nonblank text")


MONTH_NAMES = ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
               "November", "December")


def renewal_months(spec):
    """0-based months, counted from the line's assumed month 1, in which a two-year term is paid.

    The current term ends on `renews_by`; the next one is paid in that calendar month and every 24 months after it.
    Only months inside Years 1 to 3 are returned, so the list can be empty.
    """
    ends = date.fromisoformat(spec["renews_by"])
    first_year, first_month = (int(part) for part in spec["assumes_month_one"].split("-"))
    first = (ends.year - first_year) * 12 + ends.month - first_month
    return list(range(first, len(YEARS) * MONTHS, 24))


def first_renewal(spec):
    """Year and month of the next payment, counted from the assumed month 1; the year can be past Year 3."""
    ends = date.fromisoformat(spec["renews_by"])
    first_year, first_month = (int(part) for part in spec["assumes_month_one"].split("-"))
    first = (ends.year - first_year) * 12 + ends.month - first_month
    return first // MONTHS + 1, first % MONTHS + 1


def month_one_text(spec):
    year, month = (int(part) for part in spec["assumes_month_one"].split("-"))
    return f"{MONTH_NAMES[month - 1]} {year}"


def calendar_date(value, location):
    """Strict YYYY-MM-DD spelling that is also a real calendar date."""
    require(isinstance(value, str) and re.fullmatch(r"20[0-9]{2}-[01][0-9]-[0-3][0-9]", value),
            f"{location}: must be YYYY-MM-DD")
    try:
        date.fromisoformat(value)
    except ValueError as error:
        raise ValueError(f"{location}: not a real calendar date: {value}") from error


def month_list(values, location):
    require(isinstance(values, list) and values, f"{location}: expected a nonempty month list")
    for value in values:
        integer(value, location, minimum=1, maximum=MONTHS)
    require(values == sorted(set(values)), f"{location}: months must be unique and ascending")


def rounded(numerator, denominator=10000):
    """Nonnegative rational to an integer: nearest, exact halves upward (#20's rule)."""
    require(numerator >= 0 and denominator > 0, "rounding expects nonnegative values")
    return (2 * numerator + denominator) // (2 * denominator)


def scaled(value, basis_points):
    return None if value is None else rounded(value * basis_points)


def complete_sum(values):
    values = list(values)
    return None if any(value is None for value in values) else sum(values)


def reject_duplicate_keys(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"duplicate JSON property: {key}")
        result[key] = value
    return result


def reject_nonfinite(value):
    raise ValueError(f"non-finite JSON number: {value}")


def reject_float(value):
    raise ValueError(f"use integer cents or basis points, not a JSON float: {value}")


def load_json(path, *, integers_only=True):
    """Strict load. The plan itself must use integer cents and basis points."""
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=reject_duplicate_keys,
                      parse_constant=reject_nonfinite,
                      parse_float=reject_float if integers_only else float)


def shared_inputs(shared):
    """Read, never copy, the accepted #20 inputs this plan depends on."""
    require(isinstance(shared, dict) and shared.get("schema_version") == SHARED_SCHEMA,
            f"shared inputs must be {SHARED_SCHEMA}")
    parameters = shared.get("parameters")
    require(isinstance(parameters, dict) and parameters.get("currency") == "USD",
            "operating-budget currency must be USD")
    require(type(parameters.get("months")) is int and parameters["months"] == MONTHS,
            "operating-budget horizon must be twelve months")
    hosting = shared["hosting"]
    for key in ("vm_count", "vm_unit_monthly_cents", "database_count", "database_unit_monthly_cents",
                "backup_bps_of_vm_cost", "export_monthly_cents", "same_scope_ceiling_monthly_cents"):
        integer(hosting[key], f"operating-budget hosting.{key}")
    require(hosting["backup_bps_of_vm_cost"] <= 10000, "operating-budget backup share exceeds 100%")
    vm = hosting["vm_count"] * hosting["vm_unit_monthly_cents"]
    components = {
        "vms": vm,
        "databases": hosting["database_count"] * hosting["database_unit_monthly_cents"],
        "backups": rounded(vm * hosting["backup_bps_of_vm_cost"]),
        "exports": hosting["export_monthly_cents"],
    }
    paths = {}
    for path in shared["legal_paths"]:
        require(path["id"] not in paths, f"duplicate operating-budget legal path {path['id']}")
        integer(path["host_fee_bps"], f"{path['id']}.host_fee_bps", maximum=10000)
        integer(path["federal_application_fee_cents"], f"{path['id']}.federal_application_fee_cents")
        text(path["host_fee_basis"], f"{path['id']}.host_fee_basis")
        paths[path["id"]] = {key: path[key] for key in
                             ("host_fee_bps", "federal_application_fee_cents", "host_fee_basis")}
    require(set(paths) == set(SHARED_PATHS), "operating-budget legal paths changed; review the plan")
    scenarios = {}
    for scenario in shared["scenarios"]:
        require(scenario["id"] not in scenarios, f"duplicate operating-budget scenario {scenario['id']}")
        integer(scenario["workload_multiplier_bps"], f"{scenario['id']}.workload_multiplier_bps")
        require(scenario["hosting_profile"] in {"planned", "same_scope_ceiling"},
                "unknown hosting profile in operating-budget")
        scenarios[scenario["id"]] = {"workload_multiplier_bps": scenario["workload_multiplier_bps"],
                                     "hosting_profile": scenario["hosting_profile"]}
    require(tuple(sorted(scenarios)) == tuple(sorted(SCENARIOS)),
            "operating-budget must keep lean, expected and stress")
    return {
        "schema_version": SHARED_SCHEMA,
        "n01_components_monthly_cents": components,
        "n01_planned_monthly_cents": sum(components.values()),
        "n01_ceiling_monthly_cents": hosting["same_scope_ceiling_monthly_cents"],
        "legal_paths": paths,
        "scenarios": scenarios,
    }


DEVELOPER_WAGES = ("software_developers", "data_scientists")


def validate_headcounts(plan, refs):
    """Headcounts that must agree with each other, so one can't drift from the number it was sized from."""
    team = plan["team"]
    integer(team["github_people"], "team.github_people", minimum=1)
    calendar_date(team["counted_on"], "team.counted_on")
    refs([team["source_ref"]], "team")
    text(team["note"], "team.note")
    lines = {line["id"]: line for line in plan["lines"]}
    roles = [line for line in plan["lines"] if line["formula"] == "role"]
    # Fully funded sizes its positions from a dated count of accounts that could be assigned work in this
    # repository: a planning proxy, not a contributor roster. Every position stays unfilled.
    paid = sum(line["tiers"]["full"]["people"] for line in roles if "full" in line["tiers"])
    require(paid == team["github_people"],
            f"Fully funded pays {paid} people, but team.github_people is {team['github_people']}")
    # Each planned meetup attendee gets one shirt.
    meetup, shirts = lines["n13_meetup"], lines["n14_apparel"]
    require(set(shirts["tiers"]) == set(meetup["tiers"]) and
            all(shirts["tiers"][tier]["quantity"] == meetup["tiers"][tier]["attendees"] for tier in meetup["tiers"]),
            "n14_apparel: one shirt per meetup attendee, in every tier with a meetup")
    # AI seats go to the coordinator and every paid developer, in exactly the tiers that pay developers: a tier
    # dropped from the seat line, or seats added where no developer is paid (Moderate), is refused.
    developer_tiers = {tier for line in roles for tier, spec in line["tiers"].items() if spec["wage"] in DEVELOPER_WAGES}
    seat_tiers = set(lines["n17_ai_development_seats"]["tiers"])
    require(seat_tiers == developer_tiers,
            "n17_ai_development_seats: seats belong in exactly the tiers with paid developers ("
            + ", ".join(tier for tier in TIERS if tier in developer_tiers) + "), not "
            + (", ".join(tier for tier in TIERS if tier in seat_tiers) or "none"))
    for tier, spec in lines["n17_ai_development_seats"]["tiers"].items():
        users = sum(line["tiers"][tier]["people"] for line in roles if tier in line["tiers"]
                    and (line["id"] == "n15_program_coordinator" or line["tiers"][tier]["wage"] in DEVELOPER_WAGES))
        require(spec["quantity"] == users,
                f"n17_ai_development_seats[{tier}]: {spec['quantity']} seats for {users} coordinator and developers")


def validate(plan, source_ids=None):
    require(isinstance(plan, dict) and plan.get("schema_version") == SCHEMA,
            f"expected schema_version {SCHEMA}")
    sources = plan["sources"]
    ids = [source["id"] for source in sources]
    require(len(ids) == len(set(ids)), "duplicate source ID")
    for source in sources:
        for key in ("publisher", "url", "evidence_class", "finding"):
            text(source[key], f"source {source['id']}.{key}")
        require(source["url"].startswith("https://"), f"source {source['id']}: https link required")
        calendar_date(source["checked_on"], f"source {source['id']}.checked_on")
    known = set(ids) if source_ids is None else set(source_ids)

    def refs(values, location):
        require(isinstance(values, list) and values and all(ref in known for ref in values),
                f"{location}: every number needs known source provenance")

    calendar_date(plan["research"]["prepared_on"], "research.prepared_on")
    parameters = plan["parameters"]
    require(parameters["currency"] == "USD", "v1 calculates USD cents only; never mix currencies")
    require(parameters["year1_months"] == MONTHS and parameters["years"] == len(YEARS),
            "horizon is twelve relative months plus Years 2 and 3")
    require(parameters["start_month"] is None, "relative months only; no calendar start date")
    require(parameters["selected_tier"] is None and parameters["selected_route"] is None,
            "this plan proposes; it doesn't select a tier or route")
    # The documentation labels every headline "Expected scenario", so this version renders no other.
    require(parameters["headline_scenario"] == "expected",
            "headline_scenario must be expected: the summary tables label their figures as the expected scenario")
    require(parameters["contingency_options_bps"] == [500, 1000],
            "contingency options are the 5% and 10% choices")
    require(parameters["reserve_options_months"] == [3, 6], "reserve options are 3 and 6 months")

    tiers = plan["tiers"]
    require([tier["id"] for tier in tiers] == list(TIERS), "tiers must be the five ordered tiers")
    for position, tier in enumerate(tiers, start=1):
        # The charitable-route checks below read `order`, so it must be the tier's real place in the list.
        require(tier["order"] == position, f"{tier['id']}: order must be {position}, its place in the tier list")
        require(tier["headline_route"] in ROUTES, f"{tier['id']}: unknown headline route")
        integer(tier["online_gift_share_bps"], f"{tier['id']}.online_gift_share_bps", maximum=10000)
        for key in ("title", "covers", "biggest_unknowns", "headline_short", "headline_label"):
            text(tier[key], f"{tier['id']}.{key}")
        charitable = {"sfc", "spi"} | set(INDEPENDENT_ROUTES)
        if tier["order"] >= 3:
            # The posted tier definitions put Moderate and above with a 501(c)(3) sponsor or our own nonprofit.
            require(tier["headline_route"] in charitable,
                    f"{tier['id']}: headline route must be able to take charitable gifts")
        net_routes = tier["net_routes"]
        require(type(net_routes) is list and net_routes and len(set(net_routes)) == len(net_routes)
                and all(route in ROUTES for route in net_routes),
                f"{tier['id']}: net_routes must be distinct known routes")
        require(net_routes[0] == tier["headline_route"], f"{tier['id']}: net_routes must start with the headline route")
        require(tier["order"] < 3 or set(net_routes) <= charitable,
                f"{tier['id']}: every route in net_routes must be able to take charitable gifts")
    routes = plan["routes"]
    require([route["id"] for route in routes] == list(ROUTES), "routes must match the #20 alternatives")
    for route in routes:
        expected_kind = ("community" if route["id"] == "community" else
                         "host" if route["id"] in HOST_ROUTES else "independent")
        require(route["kind"] == expected_kind, f"{route['id']}: wrong route kind")
        require(route["fee_legal_path"] == (None if expected_kind == "independent" else route["id"]),
                f"{route['id']}: fee path must map to the #20 legal path")
        require(route.get("state") == ROUTE_STATES.get(route["id"]),
                f"{route['id']}: state must be {ROUTE_STATES.get(route['id'])}, fixed by the route ID")
        text(route["gate"], f"{route['id']}.gate")
        text(route["short_label"], f"{route['id']}.short_label")
        if "gross_label" in route:
            text(route["gross_label"], f"{route['id']}.gross_label")
    short_labels = {route["id"]: route["short_label"] for route in routes}
    for tier in tiers:
        # A headline label promises one net for every host it names, so it must name exactly the net routes.
        named = {route for route in HOST_ROUTES if short_labels[route] in tier["headline_label"]}
        require(named == set(tier["net_routes"]) & set(HOST_ROUTES),
                f"{tier['id']}: headline_label must name exactly the hosts in net_routes")

    rates = plan["rates"]
    wages = {}
    for wage in rates["wages"]:
        require(wage["id"] not in wages, f"duplicate wage {wage['id']}")
        integer(wage["median_hourly_cents"], f"wage {wage['id']}", minimum=1)
        refs([wage["source_ref"]], f"wage {wage['id']}")
        wages[wage["id"]] = wage["median_hourly_cents"]
    employer = rates["employer_cost"]
    refs([employer["source_ref"]], "employer cost")
    for ratio in RATIOS:
        integer(employer[ratio]["wages_cents"], f"{ratio}.wages_cents", minimum=1)
        integer(employer[ratio]["total_compensation_cents"], f"{ratio}.total_compensation_cents",
                minimum=employer[ratio]["wages_cents"])
    integer(rates["airfare_round_trip_cents"], "airfare")
    refs([rates["airfare_source_ref"]], "airfare")

    compute = plan["compute"]
    evaluation = compute["eval_49"]
    for key in ("attempts_per_route", "input_tokens_per_attempt", "output_tokens_per_attempt"):
        integer(evaluation[key], f"eval_49.{key}", minimum=1)
    require(evaluation["rate_points"], "eval_49 needs at least one published rate point")
    point_ids = [point["id"] for point in evaluation["rate_points"]]
    require(len(point_ids) == len(set(point_ids)),
            "duplicate eval_49 rate point ID: each point's study cost is keyed by its ID")
    for point in evaluation["rate_points"]:
        text(point["id"], "rate point id")
        integer(point["input_cents_per_million_tokens"], "rate point input")
        integer(point["output_cents_per_million_tokens"], "rate point output")
        refs([point["source_ref"]], f"rate point {point['id']}")
    for key in ("gpu_hours", "gpu_hour_cents", "storage_gb", "storage_gb_month_cents", "storage_months"):
        integer(compute["gpu_61"][key], f"gpu_61.{key}")
    parts = compute["gpu_61"]["gpu_hour_parts"]
    require(parts, "gpu_61 needs its GPU hours split into parts")
    part_ids = [part["id"] for part in parts]
    require(len(part_ids) == len(set(part_ids)), "duplicate gpu_61 GPU-hour part ID")
    for part in parts:
        text(part["id"], "gpu_61 part id")
        text(part["label"], f"gpu_61 part {part['id']} label")
        require(part["basis"] in GPU_HOUR_BASES, f"gpu_61 part {part['id']} has unknown basis {part['basis']!r}")
        integer(part["gpu_hours"], f"gpu_61 part {part['id']} gpu_hours", minimum=1)
    require(sum(part["gpu_hours"] for part in parts) == compute["gpu_61"]["gpu_hours"],
            "gpu_61 GPU-hour parts must add up to gpu_hours")
    for key in ("physical_minute_cents", "emulator_minute_cents"):
        integer(compute["device_minutes"][key], f"device_minutes.{key}")
    for block in ("eval_49", "gpu_61", "device_minutes"):
        refs(compute[block]["source_refs"], f"compute {block}")

    processing = plan["processing"]
    integer(processing["card_percent_bps"], "card_percent_bps", maximum=10000)
    integer(processing["card_fixed_cents"], "card_fixed_cents")
    integer(processing["average_gift_cents"], "average_gift_cents", minimum=1)
    refs(processing["source_refs"], "processing")

    irs = plan["irs"]
    refs(irs["source_refs"], "irs")
    for key, value in irs.items():
        if key.endswith("_cents"):
            integer(value, f"irs.{key}")
    integer(irs["federal_application_month"], "federal_application_month", minimum=1, maximum=MONTHS)
    integer(irs["return_filing_month"], "return_filing_month", minimum=1, maximum=MONTHS)
    preparation = irs["return_preparation"]
    require(preparation["wage"] in wages and preparation["ratio"] in RATIOS, "return preparation rate")
    require(set(preparation["hours_by_form"]) == set(RETURN_FORMS), "return hours by form")
    for form, hours in preparation["hours_by_form"].items():
        integer(hours, f"hours for {form}")

    ohio = plan["ohio_charitable_registration"]
    refs(ohio["source_refs"], "ohio registration")
    previous = -1
    for position, bracket in enumerate(ohio["brackets"]):
        integer(bracket["fee_cents"], "ohio bracket fee")
        limit = bracket["contributions_below_cents"]
        if position == len(ohio["brackets"]) - 1:
            require(limit is None, "the last Ohio bracket must be open-ended")
        else:
            integer(limit, "ohio bracket limit", minimum=previous + 1)
            previous = limit

    lines = plan["lines"]
    line_ids = [line["id"] for line in lines]
    require(len(line_ids) == len(set(line_ids)), "duplicate line ID: a cost must appear once")
    clash = sorted(set(line_ids) & set(ROUTE_COST_LINES))
    require(not clash, "line IDs reuse generated route-cost IDs, which would charge them twice: " + ", ".join(clash))
    require(sum(line["formula"] == "n01_hosting" for line in lines) == 1,
            "N01 hosting is priced exactly once; the ceiling replaces it, never adds to it")
    require(sum(line["formula"] == "n01_extras" for line in lines) == 1, "one N01 extras line")
    require(sum(1 for line in lines if line.get("charter_role")) == 5,
            "docs/charter.md names five required roles; mark each role line once")
    for line in lines:
        name, formula = line["id"], line["formula"]
        require(formula in FORMULA_KEYS, f"{name}: unknown formula")
        text(line["title"], f"{name}.title")
        require(line["price_basis"] in PRICE_BASES, f"{name}: unknown price basis")
        require(line["quantity_basis"] in QUANTITY_BASES, f"{name}: unknown quantity basis")
        require(isinstance(line["need_ids"], list) and line["need_ids"] and
                all(re.fullmatch(r"N[0-9]{2}", need or "") for need in line["need_ids"]),
                f"{name}: tie every line to a need ID")
        require(line["routes"] == "all" or (isinstance(line["routes"], list) and line["routes"] and
                len(set(line["routes"])) == len(line["routes"]) and set(line["routes"]) <= set(ROUTES)),
                f"{name}: routes must be 'all' or known route IDs")
        refs(line["source_refs"], name)
        if "providers" in line:
            names = line["providers"]
            require(isinstance(names, list) and names and len(names) == len(set(names)),
                    f"{name}.providers: list each priced provider once")
            for provider in names:
                text(provider, f"{name}.providers")
        if "charter_role" in line:
            require(line["charter_role"] is True and formula == "role", f"{name}: charter_role marks role lines")
        unknown = formula in {"unknown", "n01_extras"}
        require(unknown == (line["price_basis"] == "unknown"),
                f"{name}: only unknown lines may lack a price basis, and they can't carry one")
        if formula == "unknown" or formula == "n01_extras":
            text(line["unknown_reason"], f"{name}.unknown_reason")
        if formula in USAGE_FORMULAS:
            require(line["price_basis"] == "published_price", f"{name}: usage lines need published rates")
        if name in HOST_INCLUDED_LINES:
            require(line["routes"] != "all" and not set(line["routes"]) & set(HOST_ROUTES),
                    f"{name}: a host fee already includes ordinary accounting")
        if "taxes" in name:
            require("N01" not in line["need_ids"], f"{name}: N01 taxes stay in the N01 extras line")
        if formula == "bundle_one_time":
            require("components" in line, f"{name}: a bundle needs its priced components")
        if formula in COMPONENT_FORMULAS and "components" in line:
            require(line["components"], f"{name}: empty component list")
            for component in line["components"]:
                text(component["label"], f"{name} component label")
                integer(component["unit_cents"], f"{name} component")
                integer(component["quantity"], f"{name} component quantity", minimum=1)
                refs([component["source_ref"]], f"{name} component")
        else:
            require("components" not in line, f"{name}: components only apply to bundles")
        require(line["tiers"] and set(line["tiers"]) <= set(TIERS), f"{name}: unknown tier")
        for tier, spec in line["tiers"].items():
            where = f"{name}[{tier}]"
            expected = set(FORMULA_KEYS[formula])
            if formula == "fixed_monthly" and "components" in line:
                expected.discard("unit_cents")
            require(set(spec) == expected, f"{where}: expected keys {sorted(expected)}")
            for key, value in spec.items():
                if key in ("months",):
                    month_list(value, where)
                elif key == "years":
                    require(isinstance(value, list) and set(value) <= set(YEARS) and 3 in value and
                            value == sorted(set(value)), f"{where}: recurring years must include year 3")
                elif key in ("start_month", "month"):
                    integer(value, f"{where}.{key}", minimum=1, maximum=MONTHS)
                elif key == "renews_by":
                    calendar_date(value, f"{where}.renews_by")
                elif key == "assumes_month_one":
                    require(isinstance(value, str) and re.fullmatch(r"20[0-9]{2}-(0[1-9]|1[0-2])", value),
                            f"{where}.assumes_month_one: must be YYYY-MM")
                elif key == "year":
                    integer(value, f"{where}.year", minimum=1, maximum=3)
                elif key == "wage":
                    require(value in wages, f"{where}: unknown wage {value}")
                elif key == "ratio":
                    require(value in RATIOS, f"{where}: unknown cost ratio")
                elif key == "installments":
                    require(sum(item["share_bps"] for item in value) == 10000, f"{where}: shares must total 100%")
                    for item in value:
                        integer(item["month"], f"{where} installment month", minimum=1, maximum=MONTHS)
                        integer(item["share_bps"], f"{where} installment share", minimum=1, maximum=10000)
                else:
                    integer(value, f"{where}.{key}")
            if formula == "role":
                integer(spec["people"], f"{where}.people", minimum=1)
                integer(spec["weekly_hours"], f"{where}.weekly_hours", minimum=1, maximum=60)
                expected_ratio = "full_time" if spec["weekly_hours"] >= PART_TIME_LIMIT_HOURS else "part_time"
                require(spec["ratio"] == expected_ratio,
                        f"{where}: {spec['weekly_hours']} hours/week uses the {expected_ratio} cost ratio")
            if formula == "biennial_renewal":
                require(first_renewal(spec) >= (1, 1),
                        f"{where}: assumed month 1 ({spec['assumes_month_one']}) is after the paid term ends "
                        f"({spec['renews_by']}); set renews_by to the end of the term in force at month 1")
            if formula == "envelope_monthly":
                require(spec["low_cents"] <= spec["high_cents"], f"{where}: low end above high end")
            if formula == "meetup":
                require(spec["group_low_cents"] <= spec["group_high_cents"], f"{where}: low above high")
    validate_headcounts(plan, refs)
    route_lines = plan["route_cost_lines"]
    require([line["id"] for line in route_lines] == list(ROUTE_COST_LINES), "route cost lines changed")
    for line in route_lines:
        refs(line["source_refs"], line["id"])
        routes_expected, kind_expected = ROUTE_COST_SCOPE[line["id"]]
        require(line["routes"] == list(routes_expected),
                f"{line['id']}: routes must be exactly {', '.join(routes_expected)}, as the calculation prices it")
        require(line["kind"] == kind_expected, f"{line['id']}: kind must be {kind_expected}")
    candidates = plan["funding_candidates"]
    seen = set()
    for candidate in candidates:
        identity = candidate["opportunity_id"]
        require(identity not in seen, f"duplicate candidate {identity}")
        seen.add(identity)
        require(candidate["role"] in {"cash", "could_lower"}, f"{identity}: unknown role")
        require(candidate["tiers"] and set(candidate["tiers"]) <= set(TIERS), f"{identity}: tiers")
        require(candidate["routes"] and set(candidate["routes"]) <= set(ROUTES), f"{identity}: routes")
        text(candidate["route_and_gates"], f"{identity}.route_and_gates")
        if "support_ends_on" in candidate:
            calendar_date(candidate["support_ends_on"], f"{identity}.support_ends_on")
    indicators = plan["risk_indicators"]
    require([item["indicator"] for item in indicators] == list(RISK_INDICATORS),
            "risk_indicators: list the eight indicators of docs/risk-indicators.md, in order")
    for item in indicators:
        require(item["result"] in RISK_RESULTS, f"{item['indicator']}: no measured value without actual records")
        text(item["reason"], f"{item['indicator']}.reason")
    budget = plan["budget"]
    category_ids = [item["id"] for item in budget["categories"]]
    require(len(category_ids) == len(set(category_ids)), "budget categories: duplicate ID")
    for item in budget["categories"]:
        text(item["label"], f"category {item['id']}.label")
        require(item["escalation"] in ESCALATIONS, f"category {item['id']}: escalation must be wages, prices or none")
    require([item["id"] for item in budget["functions"]] == list(FUNCTIONS),
            "budget functions must be program, management and fundraising")
    for item in budget["functions"]:
        text(item["label"], f"function {item['id']}.label")
    require(set(budget["escalation_bps"]) == set(ESCALATIONS) and budget["escalation_bps"]["none"] == 0,
            "escalation_bps: wages, prices and none (zero)")
    for key in ESCALATIONS:
        integer(budget["escalation_bps"][key], f"escalation_bps.{key}", maximum=10000)
    refs(budget["escalation_source_refs"], "budget.escalation")
    for key in ("function_assumption", "escalation_assumption", "cash_flow_assumption"):
        text(budget[key], f"budget.{key}")
    for item in plan["lines"] + plan["route_cost_lines"]:
        require(item.get("category") in category_ids, f"{item['id']}: unknown budget category")
        function_split(item)
        require(item.get("escalation", "prices") in ESCALATIONS, f"{item['id']}: unknown escalation")
    for recheck in plan["price_rechecks"]:
        refs(recheck["source_refs"], f"recheck {recheck['item']}")
        require(type(recheck["changed"]) is bool, "recheck changed flag must be boolean")


def loaded_rates(plan):
    employer = plan["rates"]["employer_cost"]
    return {wage["id"]: {ratio: rounded(wage["median_hourly_cents"] * employer[ratio]["total_compensation_cents"],
                                        employer[ratio]["wages_cents"])
                         for ratio in RATIOS}
            for wage in plan["rates"]["wages"]}


def unit_costs(plan):
    evaluation = plan["compute"]["eval_49"]
    per_point = {}
    for point in evaluation["rate_points"]:
        per_point[point["id"]] = rounded(
            evaluation["attempts_per_route"] *
            (evaluation["input_tokens_per_attempt"] * point["input_cents_per_million_tokens"] +
             evaluation["output_tokens_per_attempt"] * point["output_cents_per_million_tokens"]),
            1_000_000)
    gpu = plan["compute"]["gpu_61"]
    minutes = plan["compute"]["device_minutes"]
    return {
        "eval_49_per_rate_point_cents": per_point,
        "eval_49_study_cents": sum(per_point.values()),
        "gpu_61_campaign_cents": gpu["gpu_hours"] * gpu["gpu_hour_cents"] +
        gpu["storage_gb"] * gpu["storage_gb_month_cents"] * gpu["storage_months"],
        "gpu_61_hours_by_basis": {basis: sum(part["gpu_hours"] for part in gpu["gpu_hour_parts"]
                                             if part["basis"] == basis) for basis in GPU_HOUR_BASES},
        "physical_minute_cents": minutes["physical_minute_cents"],
        "emulator_minute_cents": minutes["emulator_minute_cents"],
    }


def envelope(low, high, scenario):
    # A provisional range keeps both ends visible: lean low, stress high, expected midpoint.
    return low if scenario == "lean" else high if scenario == "stress" else rounded(low + high, 2)


def components_total(line):
    return sum(item["unit_cents"] * item["quantity"] for item in line["components"])


def role_people(plan, tier):
    roles = [line["tiers"][tier] for line in plan["lines"]
             if line["formula"] == "role" and tier in line["tiers"]]

    def people(year, month):
        return sum(spec["people"] for spec in roles if year != 1 or month >= spec["start_month"])
    return people


def month_function(line, spec, context, scenario):
    formula = line["formula"]
    profile = context["shared"]["scenarios"][scenario]
    bps = profile["workload_multiplier_bps"]
    ceiling = profile["hosting_profile"] == "same_scope_ceiling"
    rates = context["loaded_rates"]
    units = context["units"]

    def monthly(value, start):
        return lambda year, month: value if year != 1 or month >= start else 0

    def annual(value, months, years=YEARS):
        recurring = 3 in years
        return lambda year, month: (value if month in months and
                                    (recurring if year == ONGOING else year in years) else 0)

    def once(value, at_year, at_month):
        return lambda year, month: value if year == at_year and month == at_month else 0

    if formula == "n01_hosting":
        # The all-in USD 200 ceiling replaces the four planned components in stress.
        value = (context["shared"]["n01_ceiling_monthly_cents"] if ceiling
                 else context["shared"]["n01_planned_monthly_cents"])
        return monthly(value, spec["start_month"])
    if formula == "n01_extras":
        # Zero in stress only because the ceiling already includes these costs.
        return (lambda year, month: 0) if ceiling else (lambda year, month: None)
    if formula == "fixed_monthly":
        unit = components_total(line) if "components" in line else spec["unit_cents"]
        return monthly(unit * spec["quantity"], spec["start_month"])
    if formula == "fixed_annual":
        return annual(spec["unit_cents"] * spec["quantity"], spec["months"], tuple(spec["years"]))
    if formula == "fixed_one_time":
        return once(spec["unit_cents"] * spec["quantity"], spec["year"], spec["month"])
    if formula == "biennial_renewal":
        term = spec["unit_cents"] * spec["quantity"]
        paid = set(renewal_months(spec))
        due_month = first_renewal(spec)[1]

        def biennial(year, month):
            if year == ONGOING:
                return rounded(term, 2) if month == due_month else 0  # the two-year term, annualized
            return term if (year - 1) * MONTHS + month - 1 in paid else 0
        return biennial
    if formula == "bundle_one_time":
        return once(components_total(line), spec["year"], spec["month"])
    if formula == "envelope_monthly":
        return monthly(envelope(spec["low_cents"], spec["high_cents"], scenario), spec["start_month"])
    if formula == "meetup":
        group = envelope(spec["group_low_cents"], spec["group_high_cents"], scenario)
        return annual(group + spec["attendees"] * context["airfare_cents"], [spec["month"]])
    if formula == "eval_study":
        return annual(scaled(units["eval_49_study_cents"], bps), spec["months"])
    if formula == "gpu_campaign":
        return annual(scaled(units["gpu_61_campaign_cents"], bps), spec["months"])
    if formula == "device_minutes":
        base = (spec["physical_minutes"] * units["physical_minute_cents"] +
                spec["emulator_minutes"] * units["emulator_minute_cents"])
        return monthly(scaled(base, bps), spec["start_month"])
    if formula == "role":
        rate = rates[spec["wage"]][spec["ratio"]]
        return monthly(rounded(rate * spec["people"] * spec["weekly_hours"] * 52, MONTHS),
                       spec["start_month"])
    if formula == "labor_monthly":
        return monthly(rates[spec["wage"]][spec["ratio"]] * spec["hours_per_month"], spec["start_month"])
    if formula == "labor_annual":
        return annual(rates[spec["wage"]][spec["ratio"]] * spec["hours"], spec["months"])
    if formula == "labor_one_time":
        return once(rates[spec["wage"]][spec["ratio"]] * spec["hours"], spec["year"], spec["month"])
    if formula == "stipends":
        # Cumulative rounding: each installment is the rounded running total minus what was already scheduled,
        # so the installments always add up to count × amount, whatever the split.
        total = spec["count"] * spec["amount_cents"]
        by_month, running_bps, scheduled = {}, 0, 0
        for item in spec["installments"]:
            running_bps += item["share_bps"]
            upto = rounded(total * running_bps)
            by_month[item["month"]] = by_month.get(item["month"], 0) + upto - scheduled
            scheduled = upto
        return lambda year, month: by_month.get(month, 0)
    if formula == "payroll":
        people = context["role_people"]
        return lambda year, month: (spec["base_cents"] + spec["per_person_cents"] * people(year, month)
                                    if people(year, month) else 0)
    if formula == "known_zero":
        return lambda year, month: 0
    return lambda year, month: None


def schedule(function, one_time):
    months = [function(1, month) for month in range(1, MONTHS + 1)]
    values = {"y1_months": months, "y1": complete_sum(months)}
    for year in (2, 3):
        values[f"y{year}"] = complete_sum(function(year, month) for month in range(1, MONTHS + 1))
    values["ongoing"] = 0 if one_time else complete_sum(function(ONGOING, month)
                                                         for month in range(1, MONTHS + 1))
    return values


def line_class(line, values):
    if values["y1"] is None or any(values[period] is None for period in PERIODS):
        return "unknown"
    if line["price_basis"] == "unknown":
        return "a"  # Only N01 extras inside the all-in stress ceiling reach this branch.
    if line["price_basis"] in PRICED_BASES and line["quantity_basis"] == "structural":
        return "a"
    return "b"


def gross_up(net, host_bps, gift_share_bps, processing):
    """Smallest integer-cent gross whose host and processing fees still leave `net`."""
    if net is None:
        return None
    average = processing["average_gift_cents"]
    processing_rate = gift_share_bps * (processing["card_percent_bps"] * average +
                                        processing["card_fixed_cents"] * 10000)
    processing_denominator = 10000 * 10000 * average

    def fees(gross):
        return rounded(gross * host_bps), rounded(gross * processing_rate, processing_denominator)

    combined_denominator = processing_denominator * 10000
    combined_numerator = host_bps * processing_denominator + processing_rate * 10000
    require(2 * combined_numerator <= combined_denominator, "fees would consume half of receipts")
    gross = max(net, net * combined_denominator // (combined_denominator - combined_numerator) - 2)
    while gross - sum(fees(gross)) < net:
        gross += 1
    host_fee, processing_fee = fees(gross)
    return {"gross": gross, "host_fee": host_fee, "processing": processing_fee}


def ohio_fee(plan, contributions):
    for bracket in plan["ohio_charitable_registration"]["brackets"]:
        if bracket["contributions_below_cents"] is None or contributions < bracket["contributions_below_cents"]:
            return bracket["fee_cents"]
    raise ValueError("unreachable Ohio bracket")


def return_form(plan, receipts_so_far, steady=False):
    irs = plan["irs"]
    latest = receipts_so_far[-1]
    if steady:
        small = latest <= irs["form_990n_three_year_average_max_cents"]
    elif len(receipts_so_far) == 1:
        small = latest <= irs["form_990n_first_year_max_cents"]
    elif len(receipts_so_far) == 2:
        small = sum(receipts_so_far) <= 2 * irs["form_990n_two_year_average_max_cents"]
    else:
        small = sum(receipts_so_far[-3:]) <= 3 * irs["form_990n_three_year_average_max_cents"]
    if small:
        return "990-N"
    return "990-EZ" if latest < irs["form_990ez_gross_receipts_below_cents"] else "990"


def preparation_cost(plan, rates, form):
    preparation = plan["irs"]["return_preparation"]
    return rates[preparation["wage"]][preparation["ratio"]] * preparation["hours_by_form"][form]


def totals(entries):
    result = {}
    for label, classes in (("a", {"a"}), ("b", {"a", "b"})):
        chosen = [entry for entry in entries if entry["class"] in classes]
        months = [sum(entry["y1_months"][i] for entry in chosen) for i in range(MONTHS)]
        result[label] = {"y1_months": months, "y1": sum(months)}
        for period in ("y2", "y3", "ongoing"):
            result[label][period] = sum(entry[period] for entry in chosen)
    for kind in ("one_time", "recurring"):
        chosen = [entry for entry in entries if entry["class"] in {"a", "b"} and entry["kind"] == kind]
        result[f"b_{kind}"] = {period: sum(entry[period] for entry in chosen) for period in PERIODS}
    return result


def route_line(definition, line_class_name, values):
    return {"id": definition["id"], "need_ids": definition["need_ids"], "class": line_class_name,
            "kind": definition["kind"], **values}


def evaluate_route(plan, context, tier, scenario, route, entries):
    tier_info = context["tiers"][tier]
    shared = context["shared"]
    processing = plan["processing"]
    share = tier_info["online_gift_share_bps"]
    route_info = context["routes"][route]
    applicable = [entry for entry in entries if entry["routes"] == "all" or route in entry["routes"]]
    unknown_ids = [entry["id"] for entry in applicable if entry["class"] == "unknown"]
    base = totals(applicable)
    irs_out = None
    extra_lines = []
    if route_info["kind"] == "independent":
        definitions = {line["id"]: line for line in plan["route_cost_lines"]}
        irs = plan["irs"]
        ohio = route_info["state"] == "OH"
        rates = context["loaded_rates"]
        path = EZ_PATH
        for _ in range(2):
            fee = shared["legal_paths"][path]["federal_application_fee_cents"]
            fee_months = [fee if month == irs["federal_application_month"] else 0
                          for month in range(1, MONTHS + 1)]
            y1 = base["b"]["y1"] + fee
            gross1 = gross_up(y1, 0, share, processing)["gross"]
            form1 = return_form(plan, [gross1])
            prep2 = preparation_cost(plan, rates, form1)
            ohio2 = ohio_fee(plan, gross1) if ohio else 0
            gross2 = gross_up(base["b"]["y2"] + prep2 + ohio2, 0, share, processing)["gross"]
            form2 = return_form(plan, [gross1, gross2])
            prep3 = preparation_cost(plan, rates, form2)
            ohio3 = ohio_fee(plan, gross2) if ohio else 0
            gross3 = gross_up(base["b"]["y3"] + prep3 + ohio3, 0, share, processing)["gross"]
            ez_eligible = all(gross <= irs["form_1023_ez_max_projected_gross_receipts_cents"]
                              for gross in (gross1, gross2, gross3))
            if path == EZ_PATH and not ez_eligible:
                path = FULL_PATH
                continue
            break
        form3 = return_form(plan, [gross1, gross2, gross3])
        steady_extra, steady_form = 0, None
        for _ in range(len(RETURN_FORMS) + 2):
            steady_gross = gross_up(base["b"]["ongoing"] + steady_extra, 0, share, processing)["gross"]
            steady_form = return_form(plan, [steady_gross], steady=True)
            new_extra = (preparation_cost(plan, rates, steady_form) +
                         (ohio_fee(plan, steady_gross) if ohio else 0))
            if new_extra == steady_extra:
                break
            steady_extra = new_extra
        else:
            raise ValueError(f"{tier}/{scenario}/{route}: ongoing return form did not settle")
        filing = irs["return_filing_month"]
        prep_ongoing = preparation_cost(plan, rates, steady_form)
        extra_lines.append(route_line(definitions["n09_federal_application_fee"], "a", {
            "y1_months": fee_months, "y1": fee, "y2": 0, "y3": 0, "ongoing": 0}))
        extra_lines.append(route_line(definitions["n09_irs_return_preparation"], "b", {
            "y1_months": [0] * MONTHS, "y1": 0, "y2": prep2, "y3": prep3, "ongoing": prep_ongoing}))
        if ohio:
            first = plan["ohio_charitable_registration"]
            extra_lines.append(route_line(definitions["n09_ohio_charitable_registration"], "b", {
                "y1_months": [0] * MONTHS, "y1": 0, "y2": ohio2, "y3": ohio3,
                "ongoing": steady_extra - prep_ongoing}))
            require(first["first_year_month"] >= 1 and first["renewal_month"] == filing,
                    "Ohio renewal follows the return month")
        irs_out = {
            "applies_to_project": True,
            "federal_application_form": "1023-EZ" if path == EZ_PATH else "1023",
            "federal_application_fee_cents": fee,
            "form_1023_ez_eligible_by_receipts": ez_eligible,
            "form_choice_basis": "receipts only; assets and the 1023-EZ eligibility worksheet are Unknown",
            "annual_return_forms": {"y1": form1, "y2": form2, "y3": form3, "ongoing": steady_form},
            "return_preparation_cents": {"y2": prep2, "y3": prep3, "ongoing": prep_ongoing},
        }
        base = totals(applicable + extra_lines)
    host_bps = 0 if route_info["kind"] == "independent" else shared["legal_paths"][route]["host_fee_bps"]
    gross = {period: gross_up(base["b"][period], host_bps, share, processing) for period in PERIODS}
    if irs_out is not None:
        require([gross[p]["gross"] for p in ("y1", "y2", "y3")] == [gross1, gross2, gross3],
                "independent gross must match the IRS iteration")
    ceiling = {period: 0 for period in PERIODS}
    profile = shared["scenarios"][scenario]["hosting_profile"]
    for entry in applicable:
        if entry["formula"] == "n01_hosting" and profile == "same_scope_ceiling":
            ceiling = {period: entry[period] for period in PERIODS}
    contingency = {}
    for bps in plan["parameters"]["contingency_options_bps"]:
        option = {}
        for period in PERIODS:
            # #20: the all-in N01 ceiling already carries its own contingency.
            amount = rounded((base["b"][period] - ceiling[period]) * bps)
            option[period] = {"net": amount, "gross_with_base": gross_up(
                base["b"][period] + amount, host_bps, share, processing)["gross"]}
        contingency[str(bps)] = option
    reserve = {}
    asset_flags = {}
    for months in plan["parameters"]["reserve_options_months"]:
        # A reserve is cash on hand: a stock built once, never a monthly expense.
        amount = rounded(base["b_recurring"]["ongoing"] * months, MONTHS)
        reserve[str(months)] = {"net": amount,
                                "gross_to_raise": gross_up(amount, host_bps, share, processing)["gross"]}
        asset_flags[str(months)] = {
            "exceeds_1023_ez_asset_limit": amount > plan["irs"]["form_1023_ez_max_assets_cents"],
            "reaches_form_990_asset_threshold": amount >= plan["irs"]["form_990ez_assets_below_cents"],
        }
    if irs_out is not None:
        irs_out["reserve_asset_flags"] = asset_flags
    receipts = [gross[period]["gross"] for period in ("y1", "y2", "y3")]
    thresholds = {
        "applies_to_project": route_info["kind"] == "independent",
        "over_1023_ez_receipts_limit_in_any_year": any(
            value > plan["irs"]["form_1023_ez_max_projected_gross_receipts_cents"] for value in receipts),
        "at_or_over_990_receipts_threshold_in_any_year": any(
            value >= plan["irs"]["form_990ez_gross_receipts_below_cents"] for value in receipts),
        "return_forms_if_own_receipts": {
            "y1": return_form(plan, receipts[:1]), "y2": return_form(plan, receipts[:2]),
            "y3": return_form(plan, receipts), "ongoing": return_form(plan, [gross["ongoing"]["gross"]], True)},
    }
    return {
        "route": route,
        "fee_legal_path": (route if route_info["kind"] != "independent" else
                           FULL_PATH if irs_out["federal_application_form"] == "1023" else EZ_PATH),
        "host_fee_bps": host_bps,
        "net": base,
        "complete_total": None if unknown_ids else base["b"],
        "unknown_line_ids": unknown_ids,
        "route_lines": extra_lines,
        "gross": gross,
        "contingency": contingency,
        "reserve": reserve,
        "irs_thresholds": thresholds,
        "irs": irs_out,
    }


def candidates(plan, register):
    records = {record["opportunity_id"]: record for record in register["records"]}
    result = []
    for candidate in plan["funding_candidates"]:
        identity = candidate["opportunity_id"]
        require(identity in records, f"{identity}: not in data/opportunities.json")
        record = records[identity]
        for field in ("current_disposition", "recommended_disposition"):
            disposition = record.get(field) or ""
            require(not disposition.startswith("Not Pursuing"), f"{identity}: register says Not Pursuing ({field})")
        result.append({
            "opportunity_id": identity,
            "role": candidate["role"],
            "program_name": record["program_name"],
            "provider": record["provider"],
            "support_type": record["support_type"],
            "currency": record.get("currency"),
            "verified_deadline": record.get("verified_deadline"),
            "tiers": candidate["tiers"],
            "need_ids": candidate["need_ids"],
            "routes": candidate["routes"],
            "counted_as_income_or_offset": False,
        })
    return result


def calculate(plan, shared_document, register):
    validate(plan)
    shared = shared_inputs(shared_document)
    rates = loaded_rates(plan)
    units = unit_costs(plan)
    context = {
        "shared": shared,
        "loaded_rates": rates,
        "units": units,
        "airfare_cents": plan["rates"]["airfare_round_trip_cents"],
        "tiers": {tier["id"]: tier for tier in plan["tiers"]},
        "routes": {route["id"]: route for route in plan["routes"]},
    }
    tiers_out = []
    for tier in TIERS:
        context["role_people"] = role_people(plan, tier)
        scenarios_out = []
        for scenario in SCENARIOS:
            entries = []
            for line in plan["lines"]:
                spec = line["tiers"].get(tier)
                if spec is None:
                    continue
                values = schedule(month_function(line, spec, context, scenario),
                                  line["formula"] in ONE_TIME_FORMULAS)
                entries.append({
                    "id": line["id"], "need_ids": line["need_ids"], "formula": line["formula"],
                    "routes": line["routes"], "class": line_class(line, values),
                    "kind": "one_time" if line["formula"] in ONE_TIME_FORMULAS else "recurring",
                    **values,
                })
            routes_out = [evaluate_route(plan, context, tier, scenario, route, entries) for route in ROUTES]
            public_entries = [{key: value for key, value in entry.items() if key != "formula"}
                              for entry in entries]
            scenarios_out.append({"scenario": scenario, "lines": public_entries, "routes": routes_out})
        tiers_out.append({"tier": tier, "headline_route": context["tiers"][tier]["headline_route"],
                          "scenarios": scenarios_out})
    return {
        "currency": "USD",
        "money_unit": "integer cents",
        "status": ("Planning only. Totals (a) and (b) are known subtotals; Unknown lines are listed, "
                   "never counted as zero, so every complete total stays null while any remain."),
        "shared_inputs": shared,
        "loaded_hourly_rates_cents": rates,
        "unit_costs": units,
        "tiers": tiers_out,
        "funding_candidates": candidates(plan, register),
    }


def find(calculated, tier, scenario, route=None):
    tier_out = next(item for item in calculated["tiers"] if item["tier"] == tier)
    scenario_out = next(item for item in tier_out["scenarios"] if item["scenario"] == scenario)
    if route is None:
        return scenario_out
    return next(item for item in scenario_out["routes"] if item["route"] == route)


def csv_text(calculated):
    buffer = io.StringIO()
    writer = csv.writer(buffer, lineterminator="\n")
    writer.writerow(CSV_COLUMNS)
    for tier_out in calculated["tiers"]:
        for scenario_out in tier_out["scenarios"]:
            for route in scenario_out["routes"]:
                net, gross, irs = route["net"], route["gross"], route["irs"] or {}
                forms = irs.get("annual_return_forms", {})
                row = [
                    tier_out["tier"], scenario_out["scenario"], route["route"],
                    "yes" if route["route"] == tier_out["headline_route"] else "no",
                    net["a"]["y1"], net["b"]["y1"], net["b_one_time"]["y1"], net["b_recurring"]["y1"],
                    net["b"]["y2"], net["b"]["y3"], net["b"]["ongoing"], len(route["unknown_line_ids"]),
                    ";".join(route["unknown_line_ids"]), gross["y1"]["gross"], gross["y1"]["host_fee"],
                    gross["y1"]["processing"], gross["y2"]["gross"], gross["y3"]["gross"],
                    gross["ongoing"]["gross"], route["contingency"]["500"]["y1"]["net"],
                    route["contingency"]["1000"]["y1"]["net"], route["reserve"]["3"]["net"],
                    route["reserve"]["6"]["net"], irs.get("federal_application_form", ""),
                    forms.get("y1", ""), forms.get("y2", ""), forms.get("y3", ""), forms.get("ongoing", ""),
                ]
                writer.writerow(row)
    return buffer.getvalue()


def function_split(item):
    """A line's share of each function in basis points: one function, or a split that sums to 10,000."""
    value = item["function"]
    split = {value: 10000} if isinstance(value, str) else dict(value)
    require(split and set(split) <= set(FUNCTIONS) and all(type(bps) is int and bps > 0 for bps in split.values())
            and sum(split.values()) == 10000,
            f"{item['id']}: function must be program, management or fundraising, or a split of 10000 bps")
    return {name: split.get(name, 0) for name in FUNCTIONS}


def function_text(item):
    split = function_split(item)
    parts = [(name, bps) for name, bps in split.items() if bps]
    return parts[0][0] if len(parts) == 1 else "; ".join(f"{name} {bps / 100:g}%" for name, bps in parts)


def split_cents(amount, split):
    """Integer cents shared by basis points; the rounding remainder goes to the largest share."""
    parts = {name: amount * bps // 10000 for name, bps in split.items()}
    parts[max(FUNCTIONS, key=lambda name: split[name])] += amount - sum(parts.values())
    return parts


def escalation_class(plan, item):
    if "escalation" in item:
        return item["escalation"]
    return next(category["escalation"] for category in plan["budget"]["categories"] if category["id"] == item["category"])


def route_items(plan, calculated, tier_id, scenario, route):
    """Every line on one route as (definition, entry): the tier's lines that the route carries, then its own."""
    definitions = {item["id"]: item for item in plan["lines"] + plan["route_cost_lines"]}
    entries = [entry for entry in find(calculated, tier_id, scenario)["lines"]
               if entry["routes"] == "all" or route in entry["routes"]]
    entries += find(calculated, tier_id, scenario, route)["route_lines"]
    return [(definitions[entry["id"]], entry) for entry in entries]


def category_budget(plan, calculated, tier_id, scenario, route):
    """Net cash by budget category for each period; Unknown lines are counted beside their category, never added."""
    totals = {}
    for definition, entry in route_items(plan, calculated, tier_id, scenario, route):
        row = totals.setdefault(definition["category"], {"periods": {period: 0 for period in PERIODS},
                                                         "months": [0] * MONTHS, "unknown": 0, "priced": 0})
        if entry["class"] == "unknown":
            row["unknown"] += 1
            continue
        row["priced"] += 1
        for period in PERIODS:
            row["periods"][period] += entry[period]
        row["months"] = [total + value for total, value in zip(row["months"], entry["y1_months"])]
    return [(category, totals[category]) for category in (item["id"] for item in plan["budget"]["categories"])
            if category in totals]


def function_budget(plan, calculated, tier_id, scenario, route):
    totals = {name: {period: 0 for period in PERIODS} for name in FUNCTIONS}
    for definition, entry in route_items(plan, calculated, tier_id, scenario, route):
        if entry["class"] == "unknown":
            continue
        split = function_split(definition)
        for period in PERIODS:
            for name, part in split_cents(entry[period], split).items():
                totals[name][period] += part
    return totals


def funding_plan(plan, calculated, tier_id, scenario, route):
    """Gross funding split into small online gifts and grants or large gifts, as the processing model assumes."""
    share = next(tier["online_gift_share_bps"] for tier in plan["tiers"] if tier["id"] == tier_id)
    gross = find(calculated, tier_id, scenario, route)["gross"]
    periods = {}
    for period in PERIODS:
        total = gross[period]["gross"]
        gifts = rounded(total * share)
        periods[period] = {"gifts": gifts, "grants": total - gifts, "total": total}
    average = plan["processing"]["average_gift_cents"]
    gifts_a_month = -(-periods["ongoing"]["gifts"] // (MONTHS * average))
    return {"share_bps": share, "periods": periods, "gifts_a_month": gifts_a_month}


def cash_flow(calculated, tier_id, scenario, route):
    """Year 1 by month: even income net of fees against the months that costs fall in."""
    net = find(calculated, tier_id, scenario, route)["net"]["b"]
    total = net["y1"]
    money_in = [total * month // MONTHS - total * (month - 1) // MONTHS for month in range(1, MONTHS + 1)]
    positions, position = [], 0
    for incoming, outgoing in zip(money_in, net["y1_months"]):
        position += incoming - outgoing
        positions.append(position)
    low = min(positions + [0])
    return {"in": money_in, "out": list(net["y1_months"]), "positions": positions, "low": low,
            "low_month": positions.index(low) + 1 if low < 0 else None}


def escalated(plan, calculated, tier_id, scenario, route):
    """Years 2 and 3 with raises and inflation, beside today's prices, by escalation class; then the gross."""
    rates = plan["budget"]["escalation_bps"]
    classes = {name: {"y2": 0, "y3": 0, "y2_grown": 0, "y3_grown": 0} for name in ESCALATIONS}
    for definition, entry in route_items(plan, calculated, tier_id, scenario, route):
        if entry["class"] == "unknown":
            continue
        name = escalation_class(plan, definition)
        growth = 10000 + rates[name]
        row = classes[name]
        row["y2"] += entry["y2"]
        row["y3"] += entry["y3"]
        row["y2_grown"] += rounded(entry["y2"] * growth)
        row["y3_grown"] += rounded(entry["y3"] * growth * growth, 10000 * 10000)
    net = {key: sum(row[key] for row in classes.values()) for key in ("y2", "y3", "y2_grown", "y3_grown")}
    route_out = find(calculated, tier_id, scenario, route)
    share = next(tier["online_gift_share_bps"] for tier in plan["tiers"] if tier["id"] == tier_id)
    gross = {key: gross_up(value, route_out["host_fee_bps"], share, plan["processing"])["gross"]
             for key, value in net.items()}
    return {"classes": classes, "net": net, "gross": gross}


def fte_hundredths(people, weekly_hours):
    return rounded(people * weekly_hours * 100, 40)


def fte_text(hundredths):
    return f"{hundredths // 100}.{hundredths % 100:02d}"


def business_measures(plan, calculated, tier_id):
    """The figures a business budget leads with, for one tier on its headline route in the expected scenario."""
    tier = next(item for item in plan["tiers"] if item["id"] == tier_id)
    route, scenario = tier["headline_route"], plan["parameters"]["headline_scenario"]
    item = find(calculated, tier_id, scenario, route)
    net, gross = item["net"], item["gross"]
    functions = function_budget(plan, calculated, tier_id, scenario, route)
    roles = [(line, line["tiers"][tier_id]) for line in plan["lines"]
             if line["formula"] == "role" and tier_id in line["tiers"]]
    role_cost = sum(entry["ongoing"] for entry in find(calculated, tier_id, scenario)["lines"]
                    if lines_formula(plan, entry["id"]) == "role")
    funding = funding_plan(plan, calculated, tier_id, scenario, route)
    flow = cash_flow(calculated, tier_id, scenario, route)
    grown = escalated(plan, calculated, tier_id, scenario, route)
    ongoing = net["b"]["ongoing"]
    cost_of_funds = gross["ongoing"]["host_fee"] + gross["ongoing"]["processing"]
    groups = gross_groups(calculated, tier)
    other_gross = [host_terms(plan, calculated, tier_id, routes)
                   + (find(calculated, tier_id, scenario, routes[0])["gross"]["ongoing"]["gross"],)
                   for routes in groups[1:]]
    return {
        "route": tier["headline_short"], "gross_host": host_terms(plan, calculated, tier_id, groups[0]),
        "other_gross": other_gross, "y1": net["b"]["y1"], "one_time": net["b_one_time"]["y1"],
        "ongoing": ongoing, "burn": rounded(ongoing, MONTHS), "gross": gross["ongoing"]["gross"],
        "gifts_a_month": funding["gifts_a_month"], "grants": funding["periods"]["ongoing"]["grants"],
        "cost_of_funds": cost_of_funds, "cost_of_funds_share": percent_text(cost_of_funds, gross["ongoing"]["gross"]),
        "fte": fte_hundredths(1, sum(spec["people"] * spec["weekly_hours"] for _, spec in roles)),
        "people": sum(spec["people"] for _, spec in roles),
        "role_share": percent_text(role_cost, ongoing), "program_share": percent_text(functions["program"]["ongoing"], ongoing),
        "start_cash": -flow["low"], "low_month": flow["low_month"], "reserve_3": item["reserve"]["3"]["net"],
        "y3_grown": grown["net"]["y3_grown"], "y3_gross_grown": grown["gross"]["y3_grown"],
    }


def lines_formula(plan, line_id):
    return next((line["formula"] for line in plan["lines"] if line["id"] == line_id), None)


def price(cents):
    """A unit price in exact dollars and cents; whole-dollar amounts drop the cents."""
    if cents is None:
        return "Unknown"
    whole, part = divmod(cents, 100)
    return f"${whole:,}" + (f".{part:02d}" if part else "")


def factor_text(bps):
    return f"{bps / 10000:g}"


def times_a_year(each, months):
    count = len(months)
    if count == 1:
        return f"{price(each)} a year"
    return f"{price(each)} each time, {count} times a year = {price(each * count)}"


def range_choice(low, high, scenario):
    chosen = envelope(low, high, scenario)
    return {"lean": "the low end", "stress": "the high end"}.get(scenario, f"the midpoint, {price(chosen)}")


BUNDLED_FORMULAS = {"n01_hosting", "meetup", "eval_study", "gpu_campaign", "device_minutes"}


def is_bundled(line):
    """Lines whose amount is built from several items, each shown under "Inside the bundled lines"."""
    return line["formula"] in BUNDLED_FORMULAS or "components" in line


def build_up(plan, calculated, tier_id, line, spec, scenario):
    """The arithmetic behind one line in one scenario, in words a reader can check."""
    formula = line["formula"]
    shared = calculated["shared_inputs"]
    profile = shared["scenarios"][scenario]
    bps = profile["workload_multiplier_bps"]
    rates = calculated["loaded_hourly_rates_cents"]
    units = calculated["unit_costs"]
    ceiling = profile["hosting_profile"] == "same_scope_ceiling"

    def scaled_text(base, noun):
        if bps == 10000:
            return f"{price(base)} {noun}"
        return f"{price(base)} {noun} × {factor_text(bps)} in {scenario} = {price(scaled(base, bps))}"

    def rate():
        return rates[spec["wage"]][spec["ratio"]]

    if formula == "n01_hosting":
        if ceiling:
            return (f"#20's all-in ceiling, {price(shared['n01_ceiling_monthly_cents'])} a month, replaces the "
                    f"four planned components")
        return (f"#20's four planned components = {price(shared['n01_planned_monthly_cents'])} a month; "
                f"stress uses #20's {price(shared['n01_ceiling_monthly_cents'])} ceiling instead")
    if formula == "n01_extras":
        return "Inside #20's all-in ceiling, so nothing is added" if ceiling else line["unknown_reason"]
    if formula == "fixed_monthly":
        quantity = spec["quantity"]
        if "components" in line:
            unit = components_total(line)
            parts = " + ".join(price(item["unit_cents"] * item["quantity"]) for item in line["components"])
            each = f"{parts} = {price(unit)}"
            if quantity != 1:
                each = f"{quantity} × {price(unit)} = {price(unit * quantity)}"
            return each + " a month"
        unit = spec["unit_cents"]
        return (f"{price(unit)} a month" if quantity == 1 else
                f"{quantity} × {price(unit)} = {price(unit * quantity)} a month")
    if formula == "fixed_annual":
        unit, quantity = spec["unit_cents"], spec["quantity"]
        each = unit * quantity
        prefix = "" if quantity == 1 else f"{quantity} × {price(unit)} = "
        if len(spec["months"]) == 1:
            return prefix + f"{price(each)} a year"
        return prefix + times_a_year(each, spec["months"])
    if formula == "fixed_one_time":
        unit, quantity = spec["unit_cents"], spec["quantity"]
        prefix = "" if quantity == 1 else f"{quantity} × {price(unit)} = "
        return prefix + f"{price(unit * quantity)} once"
    if formula == "biennial_renewal":
        term = spec["unit_cents"] * spec["quantity"]
        years = [index // MONTHS + 1 for index in renewal_months(spec)]
        paid = ("in none of Years 1 to 3" if not years else
                f"in Year {years[0]}" if len(years) == 1 else
                "in Years " + " and ".join(str(year) for year in years))
        return f"{price(term)} for a two-year term, paid {paid}; ongoing shows {price(rounded(term, 2))} a year"
    if formula == "bundle_one_time":
        return f"{len(line['components'])} items totalling {price(components_total(line))}, once"
    if formula == "envelope_monthly":
        low, high = spec["low_cents"], spec["high_cents"]
        return f"{price(low)} to {price(high)} a month; {scenario} uses {range_choice(low, high, scenario)}"
    if formula == "meetup":
        airfare = plan["rates"]["airfare_round_trip_cents"]
        people = spec["attendees"]
        low, high = spec["group_low_cents"], spec["group_high_cents"]
        group = envelope(low, high, scenario)
        return (f"{people} attendees × {price(airfare)} airfare = {price(people * airfare)}, plus group costs of "
                f"{price(low)} to {price(high)} ({scenario} uses {range_choice(low, high, scenario)}) = "
                f"{price(people * airfare + group)}")
    if formula in {"eval_study", "gpu_campaign"}:
        base = units["eval_49_study_cents" if formula == "eval_study" else "gpu_61_campaign_cents"]
        noun = "a study" if formula == "eval_study" else "a campaign"
        each = scaled(base, bps)
        count = len(spec["months"])
        if count == 1:
            return f"{scaled_text(base, noun)}, once a year"
        return f"{scaled_text(base, noun)}; {count} a year = {price(each * count)}"
    if formula == "device_minutes":
        physical, emulator = spec["physical_minutes"], spec["emulator_minutes"]
        base = physical * units["physical_minute_cents"] + emulator * units["emulator_minute_cents"]
        return (f"{physical:,} physical min × {price(units['physical_minute_cents'])} + {emulator:,} emulator "
                f"min × {price(units['emulator_minute_cents'])} = {scaled_text(base, 'a month')}")
    if formula == "role":
        monthly = rounded(rate() * spec["people"] * spec["weekly_hours"] * 52, MONTHS)
        return (f"{spec['people']} × {spec['weekly_hours']} h a week × 52 weeks ÷ 12 months × "
                f"{price(rate())} an hour = {price(monthly)} a month")
    if formula == "labor_monthly":
        return f"{spec['hours_per_month']} h × {price(rate())} an hour = {price(rate() * spec['hours_per_month'])} a month"
    if formula == "labor_annual":
        each = rate() * spec["hours"]
        return f"{spec['hours']} h × {price(rate())} an hour = " + times_a_year(each, spec["months"])
    if formula == "labor_one_time":
        return f"{spec['hours']} h × {price(rate())} an hour = {price(rate() * spec['hours'])}, once"
    if formula == "stipends":
        shares = " and ".join(f"{item['share_bps'] / 100:g}% in month {item['month']}"
                              for item in spec["installments"])
        return (f"{spec['count']} × {price(spec['amount_cents'])} = {price(spec['count'] * spec['amount_cents'])} "
                f"a year, paid {shares}")
    if formula == "payroll":
        peak = role_people(plan, tier_id)(2, 1)
        return (f"{price(spec['base_cents'])} a month + {price(spec['per_person_cents'])} for each paid person "
                f"that month; at {peak} {'person' if peak == 1 else 'people'}, "
                f"{price(spec['base_cents'] + spec['per_person_cents'] * peak)} a month")
    if formula == "known_zero":
        return "No cash cost"
    return line["unknown_reason"]


def route_build_up(plan, calculated, entry, route_result):
    """Arithmetic for the own-nonprofit lines whose amounts follow each route's receipts."""
    irs = route_result["irs"]
    if entry["id"] == "n09_federal_application_fee":
        form = irs["federal_application_form"]
        text_value = f"Form {form} fee, {price(irs['federal_application_fee_cents'])}"
        if form != "1023-EZ":
            text_value += "; the cheaper 1023-EZ needs receipts at or under USD 50,000 in each year"
        else:
            text_value += ("; assumes the other 1023-EZ gates clear (assets and the eligibility worksheet are "
                           "Unknown), and Form 1023 would cost USD 325 more")
        return text_value
    if entry["id"] == "n09_irs_return_preparation":
        preparation = plan["irs"]["return_preparation"]
        hourly = calculated["loaded_hourly_rates_cents"][preparation["wage"]][preparation["ratio"]]
        form = irs["annual_return_forms"]["ongoing"]
        hours = preparation["hours_by_form"][form]
        if not hours:
            return f"Form {form}: an e-notice we file ourselves, no cost"
        condition = ""
        if form == "990-EZ":
            full = preparation["hours_by_form"]["990"]
            condition = (f" (990-EZ also needs year-end assets under USD 500,000, which are Unknown; "
                         f"Form 990 would take {full} h)")
        return f"Form {form}: {hours} h × {price(hourly)} an hour = {price(hours * hourly)} a year{condition}"
    brackets = plan["ohio_charitable_registration"]["brackets"]
    parts = []
    for bracket in brackets:
        limit = bracket["contributions_below_cents"]
        parts.append((f"under {usd(limit)}" if limit is not None else "above that") + f" {price(bracket['fee_cents'])}")
    return ("Fee follows the prior year's contributions (" + "; ".join(parts) + f"): {price(entry['ongoing'])} "
            "a year at this tier")


def bundle_rows(plan, calculated, tier_id, scenario):
    """Component rows for every bundled line in a tier: N01 hosting, itemized purchases, meetups and compute."""
    shared = calculated["shared_inputs"]
    units = calculated["unit_costs"]
    labels = {"vms": "Virtual machines", "databases": "Managed databases", "backups": "Backups",
              "exports": "Data exports"}
    rows = []
    for line in plan["lines"]:
        if tier_id not in line["tiers"]:
            continue
        spec = line["tiers"][tier_id]
        formula, title = line["formula"], line["title"]
        if formula == "n01_hosting":
            for key, value in shared["n01_components_monthly_cents"].items():
                rows.append([title, labels.get(key, key), price(value), "1 a month", price(value)])
            rows.append([title, "**Planned total a month**", "", "", f"**{price(shared['n01_planned_monthly_cents'])}**"])
            rows.append([title, "Stress: #20's all-in ceiling replaces the four", price(shared["n01_ceiling_monthly_cents"]),
                         "1 a month", price(shared["n01_ceiling_monthly_cents"])])
        elif "components" in line:
            for item in line["components"]:
                rows.append([title, item["label"], price(item["unit_cents"]), str(item["quantity"]),
                             price(item["unit_cents"] * item["quantity"])])
            cadence = " a month" if formula == "fixed_monthly" else ""
            rows.append([title, "**Total" + cadence + "**", "", "", f"**{price(components_total(line))}**"])
        elif formula == "meetup":
            airfare = plan["rates"]["airfare_round_trip_cents"]
            people = spec["attendees"]
            low, high = spec["group_low_cents"], spec["group_high_cents"]
            group = envelope(low, high, scenario)
            rows.append([title, "Round-trip airfare, average fare", price(airfare), f"{people} attendees",
                         price(airfare * people)])
            rows.append([title, f"Lodging and meals: GSA FY2027 standard per diem for three nights (low) to a "
                                f"planning scenario of four nights at the top GSA meals rate (high), not a confirmed cost "
                                f"({price(low)} to {price(high)}; {scenario} uses {range_choice(low, high, scenario)})",
                         price(group), "1 group", price(group)])
            rows.append([title, "**Total per meetup**", "", "", f"**{price(airfare * people + group)}**"])
        elif formula == "eval_study":
            evaluation = plan["compute"]["eval_49"]
            for point in evaluation["rate_points"]:
                label = ("Mid" if point["id"].endswith("mid") else "High") + " rate point"
                per_attempt = (evaluation["input_tokens_per_attempt"] * point["input_cents_per_million_tokens"] +
                               evaluation["output_tokens_per_attempt"] * point["output_cents_per_million_tokens"])
                dollars = format((Decimal(per_attempt) / Decimal(100_000_000)).normalize(), "f")
                rows.append([title, f"{label}, one attempt: {evaluation['input_tokens_per_attempt']:,} input tokens "
                                    f"at {price(point['input_cents_per_million_tokens'])} per million + "
                                    f"{evaluation['output_tokens_per_attempt']:,} output tokens at "
                                    f"{price(point['output_cents_per_million_tokens'])} per million",
                             f"${dollars}", f"{evaluation['attempts_per_route']} attempts",
                             price(units["eval_49_per_rate_point_cents"][point["id"]])])
            rows.append([title, "**Total per study, before the scenario multiplier**", "", "",
                         f"**{price(units['eval_49_study_cents'])}**"])
        elif formula == "gpu_campaign":
            gpu = plan["compute"]["gpu_61"]
            for part in gpu["gpu_hour_parts"]:
                rows.append([title, f"A100-80GB GPU hours: {part['label']}", price(gpu["gpu_hour_cents"]),
                             f"{part['gpu_hours']} h", price(part["gpu_hours"] * gpu["gpu_hour_cents"])])
            storage = gpu["storage_gb"] * gpu["storage_gb_month_cents"] * gpu["storage_months"]
            rows.append([title, "Storage, per GB-month", price(gpu["storage_gb_month_cents"]),
                         f"{gpu['storage_gb']} GB × {gpu['storage_months']} month", price(storage)])
            rows.append([title, "**Total per campaign, before the scenario multiplier**", "", "",
                         f"**{price(units['gpu_61_campaign_cents'])}**"])
        elif formula == "device_minutes":
            physical = spec["physical_minutes"] * units["physical_minute_cents"]
            emulator = spec["emulator_minutes"] * units["emulator_minute_cents"]
            rows.append([title, "Physical device minutes", price(units["physical_minute_cents"]),
                         f"{spec['physical_minutes']:,} a month", price(physical)])
            rows.append([title, "Emulator minutes", price(units["emulator_minute_cents"]),
                         f"{spec['emulator_minutes']:,} a month", price(emulator)])
            rows.append([title, "**Total a month, before the scenario multiplier**", "", "",
                         f"**{price(physical + emulator)}**"])
    return rows


def line_csv_text(plan, calculated):
    """Every line item for every tier and scenario, by month and year, in integer cents."""
    lines_by_id = {line["id"]: line for line in plan["lines"]}
    route_defs = {line["id"]: line for line in plan["route_cost_lines"]}
    buffer = io.StringIO()
    writer = csv.writer(buffer, lineterminator="\n")
    writer.writerow(LINE_CSV_COLUMNS)

    def amounts(entry):
        values = entry["y1_months"] + [entry["y1"], entry["y2"], entry["y3"], entry["ongoing"]]
        return ["" if value is None else value for value in values]

    for tier_out in calculated["tiers"]:
        tier_id = tier_out["tier"]
        for scenario_out in tier_out["scenarios"]:
            scenario = scenario_out["scenario"]
            for entry in scenario_out["lines"]:
                line = lines_by_id[entry["id"]]
                spec = line["tiers"][tier_id]
                routes = "all" if entry["routes"] == "all" else ";".join(entry["routes"])
                writer.writerow([tier_id, scenario, line["id"], line["title"], ";".join(entry["need_ids"]), routes,
                                 entry["kind"], entry["class"], line["category"], function_text(line), timing(line, spec),
                                 build_up(plan, calculated, tier_id, line, spec, scenario)]
                                + amounts(entry) + [";".join(line["source_refs"])])
            for route_out in scenario_out["routes"]:
                for entry in route_out["route_lines"]:
                    definition = route_defs[entry["id"]]
                    writer.writerow([tier_id, scenario, entry["id"], definition["title"], ";".join(entry["need_ids"]),
                                     route_out["route"], entry["kind"], entry["class"], definition["category"],
                                     function_text(definition),
                                     route_timing(plan, entry), route_build_up(plan, calculated, entry, route_out)]
                                    + amounts(entry) + [";".join(definition["source_refs"])])
    return buffer.getvalue()


def route_timing(plan, entry):
    return ("One time, Year 1 month " + str(plan["irs"]["federal_application_month"])
            if entry["kind"] == "one_time" else f"Yearly from Year 2, month {plan['irs']['return_filing_month']}")


# ---------------------------------------------------------------- documentation

def usd(cents):
    return "Unknown" if cents is None else f"${rounded(cents, 100):,}"


def cell(value):
    return str(value).replace("|", "\\|").replace("\n", " ")


def table(header, rows, align=None):
    align = align or ["---"] * len(header)
    lines = ["| " + " | ".join(header) + " |", "| " + " | ".join(align) + " |"]
    lines += ["| " + " | ".join(cell(value) for value in row) + " |" for row in rows]
    return "\n".join(lines)


def months_text(months):
    return ", ".join(str(month) for month in months[:-1]) + (" and " if len(months) > 1 else "") + str(months[-1])


def timing(line, spec):
    formula = line["formula"]
    suffix = " (usage)" if formula in USAGE_FORMULAS else " (range)" if formula in ENVELOPE_FORMULAS else ""
    if formula in MONTHLY_FORMULAS:
        return f"Monthly from month {spec['start_month']}{suffix}"
    if formula == "payroll":
        return "Monthly while paid roles are active"
    if formula in {"fixed_annual", "labor_annual", "eval_study", "gpu_campaign"}:
        years = spec.get("years", [1, 2, 3])
        count = len(spec["months"])
        if count == MONTHS:
            text_value = "Every month"
        elif count == 1:
            text_value = f"Yearly, month {spec['months'][0]}"
        else:
            label = "Twice a year" if count == 2 else f"{count} times a year"
            text_value = f"{label}, months {months_text(spec['months'])}"
        if years != [1, 2, 3]:
            text_value += f", from Year {years[0]}"
        return text_value + suffix
    if formula == "meetup":
        return f"Yearly, month {spec['month']}{suffix}"
    if formula == "stipends":
        return "Yearly, months " + months_text([item["month"] for item in spec["installments"]])
    if formula in ONE_TIME_FORMULAS:
        return f"One time, Year {spec['year']} month {spec['month']}"
    if formula == "biennial_renewal":
        year, month = first_renewal(spec)
        due = f"next in Year {year} month {month}" if year <= len(YEARS) else "none due in Years 1 to 3"
        return f"Every two years; {due}, if month 1 is {month_one_text(spec)}"
    if formula == "known_zero":
        return "No cash cost"
    return "Unpriced"


def basis_text(line, line_class_name):
    labels = {"repository_estimate": "repository estimate", "published_price": "published price",
              "published_benchmark": "published benchmark", "unknown": "Unknown"}
    if line_class_name == "unknown":
        return "Unknown"
    if line["price_basis"] == "unknown":
        return "(a) inside the stress ceiling"
    quantity = "" if line["quantity_basis"] == "structural" else ", assumed quantity"
    return f"({line_class_name}) {labels[line['price_basis']]}{quantity}"


def routes_text(routes, labels):
    return "All" if routes == "all" else ", ".join(labels[route] for route in routes)


def gross_labels(plan):
    return {route["id"]: route.get("gross_label", route["short_label"]) for route in plan["routes"]}


def route_figures(calculated, tier_id, route, key):
    return json.dumps([find(calculated, tier_id, scenario, route)[key] for scenario in SCENARIOS], sort_keys=True)


def require_shared_net(calculated, tier):
    # A headline label such as "any fiscal host" is true only while every route it names has the same net.
    nets = {route_figures(calculated, tier["id"], route, "net") for route in tier["net_routes"]}
    require(len(nets) == 1, f"{tier['id']}: the routes in net_routes no longer share one net; revise the headline label")


def require_shared_gross(calculated, tier_id, routes):
    # One gross label may name several routes only while each needs the same gross, fees and all.
    grosses = {route_figures(calculated, tier_id, route, "gross") for route in routes}
    require(len(grosses) == 1, f"{tier_id}: {', '.join(routes)} no longer need the same gross; label them apart")


def gross_groups(calculated, tier):
    """The tier's net routes grouped by host fee, the headline route's group first.

    The net is the same on every route a headline label names; the gross isn't, because hosts charge different
    fees. So gross figures name the routes they hold for, and each group must need one gross.
    """
    require_shared_net(calculated, tier)
    by_fee = {}
    for route in tier["net_routes"]:
        by_fee.setdefault(find(calculated, tier["id"], "expected", route)["host_fee_bps"], []).append(route)
    groups = sorted(by_fee.values(), key=lambda routes: tier["headline_route"] not in routes)
    for routes in groups:
        require_shared_gross(calculated, tier["id"], routes)
    return groups


def routes_named(plan, routes):
    labels = {route["id"]: route["short_label"] for route in plan["routes"]}
    names = [labels[route] for route in routes]
    return names[0] if len(names) == 1 else ", ".join(names[:-1]) + " or " + names[-1]


def host_terms(plan, calculated, tier_id, routes):
    """The routes a gross figure holds for and the host fee they share, in bps: ("OSC or SFC", 1000)."""
    return routes_named(plan, routes), find(calculated, tier_id, "expected", routes[0])["host_fee_bps"]


def fee_text(bps):
    return f"{bps / 100:g}%"


def fee_words(bps):
    return f"{fee_text(bps)} host fee" if bps else "no host fee"


def summary_block(plan, calculated):
    labels = gross_labels(plan)
    scenario = plan["parameters"]["headline_scenario"]
    rows = []
    for tier in plan["tiers"]:
        headline = find(calculated, tier["id"], scenario, tier["headline_route"])
        require_shared_net(calculated, tier)
        gross = " · ".join(f"{labels[route]} {usd(find(calculated, tier['id'], scenario, route)['gross']['y1']['gross'])}"
                           for route in ROUTES)
        rows.append([f"**{tier['title']}**", tier["covers"],
                     f"{usd(headline['net']['b']['y1'])} ({tier['headline_short']})",
                     usd(headline["net"]["b"]["ongoing"]), gross, tier["biggest_unknowns"]])
    return table(["Tier", "What it covers", "Year 1 cash (net)", "Ongoing yearly cost",
                  "Gross funding needed in Year 1, by route", "Biggest unknowns"], rows,
                 ["---", "---", "---:", "---:", "---", "---"])


def tier_block(plan, calculated, tier_id):
    lines_by_id = {line["id"]: line for line in plan["lines"]}
    route_defs = {line["id"]: line for line in plan["route_cost_lines"]}
    labels = {route["id"]: route["short_label"] for route in plan["routes"]}
    tier = next(item for item in plan["tiers"] if item["id"] == tier_id)
    scenario = plan["parameters"]["headline_scenario"]
    headline_route = tier["headline_route"]
    expected = find(calculated, tier_id, scenario)
    headline = find(calculated, tier_id, scenario, headline_route)
    route_name = tier["headline_label"]
    money_labels = gross_labels(plan)
    out = []

    other_scenarios = {name: {entry["id"]: entry for entry in find(calculated, tier_id, name)["lines"]}
                       for name in SCENARIOS if name != scenario}
    rows = []
    for entry in expected["lines"]:
        line = lines_by_id[entry["id"]]
        spec = line["tiers"][tier_id]
        how = build_up(plan, calculated, tier_id, line, spec, scenario)
        if is_bundled(line):
            how += " (itemized below)"
        others = {name: values[entry["id"]]["y1"] for name, values in other_scenarios.items()}
        if any(value != entry["y1"] for value in others.values()):
            how += " (Year 1: " + ", ".join(f"{name} {usd(value)}" for name, value in others.items()) + ")"
        rows.append([line["title"], ", ".join(entry["need_ids"]), how, timing(line, spec),
                     usd(entry["y1"]), usd(entry["y2"]), usd(entry["y3"]), usd(entry["ongoing"]),
                     basis_text(line, entry["class"]), routes_text(entry["routes"], labels)])
    own = find(calculated, tier_id, scenario, "independent_oh")
    for entry in own["route_lines"]:
        definition = route_defs[entry["id"]]
        basis = {"n09_federal_application_fee": "published fee; form follows receipts",
                 "n09_irs_return_preparation": "published benchmark; form follows receipts",
                 "n09_ohio_charitable_registration": "published fee; bracket follows receipts"}[entry["id"]]
        rows.append([definition["title"] + " (Ohio values shown)", ", ".join(entry["need_ids"]),
                     route_build_up(plan, calculated, entry, own), route_timing(plan, entry),
                     usd(entry["y1"]), usd(entry["y2"]), usd(entry["y3"]), usd(entry["ongoing"]),
                     f"({entry['class']}) {basis}", routes_text(definition["routes"], labels)])
    out.append("#### Cost lines\n")
    out.append("Expected scenario, whole US dollars (the JSON and the line-item CSV keep exact cents). "
               "\"How it's built\" shows the arithmetic, with Year 1 under lean and stress where they differ. "
               "The Routes column says which legal routes carry a line.\n")
    out.append(table(["Line", "Need", "How it's built", "When", "Year 1", "Year 2", "Year 3", "Ongoing/yr", "Basis",
                      "Routes"],
                     rows, ["---", "---", "---", "---", "---:", "---:", "---:", "---:", "---", "---"]))
    bundles = bundle_rows(plan, calculated, tier_id, scenario)
    if bundles:
        out.append("\n#### Inside the bundled lines\n\nEach bundled line above, item by item, in the expected "
                   "scenario. Usage lines show the base amount; lean halves it and stress doubles it.\n")
        out.append(table(["Line", "Item", "Unit price", "Quantity", "Amount"], bundles,
                         ["---", "---", "---:", "---", "---:"]))

    net = headline["net"]
    month_header = ["Net cash, " + labels[headline_route]] + [f"M{month}" for month in range(1, MONTHS + 1)] + ["Year 1"]
    one_time_months = [sum(entry["y1_months"][i] for entry in expected["lines"]
                           if entry["class"] in {"a", "b"} and entry["kind"] == "one_time" and
                           (entry["routes"] == "all" or headline_route in entry["routes"]))
                       for i in range(MONTHS)]
    for entry in headline["route_lines"]:
        if entry["kind"] == "one_time":
            one_time_months = [a + b for a, b in zip(one_time_months, entry["y1_months"])]
    recurring_months = [total - once for total, once in zip(net["b"]["y1_months"], one_time_months)]
    item_rows, item_totals = [], [0] * MONTHS
    priced = [entry for entry in expected["lines"]
              if entry["class"] in {"a", "b"} and (entry["routes"] == "all" or headline_route in entry["routes"])]
    for entry in priced + list(headline["route_lines"]):
        item_totals = [total + value for total, value in zip(item_totals, entry["y1_months"])]
        if entry["y1"]:
            title = (lines_by_id[entry["id"]] if entry["id"] in lines_by_id else route_defs[entry["id"]])["title"]
            item_rows.append([title] + [usd(value) if value else "" for value in entry["y1_months"]]
                             + [usd(entry["y1"])])
    require(item_totals == net["b"]["y1_months"], f"{tier_id}: line items don't add up to the monthly net")
    month_rows = item_rows + [
        ["Recurring (b)"] + [usd(value) for value in recurring_months] + [usd(sum(recurring_months))],
        ["One-time (b)"] + [usd(value) for value in one_time_months] + [usd(sum(one_time_months))],
        ["**Total (b)**"] + [usd(value) for value in net["b"]["y1_months"]] + [usd(net["b"]["y1"])],
        ["Of which (a)"] + [usd(value) for value in net["a"]["y1_months"]] + [usd(net["a"]["y1"])],
    ]
    out.append(f"\n#### Year 1 by month\n\nExpected scenario under {route_name}: every line item with Year 1 "
               "cash on this route, then the totals. Blank cells are months with no payment. Cells are rounded to "
               "whole dollars; totals use exact cents. Unknown lines are listed under (c).\n")
    out.append(table(month_header, month_rows, ["---"] + ["---:"] * (MONTHS + 1)))

    scenario_rows = []
    for name in SCENARIOS:
        item = find(calculated, tier_id, name, headline_route)["net"]
        scenario_rows.append([name.capitalize(), usd(item["a"]["y1"]), usd(item["b"]["y1"]),
                              usd(item["b_one_time"]["y1"]), usd(item["b"]["y2"]), usd(item["b"]["y3"]),
                              usd(item["b"]["ongoing"])])
    out.append(f"\n#### Totals (a), (b) and (c)\n\nNet cash under {route_name}. (a) is lines with a real price "
               "or existing estimate; (b) adds planning assumptions.\n")
    out.append(table(["Scenario", "(a) Year 1", "(b) Year 1", "of which one-time", "(b) Year 2", "(b) Year 3",
                      "(b) Ongoing/yr"], scenario_rows, ["---"] + ["---:"] * 6))
    unknown_titles = []
    for entry in expected["lines"]:
        if any(entry["id"] in route["unknown_line_ids"] for route in expected["routes"]):
            line = lines_by_id[entry["id"]]
            where = "" if entry["routes"] == "all" else f" ({routes_text(entry['routes'], labels)} only)"
            unknown_titles.append(line["title"] + where)
    out.append("\n**(c) Unknown, never counted as zero:** " + "; ".join(unknown_titles) + ".")
    out.append(business_sections(plan, calculated, tier_id))

    gross_rows = []
    for route in ROUTES:
        item = find(calculated, tier_id, scenario, route)
        gross = item["gross"]
        gross_rows.append([money_labels[route], usd(item["net"]["b"]["y1"]), usd(gross["y1"]["host_fee"]),
                           usd(gross["y1"]["processing"]), f"**{usd(gross['y1']['gross'])}**",
                           usd(gross["y2"]["gross"]), usd(gross["y3"]["gross"]), usd(gross["ongoing"]["gross"]),
                           str(len(item["unknown_line_ids"]))])
    out.append("\n#### Gross funding needed by route\n\nExpected scenario. Gross is the smallest amount "
               "that still covers net cash (b) after the host fee and payment processing. It excludes "
               "Unknown lines, so it is a floor.\n")
    out.append(table(["Route", "Net Year 1 (b)", "Host fee", "Processing", "Gross Year 1", "Gross Year 2",
                      "Gross Year 3", "Gross ongoing/yr", "Unknown lines"], gross_rows,
                     ["---"] + ["---:"] * 8))

    irs_rows = []
    for route in INDEPENDENT_ROUTES:
        irs = find(calculated, tier_id, scenario, route)["irs"]
        gross = find(calculated, tier_id, scenario, route)["gross"]
        forms = irs["annual_return_forms"]
        irs_rows.append([labels[route], f"Form {irs['federal_application_form']} "
                         f"({usd(irs['federal_application_fee_cents'])})",
                         " / ".join(usd(gross[p]["gross"]) for p in ("y1", "y2", "y3")),
                         forms["y1"], forms["y2"], forms["y3"], forms["ongoing"]])
    out.append("\n#### IRS thresholds\n\nThese bind only if we form our own nonprofit; under a host, the host "
               "files and our receipts count toward its totals.\n")
    out.append(table(["Route", "Exemption application", "Gross receipts Y1 / Y2 / Y3",
                      "Return for Y1", "Return for Y2", "Return for Y3", "Ongoing return"], irs_rows))
    out.append("\nForms are chosen from receipts alone, so the cheaper ones are assumptions. Form 1023-EZ also "
               "needs assets of USD 250,000 or less and a clean eligibility worksheet, and Form 990-EZ needs "
               "year-end assets under USD 500,000. Assets and the worksheet are Unknown: Form 1023 would cost "
               "USD 325 more, and a full Form 990 takes longer to prepare.")
    flags = find(calculated, tier_id, scenario, headline_route)["irs_thresholds"]
    crossed = []
    if flags["over_1023_ez_receipts_limit_in_any_year"]:
        crossed.append("the Form 1023-EZ USD 50,000 receipts limit")
    if flags["at_or_over_990_receipts_threshold_in_any_year"]:
        crossed.append("the USD 200,000 line that requires the full Form 990")
    out.append("\nIf the headline route's gross were our own nonprofit's receipts, they would cross "
               + (" and ".join(crossed) if crossed else "neither the 1023-EZ limit nor the Form 990 line") + ".")

    role_rows = []
    rates = calculated["loaded_hourly_rates_cents"]
    wages = {wage["id"]: wage for wage in plan["rates"]["wages"]}
    hours_total = y1_total = ongoing_total = 0
    for entry in expected["lines"]:
        line = lines_by_id[entry["id"]]
        spec = line["tiers"][tier_id]
        if line["formula"] == "role":
            wage = wages[spec["wage"]]
            fte = fte_hundredths(spec["people"], spec["weekly_hours"])
            hours_total += spec["people"] * spec["weekly_hours"]
            role_rows.append([line["title"], ", ".join(line["need_ids"]),
                              f"{spec['people']} × {spec['weekly_hours']} h/week from month {spec['start_month']}",
                              fte_text(fte), f"{wage['occupation']}: ${wage['median_hourly_cents'] / 100:,.2f}",
                              spec["ratio"].replace("_", "-"),
                              f"${rates[spec['wage']][spec['ratio']] / 100:,.2f}", usd(entry["y1"]),
                              usd(entry["ongoing"])])
        elif line["formula"] == "stipends":
            role_rows.append([line["title"], ", ".join(line["need_ids"]),
                              f"{spec['count']} stipends a year", "", f"GSoC medium base ${spec['amount_cents'] / 100:,.0f}",
                              "not wages", "fixed amount", usd(entry["y1"]), usd(entry["ongoing"])])
        else:
            continue
        y1_total += entry["y1"]
        ongoing_total += entry["ongoing"]
    if role_rows:
        role_rows.append(["**Total**", "", "", f"**{fte_text(fte_hundredths(1, hours_total))}**", "", "", "", f"**{usd(y1_total)}**",
                          f"**{usd(ongoing_total)}**"])
        out.append("\n#### Paid roles\n\nRoles only: every role is unfilled, with no names and no commitments. "
                   "The loaded rate is the BLS median wage times the BLS employer-cost ratio for the schedule.\n")
        out.append(table(["Role", "Need", "Hours", "FTE", "Median wage (BLS, May 2025)", "Cost ratio",
                          "Loaded rate", "Year 1", "Ongoing/yr"], role_rows,
                         ["---", "---", "---", "---:", "---", "---", "---:", "---:", "---:"]))

    option_rows = []
    for route in ROUTES:
        item = find(calculated, tier_id, scenario, route)
        cells = [money_labels[route]]
        for bps in plan["parameters"]["contingency_options_bps"]:
            option = item["contingency"][str(bps)]["y1"]
            extra_gross = option["gross_with_base"] - item["gross"]["y1"]["gross"]
            cells.append(f"{usd(option['net'])} ({usd(extra_gross)} gross)")
        for months in plan["parameters"]["reserve_options_months"]:
            option = item["reserve"][str(months)]
            cells.append(f"{usd(option['net'])} ({usd(option['gross_to_raise'])} gross)")
        option_rows.append(cells)
    header = (["Route"] + [f"{bps / 100:g}% contingency, Year 1" for bps in plan["parameters"]["contingency_options_bps"]]
              + [f"{months}-month reserve, cash on hand" for months in plan["parameters"]["reserve_options_months"]])
    out.append("\n#### Reserve and contingency options\n\nChoices for the team, not adopted. Each cell shows the "
               "amount and, in brackets, the extra gross funding needed to raise it on that route. Contingency is "
               "an allowance on (b), excluding the N01 ceiling in stress. A reserve is a cash stock built once from "
               "ongoing recurring cost; it is never added to the monthly or yearly totals.\n")
    out.append(table(header, option_rows, ["---"] + ["---:"] * (len(header) - 1)))

    for role, title, note in (("cash", "Candidate funding sources",
                               "Candidates from `data/opportunities.json`, not income."),
                              ("could_lower", "Could lower cash needs if awarded",
                               "Credits, waivers, donated tools and services. Never subtracted from any total.")):
        rows = []
        for candidate in calculated["funding_candidates"]:
            if candidate["role"] != role or tier_id not in candidate["tiers"]:
                continue
            gates = next(item["route_and_gates"] for item in plan["funding_candidates"]
                         if item["opportunity_id"] == candidate["opportunity_id"])
            rows.append([f"{candidate['program_name']} — {candidate['provider']}", candidate["support_type"],
                         candidate["currency"] or "not stated", ", ".join(candidate["need_ids"]),
                         routes_text(candidate["routes"], labels), gates])
        if rows:
            out.append(f"\n#### {title}\n\n{note}\n")
            out.append(table(["Source", "Type", "Currency", "Need", "Routes", "Route and gates"], rows))
    return "\n".join(out)


def signed_usd(cents):
    return f"−{usd(-cents)}" if cents < 0 else usd(cents)


def business_sections(plan, calculated, tier_id):
    """A tier's operating budget, functions, funding plan, cash flow and escalation, on its headline route."""
    tier = next(item for item in plan["tiers"] if item["id"] == tier_id)
    route, scenario = tier["headline_route"], plan["parameters"]["headline_scenario"]
    budget = plan["budget"]
    category_labels = {item["id"]: item["label"] for item in budget["categories"]}
    function_labels = {item["id"]: item["label"] for item in budget["functions"]}
    item = find(calculated, tier_id, scenario, route)
    net, gross = item["net"]["b"], item["gross"]
    where = f"Expected scenario under {tier['headline_label']}"
    # The net holds for every route the label names; fees and gross hold only for the routes they name.
    groups = gross_groups(calculated, tier)
    names, bps = host_terms(plan, calculated, tier_id, groups[0])
    hosted = route in HOST_ROUTES
    on = f", {names}" if hosted else ""
    others = []
    for routes in groups[1:]:
        other_names, other_bps = host_terms(plan, calculated, tier_id, routes)
        others.append({"label": f"{other_names} ({fee_text(other_bps)})", "words": f"{other_names} ({fee_words(other_bps)})",
                       "route": routes[0], "gross": find(calculated, tier_id, scenario, routes[0])["gross"]})
    fees_note = ""
    if hosted:
        fees_note = (f" Fees and gross depend on the host, so those rows name it: {names} ({fee_words(bps)})"
                     + "".join(f", then {other['words']}" for other in others) + ".")
    out = []

    rows, unknown_total = [], 0
    categories = category_budget(plan, calculated, tier_id, scenario, route)
    for period in PERIODS:
        require(sum(row["periods"][period] for _, row in categories) == net[period],
                f"{tier_id}: categories don't add up to the net")
    for category, row in categories:
        unknown_total += row["unknown"]
        if not row["priced"]:
            rows.append([category_labels[category]] + ["Unknown"] * len(PERIODS) + ["—", str(row["unknown"])])
            continue
        rows.append([category_labels[category]] + [usd(row["periods"][period]) for period in PERIODS]
                    + [percent_text(row["periods"]["ongoing"], net["ongoing"]), str(row["unknown"] or "")])
    rows.append(["**Operating cost (net)**"] + [f"**{usd(net[period])}**" for period in PERIODS]
                + ["100.0%", str(unknown_total or "")])
    rows.append([f"Host fee{on}" + (f" ({fee_text(bps)})" if hosted else "")]
                + [usd(gross[period]["host_fee"]) for period in PERIODS] + ["", ""])
    rows.append([f"Card processing{on}"] + [usd(gross[period]["processing"]) for period in PERIODS] + ["", ""])
    rows.append([f"**Funding to raise (gross){on}**"] + [f"**{usd(gross[period]['gross'])}**" for period in PERIODS]
                + ["", ""])
    for other in others:
        rows.append([f"Funding to raise (gross), {other['label']}"]
                    + [usd(other["gross"][period]["gross"]) for period in PERIODS] + ["", ""])
    out.append(f"\n#### Operating budget by category\n\n{where}. Every line item above sits in one category. "
               f"Unknown lines are counted beside their category, never added.{fees_note}\n")
    out.append(table(["Category", "Year 1", "Year 2", "Year 3", "Full year", "Share of full year", "Unknown lines"],
                     rows, ["---", "---:", "---:", "---:", "---:", "---:", "---:"]))

    functions = function_budget(plan, calculated, tier_id, scenario, route)
    fees = {period: gross[period]["host_fee"] + gross[period]["processing"] for period in PERIODS}
    rows = [[function_labels[name], usd(functions[name]["y1"]), usd(functions[name]["ongoing"]),
             percent_text(functions[name]["ongoing"], net["ongoing"])] for name in FUNCTIONS]
    rows.append(["**Operating cost (net)**", f"**{usd(net['y1'])}**", f"**{usd(net['ongoing'])}**", "100.0%"])
    rows.append([f"Host fee and card processing, on top{on}" + (f" ({fee_text(bps)})" if hosted else ""),
                 usd(fees["y1"]), usd(fees["ongoing"]), percent_text(fees["ongoing"], gross["ongoing"]["gross"]) + " of gross"])
    for other in others:
        other_fees = {period: other["gross"][period]["host_fee"] + other["gross"][period]["processing"]
                      for period in ("y1", "ongoing")}
        rows.append([f"The same at {other['label']}, instead", usd(other_fees["y1"]), usd(other_fees["ongoing"]),
                     percent_text(other_fees["ongoing"], other["gross"]["ongoing"]["gross"]) + " of gross"])
    out.append(f"\n#### Budget by function\n\n{where}. {budget['function_assumption']} Overhead is management "
               f"and general plus fundraising.{fees_note}\n")
    out.append(table(["Function", "Year 1", "Full year", "Share of full year"], rows,
                     ["---", "---:", "---:", "---:"]))

    funding = funding_plan(plan, calculated, tier_id, scenario, route)
    periods = funding["periods"]
    rows = [[f"Small online gifts ({funding['share_bps'] / 100:g}% of receipts)"]
            + [usd(periods[period]["gifts"]) for period in PERIODS] + [usd(rounded(periods["ongoing"]["gifts"], MONTHS))],
            ["Grants and large gifts"] + [usd(periods[period]["grants"]) for period in PERIODS]
            + [usd(rounded(periods["ongoing"]["grants"], MONTHS))],
            [f"**Total to raise (gross){on}**"] + [f"**{usd(periods[period]['total'])}**" for period in PERIODS]
            + [f"**{usd(rounded(periods['ongoing']['total'], MONTHS))}**"]]
    average = plan["processing"]["average_gift_cents"]
    raised = f"{where}."
    if hosted:
        raised = f"Expected scenario, raised through {names} ({fee_words(bps)})." + "".join(
            f" Through {other['words']}, a full year needs {usd(other['gross']['ongoing']['gross'])} instead."
            for other in others)
    count = funding["gifts_a_month"]
    out.append(f"\n#### Funding plan\n\n{raised} Small gifts pay card fees and grants arrive by bank transfer, as "
               f"the gross-up assumes. At a {price(average)} average gift, a full year takes about "
               f"{count:,} small {'gift' if count == 1 else 'gifts'} a month. The candidates below say who might give.\n")
    out.append(table(["Source", "Year 1", "Year 2", "Year 3", "Full year", "A month, full year"], rows,
                     ["---", "---:", "---:", "---:", "---:", "---:"]))

    flow = cash_flow(calculated, tier_id, scenario, route)
    header = ["Year 1 cash"] + [f"M{month}" for month in range(1, MONTHS + 1)] + ["Year 1"]
    rows = [["Money in, after fees"] + [usd(value) for value in flow["in"]] + [usd(sum(flow["in"]))],
            ["Money out"] + [usd(value) for value in flow["out"]] + [usd(sum(flow["out"]))],
            ["Net for the month"] + [signed_usd(a - b) for a, b in zip(flow["in"], flow["out"])]
            + [signed_usd(sum(flow["in"]) - sum(flow["out"]))],
            ["**Cash position**"] + [f"**{signed_usd(value)}**" for value in flow["positions"]]
            + [f"**{signed_usd(flow['positions'][-1])}**"]]
    if flow["low"] < 0:
        # Offer a grant as the way to cover the low point only where the funding plan has grants at all.
        grant = ", or a grant paid up front" if funding["share_bps"] < 10000 else ""
        verdict = (f"The low point is {signed_usd(flow['low'])} at the end of month {flow['low_month']}, so Year 1 "
                   f"needs {usd(-flow['low'])} in the bank at the start, before any reserve{grant}.")
    else:
        verdict = "Cash never goes below zero, so Year 1 needs no starting cash before any reserve."
    out.append(f"\n#### Cash flow, Year 1\n\n{where}. {budget['cash_flow_assumption']} {verdict}\n")
    out.append(table(header, rows, ["---"] + ["---:"] * (MONTHS + 1)))

    grown = escalated(plan, calculated, tier_id, scenario, route)
    rates = budget["escalation_bps"]
    class_labels = {"wages": f"Paid roles and hourly services (+{rates['wages'] / 100:g}% a year)",
                    "prices": f"Other purchases (+{rates['prices'] / 100:g}% a year)",
                    "none": "Stipends and government fees (unchanged)"}
    rows = []
    for name in ESCALATIONS:
        row = grown["classes"][name]
        if any(row.values()):
            rows.append([class_labels[name], usd(row["y2"]), usd(row["y2_grown"]), usd(row["y3"]),
                         usd(row["y3_grown"])])
    rows.append(["**Operating cost (net)**"] + [f"**{usd(grown['net'][key])}**"
                                                for key in ("y2", "y2_grown", "y3", "y3_grown")])
    rows.append([f"Funding to raise (gross){on}"] + [usd(grown["gross"][key]) for key in ("y2", "y2_grown", "y3", "y3_grown")])
    for other in others:
        other_grown = escalated(plan, calculated, tier_id, scenario, other["route"])
        rows.append([f"Funding to raise (gross), {other['label']}"]
                    + [usd(other_grown["gross"][key]) for key in ("y2", "y2_grown", "y3", "y3_grown")])
    out.append(f"\n#### Years 2 and 3 with raises and inflation\n\n{where}. {budget['escalation_assumption']}{fees_note}\n")
    out.append(table(["", "Year 2, today's prices", "Year 2, with raises and inflation", "Year 3, today's prices",
                      "Year 3, with raises and inflation"], rows, ["---", "---:", "---:", "---:", "---:"]))
    return "\n".join(out)


def business_summary_block(plan, calculated):
    measures = {tier: business_measures(plan, calculated, tier) for tier in TIERS}
    average = price(plan["processing"]["average_gift_cents"])

    def row(label, value):
        return [label] + [value(measures[tier]) for tier in TIERS]

    rows = [
        row("Assumed legal route", lambda m: m["route"]),
        row("Year 1 cash need (net)", lambda m: usd(m["y1"])),
        row("of which one-time startup costs", lambda m: usd(m["one_time"])),
        row("Full-year operating cost (net)", lambda m: usd(m["ongoing"])),
        row("Monthly burn, full year", lambda m: usd(m["burn"])),
        row("Host and fee behind the gross figures", lambda m: f"{m['gross_host'][0]}, {fee_words(m['gross_host'][1])}"),
        row("Full-year funding to raise (gross)", lambda m: usd(m["gross"])),
        row("Full-year funding to raise (gross), other host named", lambda m: "; ".join(
            f"{usd(gross)} at {names}, {fee_words(bps)}" for names, bps, gross in m["other_gross"]) or "—"),
        row(f"Small online gifts a month, at {average} each", lambda m: f"{m['gifts_a_month']:,}"),
        row("Grants and large gifts a year", lambda m: usd(m["grants"])),
        row("Host fee and card processing, share of gross", lambda m: f"{m['cost_of_funds_share']} ({usd(m['cost_of_funds'])})"),
        row(f"Paid positions (sized from {plan['team']['github_people']} assignable accounts on "
            f"{plan['team']['counted_on']})",
            lambda m: f"{m['people']:,}"),
        row("Paid staff, full-time equivalents", lambda m: fte_text(m["fte"])),
        row("Paid roles, share of operating cost", lambda m: m["role_share"]),
        row("Program share of operating cost", lambda m: m["program_share"]),
        row("Cash to hold at the start of Year 1", lambda m: usd(m["start_cash"])
            + (f" (low in month {m['low_month']})" if m["low_month"] else "")),
        row("Three-month operating reserve, cash on hand", lambda m: usd(m["reserve_3"])),
        row("Year 3 operating cost with raises and inflation", lambda m: usd(m["y3_grown"])),
        row("Year 3 funding to raise with raises and inflation", lambda m: usd(m["y3_gross_grown"])),
    ]
    return table(["Measure"] + [tier["title"] for tier in plan["tiers"]], rows, ["---"] + ["---:"] * len(TIERS))


def line_items_block(plan, calculated):
    """Every line item across the five tiers: Year 1 cash in the expected scenario, or why it has none."""
    labels = {route["id"]: route["short_label"] for route in plan["routes"]}
    scenario = plan["parameters"]["headline_scenario"]
    by_tier = {tier: {entry["id"]: entry for entry in find(calculated, tier, scenario)["lines"]} for tier in TIERS}
    def glance(entry):
        if entry is None:
            return "—"
        if entry["kind"] == "one_time" and entry["y1"]:
            return f"{usd(entry['y1'])} (one-time)"
        if entry["y1"] is not None and entry["ongoing"] != entry["y1"]:
            return f"{usd(entry['y1'])} (then {usd(entry['ongoing'])} a year)"
        return usd(entry["y1"])

    rows = []
    for line in plan["lines"]:
        cells = [glance(by_tier[tier].get(line["id"])) for tier in TIERS]
        routes = "All" if line["routes"] == "all" else routes_text(line["routes"], labels)
        rows.append([line["title"], ", ".join(line["need_ids"]), routes] + cells)
    for definition in plan["route_cost_lines"]:
        cells = [glance(next(entry for entry in find(calculated, tier, scenario, "independent_oh")["route_lines"]
                             if entry["id"] == definition["id"])) for tier in TIERS]
        rows.append([definition["title"] + " (Ohio values)", ", ".join(definition["need_ids"]),
                     routes_text(definition["routes"], labels)] + cells)
    header = ["Line item", "Need", "Routes"] + [tier["title"] for tier in plan["tiers"]]
    return table(header, rows, ["---", "---", "---"] + ["---:"] * len(TIERS))


def routes_block(plan, calculated):
    paths = calculated["shared_inputs"]["legal_paths"]
    rows = []
    for route in plan["routes"]:
        if route["kind"] == "independent":
            fee = "None; Form 1023 or 1023-EZ fee instead"
        else:
            fee = f"{paths[route['id']]['host_fee_bps'] / 100:g}% (read from #20)"
        rows.append([route["label"], fee, route["gate"]])
    return table(["Route", "Host fee", "Gates and limits"], rows)


def percent_text(part, whole):
    tenths = rounded(part * 1000, whole) if whole else 0
    return f"{tenths // 10}.{tenths % 10}%"


def risks_block(plan):
    rows = [[item["indicator"], RISK_RESULTS[item["result"]], item["reason"]] for item in plan["risk_indicators"]]
    return table(["Indicator", "Result in every tier", "Why"], rows)


def risk_subtotals_block(plan, calculated):
    """Subtotals the plan itself supplies. The method keeps them beside an Unknown result, never as a score."""
    names = {item["opportunity_id"]: item["program_name"] for item in calculated["funding_candidates"]}
    rows = {"Essential-resource dependence: hosting and device-testing services, by the provider they're priced on": [],
            "Expiring support: listed benefits with an end date": [],
            "Overage and renewal: the stress scenario's increase in ongoing cost": [],
            "Ownership continuity: paid positions funded and filled": [],
            "Ownership continuity: the charter's five required roles with funding": []}
    columns = list(rows.values())
    for tier in plan["tiers"]:
        tier_id, route = tier["id"], tier["headline_route"]
        lines = [line for line in plan["lines"] if tier_id in line["tiers"]]
        counts = {}
        for line in lines:
            for provider in line.get("providers", []):
                counts[provider] = counts.get(provider, 0) + 1
        columns[0].append(", ".join(f"{name} ({count})" for name, count in
                                    sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))) or "None")
        ending = [f"{names[item['opportunity_id']]}, ends {item['support_ends_on']}"
                  for item in plan["funding_candidates"] if "support_ends_on" in item and tier_id in item["tiers"]]
        columns[1].append("; ".join(ending) or "None")
        expected = find(calculated, tier_id, "expected", route)["net"]["b"]["ongoing"]
        stress = find(calculated, tier_id, "stress", route)["net"]["b"]["ongoing"]
        columns[2].append("None" if stress == expected else
                          f"{percent_text(stress - expected, expected)} ({usd(stress - expected)} a year)")
        people = sum(line["tiers"][tier_id]["people"] for line in lines if line["formula"] == "role")
        columns[3].append(f"{people} funded, 0 filled" if people else "None")
        charter = sum(1 for line in lines if line.get("charter_role"))
        columns[4].append(f"{charter} of 5")
    header = ["Indicator: what the plan already shows"] + [tier["title"] for tier in plan["tiers"]]
    return table(header, [[name] + values for name, values in rows.items()])


def rechecks_block(plan):
    rows = [[item["item"], item["recorded"], item["current"], "Yes" if item["changed"] else "No",
             ", ".join(item["source_refs"])] for item in plan["price_rechecks"]]
    return table(["Item", "Recorded in the repositories", "Checked 2026-12-01", "Changed", "Sources"], rows)


def sources_block(plan):
    rows = [[source["id"], source["publisher"], f"[{source['publisher']}, {source['id']}]({source['url']})", source["checked_on"],
             source["evidence_class"], source["finding"]] for source in plan["sources"]]
    return table(["ID", "Publisher", "Link", "Checked", "Evidence", "What it supports"], rows)


def doc_blocks(plan, calculated):
    blocks = {"summary": summary_block(plan, calculated), "business": business_summary_block(plan, calculated),
              "line-items": line_items_block(plan, calculated),
              "routes": routes_block(plan, calculated),
              "risks": risks_block(plan), "risk-subtotals": risk_subtotals_block(plan, calculated),
              "rechecks": rechecks_block(plan),
              "sources": sources_block(plan)}
    for tier in TIERS:
        blocks[f"tier:{tier}"] = tier_block(plan, calculated, tier)
    return blocks


def marker_spans(document_text, names):
    """Check every generated marker and return each block's span, from its start marker to its end marker.

    Every marker must be well formed and name an expected block; each block starts once, then ends, with no
    block inside another and no stray start or end anywhere.
    """
    markers = list(MARKER.finditer(document_text))
    require(document_text.count(MARKER_PREFIX) == len(markers),
            "documentation markers: a generated marker is malformed")
    expected, spans, open_block = set(names), {}, None
    for match in markers:
        name, edge = match.group(1), match.group(2)
        require(name in expected, f"documentation markers: unknown block {name!r}")
        if edge == "start":
            require(open_block is None, f"documentation markers: {name} starts inside {open_block and open_block[0]}")
            require(name not in spans, f"documentation markers: {name} appears more than once")
            open_block = (name, match.start())
        else:
            require(open_block is not None and open_block[0] == name, f"documentation markers: stray end of {name}")
            spans[name] = (open_block[1], match.end())
            open_block = None
    require(open_block is None, f"documentation markers: {open_block and open_block[0]} never ends")
    require(set(spans) == expected, f"documentation markers must be exactly {sorted(expected)}")
    return spans


def apply_blocks(document_text, blocks):
    spans = marker_spans(document_text, blocks)
    for name, block in blocks.items():
        # Generated text comes partly from data (source findings, gates, notes). Marker text inside it would
        # leave a document that the next --check or --write can't parse, so it is refused before anything is
        # written. Ordinary HTML comments are fine; only the reserved prefix is.
        require(MARKER_PREFIX not in block,
                f"documentation markers: the {name} block contains the reserved text {MARKER_PREFIX!r}")
    out, position = [], 0
    for name, (begin, end) in sorted(spans.items(), key=lambda item: item[1][0]):
        out.append(document_text[position:begin])
        out.append(f"<!-- generated:{name}:start -->\n{blocks[name]}\n<!-- generated:{name}:end -->")
        position = end
    out.append(document_text[position:])
    rendered = "".join(out)
    marker_spans(rendered, blocks)  # The rendered document must keep exactly the same marker inventory.
    return rendered


# ---------------------------------------------------------------- output

def dumps(value, indent=0):
    """Indented JSON with short scalar arrays on one line for reviewable diffs."""
    pad = " " * indent
    if isinstance(value, dict):
        if not value:
            return "{}"
        if all(not isinstance(item, (dict, list)) for item in value.values()):
            inline = "{" + ", ".join(f"{json.dumps(key, ensure_ascii=False)}: {json.dumps(item, ensure_ascii=False)}"
                                     for key, item in value.items()) + "}"
            if len(inline) <= 120:
                return inline
        items = [f"{pad}  {json.dumps(key, ensure_ascii=False)}: {dumps(item, indent + 2)}"
                 for key, item in value.items()]
        return "{\n" + ",\n".join(items) + f"\n{pad}}}"
    if isinstance(value, list):
        if not value:
            return "[]"
        if all(not isinstance(item, (dict, list)) for item in value):
            return "[" + ", ".join(json.dumps(item, ensure_ascii=False) for item in value) + "]"
        return "[\n" + ",\n".join(f"{pad}  {dumps(item, indent + 2)}" for item in value) + f"\n{pad}]"
    return json.dumps(value, ensure_ascii=False)


def same_file(left, right):
    """True when two paths name one file, through symlinks, ".." segments or hard links."""
    if left.resolve() == right.resolve():
        return True
    try:
        return os.path.samefile(left, right)
    except OSError:
        return False  # One path doesn't exist yet and their resolved spellings differ.


def check_write_targets(outputs, read_only):
    """Refuse a write that would land on an input, another output or a protected file."""
    protected = list(read_only) + [("an accepted file", path) for path in PROTECTED_PATHS]
    for index, (label, path) in enumerate(outputs):
        for other_label, other in outputs[index + 1:]:
            require(not same_file(path, other), f"{label} and {other_label} name the same file: {path}")
        for other_label, other in protected:
            require(not same_file(path, other),
                    f"{label} would overwrite {other_label} ({other}); refusing to write")
        target = path.resolve()
        require(target.parent.is_dir(), f"{label}: directory does not exist: {target.parent}")
        require(not target.exists() or target.is_file(), f"{label}: not a regular file: {target}")


def replace_file(path, content):
    """Replace one file atomically: write a same-directory temporary file, then os.replace."""
    target = path.resolve()
    mode = stat.S_IMODE(target.stat().st_mode) if target.exists() else 0o644
    descriptor, temporary = tempfile.mkstemp(dir=target.parent, prefix=f".{target.name}.", suffix=".tmp")
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8", newline="") as handle:
            handle.write(content)
        os.chmod(temporary, mode)
        os.replace(temporary, target)
    except BaseException:
        with contextlib.suppress(FileNotFoundError):
            os.unlink(temporary)
        raise


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--shared", type=Path, default=DEFAULT_SHARED)
    parser.add_argument("--register", type=Path, default=DEFAULT_REGISTER)
    parser.add_argument("--csv", type=Path, default=DEFAULT_CSV)
    parser.add_argument("--lines-csv", type=Path, default=DEFAULT_LINES_CSV)
    parser.add_argument("--doc", type=Path, default=DEFAULT_DOC)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="verify the committed JSON, both CSVs and doc tables")
    mode.add_argument("--write", action="store_true",
                      help="render and check every output first, then replace the plan's calculated "
                           "block, both CSVs and the generated doc tables")
    args = parser.parse_args(argv)
    written = []
    try:
        outputs = (("--input", args.input), ("--csv", args.csv), ("--lines-csv", args.lines_csv),
                   ("--doc", args.doc))
        if args.write:
            check_write_targets(outputs, (("--shared", args.shared), ("--register", args.register)))
        plan = load_json(args.input)
        calculated = calculate(plan, load_json(args.shared, integers_only=False),
                               load_json(args.register, integers_only=False))
        summary = csv_text(calculated)
        line_items = line_csv_text(plan, calculated)
        blocks = doc_blocks(plan, calculated)
        document_text = args.doc.read_text(encoding="utf-8")
        if args.check:
            require(json.dumps(plan.get("calculated"), sort_keys=True) == json.dumps(calculated, sort_keys=True),
                    "calculated plan is stale or has wrong value types; recalculate with --write")
            require(args.csv.read_text(encoding="utf-8") == summary, "summary CSV is stale; rerun --write")
            require(args.lines_csv.exists() and args.lines_csv.read_text(encoding="utf-8") == line_items,
                    "line-item CSV is stale or missing; rerun --write")
            require(apply_blocks(document_text, blocks) == document_text,
                    "generated documentation tables are stale; rerun --write")
            print(f"PASS: {len(TIERS)} tiers × {len(SCENARIOS)} scenarios × {len(ROUTES)} routes; "
                  "integer-cent JSON, both CSVs and documentation tables reproduced")
        elif args.write:
            plan["calculated"] = calculated
            # Preflight: render every output, including the doc markers, before writing any file.
            rendered = [(args.input, dumps(plan) + "\n"), (args.csv, summary), (args.lines_csv, line_items),
                        (args.doc, apply_blocks(document_text, blocks))]
            for path, content in rendered:
                replace_file(path, content)
                written.append(str(path))
        else:
            print(summary, end="")
    except (OSError, ValueError, KeyError, TypeError, StopIteration) as error:
        print(f"ERROR: {type(error).__name__}: {error}", file=sys.stderr)
        if written:
            print("ERROR: already replaced before the failure: " + ", ".join(written) +
                  "; rerun --write, and --check reports any remaining mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
