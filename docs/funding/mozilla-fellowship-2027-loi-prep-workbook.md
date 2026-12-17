# Mozilla Foundation Fellowships 2027–2028 — Evidence-Verified LOI Prep Workbook

> **Status:** `DRAFT FOR TEAM DISCUSSION — NO EXTERNAL SUBMISSION AUTHORIZED` · Tracking issues [`#4`](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/4), [`#23`](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/23) · Prepared **2026-12-08 UTC**
>
> **Deadline (`Observed`):** **December 17, 2026 at 11:59 PM PT (UTC-8)**
>
> **Primary Program & Qualification Sources:**
> - [Official Call Page](https://www.mozillafoundation.org/en/what-we-do/grantmaking/fellowship/2027-call-for-applications/)
> - [Full 16-Page RFP PDF](https://assets.mofoprod.net/network/documents/PUBLIC_2027_2028_Fellowship_RFP-3.pdf)
> - [Program FAQs](https://www.mozillafoundation.org/en/what-we-do/grantmaking/fellowship/2027-call-for-applications/faqs/)
> - [LOI Submission Portal (`mzl.la/fellowshipsLOI`)](https://mzl.la/fellowshipsLOI) *(zero fields submitted; human applicant approval required)*
> - Companion Qualification Brief PR (open for review): [`Pick-Your-AI/pick-your-ai-sustainability#207`](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/pull/207)

## AI Drafting Provenance & Mozilla AI-Use Policy Guardrail

> **Mozilla AI-Use Policy (`Observed`, RFP pp. 12 & 16):** Mozilla states that AI tools may be used only for supportive functions — specifically **brainstorming, clarifying language, and translation** — and must **never** replace an applicant's own voice or generate full application responses. All LOI answers submitted to Mozilla must be authored by the human applicant and accompanied by a transparent Section 6 AI disclosure matching actual supportive use.

- **AI Drafting Provenance (following the repository format in [Grant Application Kit](grant-application-kit.md#ai-provenance-and-responsible-authorship)):** This workbook was compiled with AI assistance on **2026-12-08** to extract word limits and requirements from Mozilla's official 16-page [RFP PDF](https://assets.mofoprod.net/network/documents/PUBLIC_2027_2028_Fellowship_RFP-3.pdf) (pp. 12 & 16) and live [LOI portal](https://mzl.la/fellowshipsLOI), cross-check live public Pick Your AI URLs and repository baselines, and organize prompt guidance for human authors. **It is not a pre-written or authorized LOI submission**, carries zero external portal entries, and assumes no institutional or individual endorsement without team and applicant review. (The kit provenance section cited above covers NLnet separately and is linked here strictly for local repository formatting.)
- **Evidence Discipline:** Every claim distinguishes **`Observed`** (verified public repositories, live web pages, or published RFP terms), **`Proposed`** (intended 12-month fellowship milestones or framing options), and **`Unknown`** (unresolved human applicant identity, legal eligibility, or unmeasured user adoption). Refer to the [Grant Application Kit](grant-application-kit.md), [Needs Assessment](needs-assessment.md), [Public-Benefit Measurement Plan](public-benefit-measurement-plan.md), [Entity Baseline](../nonprofit/entity-baseline.md), and [Program Boundaries](../../README.md#current-boundaries) for canonical baselines.

---

## 1. Key Facts & Timeline (`Observed` from Official 16-Page RFP)

| Item | Verified Program Terms (`Observed`) |
| --- | --- |
| **Recommended Track (`Proposed`; applicant fit `Unknown`)** | **Track II: Independent Fellow** — individual, self-directed project targeting *"senior, recognized innovators with a record of independent leadership"* (`Observed`, RFP); individual applicant fit remains **`Unknown`** until an applicant is named and assessed |
| **Award Structure** | **$125,000 USD** total ($100,000 stipend + $25,000 project budget) under Track II *(Track I Embedded Fellows receive $100,000 across 5 named host organizations)* |
| **Duration & Attendance** | **12 months starting June 1, 2027**; remote-first (~5–10 hrs/month cohort calls) plus mandatory all-expenses-paid **July 2027 Kick-Off** and **October 2027 MozFest** |
| **Cohort Size** | **10 Fellowships total** across Track I (5 slots) and Track II (Independent slots, including 1 Creative Advocacy slot) |
| **Published Schedule** | **LOI Due:** 2026-12-17 23:59 PT · **Full-App Invites:** 2027-02-16 · **Full App Due:** 2027-03-12 · **Notifications:** 2027-04-30 · **Start:** 2027-06-01 |
| **IP & Open Licensing** | **Fellow retains copyright, patent, and proprietary rights**, committing to release code and non-confidential outputs under open licenses in consultation with Mozilla |
| **Legal & Payment Baseline (`Observed` vs. `Unknown`)** | **Observed (RFP):** Open to **individuals globally** (not teams or organizations); requires legal capacity to receive grant funds from Mozilla Foundation. **Unknown (not stated in the RFP):** Whether a USD-capable bank account is required for disbursement and whether lack of US 501(c)(3) recognition or fiscal sponsorship affects individual tax or payment eligibility remain **`Unknown`** until verified against Mozilla grant contracting terms and applicant residency |

---

## 2. Mozilla Judging Framework (`Observed` Criteria & `Proposed` Alignment)

Every LOI is reviewed against **three core pillars** (`Observed`, RFP pp. 2 & 11) and **six selection questions**:

1. **Agency — Does it put people in control?** (`Proposed` alignment: local-first, passive-only hardware/software/compute inventory with strict refusal of hidden compute hijacking or opaque cloud lock-in.)
2. **Commons — Does it cultivate open infrastructure rather than moats?** (`Proposed` alignment: open schemas, PostgreSQL 16 row-level-security 3-collection isolation, zero-dependency Go/Python discovery runtimes, and MIT-licensed public catalogs.)
3. **Economic Conditions — Can it reshape market defaults?** (`Proposed` alignment: PCPartPicker-style transparent total-cost, hardware compatibility, API, and local-vs-hosted comparisons so builders and small orgs avoid extractive cloud defaults.)

**Six Sanity-Check Selection Questions Before Human Drafting:**
1. *Is it early?* (`Proposed`: independent local-vs-cloud AI stack compatibility and passive asset discovery still lack open, verifiable public standards.)
2. *Who is it for?* (`Proposed`: small organizations, independent developers, educators, researchers, and community technologists deciding between existing hardware and rented GPU/API stacks.)
3. *Can you build it in 12 months?* (`Proposed`: anchor Q1–Q4 on hardening existing open prototypes into signed releases and rights-cleared compatibility datasets.)
4. *Who holds the power?* (`Proposed` cross-repo architecture in [`Pick-Your-AI/universal-asset-discovery`](https://github.com/Pick-Your-AI/universal-asset-discovery) and [`Pick-Your-AI/pick-your-ai-schema`](https://github.com/Pick-Your-AI/pick-your-ai-schema)): design separates private tenant `user_data` from shared public `hardware_catalog` and `software_catalog` collections.
5. *What do you bring to and gain from the cohort?* (`Proposed`: bringing open schema/security engineering while seeking physical multi-OS host pilot feedback, MozFest visibility, and open-governance peer rigor.)
6. *Could you become a defining voice?* (`Proposed`: helping establish auditable, vendor-neutral AI stack selection practices.)

---

## 3. Section-by-Section Evidence & Human Prompt Workbook

### Section 1 — Applicant Information & Eligibility (`Unknown` Personal Fields + `Observed` Public Links)

- **Human Applicant Fields (`Unknown` — must be completed and verified by the individual applicant; check exact portal widgets live on `mzl.la/fellowshipsLOI`, which exposes no per-field character caps):**
  - Full Name, Preferred Name, Pronouns, Email, Primary City/Country, Other Work Permissions, Current Role/Affiliation, LinkedIn URL, GitHub URL, Portfolio URL, Experience bracket, 12-month availability from `2027-06-01` (`Yes/No`), Legal eligibility to receive grant funds from Mozilla Foundation (`Yes/No`).
- **Builder Profile — *"Show us the thing"* (`<= 200 words`, `Observed` public artifacts):**
  - [PickYour.AI Live Interactive Stack Builder](https://pickyour.ai/) — Interactive 7-layer (`T0`–`T6`) AI stack builder with 4 starter templates in transparent Demo Mode ([methodology & data disclosures](https://pickyour.ai/methodology#data)).
  - [`Pick-Your-AI/universal-asset-discovery`](https://github.com/Pick-Your-AI/universal-asset-discovery) — Cross-platform passive hardware, software, and compute discovery (`packages/uad_runtime` Python 3.12+, Go 1.22 zero-dependency stdlib daemon, PostgreSQL 16 RLS-isolated 3-collection storage, Compose Live-Lab E2E, CI-verified 3-OS native matrix).
  - [`Pick-Your-AI/pick-your-ai-website`](https://github.com/Pick-Your-AI/pick-your-ai-website) — Web builder interface exploring component compatibility and infrastructure trade-offs with synthetic preview data.
  - [`Pick-Your-AI/pick-your-ai-research`](https://github.com/Pick-Your-AI/pick-your-ai-research) & [`Pick-Your-AI/pick-your-ai-schema`](https://github.com/Pick-Your-AI/pick-your-ai-schema) — Shared component compatibility rules, canonical IDs, and PostgreSQL schema contracts.
  - [`Pick-Your-AI/pick-your-ai-hardware`](https://github.com/Pick-Your-AI/pick-your-ai-hardware) & [`Pick-Your-AI/pick-your-ai-datasets`](https://github.com/Pick-Your-AI/pick-your-ai-datasets) — Hardware/accelerator catalog and evidence-backed dataset rights/provenance directory.
  - [`Pick-Your-AI/pick-your-ai-sustainability`](https://github.com/Pick-Your-AI/pick-your-ai-sustainability) — Public financial transparency, nonprofit readiness, and conflict-of-interest ethics repository.

### Section 2 — Fellowship Track & Focus (`Proposed` Options Requiring Team Decision)

- **Track (`Proposed`; applicant fit `Unknown`):** `Track II: Independent Fellow` *(Targeted at **"senior, recognized innovators with a record of independent leadership"** (`Observed`, RFP); individual applicant fit remains **`Unknown`** until an applicant is named and assessed. Recommended over Track I unless the applicant plans to embed inside one of Mozilla's 5 named Track I host organizations: BASAibu, Fundación Kamanau, LAS Art Foundation, Quantum Village, or Slum & Rural Health Initiative).*
- **Primary Issue Area (`Proposed` — pick one):**
  - Primary recommendation: **`Sovereign AI, public infrastructure, and maintenance`**
  - Alternate option: **`Raising p(bloom)`** *(or `Shared security and audit infrastructure for small organizations` if scoped strictly to small-org security/audit tooling)*

### Section 3 — Project Proposal Prompts (`Observed` Baselines vs. `Proposed` Scope)

Every row below lists verified RFP caps (`Observed`), factual anchors, and prompt questions. **The human applicant must author all final sentences directly.**

| Form Field | Limit (`Observed`) | Verified Anchors (`Observed`) & Authoring Guidance (`Proposed`) |
| --- | --- | --- |
| **Proposed Project Title** | `10 words` | Keep concrete and jargon-free (`Proposed` starting themes: *Pick Your AI: Open Sovereign AI Stack & Asset Commons*; *Open Infrastructure for Sovereign, Inspectable AI Stack Discovery*). |
| **Your One-Liner** | `30 words` | State the problem + what is built + who gains control (`Proposed`: "PCPartPicker for AI" + passive local discovery + vendor-neutral local vs. hosted stack comparison without telemetry lock-in). |
| **Project Summary** | `200 words` | Suggested 4-beat outline (`Proposed`): (1) opaque local-vs-cloud AI choices force cloud lock-in; (2) `Observed` open schemas, PG 16 3-collection isolation, and CI-verified Python/Go Live-Lab prototypes; (3) `Proposed` 12-month goal to qualify physical 3-OS endpoint discovery, curate rights-cleared compatibility catalogs, and launch an auditable public stack builder; (4) `Commons` + `Economic Conditions` fit. |
| **Target Users** | `50 words` | Independent developers, researchers, small nonprofits, clinics, educators, and community technologists choosing between hardware they already own and rented GPU/API infrastructure (`Proposed`). |
| **Traction to Date** | `50 words` | Disclose **pre-launch / working prototype** status accurately (`Observed`): multi-repo open architecture, automated schema/contract tests, reproducible Go 1.22 daemon builds + SPDX 2.3 SBOM, and Compose Live-Lab E2E on synthetic fixtures; external production user counts remain `0` / `Unknown`. |
| **Primary Outputs** | Checkboxes | `Technology platform or tool`, `Dataset`, `Research publication` *(plus `Policy framework` if including catalog admission/licensing standards)*. |
| **Project Stage** | Radio | **`Working prototype`** (`Observed`: matches live `https://pickyour.ai/` Demo Mode preview + UAD Live-Lab CI without overclaiming production adoption). |
| **Project Impact** | `150 words` | Focus on measurable transparency (`Proposed` & aligned with [Public-Benefit Measurement Plan](public-benefit-measurement-plan.md)): moving AI stack selection from black-box subscriptions to inspectable compatibility, energy/RAM limits, and license/privacy boundaries. |
| **Disruption** | `50 words` | Proprietary cloud AI platforms and black-box hardware/API bundles whose lock-in relies on hiding total cost of ownership, compatibility, and local hardware capability (`Proposed`). |
| **Project Milestones** | `150 words` | **Proposed Q1–Q4 Plan (2027-06 – 2028-05):** **Q1:** Kick-Off + physical 3-OS Linux/macOS/Windows endpoint qualification + upstream license reviews; **Q2:** Rights-cleared seed hardware/software compatibility dataset + MozFest 2027 feedback; **Q3:** Integrate signed local discovery (`uad-collector`) with open compatibility/cost builder + small-org pilot (`Unknown` pilot partners today); **Q4:** Signed v1.0 open release (SBOM + SLSA provenance), public dataset release, stewardship handoff docs. |
| **Charitable Purpose & Public Benefit** | `Yes` + `150 words` | Open-source code, rights-cleared public catalogs, privacy-by-architecture (never selling or pooling private `user_data` telemetry), and practical cost reduction for resource-constrained nonprofits and educators (`Proposed`; legal status remains unverified). |
| **Work in the Open** | Checkboxes | `Open sourcing code or other assets`, `Openly sharing datasets`, `Publishing educational materials`, `Public workshops or presentations`. |

### Section 4 — Professional Background (`Unknown` Individual Narrative — Human-Authored Only)

- **Most Relevant Experience (`<= 150 words`):** Written directly by the human applicant highlighting concrete systems built and shipped.
- **Technical Expertise (`<= 100 words`):** Ground in verifiable stack components (`Observed` in org repos: Go 1.22 zero-dependency stdlib systems code, Python 3.12+, PostgreSQL 16 RLS & multi-tenant boundaries, reproducible builds/SBOM/supply-chain security, structured compatibility schemas).
- **Your Role in the Field by May 2028 (`<= 150 words`) & What's Next (`<= 150 words`):** Written directly by the applicant. Any reference to Pick Your AI's community nonprofit/fiscal-sponsorship exploration must state clearly that incorporation and institutional hosting remain *planned / under evaluation* (`Unknown`, per [Entity Baseline](../nonprofit/entity-baseline.md)).

### Sections 5–7 — Motivation, External Support, AI Disclosure & Terms

- **Fellowship Motivation (`select up to 3`):** Suggested `Proposed` candidates: `Funding to focus on my work`, `Peer learning with a cohort` (or `Access to Mozilla's network of partners and collaborators`), `Help with strategy, sustainability, or a path to scale` (or `Visibility and platforms to share my work`).
- **External Support (`<= 100 words`):** Disclose accurately (`Unknown` unless applicant submitted elsewhere; Pick Your AI sustainability research lists candidate programs in research/screening status without active grants awarded).
- **AI & Translation Disclosure (Section 6):** Select **`Yes`** if any part of this workbook or AI tooling informed preparation, and author your own transparent Section 6 statement (no paste-ready disclosure text is supplied here). To avoid under-reporting AI assistance, verify that your human-written disclosure covers every AI-assisted element used from this workbook plus any of your own supportive use:
  - RFP requirement, deadline, and word-limit extraction
  - Public repository link, artifact, and evidence verification
  - Track and issue-area recommendations (`Section 2`)
  - Suggested project titles, one-liners, and answer wording/outlines (`Section 3`)
  - Proposed Q1–Q4 milestone plan and framing options (`Section 3`)
  - Any applicant-side brainstorming, language clarification, or translation, while confirming all submitted answers are written in the human applicant's own voice
- **Prior Mozilla Engagement, Peer-Funder Sharing & Privacy Notice (Section 7):** Answer prior engagement with Mozilla Foundation, MozFest, or anyone across the pan-Mozilla community (`Observed` live portal field), and confirm Peer-Funder Sharing (`Yes` enables Mozilla to share the LOI with aligned public-interest tech funders) plus Privacy Notice agreement.
