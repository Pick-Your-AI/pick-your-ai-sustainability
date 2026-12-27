# CES 2027: in-kind compute matched to one pinned workload

Issue [#189](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/189) (CES 2027 topic 14). Prepared 2026-12-01 from the [#49 evaluation protocol](evaluation-proposal.md), the accepted [#21](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/21) compute demand model, the [compute support method](usable-support-ranking.md) ([#50](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/50), partial), the [provider coverage index](provider-coverage.md), the [opportunity register](../../data/opportunities.json) (records last verified 2026-10-19) and the draft [three-year tiered funding plan](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/blob/978f3dd0e7c413ed296373e37e871ea62f593647/docs/funding/tiered-funding-plan.md) ([#192](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/192), under review in [#194](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/pull/194)).

Updated 2026-12-16 after the [handoff review on #189](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/189#issuecomment-7718843478): section 1a lists every workload pin that is still open, section 1b says what a credit request must carry, section 2a sets what a hardware loan must have on record before it counts toward the CES target, and section 2b records a recheck of five programs' own public pages.

**Status: research draft for review.** Nothing was applied for, accepted, activated or bought, and no one was contacted. Every figure is a list-price planning estimate, not a quote or a measurement.

## Bottom line

The pinned workload is small. One [#49](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/49) study costs about USD 23 at published list prices, and the plan's whole research-compute line, [#61](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/61) GPU campaigns included, comes to USD 23 to 520 a year depending on the tier. That is the most cash in-kind compute can save. Credits are worth taking only where the terms allow a published benchmark and the applicant gate is cheap to clear. The cash fallback is small enough that no study should wait on a credit program or change its design to fit one.

## 1. The pinned workload

| Field | Pinned value | Source and status |
| --- | --- | --- |
| Workload | The [#49](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/49) explanation-fidelity study, proposed and not yet run: demand-model scenario `evaluation-proposal-49`, workload `evaluation-study`, need N06 | Protocol accepted as partial ([review 6278189775](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/49#issuecomment-6278189775)); demand model accepted and merged at `b3184c4` |
| Run count | 12 case families × 2 wordings × 2 instruction packages × 3 repetitions = 144 logical slots a route, at most 2 attempts a slot (288 a route), at most two routes: 576 attempts a study | [Protocol section 3.3](evaluation-proposal.md#33-volume-ordering-and-fixed-controls) and the demand model's stored outputs |
| Token budget | 3,000 input and 1,500 output tokens an attempt: 864,000 input and 432,000 output tokens a route, 1,728,000 and 864,000 a study | Planning assumption from the draft plan; [#49](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/49) leaves token counts null |
| Model and runtime | Two hosted API routes, still placeholders. At admission each route pins the returned model and version identifier, API version, service class, region if known, harness commit and decoding settings; a version change is a stop event | Protocol section 3.3; route selection is open |
| Dataset | The original synthetic corpus (12 families × 2 wordings) and two fixed instruction packages. The exact corpus bytes, output schema and balanced schedule aren't frozen yet | Protocol sections 3.1 to 3.3 |
| Hardware | None on the project's side; hosted APIs only. A self-hosted route would need its own hardware, runtime, precision, license and hour-cost evidence | Protocol section 7.3 |
| Comparison criteria | The protocol's prespecified scoring and descriptive analysis. Support options are compared on terms and useful coverage, never on model quality | Protocol section 5; [#50](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/50) method |
| Cadence | 1 study a year at Light, 4 at Moderate, 6 at Substantial, 12 at Fully funded | Draft plan |

**Cash baseline.** At the plan's two published rate points (USD 2 and 10, and USD 5 and 30, per million input and output tokens), one route costs USD 6.05 at the mid rate and USD 17.28 at the higher rate. A study with one route at each costs USD 23.33, so a year costs USD 23.33 at Light, 93.32 at Moderate, 139.98 at Substantial and 279.96 at Fully funded. The rate points size the cost; they don't choose models.

**GPU comparison workload.** The remaining [#61](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/61) measurement cells (OLMoE-1B-7B M1 to M4, the 8,192-position boundary, multi-GPU G1 and matched estimator pairs, three fresh-process runs each) are the only GPU work the plan sizes: about 27 A100-80GB GPU-hours (seven single-GPU cells and the two-GPU G1 cell, three runs each) and a month of 50 GB storage, or USD 59.93 a campaign at a published rental rate. The plan runs one campaign a year at Moderate, two at Substantial and four at Fully funded (USD 59.93 to 239.72). This document uses it only to judge GPU credits and hardware loans, since the [#49](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/49) workload needs no hardware.

## 1a. Pins still open at handoff

The run count and token budget above are fixed planning bounds. The items below are not pinned yet. Each is set at route admission under [protocol section 7.2](evaluation-proposal.md#72-admission-and-stop-rules), and none is selected by this document.

| Pin | State on 2026-12-16 | Where it gets fixed | What stays blocked until it is fixed |
| --- | --- | --- | --- |
| Route A: provider, returned model and version identifier | Open; placeholder | Route admission ([protocol section 3.3](evaluation-proposal.md#33-volume-ordering-and-fixed-controls)) | Any credit request; choosing between the ranked programs in section 4 |
| Route B: provider, returned model and version identifier | Open; placeholder | Route admission | The second credit request; a two-route study |
| API version, service class and region for each route | Open | Route admission | The per-route rate, and so the cost estimate a request quotes |
| Harness commit and decoding settings | Open | Route admission | A reproducible run; any claim that two runs are the same study |
| Corpus revision: exact bytes and a content hash of the 12 families × 2 wordings | Open; not frozen | [Protocol section 3.1](evaluation-proposal.md#31-original-synthetic-case-families) | The token count per attempt, which is still a planning assumption |
| Output schema | Open; not frozen | [Protocol section 3.2](evaluation-proposal.md#32-fixed-prompt-packages-and-output-contract) | Scoring and the publication package |
| Balanced schedule | Open; not frozen | Protocol section 3.3 | The attempt order and any retry budget |
| Token and retry-billing bounds | Planning assumption (3,000 input and 1,500 output tokens an attempt) | Protocol section 7.2 | Turning the list-price estimate into a hard cash ceiling |
| Publication terms of the selected program | Unknown for every ranked program (section 2b) | The program's published policy before applying, then the award's own terms ([section 1b](#1b-what-a-credit-request-must-carry)) | Counting any credit as usable for this workload |

## 1b. What a credit request must carry

A request for any credit program in section 4 is ready only when it names all of these, next to its cost estimate:

1. **Selected route:** the provider and the exact returned model and version identifier from section 1a.
2. **Version:** the API version, service class and region that the cost estimate was priced at.
3. **Corpus revision:** the frozen corpus bytes and content hash, with the output schema and schedule revisions.
4. **Allowed publication terms:** before an award, the program's own published publication or sharing policy, quoted, showing that a published benchmark of this workload is allowed. Where the program publishes no such terms, the request says so and asks for them. If the award's own terms differ from what the request relied on, the study stops before any credit is used.

On 2026-12-16 none of the four is filled for any program, so no credit request is ready. The USD 23.33 study figure is a list-price sizing of the workload. On its own it does not show usable credit or avoided spend: under the [#50](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/50) method, useful coverage `U` and net avoided cash stay Unknown until the pins above and an actual award's terms exist.

## 2. Options checked against the workload

Register records were verified on 2026-10-19; recheck each before any action. "Could cover" is the share of the workload the support could pay for if every gate cleared.

| Option (owner) | Face value, reported separately | Eligibility gate | Scope, expiry and overage | Publishing and benchmarking | Could cover |
| --- | --- | --- | --- | --- | --- |
| [OpenAI Researcher Access](openai-researcher-access.md) ([#39](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/39)) | Up to USD 1,000 in API credits | Research fit; the FAQ's affiliation, nonprofit-research and supported-country conditions; no applicant yet | OpenAI API only; one year, nonrenewable; award terms Unknown | Mapped in the program assessment; award-specific terms Unknown | One route: USD 6.05 to 17.28 a study |
| [Anthropic External Researcher Access](anthropic-researcher-access.md) ([#40](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/40)) | Typically USD 1,000 in API credit; allocation and expiry unverified | A qualifying safety or alignment proposal; a real investigator with account authority; supported region | Anthropic API only | Mapped in the program assessment; award terms Unknown | One route: USD 6.05 to 17.28 a study |
| [Groq free plan](groq-support.md) ([#43](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/43)) | Not cash: base limits of 10 requests a minute, 100 a day, 8,000 tokens a minute and 200,000 a day for each GPT-OSS model (rechecked 2026-12-16; earlier 30 and 1,000 requests) | The actual customer, account holder and authority; Services Agreement section 6.3(e) unresolved for evaluation use | GPT-OSS 20B and 120B only; no paid fallback | Unresolved | One GPT-OSS route. A route's 1.3 million tokens take seven days at the daily token limit; its 288 attempts take three days at the daily request limit |
| [Gemini Academic Program](google-gemini-research.md) ([#41](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/41)) | Credit and quota; amount Unknown | A qualifying academic affiliation | Gemini API only | No publication entitlement established | Held: no academic affiliation |
| [Azure nonprofit grant](azure-nonprofit-ai.md) ([#42](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/42)) | USD 2,000 a year, headline | Recognized nonprofit status comparable to 501(c)(3), validated | First-party Azure meters; Marketplace model fees and partner charges are separate | Mapped in the Azure assessment | Held until the project has recognized status |
| AMD Developer Cloud ([#48](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/48)) | Initial USD 100 GPU credit, AMD Instinct MI300X only | An AI Developer Program applicant with matching development use; allocation at AMD's discretion | Credit hours expire 30 days after deposit unless the award says otherwise; attached volumes, object storage and backups aren't covered; powered-off VMs keep using credit; without a payment method the VM and its data are destroyed when credit runs out, and with one on file charges start; sharing access or serving third parties is not allowed | Unknown | GPU only. Covers [#61](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/61) only if MI300X hardware is acceptable for its cells (Unknown) and a campaign finishes inside the 30-day window |
| [Hugging Face Community GPU Grants](hugging-face-community-gpu.md) ([#47](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/47)) | A Space hardware upgrade; capacity Unknown | An existing Space with a GPU need | Space-specific | Unknown | Nothing: the workload has no Space or GPU need |
| NVIDIA Academic Grant ([#48](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/48)) | Future calls only | A faculty PI at a PhD-granting institution; intake closed | Not applicable now | Not applicable now | Nothing now |
| [Cerebras trial](cerebras-support.md), [Together research credits](together-research-credits.md), [Fireworks for Startups](fireworks-support.md) ([#44](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/44) to [#46](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/46)) | USD 5 one-time trial; a few hundred dollars, not guaranteed; unspecified | Fireworks requires a venture-funded for-profit | Trial or one-year credits | Cerebras and Together terms restrict benchmarking | Excluded for this workload |

## 2a. Before a hardware loan counts toward the CES target

No loan program or offer is on record, and the pinned [#49](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/49) workload has nothing to run on a loaned machine. The only GPU work the plan sizes is the [#61](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/61) campaign above. A loan saves money only if shipping, insurance, power and operator time cost less than the USD 59.93 a campaign costs to rent.

A loan counts as zero toward the CES target until all five of these are recorded in writing:

| Requirement | What has to be on record | State on 2026-12-16 |
| --- | --- | --- |
| Willing operator | A named volunteer or partner who has accepted running the machine for the [#61](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/61) cells. An issue, plan or org membership doesn't assign anyone | None on record |
| Required configuration | Hardware that matches the [#61](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/61) cells: 80 GB-class data-centre GPUs, two in one host for the multi-GPU G1 cell, about 27 GPU-hours a campaign and 50 GB of storage for a month. Anything else, such as the MI300X in AMD's cloud, needs the [#61](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/61) owner's acceptance first | Not matched to any offer |
| Custody | Who holds the machine, where it runs, who can reach it, and who pays for power, network and insurance | Not decided |
| Return and loss terms | Loan dates, shipping both ways, support, and what happens if it is damaged or lost | No terms received |
| Disclosure | A public note naming the lender and the terms, and stating that the loan buys no placement, ranking or review of results | Not drafted |

Until then, loans stay out of the ranking in section 4.

## 2b. Program pages rechecked on 2026-12-16

These five programs were reread on their own public pages: the two ranked researcher-access programs, the conditional Groq option, and two GPU options. Gemini, Azure, Hugging Face, Cerebras, Together and Fireworks were not rechecked. These pages change; read them again before any action.

| Program | What the program's page says now | Change for this document |
| --- | --- | --- |
| OpenAI Researcher Access | The [program page](https://openai.com/science/researcher-access/), the [application form page](https://openai.com/form/researcher-access-program/) and the [grants portal page](https://grants.openai.com/prog/openai_researcher_access_program/) say up to USD 1,000 in API credits for publicly available models, valid 12 months and not renewable, with reviews in March, June, September and December. The form page points to OpenAI's [sharing and publication policy](https://openai.com/policies/sharing-publication-policy/) and states no award-specific publication terms. | No change to the USD 1,000 face value. Award-specific publication terms stay Unknown |
| Anthropic External Researcher Access | The [support article](https://support.claude.com/en/articles/9125743-what-is-the-external-researcher-access-program) (dated March 16, 2026) says USD 1,000 in API credits, more only in rare cases, for AI safety and alignment research only; applications are reviewed monthly and credits go to one Console organization. It states no expiry and no publication terms | Expiry and publication terms stay Unknown; the safety or alignment framing remains a gate |
| Groq free plan | The [rate limits page](https://console.groq.com/docs/rate-limits) lists 10 requests a minute, 100 a day, 8,000 tokens a minute and 200,000 tokens a day for both GPT-OSS models, as base limits for the Free and Developer plans | Table updated. The token limit still sets the pace at about seven days a route |
| AMD Developer Cloud | The [Developer Cloud page](https://www.amd.com/en/developer/resources/cloud-access/amd-developer-cloud.html) offers USD 100 of credit on MI300X only, in 1-GPU (192 GB) or 8-GPU instances, expiring 30 days after deposit | Table updated. MI300X differs from the A100-80GB the [#61](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/61) cells were sized on |
| NVIDIA Academic Grant | The [program page](https://www.nvidia.com/en-us/industries/higher-education-research/academic-grant-program/) says it is not accepting new applications | No change |

## 3. Net avoidable spend

The accepted [#50](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/50) method keeps face value, useful coverage and avoided cash apart. Useful coverage is `U = min(C, F, E, P)`: the workload's cost, the face value, the eligible-spend cap and what fits before expiry. Net avoided cash is `min(B, A) - I`: the purchase the support replaces, capped by what it actually covered, less the incremental cost of taking it. Yearly figures multiply the per-study cost, rounded to the cent, as the plan does.

| Tier | Studies a year | One route covered (USD, mid to higher rate) | Whole [#49](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/49) line (USD) | [#61](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/61) campaigns (USD) | Most cash in-kind support could avoid (USD) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Light | 1 | 6.05 to 17.28 | 23.33 | 0 | 23.33 |
| Moderate | 4 | 24.20 to 69.12 | 93.32 | 59.93 | 153.25 |
| Substantial | 6 | 36.30 to 103.68 | 139.98 | 119.86 | 259.84 |
| Fully funded | 12 | 72.60 to 207.36 | 279.96 | 239.72 | 519.68 |

- **Face value against use.** A USD 1,000 one-year credit would cover at most USD 207.36 of planned spend even at Fully funded, so at least USD 792.64 of it would expire unused. Running extra studies to use it up wouldn't be avoided spend.
- **Incremental cash (I).** Under the [#50](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/50) method, I is the incremental cash that taking the support causes. None is known for these credits, so it stays Unknown, and net avoided cash is at most the coverage above. Effort and risk are reported separately, not converted to dollars: application and reporting time, account custody and monitoring, acknowledgment obligations, and the risk of paid overage when a payment method is on file. Whether that effort is worth USD 6 to 17 a year of coverage per route at Light is a judgment for the team.
- **Scale.** In-kind compute can avoid at most USD 519.68 a year at Fully funded, about 0.02% of that tier's full-year operating cost (USD 2,233,080), and at most USD 153.25 at Moderate, about 0.16% of its USD 97,009. It doesn't change which tier the project can reach.

## 4. Ranked options for volunteer review

Criteria, in order: the terms must allow a published benchmark of this workload; the applicant gate must be clearable before a planned study; then the largest useful coverage. Headline credit is never a criterion.

1. **The researcher-access program of the provider that serves the higher-priced route** (OpenAI Researcher Access or Anthropic External Researcher Access, whichever the route admission selects). Covers up to USD 17.28 a study, USD 207.36 a year at Fully funded. Gates: a real investigator and applicant, research fit (Anthropic's program needs a safety or alignment framing), and award terms that allow publication.
2. **The other provider's researcher-access program, for the second route.** Covers USD 6.05 to 17.28 a study, with the same gates.
3. **Groq's free plan for a GPT-OSS route**, only if the study admits such a route and section 6.3(e) is resolved for evaluation use. No application and no cash, but a route takes about seven days at the daily token limit.

**Fallback, and the default today:** pay list price from the plan's N06 research-compute line, USD 23.33 a study, under the protocol's stop rules: a hard cash ceiling for each route, no automatic top-ups, and a stop whenever the billed scope differs from what was admitted. Because this is cheap, no study should wait on a credit decision or pick a model to fit a credit.

Held: Gemini Academic (needs an academic affiliation, which the [#63](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/63) partnership work may supply), the Azure nonprofit grant (needs recognized status; revisit after formation or the [fiscal hosting decision](../../docs/nonprofit/ces-2027-fiscal-host-fit.md)) and AMD Developer Cloud (only if the [#61](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/61) owner accepts AMD hardware for its cells). Excluded for this workload: Cerebras and Together (benchmarking restrictions), Fireworks (for-profit only), NVIDIA Academic (intake closed, faculty PI) and Hugging Face Community GPU Grants (no Space or GPU need).

## 5. Operational handoff

After the team accepts this research, and before any application:

- Record all five loan requirements in [section 2a](#2a-before-a-hardware-loan-counts-toward-the-ces-target) before a loan offer is counted.
- Pin both routes, freeze the corpus bytes, schema and schedule, and admit token and retry-billing bounds under [protocol section 7.2](evaluation-proposal.md#72-admission-and-stop-rules), filling every pin in [section 1a](#1a-pins-still-open-at-handoff); then fill the four items in [section 1b](#1b-what-a-credit-request-must-carry) before any credit request is drafted.
- Decide the account custodian and executor through the [authorization workflow](../../docs/workflow-and-authorization.md). None is assigned, and no one is inferred from this issue.
- Recheck the chosen program's current form, award terms, publication rights, region and expiry, and record them in the register.
- Set the cash ceiling and stop rules on the paid fallback account first, so a study can run without any credit.
- Export usage metadata and outputs before any credit expires ([protocol section 7.3](evaluation-proposal.md#73-portable-exit)).

## 6. At CES

Vendor conversations are general introductions; volunteers use the [conversation card](../../docs/sponsorship/ces-2027-conversation-card.md) ([#190](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/190)). Useful things to say: we have published a proposed benchmark protocol, and at our list-price assumptions a study would cost about USD 23; running it, choosing the exact models and publishing results are still to come. We can only accept research access whose terms let us publish results, and credits never buy placement, rankings or a review of results. Don't describe the study as already run, and don't present its cost as money a credit would save us; that is only the most it could. Record interest. Don't accept credits, sign up or agree to terms at the event.

## Limits

- Token counts per attempt are a planning assumption, since [#49](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/49) leaves them null. The rate points are published list prices recorded in the draft plan and only size the cost.
- Exact models, runtime settings and corpus bytes aren't pinned until route admission. The run counts are author-selected study bounds, not measurements.
- The [#61](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/61) GPU-hour figure is a planning assumption; it counts the multi-GPU G1 cell on two GPUs. Research [#61](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/61) is still open: its empirical peak-memory and error-bound criteria are outstanding, and paid compute there needs coordinator approval. Nothing here admits hardware or spending.
- Groq's free-plan request limits rechecked in section 2b supersede the 30 a minute and 1,000 a day still recorded in [groq-support.md](groq-support.md) and the Groq record in the [opportunity register](../../data/opportunities.json), which this change doesn't edit.
- Register records were verified on 2026-10-19, and several are being refreshed in open PRs ([#158](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/pull/158), [#162](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/pull/162), [#165](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/pull/165), [#183](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/pull/183)).
- This proposes an ordering for review against one pinned workload. It doesn't change the accepted [#50](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/50) finding that headline credits don't rank programs, and it doesn't select a route, apply for anything or assign anyone.
