# Mozilla Foundation Fellowships 2027–2028 — Evidence Pack & Team Discussion Packet

> **Status:** `DRAFT FOR TEAM DISCUSSION — NO EXTERNAL SUBMISSION AUTHORIZED` · Tracking issues [`#4`](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/4), [`#23`](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/23) · Prepared **2026-12-08 UTC**
>
> **Pre-Submission Guardrail:** **0** external portal edits or submissions have been performed. Nothing will be entered into [`https://mzl.la/fellowshipsLOI`](https://mzl.la/fellowshipsLOI) until the team reviews these materials and the human applicant authors and approves final responses.
>
> **Related Open Team-Review Pull Requests:**
> - Qualification brief & claim manifest: [`Pick-Your-AI/pick-your-ai-sustainability#207`](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/pull/207)
> - Section-by-section LOI prep workbook: [`Pick-Your-AI/pick-your-ai-sustainability#208`](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/pull/208)

## AI Drafting Provenance & Evidence Boundaries

- **AI Drafting Provenance (following the repository format in [Grant Application Kit](grant-application-kit.md)):** This discussion packet was assembled with AI assistance on **2026-12-08** to verify live GitHub repository metadata, assemble bare verified public links and factual anchors for Section 1 (`Builder Profile`, `200 words max`), and collect unresolved applicant and strategic decisions into one team agenda. It contains zero pre-generated applicant prose for submission fields.
- **Mozilla AI-Use Primary Source (`Observed` 2026-12-08 UTC):** Mozilla's official 16-page [Fellowship 2027–2028 RFP PDF](https://assets.mofoprod.net/network/documents/PUBLIC_2027_2028_Fellowship_RFP-3.pdf) (pp. 12 & 16) and Section 6 on the live [LOI portal (`mzl.la/fellowshipsLOI`)](https://mzl.la/fellowshipsLOI) instruct that AI tools may assist supportive preparation (**brainstorming, clarifying language, and translation**) but must not replace the applicant's own voice or generate full application answers, and require explicit AI disclosure on the submitted form. The kit's [AI provenance section](grant-application-kit.md#ai-provenance-and-responsible-authorship) documents NLnet separately and is linked here strictly for local provenance formatting.
- **Evidence Discipline:** Public repository metadata, CI results, and live web pages cited below are **`Observed`** as of **2026-12-08 UTC**; open choices for team discussion remain **`Unknown`** or **`Proposed`** per the [Grant Application Kit](grant-application-kit.md).

---

## 1. Verified Public Repository & Evidence Links (`Observed` 2026-12-08 UTC)

Bare verified public links and factual anchors (`Observed` live on `2026-12-08 UTC`) for the human applicant to select from and describe in their own voice within Mozilla's `200 words max` `Builder Profile` (*"Show us the thing"*) cap in the [Full 16-Page RFP PDF](https://assets.mofoprod.net/network/documents/PUBLIC_2027_2028_Fellowship_RFP-3.pdf). **Zero pre-generated submission prose is included here.**

- **Live interactive demo:** [`https://pickyour.ai/`](https://pickyour.ai/) · [methodology & data disclosures](https://pickyour.ai/methodology#data) *(Demo Mode preview; 7 layers `T0`–`T6`, 4 templates)*
- **GitHub organization:** [`https://github.com/Pick-Your-AI`](https://github.com/Pick-Your-AI)
- **Public repositories (`MIT`):**
  - [`https://github.com/Pick-Your-AI/universal-asset-discovery`](https://github.com/Pick-Your-AI/universal-asset-discovery) *(Go 1.22, Python 3.12+, PostgreSQL 16 RLS, Compose Live-Lab E2E, 3-OS CI matrix)*
  - [`https://github.com/Pick-Your-AI/pick-your-ai-website`](https://github.com/Pick-Your-AI/pick-your-ai-website)
  - [`https://github.com/Pick-Your-AI/pick-your-ai-research`](https://github.com/Pick-Your-AI/pick-your-ai-research)
  - [`https://github.com/Pick-Your-AI/pick-your-ai-schema`](https://github.com/Pick-Your-AI/pick-your-ai-schema)
  - [`https://github.com/Pick-Your-AI/pick-your-ai-hardware`](https://github.com/Pick-Your-AI/pick-your-ai-hardware)
  - [`https://github.com/Pick-Your-AI/pick-your-ai-datasets`](https://github.com/Pick-Your-AI/pick-your-ai-datasets)
  - [`https://github.com/Pick-Your-AI/pick-your-ai-sustainability`](https://github.com/Pick-Your-AI/pick-your-ai-sustainability)

---

## 2. Observed Public Organization, License & Milestone Audit (`2026-12-08 UTC`)

- **Organization (`Observed`):** [`github.com/Pick-Your-AI`](https://github.com/Pick-Your-AI) hosts **23 public repositories** (plus 4 private internal repositories).
- **License Audit (`Observed` via GitHub REST API):** **22 of 23 public `Pick-Your-AI` repositories** — including all 7 showcased flagship repositories (`universal-asset-discovery`, `pick-your-ai-website`, `pick-your-ai-research`, `pick-your-ai-hardware`, `pick-your-ai-datasets`, `pick-your-ai-sustainability`, `Knowledge-Base`) plus `pick-your-ai-schema` — already return GitHub-detected **`MIT License` (`spdx_id: "MIT"`)**.
  - The sole public repository without a root `LICENSE` file on `main` is [`Pick-Your-AI/pick-your-ai-volunteers`](https://github.com/Pick-Your-AI/pick-your-ai-volunteers), which already has open PR [`Pick-Your-AI/pick-your-ai-volunteers#14`](https://github.com/Pick-Your-AI/pick-your-ai-volunteers/pull/14) (`Add MIT license`). No additional `LICENSE` PRs are needed on flagship repositories.
- **Latest Verified `universal-asset-discovery` `main` Milestone (`Observed` @ `e10bf807`):**
  - 14 PRs landed (`#2442`–`#2455`): live PostgreSQL 16 verification + row-level security tests, consolidated `0000`–`0012` migrations, `psycopg` v3 tenant-scoped repositories, stdlib HTTP + OIDC JWKS stub + SSR Dashboard BFF, Go 1.22 zero-dependency stdlib daemon + BOINC/FAH/Fleet/osquery loopback collectors, deterministic 3-OS native CI matrix (`ubuntu-24.04`, `macos-latest`, `windows-latest`) + SPDX 2.3 SBOM, raw export (`PATH-08`) + outbox queue relay, `Alpha Live-Lab Compose E2E` green on `main` (run `48046265811`), and `llms.txt` (`#2449`) with companion vocabulary PR [`Pick-Your-AI/Knowledge-Base#26`](https://github.com/Pick-Your-AI/Knowledge-Base/pull/26) open with 2/2 CI green.
  - All Live-Lab E2E and fixture verifications above use synthetic data; external community adoption and live production user metrics remain **`0` / `Unknown`**.

---

## 3. Human-Authoring LOI Scratchpad (`Observed` RFP Word Limits & Live Portal Checklist)

Fill in using the human applicant's own voice, then verify exact word/character counts locally before pasting anything into [`https://mzl.la/fellowshipsLOI`](https://mzl.la/fellowshipsLOI). **Important:** Verify exact portal widget constraints live before final paste — the [Full 16-Page RFP PDF](https://assets.mofoprod.net/network/documents/PUBLIC_2027_2028_Fellowship_RFP-3.pdf) specifies prose word caps (`10w`–`200w`) while the live form (`mzl.la/fellowshipsLOI`) does not expose per-field HTML `maxlength` caps on all short inputs and includes additional questions (`Pronouns`; Section 7 prior pan-Mozilla engagement):

- **Section 1 — Personal & Eligibility (`Unknown`):**
  - Full Name, Preferred Name, Pronouns, Email, Primary City/Country, Other Work Permissions, Current Role/Affiliation, LinkedIn URL, GitHub URL, Portfolio URL, Experience bracket, 12-month availability starting `2027-06-01` (`Yes/No`), Legal eligibility to receive USD grant funds (`Yes/No`).
- **Section 2 — Track & Focus (`Proposed`):**
  - Track: `[ ] Track II: Independent Fellow` *(or `Track I: Embedded`)*
  - Primary Issue Area: `[ ] Sovereign AI, public infrastructure, and maintenance` *(alternative: `Raising p(bloom)`)*
- **Section 3 — Proposal Prompts (`Observed` RFP word caps):**
  - Proposed Project Title (`<= 10 words`):
  - Your One-Liner (`<= 30 words`):
  - Project Summary (`<= 200 words`):
  - Target Users (`<= 50 words`):
  - Traction to Date (`<= 50 words`, disclose pre-launch / synthetic Demo Mode honestly):
  - Primary Outputs (checkboxes) + Project Stage (`Working prototype`):
  - Project Impact (`<= 150 words`):
  - Disruption (`<= 50 words`):
  - Project Milestones Q1–Q4 (`<= 150 words`):
  - Charitable Purpose (`Yes`) + Public Benefit (`<= 150 words`):
  - Work in the Open (checkboxes):
- **Section 4 — Background (`Observed` RFP word caps):**
  - Most Relevant Professional Experience (`<= 150 words`):
  - Technical Expertise (`<= 100 words`):
  - Your Role in the Field by May 2028 (`<= 150 words`):
  - What's Next after Fellowship (`<= 150 words`):
- **Sections 5–7 — Motivations, Support, AI Disclosure & Terms:**
  - Top 3 Motivations (select up to 3)
  - External Support (`<= 100 words`)
  - How did you hear + Referral
  - AI Disclosure (`Yes` / `No` + explanation matching actual supportive usage)
  - Prior engagement with Mozilla Foundation / MozFest / pan-Mozilla community (`Section 7` live portal question)
  - Peer-Funder Sharing (`Yes` / `No`) + Privacy Notice agreement

```bash
# Quick local token/character count helper using whitespace-split (`str.split()`):
python3 -c 'import sys; text = sys.stdin.read().strip(); print(len(text.split()), "whitespace-split words |", len(text), "chars")'
```

---

## 4. Dated Source-Observation Log (`Observed` 2026-12-08 UTC)

| ID | Source Observed | Inspection Scope & Method (`2026-12-08 UTC`) | Limits / Unverified Areas |
| --- | --- | --- | --- |
| **M1** | [Mozilla 2027–2028 Fellowship Call Page](https://www.mozillafoundation.org/en/what-we-do/grantmaking/fellowship/2027-call-for-applications/) | Live page check: program announcement, Track I/II overview, LOI deadline `2026-12-17 23:59 PT` | Applicant individual eligibility depends on human applicant (`Unknown`) |
| **M2** | [Full 16-Page RFP PDF](https://assets.mofoprod.net/network/documents/PUBLIC_2027_2028_Fellowship_RFP-3.pdf) | Full PDF review: `$125,000` Track II breakdown, schedule dates, pillars, prose word caps, AI rules (pp. 12, 16) | Narrative quality & reviewer scoring remain subject to Mozilla selection |
| **M3** | [LOI Portal (`mzl.la/fellowshipsLOI`)](https://mzl.la/fellowshipsLOI) | Read-only form inspection across sections (`0` fields entered or submitted) | No HTML character limits exposed on several short inputs |
| **M4** | [`api.github.com/orgs/Pick-Your-AI/repos`](https://github.com/Pick-Your-AI) & REST `/license` | Verified `23` public repos, `22/23` `spdx_id: MIT`, open [`pick-your-ai-volunteers#14`](https://github.com/Pick-Your-AI/pick-your-ai-volunteers/pull/14) | `pick-your-ai-volunteers#14` remains unmerged on PR branch |
| **M5** | [`pickyour.ai`](https://pickyour.ai/) & [`/methodology#data`](https://pickyour.ai/methodology#data) | Live UI observation confirming interactive 7-layer preview in Demo Mode | Preview uses synthetic/demo baseline data |

---

## 5. Five Team Decisions Required Before Any Submission (Deadline: `2026-12-17 23:59 PT`)

1. **Applicant Identity, Track II Bar & Eligibility (Section 1 — `Unknown`):** Confirm who will apply as the individual applicant (Track II fellowships are awarded to individuals, not unincorporated groups), assess individual fit against Track II's *"senior, recognized innovators with a record of independent leadership"* bar (`Observed`, RFP; applicant fit currently **`Unknown`**), verify legal capacity to receive grant funds from Mozilla Foundation, and confirm 12-month commitment starting **June 1, 2027** (including July 2027 Kick-Off and October 2027 MozFest).
2. **Focus Area Positioning (Section 2 — `Proposed`):** Lock **`Sovereign AI, public infrastructure, and maintenance`** vs. **`Raising p(bloom)`** as the single Track II Primary Issue Area.
3. **Optional Volunteers License PR Cleanup (`Observed`):** Flagship repositories already display `MIT License` (`22/23` public repos verified). Decide whether to review and merge existing open PR [`Pick-Your-AI/pick-your-ai-volunteers#14`](https://github.com/Pick-Your-AI/pick-your-ai-volunteers/pull/14) (`Add MIT license`) for `23/23` public org-wide MIT coverage.
4. **Human-Authored Drafts (Sections 3 & 4 — `Unknown`):** Coordinate author drafting in the applicant's own voice, verifying factual consistency with `Observed / Unknown` evidence boundaries and word caps without violating Mozilla's anti-AI-generation policy.
5. **Exact Section 6 AI Disclosure Wording (`Proposed`):** Agree on the transparent 1–2 sentence disclosure matching actual supportive AI usage during preparation.
