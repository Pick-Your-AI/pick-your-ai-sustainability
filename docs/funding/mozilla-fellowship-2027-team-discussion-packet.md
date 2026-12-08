# Mozilla Foundation Fellowships 2027–2028 — Evidence Pack & Team Discussion Packet

> **Status:** `DRAFT FOR TEAM DISCUSSION — NO EXTERNAL SUBMISSION AUTHORIZED` · Prepared **2026-12-08 UTC**
>
> **Pre-Submission Guardrail:** **0** external portal edits or submissions have been performed. Nothing will be entered into [`https://mzl.la/fellowshipsLOI`](https://mzl.la/fellowshipsLOI) until the team reviews these materials and the human applicant authors and approves final responses.
>
> **Related Open Team-Review Pull Requests:**
> - Qualification brief & claim manifest: [`Pick-Your-AI/pick-your-ai-sustainability#207`](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/pull/207)
> - Section-by-section LOI prep workbook: [`Pick-Your-AI/pick-your-ai-sustainability#208`](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/pull/208)

## AI Drafting Provenance & Evidence Boundaries

- **AI Drafting Provenance (matching [Grant Application Kit](grant-application-kit.md#ai-provenance-and-responsible-authorship)):** This discussion packet was assembled with AI assistance on **2026-12-08** to verify live GitHub repository metadata, count words in the factual "Show us the thing" link block against the Mozilla RFP cap (`<= 200 words`), and collect unresolved applicant and strategic decisions into one team agenda. It contains zero pre-generated applicant prose for submission fields. Under Mozilla RFP pp. 12 & 16 ([Full 16-Page RFP PDF](https://assets.mofoprod.net/network/documents/PUBLIC_2027_2028_Fellowship_RFP-3.pdf)), AI tools may support preparation, but the human applicant must write final answers in their own voice and disclose supportive AI usage in Section 6.
- **Evidence Discipline:** Public repository metadata, CI results, and live web pages cited below are **`Observed`** as of **2026-12-08 UTC**; open choices for team discussion remain **`Unknown`** or **`Proposed`** per the [Grant Application Kit](grant-application-kit.md).

---

## 1. Verified `"Show Us the Thing"` Link Block (`Observed`, `112 words`, `<= 200 words` cap)

Verified live on `2026-12-08` for Section 1 (`Builder Profile`, `200 words max` RFP cap) using strictly factual descriptions and working public URLs:

```text
Live Interactive Prototype:
- PickYour.AI Stack Builder (https://pickyour.ai/) — Interactive 7-layer (T0–T6) AI stack comparison tool and starter templates (transparent Demo Mode with methodology notes at https://pickyour.ai/methodology#data).

Open-Source Repositories (https://github.com/Pick-Your-AI):
- universal-asset-discovery (https://github.com/Pick-Your-AI/universal-asset-discovery) — Cross-platform passive hardware, software, and compute discovery (Go 1.22 zero-dependency stdlib daemon, Python 3.12+ contracts, PostgreSQL 16 row-level-security 3-collection isolation, Compose Live-Lab E2E, CI-verified 3-OS matrix).
- pick-your-ai-website (https://github.com/Pick-Your-AI/pick-your-ai-website) — Source code for PickYour.AI web builder preview.
- pick-your-ai-research (https://github.com/Pick-Your-AI/pick-your-ai-research) & pick-your-ai-schema (https://github.com/Pick-Your-AI/pick-your-ai-schema) — Shared component compatibility rules, IDs, and PostgreSQL schema contracts.
- pick-your-ai-hardware (https://github.com/Pick-Your-AI/pick-your-ai-hardware) & pick-your-ai-datasets (https://github.com/Pick-Your-AI/pick-your-ai-datasets) — Hardware/accelerator and dataset provenance & rights catalogs.
- pick-your-ai-sustainability (https://github.com/Pick-Your-AI/pick-your-ai-sustainability) — Open funding, ethics, and governance transparency ledger.
```

---

## 2. Observed Public Organization, License & Milestone Audit (`2026-12-08 UTC`)

- **Organization (`Observed`):** [`github.com/Pick-Your-AI`](https://github.com/Pick-Your-AI) hosts **23 public repositories** (plus 4 private internal repositories).
- **License Audit (`Observed` via GitHub REST API):** **22 of 23 public `Pick-Your-AI` repositories** — including all 7 showcased flagship repositories (`universal-asset-discovery`, `pick-your-ai-website`, `pick-your-ai-research`, `pick-your-ai-hardware`, `pick-your-ai-datasets`, `pick-your-ai-sustainability`, `Knowledge-Base`) plus `pick-your-ai-schema` — already return GitHub-detected **`MIT License` (`spdx_id: "MIT"`)**.
  - The sole public repository without a root `LICENSE` file on `main` is [`Pick-Your-AI/pick-your-ai-volunteers`](https://github.com/Pick-Your-AI/pick-your-ai-volunteers), which already has open PR [`Pick-Your-AI/pick-your-ai-volunteers#14`](https://github.com/Pick-Your-AI/pick-your-ai-volunteers/pull/14) (`Add MIT license`). No additional `LICENSE` PRs are needed on flagship repositories.
- **Latest Verified `universal-asset-discovery` `main` Milestone (`Observed` @ `e10bf807`):**
  - 14 PRs landed (`#2442`–`#2455`): live PostgreSQL 16 verification + row-level security tests, consolidated `0000`–`0012` migrations, `psycopg` v3 tenant-scoped repositories, stdlib HTTP + OIDC JWKS stub + SSR Dashboard BFF, Go 1.22 zero-dependency stdlib daemon + BOINC/FAH/Fleet/osquery loopback collectors, deterministic 3-OS native CI matrix (`ubuntu-24.04`, `macos-latest`, `windows-latest`) + SPDX 2.3 SBOM, raw export (`PATH-08`) + outbox queue relay, `Alpha Live-Lab Compose E2E` green on `main` (run `48046265811`), and `llms.txt` (`#2449`) with companion vocabulary PR [`Pick-Your-AI/Knowledge-Base#26`](https://github.com/Pick-Your-AI/Knowledge-Base/pull/26) open with 2/2 CI green.
  - All Live-Lab E2E and fixture verifications above use synthetic data; external community adoption and live production user metrics remain **`0` / `Unknown`**.

---

## 3. Human-Authoring LOI Scratchpad (`Observed` Exact RFP Caps)

Fill in using the human applicant's own voice, then verify exact word/character counts locally before pasting anything into [`https://mzl.la/fellowshipsLOI`](https://mzl.la/fellowshipsLOI):

- **Section 1 — Personal & Eligibility (`Unknown`):**
  - Full Name (`100 chars`), Preferred Name (`100 chars`), Email (`100 chars`), Primary City/Country, Other Work Permissions (`100 chars`), Current Role/Affiliation (`150 chars`), LinkedIn URL, GitHub URL, Portfolio URL, Experience bracket, 12-month availability starting `2027-06-01` (`Yes/No`), Legal eligibility to receive USD grant funds (`Yes/No`).
- **Section 2 — Track & Focus (`Proposed`):**
  - Track: `[ ] Track II: Independent Fellow` *(or `Track I: Embedded`)*
  - Primary Issue Area: `[ ] Sovereign AI, public infrastructure, and maintenance` *(alternative: `Raising p(bloom)`)*
- **Section 3 — Proposal Prompts:**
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
- **Section 4 — Background:**
  - Most Relevant Professional Experience (`<= 150 words`):
  - Technical Expertise (`<= 100 words`):
  - Your Role in the Field by May 2028 (`<= 150 words`):
  - What's Next after Fellowship (`<= 150 words`):
- **Sections 5–7 — Motivations, Support, AI Disclosure & Terms:**
  - Top 3 Motivations (select up to 3)
  - External Support (`<= 100 words`)
  - How did you hear + Referral (`<= 50 chars`)
  - AI Disclosure (`Yes` / `No` + explanation matching actual supportive usage)
  - Peer-Funder Sharing (`Yes` / `No`) + Privacy Notice agreement

```bash
# Quick local word-count check for any human-authored paragraph:
python3 -c 'import sys; text = sys.stdin.read().strip(); print(len(text.split()), "words |", len(text), "chars")'
```

---

## 4. Five Team Decisions Required Before Any Submission (Deadline: `2026-12-17 23:59 PT`)

1. **Applicant Identity & Eligibility (Section 1 — `Unknown`):** Confirm who will apply as the individual applicant (Track II fellowships are awarded to individuals, not unincorporated groups), legal capacity to receive USD grant funds from Mozilla Foundation, and 12-month commitment starting **June 1, 2027** (including July 2027 Kick-Off and October 2027 MozFest).
2. **Focus Area Positioning (Section 2 — `Proposed`):** Lock **`Sovereign AI, public infrastructure, and maintenance`** vs. **`Raising p(bloom)`** as the single Track II Primary Issue Area.
3. **Optional Volunteers License PR Cleanup (`Observed`):** Flagship repositories already display `MIT License` (`22/23` public repos verified). Decide whether to review and merge existing open PR [`Pick-Your-AI/pick-your-ai-volunteers#14`](https://github.com/Pick-Your-AI/pick-your-ai-volunteers/pull/14) (`Add MIT license`) for `23/23` public org-wide MIT coverage.
4. **Human-Authored Drafts (Sections 3 & 4 — `Unknown`):** Coordinate author drafting in the applicant's own voice, verifying factual consistency with `Observed / Unknown` evidence boundaries and word caps without violating Mozilla's anti-AI-generation policy.
5. **Exact Section 6 AI Disclosure Wording (`Proposed`):** Agree on the transparent 1–2 sentence disclosure matching actual supportive AI usage during preparation.
