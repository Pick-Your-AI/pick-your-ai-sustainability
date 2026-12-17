# Mozilla Foundation Fellowships (2027–2028) — Program Qualification & LOI Research Brief

- **Related issues:** [EPIC 03 / #4](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/4) · [E02-05 / #23](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/23) · [CES 2027 / #188](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/188)
- **Source review date:** `2026-12-08 UTC` (verified via official call page, FAQ page, LOI form intro page, and full 16-page RFP PDF `[M1–M4]`)
- **Research status:** Prepared for independent review. This brief is a program assessment and evidence manifest — **not** an external submission, award, applicant eligibility determination, or legal opinion.
- **Drafting provenance:** AI-assisted primary-source retrieval, RFP breakdown, and repository cross-checking on `2026-12-08 UTC` (aligned with [grant-application-kit.md § AI provenance](../../docs/funding/grant-application-kit.md#ai-provenance-and-responsible-authorship)). No external application submission, portal input, or human applicant authorization was performed.

---

## 1. Executive Summary & Recommendation

Mozilla Foundation's **2027–2028 Fellowships** call is an active, pre-incorporation-compatible public-interest funding route with an imminent **Letter of Intent (LOI) deadline of December 17, 2026 at 11:59 PM Pacific Time (UTC-8)** (`9` days from `2026-12-08`).

Because Mozilla Fellowships are awarded **strictly to individuals** (`Track I` Embedded or `Track II` Independent) and explicitly welcome builders across sectors provided the work has a charitable purpose and meaningful public benefit, this route **bypasses Pick Your AI's unresolved US 501(c)(3) / fiscal-sponsorship entity blocker** recorded in [docs/nonprofit/entity-baseline.md](../../docs/nonprofit/entity-baseline.md).

- **Recommended Track:** **Track II: Independent Fellow** (`USD 125,000` total: `USD 100,000` stipend + `USD 25,000` project budget, `12 months` beginning `2027-06-01`, remote with funded travel for July 2027 Kick-Off and October 2027 MozFest).
- **Primary Focus Area Match:** **`Sovereign AI, public infrastructure, and maintenance`** (Focus Area #6 — local/user-owned AI & infrastructure that outlives any single vendor, mapping dependencies and breaking cloud lock-in).
- **Secondary / Alternative Focus Areas:** **`Raising p(bloom)`** (#3 — resource-conscious AI + independent evaluation) or **`Shared security and audit infrastructure for small organizations`** (#5).
- **Critical Caveat:** Mozilla's AI-Use Policy (RFP pp. 12 & 16) limits AI assistance strictly to supportive functions (brainstorming, clarity, translation) and forbids submitting AI-generated responses in place of the individual applicant's authentic ideas and voice. Any LOI submission must be authored directly by the individual applicant and disclose supportive AI use honestly.

---

## 2. Verified Program Facts & Timeline (Official Primary Sources)

| Attribute | Verified Terms | Source Citation |
|---|---|---|
| **Program** | Mozilla Foundation Fellowships 2027–2028 (`10` fellowships awarded total) | `[M1]`, `[M2]` p. 1 |
| **Eligibility** | **Individuals only** (teams cannot apply); global applicants; no nonprofit employment prerequisite, though proposed work must have a charitable purpose & public benefit and applicant must be legally able to receive grant funds from Mozilla Foundation | `[M2]` pp. 1, 10–11 |
| **Track I: Embedded** | `USD 100,000` (`USD 75,000` stipend + `USD 25,000` project budget), partnered with one of 5 named host orgs (BASAibu, Fundación Kamanau, LAS Art Foundation, Quantum Village, Slum & Rural Health Initiative) | `[M1]`, `[M2]` pp. 5–8 |
| **Track II: Independent** | `USD 125,000` (`USD 100,000` stipend + `USD 25,000` project budget), senior builders pursuing an independent project in one of the 8 focus areas | `[M1]`, `[M2]` pp. 8 |
| **Schedule & Cohort** | `12 months` starting **June 1, 2027**; part-time outside work allowed alongside completing deliverables and ~5–10 hrs/month cohort engagement + mandatory funded **July 2027 Kick-Off** and **October 2027 MozFest** | `[M2]` pp. 1, 9–10 |
| **LOI Deadline** | **December 17, 2026 at 11:59 PM PST (UTC-8)** via FormAssembly portal `[M4]` | `[M1]`, `[M2]` p. 11 |
| **Review Schedule** | Shortlist invites: **Feb 16, 2027** · Full app due: **Mar 12, 2027 (11:59 PM PT)** · Notifications: **Apr 30, 2027** | `[M2]` p. 11 |
| **IP & Open Source** | Fellow **retains copyright, patent, and proprietary interests** in materials produced, and agrees to release code and non-confidential content under open licenses determined in consultation with Mozilla | `[M2]` p. 9 |
| **Evaluative Lens** | Three pillars — **Agency** (people in control), **Commons** (open infrastructure), **Economic conditions** (changing markets) — plus 6 selection questions and *"Show us the thing"* open artifact rule | `[M2]` pp. 2, 11 |

---

## 3. Compatibility with Pick Your AI Entity & Grant Standards

Per the [entity baseline ledger](../../docs/nonprofit/entity-baseline.md), Pick Your AI records an intention to pursue US 501(c)(3) recognition, with no verified legal entity, EIN, fiscal host, or authorized organizational signatory yet. Assessing Mozilla Fellowships against the three standard routes in this repository yields:

| Route | Program Compatibility | Current Verified State / Missing Evidence |
|---|---|---|
| **Present individual / pre-incorporation** | **Compatible in structure:** Track II explicitly funds **individuals** rather than corporate entities or registered nonprofits | Applicant individual identity, legal capacity to contract/receive USD grants from Mozilla Foundation, tax/sanctions screening, and personal commitment for June 2027–May 2028 remain **Unknown** until confirmed by the human applicant |
| **Fiscal-sponsored project** | Not applicable as primary applicant (`[M2]` restricts Fellowship awards to individuals) | Track I instead embeds individuals with 5 Mozilla-selected civil-society host orgs |
| **Recognized 501(c)(3)** | Not required by `[M2]` p. 10 (individual fellowship award, though project must serve a charitable purpose) | Pick Your AI has no established 501(c)(3) recognition; Fellowship would run as an individual award producing open-source public commons |

---

## 4. Strategic Fit Assessment & Claim Boundaries

Following [docs/funding/grant-application-kit.md](../../docs/funding/grant-application-kit.md), any LOI or follow-up narrative referencing Pick Your AI work must preserve strict separation between **Observed**, **Proposed**, and **Unknown** facts:

| Area | Status / Grade | Factual Basis & Claim Boundary |
|---|---|---|
| **Open technical prototypes (*"Show us the thing"*)** | **Observed** | Live interactive Demo Mode stack builder at [`https://pickyour.ai/`](https://pickyour.ai/) (`T0`–`T6` layers, 4 starter builds, explicit Demo Mode disclosure linking `/methodology#data`), backed by public MIT-licensed repositories under `https://github.com/Pick-Your-AI`: [`universal-asset-discovery`](https://github.com/Pick-Your-AI/universal-asset-discovery) (passive Python 3.12+ runtime contracts, Go 1.22 zero-dependency stdlib collector daemon, PostgreSQL 16 row-level-security 3-collection isolation, Compose Live-Lab E2E, and 3-OS CI matrix), [`pick-your-ai-website`](https://github.com/Pick-Your-AI/pick-your-ai-website), [`pick-your-ai-research`](https://github.com/Pick-Your-AI/pick-your-ai-research), [`pick-your-ai-hardware`](https://github.com/Pick-Your-AI/pick-your-ai-hardware), [`pick-your-ai-datasets`](https://github.com/Pick-Your-AI/pick-your-ai-datasets), and [`pick-your-ai-sustainability`](https://github.com/Pick-Your-AI/pick-your-ai-sustainability). |
| **Agency & Commons alignment** | **Observed (Design) / Proposed (Impact)** | Architecture enforces strict separation between private device/user observations (`user_data`), hardware catalogs (`hardware_catalog`), and software catalogs (`software_catalog`), blocking compute-hijacking/mutating RPCs pre-wire. Real-world user benefit beyond synthetic/lab environments remains **Proposed** until external pilot deployment. |
| **12-Month Fellowship Deliverables (Jun 2027 – May 2028)** | **Proposed** | Completing isolated F3 native Linux/macOS/Windows host validation, upstream per-build license clearance, rights-cleared hardware/software/benchmark dataset curation, public beta launch of the vendor-neutral AI stack builder, and open governance/stewardship documentation as outlined in [docs/funding/needs-assessment.md](../../docs/funding/needs-assessment.md). |
| **Adoption, User Metrics & Entity Status** | **Unknown / Pre-launch** | External end-user counts, institutional host partnerships, and post-Fellowship incorporated/fiscal-host structure are **Unknown** / pre-launch and must be disclosed honestly under `"Traction to Date"` and `"Working prototype"` stage selection (RFP p. 14). |
| **Needs Alignment (`needs-assessment.md`)** | **Proposed Partial Match** | Stipend + `$25,000` project budget could support focused engineering time, hardware test validation (`N04`/`N05`/`N06`), and public evidence tooling (`N07`/`N08`); it does **not** establish recurring organizational operating revenue post-May 2028. |

---

## 5. LOI Form Constraints & AI-Use Governance (`[M2]` pp. 12–16)

1. **Form Scope (~60 min):** 7 sections with strict word limits — notable caps include Builder Profile (`200 words`), Project Summary (`200 words`), One-Liner (`30 words`), Target Users (`50 words`), Traction (`50 words`), Project Impact (`150 words`), Disruption (`50 words`), Quarterly Milestones (`150 words`), Public Benefit (`150 words`), Relevant Experience (`150 words`), Technical Expertise (`100 words`), Role in the Field (`150 words`), What's Next (`150 words`), External Support (`100 words`).
2. **AI-Use Policy (Mandatory Disclosure):** *"The use of AI or translation tools should be limited to supportive functions, not to generate full responses or replace your personal input."* (`[M2]` pp. 12 & 16). Section 6 explicitly requires answering whether AI tools were used (`Yes`/`No`) and how.

---

## 6. Deferred Register Integration Note

To avoid merge conflicts with the active stacked register reconciliation PRs (`#165`–`#183`) touching [data/opportunities.json](../../data/opportunities.json), [data/funding-pipeline.json](../../data/funding-pipeline.json), and [data/research-freshness.json](../../data/research-freshness.json), this research brief leaves those shared JSON registries unmodified.

When integrating after the open stack lands, treat the list below strictly as a **partial `data/opportunities.schema.json`-typed field subset** (re-checked at integration time). A full [data/opportunities.json](../../data/opportunities.json) record must also supply the remaining schema-required fields (`provider`, `program_name`, `official_program_url`, `official_application_url`, `last_verified`, `application_gate`, `source_review_status`, `scoring`, `priority`), and [data/funding-pipeline.json](../../data/funding-pipeline.json) projects those canonical values into its own keys (`owning_research_issue` from `linked_github_research_issue`; `eligibility` from `eligibility_status`):
- `opportunity_id`: `"MOZILLA-FOUNDATION-FELLOWSHIP-2027"`
- `owning_research_key` *(schema)*: `"E03-TBD"` *(assign when creating a dedicated Mozilla research issue under [EPIC 03 / #4](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/4))*
- `linked_github_research_issue` *(schema; projected as `owning_research_issue` in pipeline)*: `"https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/4"` *(temporary EPIC parent until a leaf issue is assigned)*
- `available_before_incorporation`: `"Conditionally available applicant type: Open to individual builders globally across Track I and Track II provided the project serves a charitable purpose and public benefit; actual individual applicant identity, legal grant-receipt eligibility, and USD banking remain Unknown."`
- `available_through_fiscal_sponsorship`: `"Not applicable as primary applicant: Fellowship awards are strictly for individuals, not fiscal-sponsored organizations; Track I partners individuals with five Mozilla-selected host organizations."`
- `available_after_501c3_recognition`: `"Not required for eligibility (individuals only); institutional recognition does not apply to individual Fellowship awards."`
- `eligibility_status` *(schema; projected as `eligibility` in pipeline)*: `"Unknown"`
- `verified_deadline`: `"2026-12-17"`, `deadline_timezone`: `"PT (UTC-08:00)"`
- `source_urls` *(schema)*: `[M1]`–`[M4]` below.

---

## 7. Primary Source Citations (`2026-12-08 UTC`)

- **`[M1]`** Mozilla Foundation, *Fellowships 2027 Call for Applications*: https://www.mozillafoundation.org/en/what-we-do/grantmaking/fellowship/2027-call-for-applications/
- **`[M2]`** Mozilla Foundation, *Fellowships 2027–2028 Request for Proposals (Full 16-Page PDF)*: https://assets.mofoprod.net/network/documents/PUBLIC_2027_2028_Fellowship_RFP-3.pdf
- **`[M3]`** Mozilla Foundation, *2027 Application FAQs (Updated October 25, 2026)*: https://www.mozillafoundation.org/en/what-we-do/grantmaking/fellowship/2027-call-for-applications/faqs/
- **`[M4]`** Mozilla Foundation, *Fellowships 2027/2028 Letter of Intent Portal*: https://mzl.la/fellowshipsLOI
