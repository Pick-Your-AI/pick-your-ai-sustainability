# Research Software Catalyst Fund — Exploratory Grant Qualification & Discussion Brief

> **Status:** `DRAFT FOR TEAM DISCUSSION — NO EXTERNAL SUBMISSION AUTHORIZED` · Lineage: [`#23`](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/23) · Prepared **2026-12-08 UTC**
>
> **Deadline (`Observed`):** **December 31, 2026** (Track 01: Catalyst Exploratory Fund)
>
> **Primary Program Sources (`Observed` 2026-12-08 UTC):**
> - [Program Overview (`researchsoftwarecatalyst.fund`)](https://researchsoftwarecatalyst.fund/)
> - [Application Guidelines & Eligibility (`/apply/`)](https://researchsoftwarecatalyst.fund/apply/)
> - Companion Funding Drafts (open for review): Three-year tiered funding plan [`PR #194`](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/pull/194), CES 2027 funding/nonprofit briefs [`PR #195`](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/pull/195), Mozilla Fellowship 2027 brief [`PR #207`](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/pull/207)

## AI Drafting Provenance & Evidence Discipline

- **AI Drafting Provenance (following the repository format in [Grant Application Kit](../../docs/funding/grant-application-kit.md#ai-provenance-and-responsible-authorship)):** This research brief was assembled with AI assistance on **2026-12-08** by fetching and summarizing the live `researchsoftwarecatalyst.fund` pages and mapping them against Pick Your AI's public repositories and open sustainability budget/entity drafts. No external application form has been started or submitted, no pre-submission program inquiry has been sent, and no individual or institutional applicant is named or bound here.
- **Evidence Discipline:** Program terms fetched from the live primary pages on `2026-12-08 UTC` are labeled **`Observed`**. Candidate scope alignments and budget mappings remain **`Proposed`**. Unverified applicant identities, team commitments, fiscal-payout tax treatment, and reviewer fit remain **`Unknown`** until confirmed by the team. Canonical project constraints follow the [Grant Application Kit](../../docs/funding/grant-application-kit.md), [Needs Assessment](../../docs/funding/needs-assessment.md), [Entity Baseline](../../docs/nonprofit/entity-baseline.md), and [Program Boundaries](../../README.md#current-boundaries).

---

## 1. Program Overview & Verified Terms (`Observed` 2026-12-08 UTC)

| Field | Verified Fact (`Observed`) |
| --- | --- |
| **Program Name** | **Research Software Catalyst Fund** — Track 01: *Catalyst Exploratory Fund* (with Track 02: *Catalyst Impact Fund* up to **$200,000** for 9–12 months planned for **2027**) |
| **Focus** | *"Supporting the practices that make AI-assisted research software trustworthy"* — open tools, verification methods, maintenance agent workflows, playbooks, case studies, and curricula |
| **Award Size & Duration** | **Up to $50,000 USD** per exploratory project; **3–6 months** |
| **Schedule** | Opened **2026-10-30** · **Deadline: 2026-12-31** · Panel review: **Jan–Mar 2027** (5–7 community reviewers, no individual feedback) · Notifications: **Mid-March 2027** · Anticipated work window: **April–September 2027** |
| **Who Can Apply** | *"Individuals, informal teams, institutions, and non-profits, anywhere in the world, unless US sanctions law prevents us from paying them."* |
| **Explicit Entity Exclusion** | **"Not LLCs, companies, or other for-profit organisations."** |
| **Unincorporated Payout Channel** | Fiscally sponsored by **The Hack Foundation**; hosted via **Hack Club Bank**, which can pay individuals and unincorporated groups directly |
| **Proposal Format & Budget Rules** | **Five pages maximum**, plain language (what will be done and produced, who is involved and what they bring, simple budget, 3–6 month schedule); indirect costs/overheads allowed up to **10%** of the budget |
| **Open-Licensing Rule** | Concrete reusable public output released under an open license: **OSI-approved** for software (`MIT` already used across public flagship repos), **CC BY** or **CC0** for all other materials |
| **Program Leadership & Contact Policy** | Chaired by **Karthik Ram** (UC Berkeley); welcomes eligibility and process questions by email, but cannot review project ideas or say whether a proposal is in scope before submission |

---

## 2. Entity & Org-Plan Alignment (`Observed` Rules vs. `Proposed` Fit)

- **Solves Current Entity Deadlock (`Observed`):** Because Pick Your AI's legal entity, EIN, and 501(c)(3) status remain **`Unknown`** ([Entity Baseline](../../docs/nonprofit/entity-baseline.md)), and the fund can pay individuals or informal unincorporated groups globally through **Hack Club Bank**, eligibility is **not** blocked on US nonprofit incorporation or IRS 501(c)(3) approval before **2026-12-31**.
- **For-Profit US LLC Exclusion (`Observed`):** The live eligibility rules explicitly state **"Not LLCs, companies, or other for-profit organisations."** Pursuing a standalone for-profit US LLC disqualifies Pick Your AI from this route (and its planned 2027 **$200,000** Impact Fund follow-on); keeping Pick Your AI strictly on an unincorporated-community or nonprofit path preserves eligibility.
- **Project Budget vs. Operating Tiers (`Proposed` against [`PR #194`](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/pull/194) and [`PR #166`](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/pull/166)):** An exploratory project award up to **$50,000** over **3–6 months** (with indirect costs/overhead capped at **10%**) is scoped to bounded project deliverables during April–September 2027 and does **not** cover ongoing operating tiers in `#194` (such as recurring hosting, entity formation, or insurance, where `#194` models `$8,368` expected Year 1 net cash for **Light** and `$86,714` for **Moderate**). Separately, `#166` records current support-stack dispositions (marking specific vendor credit records *Not Pursuing*) rather than vendor-neutrality conflicts; as a cash project grant, this Catalyst Fund route introduces no model-vendor lock-in.

---

## 3. Scope Fit Assessment (`Proposed` Scope vs. Exclusions)

The program evaluates five criteria (`Observed` on `/apply/`): **Readiness** (start and finish within 6 months), **Concrete Open Output** (OSI-approved code / CC BY or CC0 materials), **Relevance** (*"advances the practice of producing trustworthy research software with AI"*), **Who Benefits** (beyond the applicants), and **Proportionate Budget**.

| Candidate Pick Your AI Scope | Fit Assessment (`Proposed` / `Unknown`) | Rationale |
| --- | --- | --- |
| **Reproducible AI-Assisted Verification & Provenance Workbench** (`Pick-Your-AI/universal-asset-discovery` offline/CI contract, schema & provenance suites + open engineering case study) | **Strong `Proposed` fit** *(actual reviewer scoring `Unknown`)* | Directly addresses two named failure modes cited on the Catalyst Fund homepage (*"When code and tests are both generated, validation risks becoming circular"* and *"decisions and reasoning behind generated code are often not recorded"*), plus published homepage examples (*agentic verification tools ~$50k*, *agent maintenance workflows ~$30k*, *public case studies ~$25k*). |
| **Excluded Fork (`Pick-Your-AI/ai-usage-ledger-skill`)** | **Excluded / Not Recommended as Anchor** | `Pick-Your-AI/ai-usage-ledger-skill` is a fork of [`CompleteTech-Skills/ai-usage-ledger-skill`](https://github.com/CompleteTech-Skills/ai-usage-ledger-skill) (`Copyright (c) 2026 CompleteTech LLC`). Dropping it from anchor scope avoids LLC eligibility conflict (`"Not LLCs, companies, or other for-profit organisations"`) and authorship/provenance ambiguity. |
| **Compatibility Catalog / Website Listing Alone** (`pickyour.ai`) | **Weak / Not Recommended** | A hardware/model product comparison directory alone does not advance trustworthy AI-assisted *research software engineering* practice unless scoped specifically around reproducible evidence verification and open provenance datasets (`N07`/`N08` in [Needs Assessment](../../docs/funding/needs-assessment.md)). |

---

## 4. Dated Source-Observation Log (`Observed` 2026-12-08 UTC)

| ID | Source Inspected | Verification Scope & Method (`2026-12-08 UTC`) | Limits / Unverified Areas |
| --- | --- | --- | --- |
| **C1** | [`researchsoftwarecatalyst.fund/`](https://researchsoftwarecatalyst.fund/) | Live HTML read: Track 01/02 award amounts (`$50k` / `$200k`), focus statement, failure modes, homepage project examples, Hack Foundation fiscal host note | FAQ & *what we cannot fund* subpages not separately archived here |
| **C2** | [`researchsoftwarecatalyst.fund/apply/`](https://researchsoftwarecatalyst.fund/apply/) | Live HTML read: verbatim eligibility (`Individuals, informal teams, institutions, and non-profits... Not LLCs, companies, or other for-profit organisations`), Hack Club Bank payout, 5-page limit, 10% overhead ceiling, OSI/CC BY/CC0 licensing, review dates (`Oct 30`–`Dec 31`–`mid-Mar`–`Apr–Sep 2027`) | Actual panel selection criteria weights remain internal to reviewers |
| **C3** | [`github.com/Pick-Your-AI`](https://github.com/Pick-Your-AI) | Verified public MIT-licensed `universal-asset-discovery` repository exists; confirmed `Pick-Your-AI/ai-usage-ledger-skill` is a fork of `CompleteTech-Skills/ai-usage-ledger-skill` (copyright CompleteTech LLC) and excluded from anchor scope | External community adoption of `universal-asset-discovery` remains `0` / `Unknown` |

---

## 5. Five Pre-December 31 Team Discussion Questions (`Unknown` / Action Decisions)

1. **Applicant & Informal Team Roles (`Unknown`):** Who will serve as lead applicant and named team members on the 5-page proposal (human contributors must commit to the **April–September 2027** 3–6 month execution window)?
2. **Scope Selection (`Proposed`):** Lock one concrete 3–6 month open deliverable authored cleanly under individual/community scope (for example, `universal-asset-discovery` AI-assisted verification / contract-provenance tooling + published case studies from multi-agent repository engineering, excluding `ai-usage-ledger-skill` due to CompleteTech LLC provenance).
3. **Human-Authored 5-Page Proposal & Schedule (`Unknown`):** Assign human writers and internal technical reviewers so a plain-language 5-page narrative, work plan, and 3–6 month schedule are finalized well before **2026-12-31**.
4. **Budget & 10% Indirect-Cost Ceiling (`Proposed`):** Price a proportionate 3–6 month budget anchored to `#194` labor/infra unit rates without inventing unverified quotes.
5. **Unincorporated Payout & Tax Handling (`Unknown`):** Confirm whether funds would be received through Hack Club Bank on behalf of named individuals/unincorporated group (or an accepted fiscal host once established) and verify local tax reporting obligations before submitting.
