# Opportunity evidence register

This register contains **66 distinct program/channel records**, including the Catalyst Exploratory Fund and the Google Cloud and AWS research-credit programs. Records distinguish historical source evidence and individually accepted findings from pending receiving work. Dated observations retain their access limits. Applicant qualification and authorization require separate evidence.

The canonical data is [opportunities.json](opportunities.json), with [schema](opportunities.schema.json). Stable `owning_research_key` values connect records to GitHub research work. The original 39 owning issue URLs were matched to the dated independent 72-issue snapshot, with 71 parent and 43 blocker relationships and a persisted Project audit. Later receiving additions do not extend that historical audit; their issue/Project readback remains separate. Historical verification and saved-view checks are reported in the [execution report](../docs/execution-report.md).

A shared owning key means one comparative research package evaluates different programs. It does not create duplicate provider tasks. Closed programs and scope exclusions are retained so future research does not revive them as current offers. The Cloudflare historical OSS name and Project Alexandria use one record.

## Funding and nonprofit records

| Program | Owning key | Opportunity disposition |
|---|---|---|
| Restack | E03-01 | Not Pursuing for ordinary AI-builder scope |
| CodeSupply | E03-01 | Defer application; P2 qualification research only |
| NGI Zero Commons Fund | E03-01 | Not Pursuing — closed |
| Secure Open Source Fund | E03-02 | Defer application; verify maintainer and project fit |
| [Sponsors for organizations](opportunities/github-sponsors.json) | E04-01 | Done / Verified readiness research; actual recipient, authority and payout route Unknown; setup remains on hold |
| Member-project fiscal sponsorship | E01-04 | Rolling inquiry/application process; acceptance may take months |
| Associated project fiscal hosting | E01-04 | Application process documented; PYA acceptance/relationship Unknown |
| Fiscal hosting for open-source projects | E01-04 | Application/validation route documented; no acceptance claimed |
| Google for Nonprofits — United States | E03-07 | Eligibility route documented; no qualified applicant established |
| Sovereign Tech Fund | E03-03 | Not Pursuing for ordinary builder scope; research only for a real foundational component |
| Open Source in Science | E03-03 | Program LOI route documented; no current special open call |
| PESOSE (NSF 26-506) | E03-06 | Active solicitation; PYA applicant route not qualified |
| Small Research Grants on Education | E03-05 | Watch for a verified reopening; do not apply |
| [New Media](../docs/research/education-accessibility-funding-screen.md) | E03-05 | Done / Verified public findings; conditional fit, actual grantee and invitation Unknown |
| Causes Portal / workplace giving channel | E04-04 | Nonprofit registration route documented; applicant validation Unknown |
| SBA 7(a) business loans | E03-08 | Completed nonbinding screen; Not Pursuing as present charitable project funding; no borrowing commitment |
| YC standard investment deal | E03-08 | Completed nonbinding screen; Not Pursuing for the current charitable-funding shortlist; no investment or issuance |
| GoFundMe personal/business fundraiser | E04-02 | P2 conditional lead; recipient/country/authority and exact permitted-use terms remain Unknown |
| GoFundMe certified nonprofit fundraiser | E04-02 | P2 conditional lead; recognized beneficiary/host, certification and agreement remain Unknown |
| Kickstarter creative-project crowdfunding | E04-02 | P3 not selected for the current maintenance scope; a new admissible creative proposal would need reassessment |
| [Catalyst Exploratory Fund](../research/funding/research-software-catalyst-fund-2026.md) | E02-05 | P2 research lead; applications open until 2026-12-31; applicant, scope and budget Unknown; no submission authorized |

## How to interpret fields

- `source_review_status` describes source consistency. `applicant_qualification_status` and the three eligibility-phase fields describe unresolved or conditional applicant gates.
- `work_status` belongs to the owning research issue. `opportunity_stage`, `current_disposition`, `application_outcome`, `award_status`, `activation_status` and `reporting_status` describe different decisions or evidence.
- `priority` is a justified research/record priority. A closed opportunity can have a lower priority than the broader package containing it. Every numeric component of `scoring` remains null until actual eligibility, effort and net-value facts exist.
- `required_application_evidence` contains only explicit published requirements captured so far. It is incomplete unless the record explicitly says otherwise. `internal_application_review_controls` are our own review needs.
- External deadlines are source-backed and timezone-specific. No internal due dates or named contributors are assigned.
- Headline dollars, euros, credits, service access and volunteer time are not added together as realized support. Currency remains unknown when the reviewed source did not establish it separately.

## Template, citations and lifecycle

Use [the fill-in record template](../templates/opportunity-record.json). It intentionally starts with unresolved values and is not a publishable opportunity as-is. Before adding a record, fill every schema-required property, including the existing owning research key, at least one official `source_urls` entry, `source_review_status`, the program identity and a justified priority; remove `template_only`. Preserve unknown applicant facts instead of manufacturing eligibility or scores.

`source_refs` contains durable official URLs, not browser-session identifiers or positional claim indices. Distinct application and registration endpoints are tracked by the freshness register, including unresolved access attempts. Identifying a link does not verify its current form contents.

Source facts checked does not mean the canonical program/intake assessment has received independent acceptance. Records awaiting findings acceptance retain Discovered under the clarified [transition rules](../docs/operations-and-reporting.md). The [Fireworks startup exclusion](../research/compute/fireworks-support.md) has independently accepted bounded findings and completed research, while preserving its historical stage after the failed applicant gate and its Not Pursuing disposition. Each record retains its own research/review state and applicant gates. Verified, Qualified and externally authorized actions have separate evidence requirements.

## Hardware partner comparison

The [E06-04 assessment](../research/hardware/partner-shortlist.md) adds two distinct TechSoup RHW and Computer Aid Get Computers records under existing [#54](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/54). They are Done / Verified for program research after [complete independent findings acceptance](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/pull/108#pullrequestreview-5573387399) at `25eb4b8e047e2adb736d6540b4588b1f3a462697`. Both retain actual overall applicant, inventory, custody, offer, value and effort Unknowns; the documented U.S. fiscal-sponsored TechSoup route is explicitly ineligible. Their shared owning issue was separately read; the original 39-record native setup audit does not extend to a new snapshot or Project item. Existing NVIDIA, AMD, Samsung and all other program rows remain unchanged. The memo distinguishes fee-based access, gifts, loans, accounting and donor-tax valuation, and includes an unsent single-station request with care and exit requirements.

## Award mechanism findings accepted

The [mechanism matrix](../docs/funding/award-mechanisms-and-restrictions.md) has [actual independent findings acceptance](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/pull/115#pullrequestreview-5575474352) for all thirteen issue #32 criteria at 5302c991db1087383f282663f7315f42d7054522. Its fourteen original `award_mechanism_screen` values remain byte-exact; their original Pending review objects are historical. A separate `award_mechanism_review` records the later scoped acceptance without changing existing program-owner workflow or findings. The two unique financing screens are Done research, retain historical Discovered stages, P3 and nonbinding Not Pursuing decisions, and preserve their original review/status history.

In the earlier receiving snapshot, the accepted-main input was af922c0f61cb2a499f4206249ff2d079756f6bdd. At that revision, all 41 identities, every original field and all previous source-array members were preserved; only the three GSoC/Sloan source additions and the two scoped fields on fourteen records were additive. The other 27 records then remained byte-exact. The original 39-owner relationship/Project audit above and the initial85 source-preservation snapshot are historical; neither is refreshed by this composition. Actual eligibility, value, recipient, authority, instrument and operating gates remain separate.

## Additional infrastructure comparison

The [E06-03 comparison](../research/infrastructure/additional-programs.md) updates Fastly and adds distinct Netlify OSS, Buildkite OSS-pricing and historical DigitalOcean OSS-credit records under existing [#53](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/53). Azure retains its separate accepted record without modification. The complete comparison is Done after [full independent findings acceptance](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/pull/105#pullrequestreview-5573556595) at `638c14596dac123cd6c785da091b680c724d1907`. Fastly, Netlify and Buildkite are Verified for program research; DigitalOcean remains historically Discovered with its Not Pursuing current-request disposition. It preserves current hosting/public CI, explicit applicant and intake Unknowns, null values/scores and a separate disposition for each candidate. The historical DigitalOcean route is retained without asserting provider-wide closure.

## Education and accessibility screen

The [#29 screen](../docs/research/education-accessibility-funding-screen.md) updates the existing Spencer program and adds distinct Sloan New Media. At reviewed source 9dcd1d1e80a2037c0f5db7ab9d861132a4ac1ea2, both findings awaited independent acceptance; Spencer remained closed/P3 and New Media P2 with no actual applicant, invitation, study, award or value. The complete earlier db07 Spencer observation remains in its dated namespace. The original source preparation at 95a26ed722e8bd1bd0b3ad1b30db934f894b5b60 preserved all 40 other db07 opportunity objects exactly and did not yet contain the later E03-08 fields.

The earlier education receiving composition used signed main bfa30ca5754e2068b06f7ff5fbf846cb39c6972b. At that input, all 42 other main opportunity objects retained their raw bytes and order, including the accepted HF record, the other thirteen E03-08 screens, their separate acceptance fields and the two financing records. Spencer keeps its exact current E03-08 screen and acceptance fields alongside the education findings; neither scope replaces the other. Sloan Open Source in Science and NSF retain their separate owners and current source additions. That snapshot contained 44 records. The original issue/Project audits remain historical; New Media shares #29 and creates no new issue or Project field.

The [actual #29 findings acceptance](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/29#issuecomment-6275510717) now supports Done research for both records. Spencer retains historical Discovered/P3 watch because intake is closed; Sloan New Media is Verified/P2 for its accepted public program assessment. The source-only acceptance snapshot contained **44 records: 29 Discovered / 15 Verified**. The original review/status values remain in each record's dated metadata history; all source, applicant, invitation and action limits remain. Ordinary source delivery and issue reconciliation are separate from this source-only acceptance continuation.

## Earlier education receiving snapshot — fab76cf2

The earlier composition received signed main fab76cf2894f4db8bab97cc0960aeb336ef69386 and preserved its separately accepted budget and additional-infrastructure outcomes. The exact accepted education Spencer object replaced its prior main version, and the distinct Sloan New Media object was added; all **45 other main opportunity objects remained raw-exact**, including the accepted Fastly, Netlify, Buildkite and historical DigitalOcean records. That snapshot contained **47 records: 29 Discovered / 18 Verified**. Both complete relative record orders survived. All fourteen original award-mechanism screens and their fourteen later review values remained exact. These are research-stage counts; actual applicant, invitation, PI/host, authority, account, application, award and benefit facts remain separate. The source-only workplace-giving proposal was not included.

## Donation-channel comparison

The [E04-02 comparison](../docs/funding/donation-channel-comparison.md) adds three distinct crowdfunding records under existing [#34](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/34). Their research is Done after [complete independent findings acceptance](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/34#issuecomment-6272380949) at `c32717e7f11e4b4720954f551ec83687176bfc19`; their opportunity stages remain Discovered. The GoFundMe routes retain P2 conditional/deferred dispositions, and Kickstarter retains P3 non-selection for the proposed maintenance scope. The [structured assessment](opportunities/donation-channel-assessment.json) records the three applicant routes, dated public-source and access observations, and remaining recipient, need, agreement and tax questions. No actual applicant, account, campaign, charitable treatment, payment or usable value is established. The existing host and Sponsors records retain their canonical ownership; this addition does not extend the historical GitHub-link or Project audits.

## Current education and donation receiving snapshot

This composition receives signed main 6b292c6d1fc42975e639f1241d01a0cdcdafa78f and preserves both complete accepted donation files and the grant-kit delivery metadata. The exact reviewed Spencer and Sloan New Media objects join all **48 other accepted-main opportunity objects byte for byte**; all 47 previous education-source objects are unchanged. The register contains **50 records: 32 Discovered / 18 Verified**. Both complete relative orders and all fourteen award-mechanism screens plus fourteen review values survive. Earlier 44-, 47- and 49-record paragraphs identify their own receiving snapshots. These are research-stage counts and preserved decisions, not new provider, applicant, campaign or funding facts.

## Accepted fiscal-host comparison

The three existing `SFC-MEMBERSHIP`, `SPI-ASSOCIATED-PROJECT` and `OSC-FISCAL-HOST` records now include the independently accepted [host comparison](../docs/nonprofit/fiscal-sponsorship-comparison.md). The [actual independent findings acceptance](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/14#issuecomment-6269526052) covers all eleven #14 criteria at `9e4e8b602b0c25b9f77b528a436644732bb6a448`. Original pending-review metadata is retained in the opportunity records’ history. Current award-mechanism findings and all 47 unrelated opportunity and pipeline rows remain unchanged. In that receiving snapshot, the register contained 50 records: 32 `Discovered` and 18 `Verified`. Actual applicant qualification, legal determination, a host decision, applicable agreement, value, application, award, receipt and activation remain unestablished. No source observation date is refreshed by this receiving update.

## Google and NSF receiving preparation — 2026-11-17

The existing `GOOGLE-NONPROFITS-US` and `NSF-PESOSE-26-506` identities now reference the exact public standalone assessments proposed in [PR #153](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/pull/153) and [PR #159](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/pull/159), their historical findings receipts and dated source observations. This new composition imports no earlier aggregate register. All 48 unrelated opportunity objects remain raw-exact; the total stays 50, with both receiving tasks In Progress and their historical Discovered stages retained until current acceptance.

Google fiscal sponsorship alone supplies no recognition or affiliation. Its documented group-exempt/chapter route is separately conditional; actual qualification stays Unknown. Two Google eligibility pages and the current NSF solicitation received narrowly scoped public rechecks on November 17; all other historical dates and unread-document nulls remain unchanged. Protected delivery, current receiving acceptance and any later external action remain separate.

## Research Software Catalyst Fund record

The `CATALYST-EXPLORATORY-FUND` record adds the program from the merged [Catalyst Fund brief](../research/funding/research-software-catalyst-fund-2026.md) ([#210](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/pull/210)). Its owning key is E02-05, the brief's [#23](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/23) lineage. The official program, apply and FAQ pages were read on 2026-12-11. The record is `Discovered` and P2. It has no independent findings acceptance. Applicant, team, scope, budget, payout, tax and usable value remain Unknown. The deadline time zone is not stated on the official pages. That addition brought the register to 51 records (33 `Discovered` and 18 `Verified`) and preserved the 50 earlier records.

## Receiving batch: gpu-route-record-reconciliation

The 2026-11-17 preparation for [#48](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/48) reconciles `AMD-DEVCLOUD`, `NVIDIA-ACADEMIC`, `GOOGLE-CLOUD-RESEARCH-CREDITS`, `AWS-CLOUD-CREDIT-RESEARCH`. It preserves all unrelated records, original source dates and existing mechanism/review history. At receipt, both new records were In Progress / Discovered with null scores and values. Applicant qualification, awards and action authority were unestablished. Independent receiving acceptance, protected delivery and issue/Project reconciliation remain pending. The dated source scopes in the JSON identify historical standalone observations and current public reads separately. No historical aggregate register was imported.

## Receiving batch: security-and-minimal-support-record-reconciliation

The 2026-11-17 preparation for [#59](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/59), [#61](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/61) reconciles `OSTIF-SECURITY`, `OPENAI-CODEX-OSS`, `ANTHROPIC-CLAUDE-OSS`, `SENTRY-OSS-SPONSORSHIP`, `CROWDIN-OSS`. It preserves all unrelated records, original source dates and existing mechanism/review history. New records remain In Progress / Discovered with null scores and values; actual applicant, award and action authority remain unestablished. Independent receiving acceptance, protected delivery and issue/Project reconciliation remain pending. The dated source scopes in the JSON identify historical standalone observations and current public reads separately. No historical aggregate register was imported.


## Receiving batch: Institutional homes and nonprofit capacity routes

The 2026-11-17 preparation for [#62](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/62) reconciles `ECLIPSE-PROJECT-HOSTING`, `ASF-INCUBATOR`, `FFWD-NONPROFIT-ACCELERATOR`, `ECHOING-GREEN-FELLOWSHIP`. It preserves all unrelated records, original source dates and existing mechanism/review history. New records remain In Progress / Discovered with null scores and values; actual applicant, award and action authority remain unestablished. Independent receiving acceptance, protected delivery and issue/Project reconciliation remain pending. The [institutional comparison](../research/partnerships/institutional-homes.md) documents the original duplicate search and the 2026-10-19 observations. No new provider checks were performed.

## Receiving batch: Academic capstone collaboration alternatives

The 2026-11-17 preparation for [#63](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/63) adds `GATECH-CS-JUNIOR-DESIGN`, `UW-ISCHOOL-MSIM-CAPSTONE` and `CMU-MSE-SS-PRACTICUM`. The [academic comparison](../research/partnerships/academic-partners.md) documents the 2026-10-19 observations. The 11 indexed URLs include three inaccessible endpoints with no verification date. Only the first page of the CMU form was checked. All three records remain In Progress / Discovered with null scores and usable values. Independent acceptance, applicant qualification and authority to act remain unresolved.

## Receiving batch: Pro bono professional-capacity routes

The 2026-11-17 [pro bono assessment](../research/partnerships/pro-bono-support.md) for [#65](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/65) updates `TAPROOT-PROBONO` and `SFLC-LEGAL` and adds `CATCHAFIRE-NONPROFIT-ACCESS`. This batch covers the initial public observations (T1–T4, S1 and C1). The November 18 Catchafire supplements remain separate. All three records remain In Progress / Discovered with no score or usable value. Independent acceptance, applicant eligibility and permission to act remain unresolved.

## Receiving batch: Mentorship project readiness

The [mentorship assessment](../research/partnerships/mentorship-volunteers.md) updates `GSOC-MENTOR-ORG` and adds `LFX-MENTORSHIP-HOST` under E08-05. Both retain the last recorded **Blocked** status of [#66](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/66) pending issue and Project reconciliation. Both remain Discovered with null scores and usable values. Independent acceptance and authorization remain pending.


## Receiving batch: Complete investigated program coverage and funding dispositions

The 2026-11-17 ET preparation for [#30](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/30), [#31](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/31), [#59](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/59), [#65](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/65) reconciles `GOOGLE-NONPROFITS-US`, `NSF-PESOSE-26-506`, `KNOWBILITY-AIR`, `LAWYERS-ALLIANCE-NYC`. It preserves all unrelated records, original source dates and existing mechanism/review history. Affected records remain In Progress / Discovered with null scores and values; actual applicant, award and action authority remain unestablished. Independent receiving acceptance, protected delivery and issue/Project reconciliation remain pending. The dated source scopes in the JSON identify historical standalone observations and current public reads separately. No historical aggregate register was imported.

## Review corrections, 2026-11-18

The November receiving snapshot contained **65 records / 47 Discovered / 18 Verified**, with all 18 previously verified records unchanged. Its source plan contained **535 exact URLs** (533 from the stacked base plus the two language-qualified Google eligibility URLs indexed with their existing November 17 scopes). NSF's previously recorded November 17 solicitation read is separately indexed without refreshing its older top-level date. The dashboard distinguishes preserved top-level observations from dated program scopes, including public Codex form fields; those reads do not verify private forms or other programs sharing a URL.

AMD's benefit summary preserves both conflicting November 17 offers (product FAQ $100/30 days; general page 25 hours/about US$50/10 days), leaving the actual offer Unknown. Claude Max 20x and the GSoC closed-intake statements are expressly October 19 observations. The Google and NSF deliverables are now available in the repository. Their records link to the [grant matrix](../docs/research/charitable-grant-prospect-matrix.md) and [NSF assessment](opportunities/nsf-pesose.json). The dated receiving fields retain the original pinned revisions. Knowbility/AIR and Lawyers Alliance alias checks were repeated against the public 63-record revision `ee14d7a03ff519161a015737b1a55f32125c9df1`, with zero matching identities; that unmerged revision is a search population, not accepted main.

A new bounded unauthenticated [AWS parent FAQ](https://aws.amazon.com/government-education/research-and-technical-computing/cloud-credit-for-research/faqs/) read on November 18 records institution-issued email, accredited-institution researcher and account prerequisites, and the stated inability to process Greater China applications. The earlier November 17 unrenewed-attribution/child-redirect history remains intact. No actual applicant, account, form submission, award or provider operation was verified.

Endpoint roles were updated on the five reviewed official URLs for Google Cloud, AWS Research Credits, Sentry and Crowdin to distinguish their program/application entry points, alongside Sentry's standard-price comparator and UW's separate Informatics/MLIS programs. Mentorship references use the original S8/S9 ledger labels and distinguish requested, redirect-target and entry URLs. The [freshness register](../docs/research-freshness-register.md) gives current totals. Among endpoints outside the source and discovery lists (`additional_endpoint_count`), `additional_endpoint_unverified_count` counts missing top-level dates and `additional_endpoints_without_successful_observation_count` counts endpoints with no top-level or scoped success. Neither measure establishes current availability. Git/jq contributor setup is supplied by prerequisite PR #151.

## November 18 supplements

The AMD FAQ describes when the redemption clock starts. AWS terms cover the credit-only account restriction and charges beyond the credit. The Hugging Face read covers Space creation. These observations leave earlier program reviews and actual account terms separate.

Two Catchafire sources cover membership, posting and rights. AIR's Rally Rules add site requirements and handoff expectations. They brought the November snapshot from 535 to 537 URLs. Four NLnet announcement and policy sources brought it to 541. The merged register tracks **549 URLs / 517 referenced / 516 canonical / 32 additional endpoints** across 66 records. Of the additional endpoints, 31 lack a successful observation.

The [November refresh](../docs/reviews/2026-11-18-primary-source-refresh.md) records NLnet second-call and policy evidence and the OpenAI FAQ expiry exception. Independent review remains pending.
