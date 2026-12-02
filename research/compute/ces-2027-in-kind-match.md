# CES 2027: in-kind compute matched to one pinned workload

Issue [#189](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/189) (CES 2027 topic 14). Prepared 2026-12-01 from the [#49 evaluation protocol](evaluation-proposal.md), the accepted #21 compute demand model, the [compute support method](usable-support-ranking.md) (#50, partial), the [provider coverage index](provider-coverage.md), the [opportunity register](../../data/opportunities.json) (records last verified 2026-10-19) and the draft [three-year tiered funding plan](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/blob/72e34c61ed511f640af16974c774bb3f8be9ab4b/docs/funding/tiered-funding-plan.md) ([#192](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/192), under review in [#194](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/pull/194)).

**Status: research draft for review.** Nothing was applied for, accepted, activated or bought, and no one was contacted. Every figure is a list-price planning estimate, not a quote or a measurement.

## Bottom line

The pinned workload is small. One #49 study costs about USD 23 at published list prices, and the plan's whole research-compute line, #61 GPU campaigns included, comes to USD 23 to 495 a year depending on the tier. That is the most cash in-kind compute can save. Credits are worth taking only where the terms allow a published benchmark and the applicant gate is cheap to clear. The cash fallback is small enough that no study should wait on a credit program or change its design to fit one.

## 1. The pinned workload

| Field | Pinned value | Source and status |
| --- | --- | --- |
| Workload | The #49 explanation-fidelity study, proposed and not yet run: demand-model scenario `evaluation-proposal-49`, workload `evaluation-study`, need N06 | Protocol accepted as partial ([review 6278189775](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/49#issuecomment-6278189775)); demand model accepted and merged at `b3184c4` |
| Run count | 12 case families × 2 wordings × 2 instruction packages × 3 repetitions = 144 logical slots a route, at most 2 attempts a slot (288 a route), at most two routes: 576 attempts a study | [Protocol section 3.3](evaluation-proposal.md#33-volume-ordering-and-fixed-controls) and the demand model's stored outputs |
| Token budget | 3,000 input and 1,500 output tokens an attempt: 864,000 input and 432,000 output tokens a route, 1,728,000 and 864,000 a study | Planning assumption from the draft plan; #49 leaves token counts null |
| Model and runtime | Two hosted API routes, still placeholders. At admission each route pins the returned model and version identifier, API version, service class, region if known, harness commit and decoding settings; a version change is a stop event | Protocol section 3.3; route selection is open |
| Dataset | The original synthetic corpus (12 families × 2 wordings) and two fixed instruction packages. The exact corpus bytes, output schema and balanced schedule aren't frozen yet | Protocol sections 3.1 to 3.3 |
| Hardware | None on the project's side; hosted APIs only. A self-hosted route would need its own hardware, runtime, precision, license and hour-cost evidence | Protocol section 7.3 |
| Comparison criteria | The protocol's prespecified scoring and descriptive analysis. Support options are compared on terms and useful coverage, never on model quality | Protocol section 5; #50 method |
| Cadence | 1 study a year at Light, 4 at Moderate, 6 at Substantial, 12 at Full | Draft plan |

**Cash baseline.** At the plan's two published rate points (USD 2 and 10, and USD 5 and 30, per million input and output tokens), one route costs USD 6.05 at the mid rate and USD 17.28 at the higher rate. A study with one route at each costs USD 23.33, so a year costs USD 23.33 at Light, 93.32 at Moderate, 139.98 at Substantial and 279.96 at Full. The rate points size the cost; they don't choose models.

**GPU comparison workload.** The remaining #61 measurement cells (OLMoE-1B-7B M1 to M4, the 8,192-position boundary, multi-GPU G1 and matched estimator pairs, three fresh-process runs each) are the only GPU work the plan sizes: about 24 A100-80GB hours and a month of 50 GB storage, or USD 53.66 a campaign at a published rental rate. The plan runs one campaign a year at Moderate, two at Substantial and four at Full (USD 53.66 to 214.64). This document uses it only to judge GPU credits and hardware loans, since the #49 workload needs no hardware.

## 2. Options checked against the workload

Register records were verified on 2026-10-19; recheck each before any action. "Could cover" is the share of the workload the support could pay for if every gate cleared.

| Option (owner) | Face value, reported separately | Eligibility gate | Scope, expiry and overage | Publishing and benchmarking | Could cover |
| --- | --- | --- | --- | --- | --- |
| [OpenAI Researcher Access](openai-researcher-access.md) ([#39](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/39)) | Up to USD 1,000 in API credits | Research fit; the FAQ's affiliation, nonprofit-research and supported-country conditions; no applicant yet | OpenAI API only; one year, nonrenewable; award terms Unknown | Mapped in the program assessment; award-specific terms Unknown | One route: USD 6.05 to 17.28 a study |
| [Anthropic External Researcher Access](anthropic-researcher-access.md) ([#40](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/40)) | Typically USD 1,000 in API credit; allocation and expiry unverified | A qualifying safety or alignment proposal; a real investigator with account authority; supported region | Anthropic API only | Mapped in the program assessment; award terms Unknown | One route: USD 6.05 to 17.28 a study |
| [Groq free plan](groq-support.md) ([#43](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/43)) | Not cash: provisional limits of 30 requests a minute, 1,000 a day, 8,000 tokens a minute and 200,000 a day for each GPT-OSS model | The actual customer, account holder and authority; Services Agreement section 6.3(e) unresolved for evaluation use | GPT-OSS 20B and 120B only; no paid fallback | Unresolved | One GPT-OSS route. A route's 1.3 million tokens take seven days at the daily limit |
| [Gemini Academic Program](google-gemini-research.md) ([#41](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/41)) | Credit and quota; amount Unknown | A qualifying academic affiliation | Gemini API only | No publication entitlement established | Held: no academic affiliation |
| [Azure nonprofit grant](azure-nonprofit-ai.md) ([#42](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/42)) | USD 2,000 a year, headline | Recognized nonprofit status comparable to 501(c)(3), validated | First-party Azure meters; Marketplace model fees and partner charges are separate | Mapped in the Azure assessment | Held until the project has recognized status |
| AMD Developer Cloud ([#48](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/48)) | Initial USD 100 GPU credit | An AI Developer Program applicant with matching development use | Powered-off VMs keep using credit; data may be lost at expiry; with a payment method on file, running out starts charges; third-party service hosting restricted | Unknown | GPU only. Covers #61 only if AMD hardware is acceptable for its cells (Unknown) |
| [Hugging Face Community GPU Grants](hugging-face-community-gpu.md) ([#47](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/47)) | A Space hardware upgrade; capacity Unknown | An existing Space with a GPU need | Space-specific | Unknown | Nothing: the workload has no Space or GPU need |
| NVIDIA Academic Grant ([#48](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/48)) | Future calls only | A faculty PI at a PhD-granting institution; intake closed | Not applicable now | Not applicable now | Nothing now |
| [Cerebras trial](cerebras-support.md), [Together research credits](together-research-credits.md), [Fireworks for Startups](fireworks-support.md) ([#44](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/44) to [#46](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/46)) | USD 5 one-time trial; a few hundred dollars, not guaranteed; unspecified | Fireworks requires a venture-funded for-profit | Trial or one-year credits | Cerebras and Together terms restrict benchmarking | Excluded for this workload |

**Hardware loans.** No loan program or offer is on record, and the pinned workload has nothing to run on a loaned machine. For #61, a loan saves money only if shipping, insurance, power and operator time cost less than the USD 53.66 a campaign costs to rent. It would also need a willing operator, a configuration that matches the #61 cells, availability dates, support terms, and loss and return terms in writing. None of these is established, so loans stay out of the ranking.

## 3. Net avoidable spend

The accepted #50 method keeps face value, useful coverage and avoided cash apart. Useful coverage is `U = min(C, F, E, P)`: the workload's cost, the face value, the eligible-spend cap and what fits before expiry. Net avoided cash is `min(B, A) - I`: the purchase the support replaces, capped by what it actually covered, less the incremental cost of taking it. Yearly figures multiply the per-study cost, rounded to the cent, as the plan does.

| Tier | Studies a year | One route covered (USD, mid to higher rate) | Whole #49 line (USD) | #61 campaigns (USD) | Most cash in-kind support could avoid (USD) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Light | 1 | 6.05 to 17.28 | 23.33 | 0 | 23.33 |
| Moderate | 4 | 24.20 to 69.12 | 93.32 | 53.66 | 146.98 |
| Substantial | 6 | 36.30 to 103.68 | 139.98 | 107.32 | 247.30 |
| Full | 12 | 72.60 to 207.36 | 279.96 | 214.64 | 494.60 |

- **Face value against use.** A USD 1,000 one-year credit would cover at most USD 207.36 of planned spend even at Full, so at least USD 792.64 of it would expire unused. Running extra studies to use it up wouldn't be avoided spend.
- **Incremental cash (I).** Under the #50 method, I is the incremental cash that taking the support causes. None is known for these credits, so it stays Unknown, and net avoided cash is at most the coverage above. Effort and risk are reported separately, not converted to dollars: application and reporting time, account custody and monitoring, acknowledgment obligations, and the risk of paid overage when a payment method is on file. Whether that effort is worth USD 6 to 17 a year of coverage per route at Light is a judgment for the team.
- **Scale.** In-kind compute can avoid at most USD 494.60 a year at Full, about 0.03% of that tier's Year 1 net budget (USD 1,907,126), and at most USD 146.98 at Moderate, about 0.17% of its USD 86,868. It doesn't change which tier the project can reach.

## 4. Ranked options for volunteer review

Criteria, in order: the terms must allow a published benchmark of this workload; the applicant gate must be clearable before a planned study; then the largest useful coverage. Headline credit is never a criterion.

1. **The researcher-access program of the provider that serves the higher-priced route** (OpenAI Researcher Access or Anthropic External Researcher Access, whichever the route admission selects). Covers up to USD 17.28 a study, USD 207.36 a year at Full. Gates: a real investigator and applicant, research fit (Anthropic's program needs a safety or alignment framing), and award terms that allow publication.
2. **The other provider's researcher-access program, for the second route.** Covers USD 6.05 to 17.28 a study, with the same gates.
3. **Groq's free plan for a GPT-OSS route**, only if the study admits such a route and section 6.3(e) is resolved for evaluation use. No application and no cash, but a route takes about seven days at the daily token limit.

**Fallback, and the default today:** pay list price from the plan's N06 research-compute line, USD 23.33 a study, under the protocol's stop rules: a hard cash ceiling for each route, no automatic top-ups, and a stop whenever the billed scope differs from what was admitted. Because this is cheap, no study should wait on a credit decision or pick a model to fit a credit.

Held: Gemini Academic (needs an academic affiliation, which the [#63](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/63) partnership work may supply), the Azure nonprofit grant (needs recognized status; revisit after formation or the [fiscal hosting decision](../../docs/nonprofit/ces-2027-fiscal-host-fit.md)) and AMD Developer Cloud (only if the #61 owner accepts AMD hardware for its cells). Excluded for this workload: Cerebras and Together (benchmarking restrictions), Fireworks (for-profit only), NVIDIA Academic (intake closed, faculty PI) and Hugging Face Community GPU Grants (no Space or GPU need).

## 5. Operational handoff

After the team accepts this research, and before any application:

- Pin both routes, freeze the corpus bytes, schema and schedule, and admit token and retry-billing bounds under [protocol section 7.2](evaluation-proposal.md#72-admission-and-stop-rules).
- Decide the account custodian and executor through the [authorization workflow](../../docs/workflow-and-authorization.md). None is assigned, and no one is inferred from this issue.
- Recheck the chosen program's current form, award terms, publication rights, region and expiry, and record them in the register.
- Set the cash ceiling and stop rules on the paid fallback account first, so a study can run without any credit.
- Export usage metadata and outputs before any credit expires ([protocol section 7.3](evaluation-proposal.md#73-portable-exit)).

## 6. At CES

Vendor conversations are general introductions; volunteers use the [conversation card](../../docs/sponsorship/ces-2027-conversation-card.md) (#190). Useful things to say: we have published a proposed benchmark protocol, and at our list-price assumptions a study would cost about USD 23; running it, choosing the exact models and publishing results are still to come. We can only accept research access whose terms let us publish results, and credits never buy placement, rankings or a review of results. Don't describe the study as already run, and don't present its cost as money a credit would save us; that is only the most it could. Record interest. Don't accept credits, sign up or agree to terms at the event.

## Limits

- Token counts per attempt are a planning assumption, since #49 leaves them null. The rate points are published list prices recorded in the draft plan and only size the cost.
- Exact models, runtime settings and corpus bytes aren't pinned until route admission. The run counts are author-selected study bounds, not measurements.
- The #61 GPU-hour figure is a planning assumption, and the multi-GPU G1 cell needs more than one GPU at a time, so its hours may be undercounted. A source review of this brief ([review 6141113797](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/pull/195#pullrequestreview-6141113797)) found Research #61 still open, with its empirical peak-memory and error-bound criteria outstanding and paid compute needing coordinator approval; nothing here admits hardware or spending.
- Register records were verified on 2026-10-19, and several are being refreshed in open PRs ([#158](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/pull/158), [#162](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/pull/162), [#165](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/pull/165), [#183](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/pull/183)).
- This proposes an ordering for review against one pinned workload. It doesn't change the accepted #50 finding that headline credits don't rank programs, and it doesn't select a route, apply for anything or assign anyone.
