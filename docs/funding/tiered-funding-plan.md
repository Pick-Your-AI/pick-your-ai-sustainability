# Three-year tiered funding plan

Owner issue: [#192](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/192) (`E02-07`) under [E02](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/3). Status: draft for independent review, prepared 2026-12-01. Data: [`tiered-funding-plan.json`](../../data/budget/tiered-funding-plan.json), the generated [summary CSV](../../data/budget/tiered-funding-plan-summary.csv) and the generated [line-item CSV](../../data/budget/tiered-funding-plan-lines.csv). Calculator: [`tiered_funding_plan.py`](../../scripts/tiered_funding_plan.py).

This plan prices Pick Your AI over three years at five levels, from keeping the project alive on the least cash to fully funded. It is a planning tool. It doesn't adopt a budget, choose a legal route or state, apply for anything, contact anyone, commit money or assign anyone to a role. Every paid role is unfilled, and no funding option may buy rankings, results or editorial control.

## Summary

<!-- generated:summary:start -->
| Tier | What it covers | Year 1 cash (net) | Ongoing yearly cost | Gross funding needed in Year 1, by route | Biggest unknowns |
| --- | --- | ---: | ---: | --- | --- |
| **Bootstrap** | Domain, existing static hosting and app-store memberships only. Volunteers, free CI and free device checks; leaderboard and planner API stay paused. | $268 (community) | $348 | Community (before income tax) $278 · OSC $310 · SFC $310 · SPI $293 · Own (OH) $795 · Own (NV) $796 | What we actually pay today for the domain and hosting; purchase taxes. |
| **Light** | Bootstrap plus the leaderboard, the shared planner API, a small catalog runtime, paid device minutes, a small research allowance, bookkeeping where a host doesn't include it, host fees and one review a year. | $8,368 (any fiscal host) | $8,448 | Community (before income tax) $9,144 · OSC $9,674 · SFC $9,674 · SPI $9,146 · Own (OH) $9,662 · Own (NV) $9,663 | Leaderboard usage and monitoring extras; catalog release signing; purchase taxes. |
| **Moderate** | Light plus a part-time coordinator, contributor stipends, formation (own nonprofit or full sponsor), insurance, accounting and returns, a yearly meetup, an education pilot and #61 GPU work. | $84,667 (a 501(c)(3) sponsor) | $94,962 | Community (before income tax) $88,089 · OSC $95,940 · SFC $95,940 · SPI $90,796 · Own (OH) $91,536 · Own (NV) $91,537 | Insurance cover under a host; evidence licensing; communications kit scope. |
| **Substantial** | Moderate plus part-time maintainers, fundraising capacity, two reviews a year, a device lab, AI development seats and larger research and education programs. | $297,276 (a 501(c)(3) sponsor) | $353,200 | Community (before income tax) $304,074 · OSC $334,206 · SFC $334,206 · SPI $316,419 · Own (OH) $307,511 · Own (NV) $307,512 | Insurance cover under a host; outgoing payment costs; evidence licensing. |
| **Fully funded** | Every charter role paid, five maintainers, research engineering, an education lead, paid positions sized from the 28 accounts that could be assigned work in this repository on 2026-12-01 (28 positions in all, every one unfilled), monthly research runs, a 14-person meetup, plus reserve and contingency options. | $1,902,323 (a 501(c)(3) sponsor) | $2,228,412 | Community (before income tax) $1,917,856 · OSC $2,130,261 · SFC $2,130,261 · SPI $2,017,309 · Own (OH) $1,921,280 · Own (NV) $1,921,281 | Insurance cover under a host; outgoing payment costs; evidence licensing; purchase taxes. |
<!-- generated:summary:end -->

How to read it:

- **Year 1 cash** is net cash need (b) in the expected scenario under the tier's assumed route: the community route for Bootstrap, any fiscal host for Light, and a 501(c)(3) fiscal sponsor (SPI, or SFC once eligible) from Moderate up, as the posted tier definitions said. OSC, SFC and SPI all include ordinary accounting in their fee, so their net is the same; their differences show up in gross funding. OSC is a 501(c)(6), so gifts through it aren't charitable deductions.
- **Ongoing yearly cost** is the tier's recurring cost for a full year once everything in it is running, without one-time costs.
- **Gross funding** is what we would need to raise so that, after the host fee and card processing, the net cash need is covered. Own-nonprofit routes include formation, insurance and filing costs that the hosts would otherwise carry. Community figures are before any income or self-employment tax on money received personally, which is Unknown.
- **(a)** counts lines with a real price or existing estimate and a fixed quantity. **(b)** adds lines that rest on a planning assumption, such as hours, minutes or headcount. **(c)** lists Unknown lines. Unknown is never counted as zero, so every gross figure is a floor.
- Year 1 is shown by relative month. No calendar start date is chosen; "month 1" is whenever a tier starts. The one line tied to a calendar date is the domain renewal, which states the month 1 it assumes (December 2026); see Bootstrap.
- **Line items.** The table below lists every line item in every tier. Each tier's section then shows how each line is built (unit price × quantity), what's inside the bundled lines, and every line's Year 1 cash month by month. The [line-item CSV](../../data/budget/tiered-funding-plan-lines.csv) has every line for every tier and scenario, by month and year, in exact cents, with its sources.

### Business view

The plan is budgeted the way a business would budget, nonprofit or not. For each tier, on its assumed route in the expected scenario: what it costs to start and to run, how much has to be raised and from whom, how many people it pays, how much of the money reaches the program, the cash it needs in hand, and what raises and inflation do by Year 3. Net figures are the same under every host a tier's route names. Gross figures aren't, because hosts charge different fees, so each gross figure names the host it assumes, with the other named host's figure beside it. Each tier's section breaks these down further: an operating budget by category, a budget by function, a funding plan, a Year 1 cash flow and an escalated Years 2 and 3.

<!-- generated:business:start -->
| Measure | Bootstrap | Light | Moderate | Substantial | Fully funded |
| --- | ---: | ---: | ---: | ---: | ---: |
| Assumed legal route | community | any fiscal host | a 501(c)(3) sponsor | a 501(c)(3) sponsor | a 501(c)(3) sponsor |
| Year 1 cash need (net) | $268 | $8,368 | $84,667 | $297,276 | $1,902,323 |
| of which one-time startup costs | $25 | $25 | $473 | $3,318 | $3,318 |
| Full-year operating cost (net) | $348 | $8,448 | $94,962 | $353,200 | $2,228,412 |
| Monthly burn, full year | $29 | $704 | $7,914 | $29,433 | $185,701 |
| Host and fee behind the gross figures | Community, no host fee | OSC or SFC, 10% host fee | SPI, 5% host fee | SPI, 5% host fee | SPI, 5% host fee |
| Full-year funding to raise (gross) | $360 | $9,767 | $101,836 | $375,945 | $2,363,109 |
| Full-year funding to raise (gross), other host named | — | $9,233 at SPI, 5% host fee | $107,606 at SFC, 10% host fee | $397,077 at SFC, 10% host fee | $2,495,422 at SFC, 10% host fee |
| Small online gifts a month, at $50 each | 1 | 17 | 85 | 188 | 788 |
| Grants and large gifts a year | $0 | $0 | $50,918 | $263,161 | $1,890,487 |
| Host fee and card processing, share of gross | 3.5% ($13) | 13.5% ($1,319) | 6.8% ($6,874) | 6.0% ($22,745) | 5.7% ($134,697) |
| Paid positions (sized from 28 assignable accounts on 2026-12-01) | 0 | 0 | 1 | 5 | 28 |
| Paid staff, full-time equivalents | 0.00 | 0.00 | 0.50 | 2.00 | 13.30 |
| Paid roles, share of operating cost | 0.0% | 0.0% | 67.4% | 81.9% | 96.0% |
| Program share of operating cost | 100.0% | 100.0% | 66.3% | 81.3% | 92.5% |
| Cash to hold at the start of Year 1 | $114 (low in month 1) | $629 (low in month 10) | $0 | $0 | $0 |
| Three-month operating reserve, cash on hand | $87 | $2,112 | $23,741 | $88,300 | $557,103 |
| Year 3 operating cost with raises and inflation | $261 | $8,950 | $100,664 | $375,977 | $2,380,121 |
| Year 3 funding to raise with raises and inflation | $271 | $10,346 | $107,951 | $400,188 | $2,523,988 |
<!-- generated:business:end -->

### Line items by tier

Year 1 cash for each line item in the expected scenario, whole US dollars. Where a recurring line's full-year cost differs from Year 1, because it starts partway through Year 1 or in Year 2, the yearly amount follows in brackets. A dash means the tier doesn't include the line. Routes says which legal routes carry it, so a column doesn't add up to one route's total. Each tier's section has the arithmetic and the months.

<!-- generated:line-items:start -->
| Line item | Need | Routes | Bootstrap | Light | Moderate | Substantial | Fully funded |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| Leaderboard hosting, staging and production | N01 | All | — | $1,352 | $1,352 | $1,352 | $1,352 |
| Leaderboard usage, monitoring, taxes and restore overlap | N01 | All | — | Unknown | Unknown | Unknown | Unknown |
| pickyour.ai domain renewal (two-year term) | N02 | All | $0 (then $105 a year) | $0 (then $105 a year) | $0 (then $105 a year) | $0 (then $105 a year) | $0 (then $105 a year) |
| Existing GoDaddy cPanel shared hosting for the static site | N02 | All | $144 | $144 | $144 | $144 | $144 |
| CI on GitHub's standard runners in public repositories | N03 | All | $0 | $0 | $0 | $0 | $0 |
| Apple Developer Program membership | N04 | All | $99 | $99 | $99 | $99 | $99 |
| Google Play developer registration | N05 | All | $25 (one-time) | $25 (one-time) | $25 (one-time) | $25 (one-time) | $25 (one-time) |
| Device checks on volunteers' own devices and emulators | N04, N05 | All | $0 | — | — | — | — |
| Cloud device minutes on Developer Device Platform | N04, N05 | All | — | $1,152 | $1,152 | $2,304 | $4,608 |
| Shared device lab: two Android and two Apple test devices plus a Mac build host | N04, N05 | All | — | — | — | $2,845 (one-time) | $2,845 (one-time) |
| #49 evaluation study runs | N06 | All | — | $23 | $93 | $140 | $280 |
| #61 empirical GPU measurement campaigns | N06 | All | — | — | $60 | $120 | $240 |
| Migration, return or exit work | N01, N02, N04, N05, N06, N07, N09 | All | Unknown | Unknown | Unknown | Unknown | Unknown |
| Paid source or evidence licensing | N07 | All | — | — | Unknown | Unknown | Unknown |
| Independent security or accessibility review, alternating yearly | N08 | All | — | $3,629 | $3,629 | — | — |
| Independent security review | N08 | All | — | — | — | $5,443 | $7,258 |
| Independent accessibility review | N08 | All | — | — | — | $5,730 | $7,640 |
| Bookkeeping software | N09 | Community, Own (OH), Own (NV) | — | $456 | $456 | $456 | $456 |
| Bookkeeping hours | N09 | Community, Own (OH), Own (NV) | — | — | $1,463 | $2,925 | — |
| Payroll service for our own employees | N09 | Own (OH), Own (NV) | — | — | $550 (then $660 a year) | $827 (then $948 a year) | $2,255 (then $2,604 a year) |
| Contractor payment service without a host | N09 | Community | — | — | $410 (then $492 a year) | $673 (then $780 a year) | $2,101 (then $2,436 a year) |
| Ohio nonprofit articles of incorporation | N09 | Own (OH) | $99 (one-time) | $99 (one-time) | $99 (one-time) | $99 (one-time) | $99 (one-time) |
| Nevada articles and initial list | N09 | Own (NV) | $100 (one-time) | $100 (one-time) | $100 (one-time) | $100 (one-time) | $100 (one-time) |
| Nevada annual list of officers | N09 | Own (NV) | $0 (then $50 a year) | $0 (then $50 a year) | $0 (then $50 a year) | $0 (then $50 a year) | $0 (then $50 a year) |
| Nevada charitable solicitation registration | N09 | Own (NV) | $0 | $0 | $0 | $0 | $0 |
| Registered (statutory) agent service | N09 | Own (OH), Own (NV) | $125 | $125 | $125 | $125 | $125 |
| Legal review of articles, bylaws, policies and the exemption application | N09 | Own (OH), Own (NV) | — | — | $1,121 (one-time) | $1,121 (one-time) | $1,121 (one-time) |
| Legal review of the host or sponsor agreement | N09 | OSC, SFC, SPI | — | — | $448 (one-time) | $448 (one-time) | $448 (one-time) |
| General liability insurance | N09, N13 | Own (OH), Own (NV) | — | — | $500 | $500 | $500 |
| Directors and officers (D&O) insurance | N09 | Own (OH), Own (NV) | — | — | $801 | $801 | $801 |
| Insurance for project activities and events without our own entity | N09, N13 | Community, OSC, SFC, SPI | — | — | Unknown | Unknown | Unknown |
| Host payout and outgoing transaction costs | N09 | OSC, SFC, SPI | — | Unknown | Unknown | Unknown | Unknown |
| Sales and use taxes on purchases | N02, N04, N05, N06, N09, N10, N11, N14, N17 | All | Unknown | Unknown | Unknown | Unknown | Unknown |
| Income and self-employment tax on money received personally | N09 | Community | Unknown | Unknown | Unknown | Unknown | Unknown |
| Shared planner API and database on Render | N10 | All | — | $1,800 | $1,800 | $1,800 | $1,800 |
| Catalog pipeline worker and artifact storage | N11 | All | — | $144 | $144 | $144 | $144 |
| Catalog release signing | N11 | All | — | Unknown | Unknown | Unknown | Unknown |
| Education pilot preparation and delivery | N12 | All | — | — | $1,862 | $5,587 | — |
| Live captioning (CART) for education sessions | N12, N08 | All | — | — | $1,088 | $3,264 | $6,528 |
| Yearly in-person meetup | N13 | All | — | — | $7,383 | $12,305 | $17,227 |
| Project T-shirts, one per meetup attendee | N14 | All | — | — | $70 | $117 | $163 |
| Communications kit beyond apparel | N14 | All | — | — | Unknown | Unknown | Unknown |
| Program coordinator (charter role) | N09, N15 | All | — | — | $53,317 (then $63,981 a year) | $58,649 (then $63,981 a year) | $136,994 (then $149,448 a year) |
| Part-time core maintainers | N15 | All | — | — | — | $143,506 (then $191,342 a year) | $354,337 (then $425,204 a year) |
| Paid positions sized from the assignable-account count | N15 | All | — | — | — | — | $1,063,010 (then $1,275,612 a year) |
| Contributor stipends | N15 | All | — | — | $12,000 | $24,000 | $36,000 |
| Financial authority (charter role) | N09, N15 | All | — | — | — | — | $23,981 (then $26,161 a year) |
| Legal reviewer (charter role) | N09, N15 | All | — | — | — | — | $18,304 (then $19,968 a year) |
| Independent research reviewer (charter role) | N06, N15 | All | — | — | — | — | $32,165 (then $35,090 a year) |
| Operating owner (charter role) | N01, N10, N15 | All | — | — | — | — | $56,819 (then $61,984 a year) |
| Research engineer | N06, N15 | All | — | — | — | — | $62,651 (then $75,182 a year) |
| Education program lead | N12, N15 | All | — | — | — | — | $20,176 (then $24,211 a year) |
| Fundraising and grant writing | N16, N15 | All | — | — | — | $28,353 (then $34,024 a year) | $41,584 (then $45,365 a year) |
| AI-assisted development seats for paid developers | N17 | All | — | — | — | $900 (then $1,200 a year) | $5,500 (then $6,600 a year) |
| IRS exemption application fee (Form 1023 or 1023-EZ) (Ohio values) | N09 | Own (OH), Own (NV) | $275 (one-time) | $275 (one-time) | $600 (one-time) | $600 (one-time) | $600 (one-time) |
| Annual IRS return preparation (Ohio values) | N09 | Own (OH), Own (NV) | $0 | $0 | $0 (then $470 a year) | $0 (then $1,175 a year) | $0 (then $1,175 a year) |
| Ohio Attorney General charitable registration (Ohio values) | N09 | Own (OH) | $0 | $0 (then $50 a year) | $0 (then $200 a year) | $0 (then $200 a year) | $0 (then $200 a year) |
<!-- generated:line-items:end -->

### Legal routes

Each route's gates come from the host's published terms and #20. No route or state is chosen.

<!-- generated:routes:start -->
| Route | Host fee | Gates and limits |
| --- | --- | --- |
| Present community, no host | 0% (read from #20) | No entity. Gifts aren't charitable deductions, Apple's organization membership isn't available, and whoever receives the money carries the tax and liability exposure. |
| Open Source Collective (fiscal host) | 10% (read from #20) | 501(c)(6) host, so gifts through it aren't charitable deductions, and funders that need a charitable recipient can't use it. Admission unverified. Fee base differs between OSC's fees page (external funds) and its agreement Exhibit A (all deposits). |
| Software Freedom Conservancy (fiscal sponsor) | 10% (read from #20) | Usually wants projects about a year old; our repositories date from October 2026. Negotiated agreement often takes months. Fee base differs between the FAQ (revenue SFC processes) and the template (project gross revenue). |
| Software in the Public Interest (fiscal sponsor) | 5% (read from #20) | Board acceptance required. 5% of donated amounts, with attributable transaction costs charged separately. |
| Own 501(c)(3), formed in Ohio | None; Form 1023 or 1023-EZ fee instead | Own board, state and federal filings. Form 1023-EZ only if receipts stay at or under USD 50,000 in each of the first three years and assets at or under USD 250,000. State not chosen. |
| Own 501(c)(3), formed in Nevada | None; Form 1023 or 1023-EZ fee instead | Same federal gates as Ohio. Nevada adds an initial and annual list; a corporation formed under NRS chapter 82 needs no state business license. State not chosen. |
<!-- generated:routes:end -->

## Why the tiers are split this way

I started from the five draft definitions in the issue and changed them where the evidence pointed elsewhere. I posted these changes on [#192](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/192) before building the numbers.

1. **Bootstrap includes free CI and free device checks.** Standard GitHub runners are free for public repositories, and volunteers can test on their own devices and emulators. Firebase Test Lab's no-cost quota helps until it shuts down on 2027-09-30; its replacement requires billing.
2. **Bookkeeping cash depends on the route.** OSC, SFC and SPI include ordinary accounting in their fee, and #20 forbids paying for it twice. Bookkeeping software and hours appear only on the community and own-nonprofit routes.
3. **Light's natural host is OSC or SPI; SFC fits only later.** SFC usually wants projects about a year old, and our repositories date from October 2026, so Light's SFC figures (the same 10% fee as OSC) apply only once SFC would accept us. From Moderate up, the headline route is a 501(c)(3) sponsor (SPI, or SFC once eligible) or our own nonprofit, because those tiers need a home that can take charitable gifts.
4. **Formation is two exclusive variants, not a sum.** An own nonprofit pays state, federal, legal, insurance and filing costs; a fiscal sponsor carries those for its fee. They appear as separate routes and are never added together.
5. **Form 1023-EZ can fit only Bootstrap and Light.** The 1023-EZ needs projected receipts at or under USD 50,000 in each of the first three years, assets of USD 250,000 or less and a clean eligibility worksheet. The plan checks only receipts, so for Bootstrap and Light the cheaper form is an assumption, and Form 1023 would cost USD 325 more. From Moderate up, every own-nonprofit route needs the full Form 1023.
6. **People cost the same on every route.** Each role uses one loaded rate: the BLS median wage times the BLS employer-cost ratio. A contractor under a host is priced at that equivalent cost, so a route choice never makes people look cheaper. A payroll service appears only where we would pay people ourselves.
7. **Insurance sits in Moderate, as drafted.** On the own-nonprofit routes it is priced from published averages; under a host or without an entity, whether anything covers our activities is Unknown.
8. **New need IDs** cover scope that appeared after the needs ledger was written on 2026-10-19. These IDs are proposals; this change doesn't edit the ledger.

| Proposed ID | Need | Where it comes from |
| --- | --- | --- |
| N10 | Shared planner API and database | Android [service baseline](https://github.com/Pick-Your-AI/pick-your-ai-android/blob/main/docs/SERVICE_BASELINE.md) |
| N11 | Catalog pipeline runtime, artifact storage and release signing | Catalog pipeline [planning](https://github.com/Pick-Your-AI/pick-your-ai-catalog-pipeline/blob/main/planning/issues/CP-01.04.md) |
| N12 | Education programs | [Education #2](https://github.com/Pick-Your-AI/pick-your-ai-education/issues/2) (not readable in this session) |
| N13 | In-person meetups | GSA's FY2027 standard per diem for lodging and meals and [#185](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/185)-[#190](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/190) |
| N14 | Communications kit and apparel | [.github #35](https://github.com/Pick-Your-AI/.github/issues/35) (not readable in this session) |
| N15 | Paid people and contributor stipends | The [charter](../charter.md)'s required roles; Fully funded also sizes positions from a dated count of the accounts that could be assigned work in this repository |
| N16 | Fundraising and grant-writing capacity | The Substantial tier definition |
| N17 | Development tooling for paid developers | The Substantial tier definition |

## Bootstrap

**Pays for:** the `pickyour.ai` domain (prepaid through 2028-10-16, so if month 1 is December 2026 its next two-year term falls in Year 2), the existing GoDaddy static hosting and, only if we release apps, Apple's yearly membership and Google Play's one-time fee. Volunteers do all the work, CI runs free and device checks happen on volunteers' devices. On the own-nonprofit routes it also pays the state filing, a registered agent and the IRS application fee, with volunteers preparing the filings.

**Leaves out:** the leaderboard, the planner API, the catalog runtime, paid device testing, research compute, reviews, insurance, meetups and every paid role. These stay paused, not cancelled.

**What it means:** the project stays visible and its code keeps moving, but nothing public that needs a server runs, and no published result depends on paid compute. Someone has to pay a few hundred dollars a year, almost certainly out of pocket, so on the community route all of the cash comes from one person. The domain is prepaid through 2028-10-16 and .ai renews two years at a time, so Year 1 carries no domain cash, Year 2 carries one USD 209.98 term and Year 3 none; that is why Bootstrap's Year 2 is higher than its Year 1 and Year 3 on the community and fiscal-host routes. On the own-nonprofit routes (Ohio and Nevada), the one-time formation costs make Year 1 the highest. That timing assumes month 1 is December 2026. The calculator derives it from the domain's paid-through date, so the line moves when that assumption changes: a March 2027 start puts the renewal in Year 2 month 8, and a start after October 2027 puts one term in Year 1 (raising Bootstrap's Year 1 net by USD 209.98) and the next in Year 3.

**Risks** (qualitative; the method's results are under [Risk indicators](#risk-indicators)): *cash concentration* would be total if one person pays; *ownership continuity* rests entirely on volunteers; *expiring support* applies to Test Lab's quota, which ends 2027-09-30; *essential-resource dependence* is one registrar and one host for the public site.

<!-- generated:tier:bootstrap:start -->
#### Cost lines

Expected scenario, whole US dollars (the JSON and the line-item CSV keep exact cents). "How it's built" shows the arithmetic, with Year 1 under lean and stress where they differ. The Routes column says which legal routes carry a line.

| Line | Need | How it's built | When | Year 1 | Year 2 | Year 3 | Ongoing/yr | Basis | Routes |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| pickyour.ai domain renewal (two-year term) | N02 | $209.98 for a two-year term, paid in Year 2; ongoing shows $104.99 a year | Every two years; next in Year 2 month 11, if month 1 is December 2026 | $0 | $210 | $0 | $105 | (a) repository estimate | All |
| Existing GoDaddy cPanel shared hosting for the static site | N02 | $11.99 a month | Monthly from month 1 | $144 | $144 | $144 | $144 | (a) published price | All |
| CI on GitHub's standard runners in public repositories | N03 | No cash cost | No cash cost | $0 | $0 | $0 | $0 | (a) published price | All |
| Apple Developer Program membership | N04 | $99 a year | Yearly, month 1 | $99 | $99 | $99 | $99 | (a) published price | All |
| Google Play developer registration | N05 | $25 once | One time, Year 1 month 1 | $25 | $0 | $0 | $0 | (a) published price | All |
| Device checks on volunteers' own devices and emulators | N04, N05 | No cash cost | No cash cost | $0 | $0 | $0 | $0 | (a) published price | All |
| Migration, return or exit work | N01, N02, N04, N05, N06, N07, N09 | #20 keeps one finite migration, return or portability scope as an Unknown one-time cost. It excludes N01's recurring exports and restore overlap, which hosting already covers, and anything already in equipment estimates. | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | All |
| Ohio nonprofit articles of incorporation | N09 | $99 once | One time, Year 1 month 1 | $99 | $0 | $0 | $0 | (a) published price | Own (OH) |
| Nevada articles and initial list | N09 | 2 items totalling $100, once (itemized below) | One time, Year 1 month 1 | $100 | $0 | $0 | $0 | (a) published price | Own (NV) |
| Nevada annual list of officers | N09 | $50 a year | Yearly, month 1, from Year 2 | $0 | $50 | $50 | $50 | (a) published price | Own (NV) |
| Nevada charitable solicitation registration | N09 | No cash cost | No cash cost | $0 | $0 | $0 | $0 | (a) published price | Own (NV) |
| Registered (statutory) agent service | N09 | $125 a year | Yearly, month 1 | $125 | $125 | $125 | $125 | (b) published price, assumed quantity | Own (OH), Own (NV) |
| Sales and use taxes on purchases | N02, N04, N05, N06, N09, N10, N11, N14, N17 | Depends on jurisdiction, vendor and any exemption; #20 keeps non-N01 taxes Unknown. N01 taxes stay inside the N01 extras line. | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | All |
| Income and self-employment tax on money received personally | N09 | Without an entity, whoever receives the money reports it. Whether a payment is a gift or taxable income, and the tax due, depend on that person's situation; #20 leaves taxes on the community route unresolved. | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | Community |
| IRS exemption application fee (Form 1023 or 1023-EZ) (Ohio values shown) | N09 | Form 1023-EZ fee, $275; assumes the other 1023-EZ gates clear (assets and the eligibility worksheet are Unknown), and Form 1023 would cost USD 325 more | One time, Year 1 month 3 | $275 | $0 | $0 | $0 | (a) published fee; form follows receipts | Own (OH), Own (NV) |
| Annual IRS return preparation (Ohio values shown) | N09 | Form 990-N: an e-notice we file ourselves, no cost | Yearly from Year 2, month 5 | $0 | $0 | $0 | $0 | (b) published benchmark; form follows receipts | Own (OH), Own (NV) |
| Ohio Attorney General charitable registration (Ohio values shown) | N09 | Fee follows the prior year's contributions (under $5,000 $0; under $25,000 $50; under $50,000 $100; above that $200): $0 a year at this tier | Yearly from Year 2, month 5 | $0 | $0 | $0 | $0 | (b) published fee; bracket follows receipts | Own (OH) |

#### Inside the bundled lines

Each bundled line above, item by item, in the expected scenario. Usage lines show the base amount; lean halves it and stress doubles it.

| Line | Item | Unit price | Quantity | Amount |
| --- | --- | ---: | --- | ---: |
| Nevada articles and initial list | Articles of incorporation | $50 | 1 | $50 |
| Nevada articles and initial list | Initial list of officers | $50 | 1 | $50 |
| Nevada articles and initial list | **Total** |  |  | **$100** |

#### Year 1 by month

Expected scenario under the community route, with no host: every line item with Year 1 cash on this route, then the totals. Blank cells are months with no payment. Cells are rounded to whole dollars; totals use exact cents. Unknown lines are listed under (c).

| Net cash, Community | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 | M9 | M10 | M11 | M12 | Year 1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Existing GoDaddy cPanel shared hosting for the static site | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $144 |
| Apple Developer Program membership | $99 |  |  |  |  |  |  |  |  |  |  |  | $99 |
| Google Play developer registration | $25 |  |  |  |  |  |  |  |  |  |  |  | $25 |
| Recurring (b) | $111 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $243 |
| One-time (b) | $25 | $0 | $0 | $0 | $0 | $0 | $0 | $0 | $0 | $0 | $0 | $0 | $25 |
| **Total (b)** | $136 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $268 |
| Of which (a) | $136 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $268 |

#### Totals (a), (b) and (c)

Net cash under the community route, with no host. (a) is lines with a real price or existing estimate; (b) adds planning assumptions.

| Scenario | (a) Year 1 | (b) Year 1 | of which one-time | (b) Year 2 | (b) Year 3 | (b) Ongoing/yr |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Lean | $268 | $268 | $25 | $453 | $243 | $348 |
| Expected | $268 | $268 | $25 | $453 | $243 | $348 |
| Stress | $268 | $268 | $25 | $453 | $243 | $348 |

**(c) Unknown, never counted as zero:** Migration, return or exit work; Sales and use taxes on purchases; Income and self-employment tax on money received personally (Community only).

#### Operating budget by category

Expected scenario under the community route, with no host. Every line item above sits in one category. Unknown lines are counted beside their category, never added.

| Category | Year 1 | Year 2 | Year 3 | Full year | Share of full year | Unknown lines |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Hosting, software and cloud services | $144 | $144 | $144 | $144 | 41.4% | 1 |
| Device testing | $0 | $0 | $0 | $0 | 0.0% |  |
| Domain and developer memberships | $124 | $309 | $99 | $204 | 58.6% |  |
| Taxes | Unknown | Unknown | Unknown | Unknown | — | 2 |
| **Operating cost (net)** | **$268** | **$453** | **$243** | **$348** | 100.0% | 3 |
| Host fee | $0 | $0 | $0 | $0 |  |  |
| Card processing | $10 | $16 | $9 | $13 |  |  |
| **Funding to raise (gross)** | **$278** | **$469** | **$252** | **$360** |  |  |

#### Budget by function

Expected scenario under the community route, with no host. Each line is assigned to the function it serves, as a nonprofit's Form 990 statement of functional expenses does. The coordinator is split evenly between program work and management. These are my planning assumptions, for the team to adjust. Overhead is management and general plus fundraising.

| Function | Year 1 | Full year | Share of full year |
| --- | ---: | ---: | ---: |
| Program | $268 | $348 | 100.0% |
| Management and general | $0 | $0 | 0.0% |
| Fundraising | $0 | $0 | 0.0% |
| **Operating cost (net)** | **$268** | **$348** | 100.0% |
| Host fee and card processing, on top | $10 | $13 | 3.5% of gross |

#### Funding plan

Expected scenario under the community route, with no host. Small gifts pay card fees and grants arrive by bank transfer, as the gross-up assumes. At a $50 average gift, a full year takes about 1 small gift a month. The candidates below say who might give.

| Source | Year 1 | Year 2 | Year 3 | Full year | A month, full year |
| --- | ---: | ---: | ---: | ---: | ---: |
| Small online gifts (100% of receipts) | $278 | $469 | $252 | $360 | $30 |
| Grants and large gifts | $0 | $0 | $0 | $0 | $0 |
| **Total to raise (gross)** | **$278** | **$469** | **$252** | **$360** | **$30** |

#### Cash flow, Year 1

Expected scenario under the community route, with no host. Money comes in evenly through the year, net of any host fee and of card processing; costs go out in the months the line items say. The low point is −$114 at the end of month 1, so Year 1 needs $114 in the bank at the start, before any reserve.

| Year 1 cash | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 | M9 | M10 | M11 | M12 | Year 1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Money in, after fees | $22 | $22 | $22 | $22 | $22 | $22 | $22 | $22 | $22 | $22 | $22 | $22 | $268 |
| Money out | $136 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $268 |
| Net for the month | −$114 | $10 | $10 | $10 | $10 | $10 | $10 | $10 | $10 | $10 | $10 | $10 | $0 |
| **Cash position** | **−$114** | **−$103** | **−$93** | **−$83** | **−$72** | **−$62** | **−$52** | **−$41** | **−$31** | **−$21** | **−$10** | **$0** | **$0** |

#### Years 2 and 3 with raises and inflation

Expected scenario under the community route, with no host. Wage-linked lines rise with civilian total compensation in the Employment Cost Index (3.4% over the year to September 2026); other purchases rise with all-items CPI-U (3.7% over the year to September 2026, raised by energy; the index less food and energy rose 2.6%). Stipends and government fees stay as set. Year 1 is at today's prices, Year 2 one year of growth, Year 3 two. The core plan stays in today's prices.

|  | Year 2, today's prices | Year 2, with raises and inflation | Year 3, today's prices | Year 3, with raises and inflation |
| --- | ---: | ---: | ---: | ---: |
| Other purchases (+3.7% a year) | $453 | $470 | $243 | $261 |
| **Operating cost (net)** | **$453** | **$470** | **$243** | **$261** |
| Funding to raise (gross) | $469 | $487 | $252 | $271 |

#### Gross funding needed by route

Expected scenario. Gross is the smallest amount that still covers net cash (b) after the host fee and payment processing. It excludes Unknown lines, so it is a floor.

| Route | Net Year 1 (b) | Host fee | Processing | Gross Year 1 | Gross Year 2 | Gross Year 3 | Gross ongoing/yr | Unknown lines |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Community (before income tax) | $268 | $0 | $10 | **$278** | $469 | $252 | $360 | 3 |
| OSC | $268 | $31 | $11 | **$310** | $524 | $281 | $402 | 2 |
| SFC | $268 | $31 | $11 | **$310** | $524 | $281 | $402 | 2 |
| SPI | $268 | $15 | $10 | **$293** | $495 | $265 | $380 | 2 |
| Own (OH) | $767 | $0 | $28 | **$795** | $599 | $381 | $490 | 2 |
| Own (NV) | $768 | $0 | $28 | **$796** | $651 | $433 | $542 | 2 |

#### IRS thresholds

These bind only if we form our own nonprofit; under a host, the host files and our receipts count toward its totals.

| Route | Exemption application | Gross receipts Y1 / Y2 / Y3 | Return for Y1 | Return for Y2 | Return for Y3 | Ongoing return |
| --- | --- | --- | --- | --- | --- | --- |
| Own (OH) | Form 1023-EZ ($275) | $795 / $599 / $381 | 990-N | 990-N | 990-N | 990-N |
| Own (NV) | Form 1023-EZ ($275) | $796 / $651 / $433 | 990-N | 990-N | 990-N | 990-N |

Forms are chosen from receipts alone, so the cheaper ones are assumptions. Form 1023-EZ also needs assets of USD 250,000 or less and a clean eligibility worksheet, and Form 990-EZ needs year-end assets under USD 500,000. Assets and the worksheet are Unknown: Form 1023 would cost USD 325 more, and a full Form 990 takes longer to prepare.

If the headline route's gross were our own nonprofit's receipts, they would cross neither the 1023-EZ limit nor the Form 990 line.

#### Reserve and contingency options

Choices for the team, not adopted. Each cell shows the amount and, in brackets, the extra gross funding needed to raise it on that route. Contingency is an allowance on (b), excluding the N01 ceiling in stress. A reserve is a cash stock built once from ongoing recurring cost; it is never added to the monthly or yearly totals.

| Route | 5% contingency, Year 1 | 10% contingency, Year 1 | 3-month reserve, cash on hand | 6-month reserve, cash on hand |
| --- | ---: | ---: | ---: | ---: |
| Community (before income tax) | $13 ($14 gross) | $27 ($28 gross) | $87 ($90 gross) | $174 ($180 gross) |
| OSC | $13 ($15 gross) | $27 ($31 gross) | $87 ($101 gross) | $174 ($201 gross) |
| SFC | $13 ($15 gross) | $27 ($31 gross) | $87 ($101 gross) | $174 ($201 gross) |
| SPI | $13 ($15 gross) | $27 ($29 gross) | $87 ($95 gross) | $174 ($190 gross) |
| Own (OH) | $38 ($40 gross) | $77 ($79 gross) | $118 ($123 gross) | $236 ($245 gross) |
| Own (NV) | $38 ($40 gross) | $77 ($80 gross) | $131 ($135 gross) | $261 ($271 gross) |

#### Candidate funding sources

Candidates from `data/opportunities.json`, not income.

| Source | Type | Currency | Need | Routes | Route and gates |
| --- | --- | --- | --- | --- | --- |
| Sponsors for organizations — GitHub | donation_channel | USD | N09 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Works for an individual or through a fiscal host; organization sponsors pay up to 6% in GitHub fees. Setup is on hold until the recipient, authority and payout route are settled. |
| Personal/business donation fundraiser — GoFundMe | Donations to a verified personal/business/beneficiary recipient; no award or guaranteed net funds | not stated | N09 | Community | Conditional P2 lead for a personal or business recipient; permitted-use and AI terms unverified. |

#### Could lower cash needs if awarded

Credits, waivers, donated tools and services. Never subtracted from any total.

| Source | Type | Currency | Need | Routes | Route and gates |
| --- | --- | --- | --- | --- | --- |
| Test Lab no-cost testing allowance — Google Firebase | device_lab_free_tier | USD | N05 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Daily no-cost quota until Test Lab shuts down on 2027-09-30; the replacement requires billing. |
| Free product access for public repositories — CodeRabbit | software_access | not stated | N08 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Free review for public repositories; quotas vary. Complements, but doesn't replace, an independent review. |
| Open Source plan — Netlify | cloud_service | not stated | N02 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Free plan for qualifying noncommercial project sites; would replace GoDaddy hosting only if we migrate. |
<!-- generated:tier:bootstrap:end -->

## Light

**Pays for:** Bootstrap plus the leaderboard's planned staging and production hosting, the shared planner API, a placeholder catalog worker and storage, cloud device minutes, one #49 study run a year, one 40-hour independent review a year (security and accessibility in alternate years), host fees and, where no host does the books, bookkeeping software.

**Leaves out:** every paid role, insurance, paid legal help with formation (the own-nonprofit routes price only the state and IRS fees and an agent, with volunteers preparing the filings), meetups, education, #61 GPU work and any paid evidence licensing.

**What it means:** the public services run and can be tested and reviewed, but every operating decision and fix still depends on volunteers. The yearly independent review is the biggest single line, at about USD 3,600; the four hosting lines (leaderboard, planner API, catalog runtime and static site) come close behind at about USD 3,400 together. Usage, monitoring and restore costs beyond the leaderboard's planned components stay Unknown until it runs, and the stress case's USD 200 ceiling shows how far they could go.

Paid leaderboard hosting is not approved. The hosting lines below show what a funded tier would pay if it were; they don't commit any spending.

**Risks** (qualitative): *essential-resource dependence* is high, with one provider each for the leaderboard (DigitalOcean), the planner API (Render) and cloud devices (Google); *exit cost* is Unknown because #20 hasn't priced a migration; *overage and renewal* applies to every usage line, which doubles in stress; *ownership continuity* still rests on volunteers who would hold production credentials.

<!-- generated:tier:light:start -->
#### Cost lines

Expected scenario, whole US dollars (the JSON and the line-item CSV keep exact cents). "How it's built" shows the arithmetic, with Year 1 under lean and stress where they differ. The Routes column says which legal routes carry a line.

| Line | Need | How it's built | When | Year 1 | Year 2 | Year 3 | Ongoing/yr | Basis | Routes |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| Leaderboard hosting, staging and production | N01 | #20's four planned components = $112.70 a month; stress uses #20's $200 ceiling instead (itemized below) (Year 1: lean $1,352, stress $2,400) | Monthly from month 1 | $1,352 | $1,352 | $1,352 | $1,352 | (a) repository estimate | All |
| Leaderboard usage, monitoring, taxes and restore overlap | N01 | Not priced in the hosting plan; #20 keeps it Unknown. The USD 200 stress ceiling already includes it, so it is zero only in stress. (Year 1: lean Unknown, stress $0) | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | All |
| pickyour.ai domain renewal (two-year term) | N02 | $209.98 for a two-year term, paid in Year 2; ongoing shows $104.99 a year | Every two years; next in Year 2 month 11, if month 1 is December 2026 | $0 | $210 | $0 | $105 | (a) repository estimate | All |
| Existing GoDaddy cPanel shared hosting for the static site | N02 | $11.99 a month | Monthly from month 1 | $144 | $144 | $144 | $144 | (a) published price | All |
| CI on GitHub's standard runners in public repositories | N03 | No cash cost | No cash cost | $0 | $0 | $0 | $0 | (a) published price | All |
| Apple Developer Program membership | N04 | $99 a year | Yearly, month 1 | $99 | $99 | $99 | $99 | (a) published price | All |
| Google Play developer registration | N05 | $25 once | One time, Year 1 month 1 | $25 | $0 | $0 | $0 | (a) published price | All |
| Cloud device minutes on Developer Device Platform | N04, N05 | 300 physical min × $0.20 + 600 emulator min × $0.06 = $96 a month (itemized below) (Year 1: lean $576, stress $2,304) | Monthly from month 1 (usage) | $1,152 | $1,152 | $1,152 | $1,152 | (b) published price, assumed quantity | All |
| #49 evaluation study runs | N06 | $23.33 a study, once a year (itemized below) (Year 1: lean $12, stress $47) | Yearly, month 4 (usage) | $23 | $23 | $23 | $23 | (b) published price, assumed quantity | All |
| Migration, return or exit work | N01, N02, N04, N05, N06, N07, N09 | #20 keeps one finite migration, return or portability scope as an Unknown one-time cost. It excludes N01's recurring exports and restore overlap, which hosting already covers, and anything already in equipment estimates. | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | All |
| Independent security or accessibility review, alternating yearly | N08 | 40 h × $90.72 an hour = $3,628.80 a year | Yearly, month 10 | $3,629 | $3,629 | $3,629 | $3,629 | (b) published benchmark, assumed quantity | All |
| Bookkeeping software | N09 | $38 a month | Monthly from month 1 | $456 | $456 | $456 | $456 | (a) published price | Community, Own (OH), Own (NV) |
| Ohio nonprofit articles of incorporation | N09 | $99 once | One time, Year 1 month 1 | $99 | $0 | $0 | $0 | (a) published price | Own (OH) |
| Nevada articles and initial list | N09 | 2 items totalling $100, once (itemized below) | One time, Year 1 month 1 | $100 | $0 | $0 | $0 | (a) published price | Own (NV) |
| Nevada annual list of officers | N09 | $50 a year | Yearly, month 1, from Year 2 | $0 | $50 | $50 | $50 | (a) published price | Own (NV) |
| Nevada charitable solicitation registration | N09 | No cash cost | No cash cost | $0 | $0 | $0 | $0 | (a) published price | Own (NV) |
| Registered (statutory) agent service | N09 | $125 a year | Yearly, month 1 | $125 | $125 | $125 | $125 | (b) published price, assumed quantity | Own (OH), Own (NV) |
| Host payout and outgoing transaction costs | N09 | Paying contractors through a host carries per-payment costs that vary by method, currency and country. | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | OSC, SFC, SPI |
| Sales and use taxes on purchases | N02, N04, N05, N06, N09, N10, N11, N14, N17 | Depends on jurisdiction, vendor and any exemption; #20 keeps non-N01 taxes Unknown. N01 taxes stay inside the N01 extras line. | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | All |
| Income and self-employment tax on money received personally | N09 | Without an entity, whoever receives the money reports it. Whether a payment is a gift or taxable income, and the tax due, depend on that person's situation; #20 leaves taxes on the community route unresolved. | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | Community |
| Shared planner API and database on Render | N10 | $100 to $200 a month; expected uses the midpoint, $150 (Year 1: lean $1,200, stress $2,400) | Monthly from month 1 (range) | $1,800 | $1,800 | $1,800 | $1,800 | (a) repository estimate | All |
| Catalog pipeline worker and artifact storage | N11 | $7 + $5 = $12 a month (itemized below) | Monthly from month 1 | $144 | $144 | $144 | $144 | (b) published price, assumed quantity | All |
| Catalog release signing | N11 | The signing design (key custody, rotation, revocation) hasn't been chosen, so its cost can't be priced. | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | All |
| IRS exemption application fee (Form 1023 or 1023-EZ) (Ohio values shown) | N09 | Form 1023-EZ fee, $275; assumes the other 1023-EZ gates clear (assets and the eligibility worksheet are Unknown), and Form 1023 would cost USD 325 more | One time, Year 1 month 3 | $275 | $0 | $0 | $0 | (a) published fee; form follows receipts | Own (OH), Own (NV) |
| Annual IRS return preparation (Ohio values shown) | N09 | Form 990-N: an e-notice we file ourselves, no cost | Yearly from Year 2, month 5 | $0 | $0 | $0 | $0 | (b) published benchmark; form follows receipts | Own (OH), Own (NV) |
| Ohio Attorney General charitable registration (Ohio values shown) | N09 | Fee follows the prior year's contributions (under $5,000 $0; under $25,000 $50; under $50,000 $100; above that $200): $50 a year at this tier | Yearly from Year 2, month 5 | $0 | $50 | $50 | $50 | (b) published fee; bracket follows receipts | Own (OH) |

#### Inside the bundled lines

Each bundled line above, item by item, in the expected scenario. Usage lines show the base amount; lean halves it and stress doubles it.

| Line | Item | Unit price | Quantity | Amount |
| --- | --- | ---: | --- | ---: |
| Leaderboard hosting, staging and production | Virtual machines | $48 | 1 a month | $48 |
| Leaderboard hosting, staging and production | Managed databases | $30.30 | 1 a month | $30.30 |
| Leaderboard hosting, staging and production | Backups | $14.40 | 1 a month | $14.40 |
| Leaderboard hosting, staging and production | Data exports | $20 | 1 a month | $20 |
| Leaderboard hosting, staging and production | **Planned total a month** |  |  | **$112.70** |
| Leaderboard hosting, staging and production | Stress: #20's all-in ceiling replaces the four | $200 | 1 a month | $200 |
| Cloud device minutes on Developer Device Platform | Physical device minutes | $0.20 | 300 a month | $60 |
| Cloud device minutes on Developer Device Platform | Emulator minutes | $0.06 | 600 a month | $36 |
| Cloud device minutes on Developer Device Platform | **Total a month, before the scenario multiplier** |  |  | **$96** |
| #49 evaluation study runs | Mid rate point, one attempt: 3,000 input tokens at $2 per million + 1,500 output tokens at $10 per million | $0.021 | 288 attempts | $6.05 |
| #49 evaluation study runs | High rate point, one attempt: 3,000 input tokens at $5 per million + 1,500 output tokens at $30 per million | $0.06 | 288 attempts | $17.28 |
| #49 evaluation study runs | **Total per study, before the scenario multiplier** |  |  | **$23.33** |
| Nevada articles and initial list | Articles of incorporation | $50 | 1 | $50 |
| Nevada articles and initial list | Initial list of officers | $50 | 1 | $50 |
| Nevada articles and initial list | **Total** |  |  | **$100** |
| Catalog pipeline worker and artifact storage | Small worker, 0.5 CPU / 512 MB | $7 | 1 | $7 |
| Catalog pipeline worker and artifact storage | Object storage, 250 GiB with 1 TiB transfer | $5 | 1 | $5 |
| Catalog pipeline worker and artifact storage | **Total a month** |  |  | **$12** |

#### Year 1 by month

Expected scenario under any fiscal host (OSC, SFC or SPI; the net is the same): every line item with Year 1 cash on this route, then the totals. Blank cells are months with no payment. Cells are rounded to whole dollars; totals use exact cents. Unknown lines are listed under (c).

| Net cash, OSC | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 | M9 | M10 | M11 | M12 | Year 1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Leaderboard hosting, staging and production | $113 | $113 | $113 | $113 | $113 | $113 | $113 | $113 | $113 | $113 | $113 | $113 | $1,352 |
| Existing GoDaddy cPanel shared hosting for the static site | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $144 |
| Apple Developer Program membership | $99 |  |  |  |  |  |  |  |  |  |  |  | $99 |
| Google Play developer registration | $25 |  |  |  |  |  |  |  |  |  |  |  | $25 |
| Cloud device minutes on Developer Device Platform | $96 | $96 | $96 | $96 | $96 | $96 | $96 | $96 | $96 | $96 | $96 | $96 | $1,152 |
| #49 evaluation study runs |  |  |  | $23 |  |  |  |  |  |  |  |  | $23 |
| Independent security or accessibility review, alternating yearly |  |  |  |  |  |  |  |  |  | $3,629 |  |  | $3,629 |
| Shared planner API and database on Render | $150 | $150 | $150 | $150 | $150 | $150 | $150 | $150 | $150 | $150 | $150 | $150 | $1,800 |
| Catalog pipeline worker and artifact storage | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $144 |
| Recurring (b) | $482 | $383 | $383 | $406 | $383 | $383 | $383 | $383 | $383 | $4,011 | $383 | $383 | $8,343 |
| One-time (b) | $25 | $0 | $0 | $0 | $0 | $0 | $0 | $0 | $0 | $0 | $0 | $0 | $25 |
| **Total (b)** | $507 | $383 | $383 | $406 | $383 | $383 | $383 | $383 | $383 | $4,011 | $383 | $383 | $8,368 |
| Of which (a) | $399 | $275 | $275 | $275 | $275 | $275 | $275 | $275 | $275 | $275 | $275 | $275 | $3,420 |

#### Totals (a), (b) and (c)

Net cash under any fiscal host (OSC, SFC or SPI; the net is the same). (a) is lines with a real price or existing estimate; (b) adds planning assumptions.

| Scenario | (a) Year 1 | (b) Year 1 | of which one-time | (b) Year 2 | (b) Year 3 | (b) Ongoing/yr |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Lean | $2,820 | $7,181 | $25 | $7,366 | $7,156 | $7,261 |
| Expected | $3,420 | $8,368 | $25 | $8,553 | $8,343 | $8,448 |
| Stress | $5,068 | $11,191 | $25 | $11,376 | $11,166 | $11,271 |

**(c) Unknown, never counted as zero:** Leaderboard usage, monitoring, taxes and restore overlap; Migration, return or exit work; Host payout and outgoing transaction costs (OSC, SFC, SPI only); Sales and use taxes on purchases; Income and self-employment tax on money received personally (Community only); Catalog release signing.

#### Operating budget by category

Expected scenario under any fiscal host (OSC, SFC or SPI; the net is the same). Every line item above sits in one category. Unknown lines are counted beside their category, never added. Fees and gross depend on the host, so those rows name it: OSC or SFC (10% host fee), then SPI (5% host fee).

| Category | Year 1 | Year 2 | Year 3 | Full year | Share of full year | Unknown lines |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Professional services by the hour | $3,629 | $3,629 | $3,629 | $3,629 | 43.0% |  |
| Hosting, software and cloud services | $3,440 | $3,440 | $3,440 | $3,440 | 40.7% | 3 |
| Device testing | $1,152 | $1,152 | $1,152 | $1,152 | 13.6% |  |
| Research compute | $23 | $23 | $23 | $23 | 0.3% |  |
| Domain and developer memberships | $124 | $309 | $99 | $204 | 2.4% |  |
| Bookkeeping, payroll and payment services | Unknown | Unknown | Unknown | Unknown | — | 1 |
| Taxes | Unknown | Unknown | Unknown | Unknown | — | 1 |
| **Operating cost (net)** | **$8,368** | **$8,553** | **$8,343** | **$8,448** | 100.0% | 5 |
| Host fee, OSC or SFC (10%) | $967 | $989 | $965 | $977 |  |  |
| Card processing, OSC or SFC | $339 | $346 | $338 | $342 |  |  |
| **Funding to raise (gross), OSC or SFC** | **$9,674** | **$9,888** | **$9,646** | **$9,767** |  |  |
| Funding to raise (gross), SPI (5%) | $9,146 | $9,348 | $9,118 | $9,233 |  |  |

#### Budget by function

Expected scenario under any fiscal host (OSC, SFC or SPI; the net is the same). Each line is assigned to the function it serves, as a nonprofit's Form 990 statement of functional expenses does. The coordinator is split evenly between program work and management. These are my planning assumptions, for the team to adjust. Overhead is management and general plus fundraising. Fees and gross depend on the host, so those rows name it: OSC or SFC (10% host fee), then SPI (5% host fee).

| Function | Year 1 | Full year | Share of full year |
| --- | ---: | ---: | ---: |
| Program | $8,368 | $8,448 | 100.0% |
| Management and general | $0 | $0 | 0.0% |
| Fundraising | $0 | $0 | 0.0% |
| **Operating cost (net)** | **$8,368** | **$8,448** | 100.0% |
| Host fee and card processing, on top, OSC or SFC (10%) | $1,306 | $1,319 | 13.5% of gross |
| The same at SPI (5%), instead | $777 | $785 | 8.5% of gross |

#### Funding plan

Expected scenario, raised through OSC or SFC (10% host fee). Through SPI (5% host fee), a full year needs $9,233 instead. Small gifts pay card fees and grants arrive by bank transfer, as the gross-up assumes. At a $50 average gift, a full year takes about 17 small gifts a month. The candidates below say who might give.

| Source | Year 1 | Year 2 | Year 3 | Full year | A month, full year |
| --- | ---: | ---: | ---: | ---: | ---: |
| Small online gifts (100% of receipts) | $9,674 | $9,888 | $9,646 | $9,767 | $814 |
| Grants and large gifts | $0 | $0 | $0 | $0 | $0 |
| **Total to raise (gross), OSC or SFC** | **$9,674** | **$9,888** | **$9,646** | **$9,767** | **$814** |

#### Cash flow, Year 1

Expected scenario under any fiscal host (OSC, SFC or SPI; the net is the same). Money comes in evenly through the year, net of any host fee and of card processing; costs go out in the months the line items say. The low point is −$629 at the end of month 10, so Year 1 needs $629 in the bank at the start, before any reserve.

| Year 1 cash | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 | M9 | M10 | M11 | M12 | Year 1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Money in, after fees | $697 | $697 | $697 | $697 | $697 | $697 | $697 | $697 | $697 | $697 | $697 | $697 | $8,368 |
| Money out | $507 | $383 | $383 | $406 | $383 | $383 | $383 | $383 | $383 | $4,011 | $383 | $383 | $8,368 |
| Net for the month | $191 | $315 | $315 | $291 | $315 | $315 | $315 | $315 | $315 | −$3,314 | $315 | $315 | $0 |
| **Cash position** | **$191** | **$505** | **$820** | **$1,111** | **$1,426** | **$1,741** | **$2,055** | **$2,370** | **$2,685** | **−$629** | **−$315** | **$0** | **$0** |

#### Years 2 and 3 with raises and inflation

Expected scenario under any fiscal host (OSC, SFC or SPI; the net is the same). Wage-linked lines rise with civilian total compensation in the Employment Cost Index (3.4% over the year to September 2026); other purchases rise with all-items CPI-U (3.7% over the year to September 2026, raised by energy; the index less food and energy rose 2.6%). Stipends and government fees stay as set. Year 1 is at today's prices, Year 2 one year of growth, Year 3 two. The core plan stays in today's prices. Fees and gross depend on the host, so those rows name it: OSC or SFC (10% host fee), then SPI (5% host fee).

|  | Year 2, today's prices | Year 2, with raises and inflation | Year 3, today's prices | Year 3, with raises and inflation |
| --- | ---: | ---: | ---: | ---: |
| Paid roles and hourly services (+3.4% a year) | $3,629 | $3,752 | $3,629 | $3,880 |
| Other purchases (+3.7% a year) | $4,925 | $5,107 | $4,715 | $5,070 |
| **Operating cost (net)** | **$8,553** | **$8,859** | **$8,343** | **$8,950** |
| Funding to raise (gross), OSC or SFC | $9,888 | $10,242 | $9,646 | $10,346 |
| Funding to raise (gross), SPI (5%) | $9,348 | $9,682 | $9,118 | $9,781 |

#### Gross funding needed by route

Expected scenario. Gross is the smallest amount that still covers net cash (b) after the host fee and payment processing. It excludes Unknown lines, so it is a floor.

| Route | Net Year 1 (b) | Host fee | Processing | Gross Year 1 | Gross Year 2 | Gross Year 3 | Gross ongoing/yr | Unknown lines |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Community (before income tax) | $8,824 | $0 | $320 | **$9,144** | $9,336 | $9,119 | $9,227 | 5 |
| OSC | $8,368 | $967 | $339 | **$9,674** | $9,888 | $9,646 | $9,767 | 5 |
| SFC | $8,368 | $967 | $339 | **$9,674** | $9,888 | $9,646 | $9,767 | 5 |
| SPI | $8,368 | $457 | $320 | **$9,146** | $9,348 | $9,118 | $9,233 | 5 |
| Own (OH) | $9,323 | $0 | $338 | **$9,662** | $9,518 | $9,300 | $9,409 | 4 |
| Own (NV) | $9,324 | $0 | $338 | **$9,663** | $9,518 | $9,300 | $9,409 | 4 |

#### IRS thresholds

These bind only if we form our own nonprofit; under a host, the host files and our receipts count toward its totals.

| Route | Exemption application | Gross receipts Y1 / Y2 / Y3 | Return for Y1 | Return for Y2 | Return for Y3 | Ongoing return |
| --- | --- | --- | --- | --- | --- | --- |
| Own (OH) | Form 1023-EZ ($275) | $9,662 / $9,518 / $9,300 | 990-N | 990-N | 990-N | 990-N |
| Own (NV) | Form 1023-EZ ($275) | $9,663 / $9,518 / $9,300 | 990-N | 990-N | 990-N | 990-N |

Forms are chosen from receipts alone, so the cheaper ones are assumptions. Form 1023-EZ also needs assets of USD 250,000 or less and a clean eligibility worksheet, and Form 990-EZ needs year-end assets under USD 500,000. Assets and the worksheet are Unknown: Form 1023 would cost USD 325 more, and a full Form 990 takes longer to prepare.

If the headline route's gross were our own nonprofit's receipts, they would cross neither the 1023-EZ limit nor the Form 990 line.

#### Reserve and contingency options

Choices for the team, not adopted. Each cell shows the amount and, in brackets, the extra gross funding needed to raise it on that route. Contingency is an allowance on (b), excluding the N01 ceiling in stress. A reserve is a cash stock built once from ongoing recurring cost; it is never added to the monthly or yearly totals.

| Route | 5% contingency, Year 1 | 10% contingency, Year 1 | 3-month reserve, cash on hand | 6-month reserve, cash on hand |
| --- | ---: | ---: | ---: | ---: |
| Community (before income tax) | $441 ($457 gross) | $882 ($914 gross) | $2,226 ($2,307 gross) | $4,452 ($4,614 gross) |
| OSC | $418 ($484 gross) | $837 ($967 gross) | $2,112 ($2,442 gross) | $4,224 ($4,883 gross) |
| SFC | $418 ($484 gross) | $837 ($967 gross) | $2,112 ($2,442 gross) | $4,224 ($4,883 gross) |
| SPI | $418 ($457 gross) | $837 ($915 gross) | $2,112 ($2,308 gross) | $4,224 ($4,617 gross) |
| Own (OH) | $466 ($483 gross) | $932 ($966 gross) | $2,270 ($2,352 gross) | $4,540 ($4,704 gross) |
| Own (NV) | $466 ($483 gross) | $932 ($966 gross) | $2,270 ($2,352 gross) | $4,540 ($4,704 gross) |

#### Candidate funding sources

Candidates from `data/opportunities.json`, not income.

| Source | Type | Currency | Need | Routes | Route and gates |
| --- | --- | --- | --- | --- | --- |
| Sponsors for organizations — GitHub | donation_channel | USD | N09 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Works for an individual or through a fiscal host; organization sponsors pay up to 6% in GitHub fees. Setup is on hold until the recipient, authority and payout route are settled. |
| Personal/business donation fundraiser — GoFundMe | Donations to a verified personal/business/beneficiary recipient; no award or guaranteed net funds | not stated | N09 | Community | Conditional P2 lead for a personal or business recipient; permitted-use and AI terms unverified. |
| Secure Open Source Fund — GitHub | cash_grant_and_security_support | USD | N08 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | USD 10,000 per project in tranches to invited maintainers; maintainer and project fit unverified. Fits the review lines. |
| CodeSupply — NLnet | cash_grant | EUR | N06, N08 | Community, Own (OH), Own (NV) | EUR range; individuals or organizations may apply. The second call is open until 2027-01-03 at 12:00 CET (register date, checked 2026-12-14); scope, European-dimension and conflict rules unverified. |

#### Could lower cash needs if awarded

Credits, waivers, donated tools and services. Never subtracted from any total.

| Source | Type | Currency | Need | Routes | Route and gates |
| --- | --- | --- | --- | --- | --- |
| Test Lab no-cost testing allowance — Google Firebase | device_lab_free_tier | USD | N05 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Daily no-cost quota until Test Lab shuts down on 2027-09-30; the replacement requires billing. |
| Free product access for public repositories — CodeRabbit | software_access | not stated | N08 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Free review for public repositories; quotas vary. Complements, but doesn't replace, an independent review. |
| Open Source plan — Netlify | cloud_service | not stated | N02 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Free plan for qualifying noncommercial project sites; would replace GoDaddy hosting only if we migrate. |
| Project Alexandria (formerly OSS Sponsorship) — Cloudflare | cloud_credit | not stated | N02, N11 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Discretionary yearly credits (Workers, Pages, R2); applicant, rights and account authority unverified. |
| Cloud Credits for Open Source — AWS | cloud_credit | not stated | N01, N10, N11 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Discretionary credits; amount and term unknown. Using them would mean moving hosting off the current providers. |
| Fast Forward — Fastly | cloud_service | not stated | N01, N02 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Free or discounted delivery services for selected projects; only for an evidenced content-delivery gap. |
| Researcher Access Program — OpenAI | api_credit | not stated | N06 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Up to USD 1,000 in one-year API credits for a qualifying study; applicant and study gates open. |
| External Researcher Access Program — Anthropic | api_credit | not stated | N06 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Typically about USD 1,000 in API credit; investigator, scope and terms gates open. |
| Public free-plan inference allowance — Groq | api_free_tier | not stated | N06 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Free-plan rate limits for open-weight models; publication of comparison results deferred. |
| Sponsored security review facilitation — OSTIF | security_service | not stated | N08 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Facilitated security engagements, case by case; funding not guaranteed. |
<!-- generated:tier:light:end -->

## Moderate

**Pays for:** Light plus a 20-hour-a-week program coordinator, four contributor stipends a year, formation (our own nonprofit or a full sponsor), insurance on the own-nonprofit routes, bookkeeping hours and annual returns where a host doesn't do them, a six-person yearly meetup with a T-shirt for each person, one education pilot with live captioning, quarterly #49 runs, one #61 GPU campaign and a legal review of the host agreement.

**Leaves out:** paid maintainers, fundraising staff, a device lab, a second yearly review and every charter role except the coordinator.

**What it means:** the project gets one accountable paid person and a legal home that can take charitable gifts: a 501(c)(3) sponsor (SPI, or SFC once eligible) or our own nonprofit, which most grants and many donors need. OSC is a 501(c)(6) host: gifts through it aren't charitable deductions, and candidates that need a charitable recipient, such as Benevity's workplace giving, can't route money through it. Receipts pass USD 50,000, so the own-nonprofit routes need the full Form 1023 and a Form 990-EZ each year.

**Risks** (qualitative): *cash concentration* — one grant would likely be most of the money; *restricted-fund exposure* — research and education grants are usually restricted, while hosting and the coordinator need unrestricted money; *ownership continuity* — the coordinator becomes the single paid point of failure; *sponsor influence* — any vendor credit must stay away from ranking and editorial decisions under the vendor-neutrality policy.

<!-- generated:tier:moderate:start -->
#### Cost lines

Expected scenario, whole US dollars (the JSON and the line-item CSV keep exact cents). "How it's built" shows the arithmetic, with Year 1 under lean and stress where they differ. The Routes column says which legal routes carry a line.

| Line | Need | How it's built | When | Year 1 | Year 2 | Year 3 | Ongoing/yr | Basis | Routes |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| Leaderboard hosting, staging and production | N01 | #20's four planned components = $112.70 a month; stress uses #20's $200 ceiling instead (itemized below) (Year 1: lean $1,352, stress $2,400) | Monthly from month 1 | $1,352 | $1,352 | $1,352 | $1,352 | (a) repository estimate | All |
| Leaderboard usage, monitoring, taxes and restore overlap | N01 | Not priced in the hosting plan; #20 keeps it Unknown. The USD 200 stress ceiling already includes it, so it is zero only in stress. (Year 1: lean Unknown, stress $0) | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | All |
| pickyour.ai domain renewal (two-year term) | N02 | $209.98 for a two-year term, paid in Year 2; ongoing shows $104.99 a year | Every two years; next in Year 2 month 11, if month 1 is December 2026 | $0 | $210 | $0 | $105 | (a) repository estimate | All |
| Existing GoDaddy cPanel shared hosting for the static site | N02 | $11.99 a month | Monthly from month 1 | $144 | $144 | $144 | $144 | (a) published price | All |
| CI on GitHub's standard runners in public repositories | N03 | No cash cost | No cash cost | $0 | $0 | $0 | $0 | (a) published price | All |
| Apple Developer Program membership | N04 | $99 a year | Yearly, month 1 | $99 | $99 | $99 | $99 | (a) published price | All |
| Google Play developer registration | N05 | $25 once | One time, Year 1 month 1 | $25 | $0 | $0 | $0 | (a) published price | All |
| Cloud device minutes on Developer Device Platform | N04, N05 | 300 physical min × $0.20 + 600 emulator min × $0.06 = $96 a month (itemized below) (Year 1: lean $576, stress $2,304) | Monthly from month 1 (usage) | $1,152 | $1,152 | $1,152 | $1,152 | (b) published price, assumed quantity | All |
| #49 evaluation study runs | N06 | $23.33 a study; 4 a year = $93.32 (itemized below) (Year 1: lean $47, stress $187) | 4 times a year, months 3, 6, 9 and 12 (usage) | $93 | $93 | $93 | $93 | (b) published price, assumed quantity | All |
| #61 empirical GPU measurement campaigns | N06 | $59.93 a campaign, once a year (itemized below) (Year 1: lean $30, stress $120) | Yearly, month 8 (usage) | $60 | $60 | $60 | $60 | (b) published price, assumed quantity | All |
| Migration, return or exit work | N01, N02, N04, N05, N06, N07, N09 | #20 keeps one finite migration, return or portability scope as an Unknown one-time cost. It excludes N01's recurring exports and restore overlap, which hosting already covers, and anything already in equipment estimates. | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | All |
| Paid source or evidence licensing | N07 | No paid source has been admitted, so there is nothing to price; #20 keeps it Unknown. | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | All |
| Independent security or accessibility review, alternating yearly | N08 | 40 h × $90.72 an hour = $3,628.80 a year | Yearly, month 10 | $3,629 | $3,629 | $3,629 | $3,629 | (b) published benchmark, assumed quantity | All |
| Bookkeeping software | N09 | $38 a month | Monthly from month 1 | $456 | $456 | $456 | $456 | (a) published price | Community, Own (OH), Own (NV) |
| Bookkeeping hours | N09 | 4 h × $30.47 an hour = $121.88 a month | Monthly from month 1 | $1,463 | $1,463 | $1,463 | $1,463 | (b) published benchmark, assumed quantity | Community, Own (OH), Own (NV) |
| Payroll service for our own employees | N09 | $49 a month + $6 for each paid person that month; at 1 person, $55 a month | Monthly while paid roles are active | $550 | $660 | $660 | $660 | (b) published price, assumed quantity | Own (OH), Own (NV) |
| Contractor payment service without a host | N09 | $35 a month + $6 for each paid person that month; at 1 person, $41 a month | Monthly while paid roles are active | $410 | $492 | $492 | $492 | (b) published price, assumed quantity | Community |
| Ohio nonprofit articles of incorporation | N09 | $99 once | One time, Year 1 month 1 | $99 | $0 | $0 | $0 | (a) published price | Own (OH) |
| Nevada articles and initial list | N09 | 2 items totalling $100, once (itemized below) | One time, Year 1 month 1 | $100 | $0 | $0 | $0 | (a) published price | Own (NV) |
| Nevada annual list of officers | N09 | $50 a year | Yearly, month 1, from Year 2 | $0 | $50 | $50 | $50 | (a) published price | Own (NV) |
| Nevada charitable solicitation registration | N09 | No cash cost | No cash cost | $0 | $0 | $0 | $0 | (a) published price | Own (NV) |
| Registered (statutory) agent service | N09 | $125 a year | Yearly, month 1 | $125 | $125 | $125 | $125 | (b) published price, assumed quantity | Own (OH), Own (NV) |
| Legal review of articles, bylaws, policies and the exemption application | N09 | 10 h × $112.12 an hour = $1,121.20, once | One time, Year 1 month 1 | $1,121 | $0 | $0 | $0 | (b) published benchmark, assumed quantity | Own (OH), Own (NV) |
| Legal review of the host or sponsor agreement | N09 | 4 h × $112.12 an hour = $448.48, once | One time, Year 1 month 1 | $448 | $0 | $0 | $0 | (b) published benchmark, assumed quantity | OSC, SFC, SPI |
| General liability insurance | N09, N13 | $500 a year | Yearly, month 1 | $500 | $500 | $500 | $500 | (b) published benchmark | Own (OH), Own (NV) |
| Directors and officers (D&O) insurance | N09 | $801 a year | Yearly, month 1 | $801 | $801 | $801 | $801 | (b) published benchmark | Own (OH), Own (NV) |
| Insurance for project activities and events without our own entity | N09, N13 | Whether a host's policy covers our activities and meetups, or what a personal or event policy would cost, is unconfirmed. | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | Community, OSC, SFC, SPI |
| Host payout and outgoing transaction costs | N09 | Paying contractors through a host carries per-payment costs that vary by method, currency and country. | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | OSC, SFC, SPI |
| Sales and use taxes on purchases | N02, N04, N05, N06, N09, N10, N11, N14, N17 | Depends on jurisdiction, vendor and any exemption; #20 keeps non-N01 taxes Unknown. N01 taxes stay inside the N01 extras line. | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | All |
| Income and self-employment tax on money received personally | N09 | Without an entity, whoever receives the money reports it. Whether a payment is a gift or taxable income, and the tax due, depend on that person's situation; #20 leaves taxes on the community route unresolved. | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | Community |
| Shared planner API and database on Render | N10 | $100 to $200 a month; expected uses the midpoint, $150 (Year 1: lean $1,200, stress $2,400) | Monthly from month 1 (range) | $1,800 | $1,800 | $1,800 | $1,800 | (a) repository estimate | All |
| Catalog pipeline worker and artifact storage | N11 | $7 + $5 = $12 a month (itemized below) | Monthly from month 1 | $144 | $144 | $144 | $144 | (b) published price, assumed quantity | All |
| Catalog release signing | N11 | The signing design (key custody, rotation, revocation) hasn't been chosen, so its cost can't be priced. | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | All |
| Education pilot preparation and delivery | N12 | 40 h × $46.56 an hour = $1,862.40 a year | Yearly, month 9 | $1,862 | $1,862 | $1,862 | $1,862 | (b) published benchmark, assumed quantity | All |
| Live captioning (CART) for education sessions | N12, N08 | 8 × $136 = $1,088 a year | Yearly, month 9 | $1,088 | $1,088 | $1,088 | $1,088 | (b) published price, assumed quantity | All |
| Yearly in-person meetup | N13 | 6 attendees × $549 airfare = $3,294, plus group costs of $3,258 to $4,920 (expected uses the midpoint, $4,089) = $7,383 (itemized below) (Year 1: lean $6,552, stress $8,214) | Yearly, month 12 (range) | $7,383 | $7,383 | $7,383 | $7,383 | (b) published benchmark, assumed quantity | All |
| Project T-shirts, one per meetup attendee | N14 | 6 × $11.65 = $69.90 a year | Yearly, month 11 | $70 | $70 | $70 | $70 | (b) published price, assumed quantity | All |
| Communications kit beyond apparel | N14 | The kit's contents live in .github #35, which this session couldn't read. | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | All |
| Program coordinator (charter role) | N09, N15 | 1 × 20 h a week × 52 weeks ÷ 12 months × $61.52 an hour = $5,331.73 a month | Monthly from month 3 | $53,317 | $63,981 | $63,981 | $63,981 | (b) published benchmark, assumed quantity | All |
| Contributor stipends | N15 | 4 × $3,000 = $12,000 a year, paid 45% in month 7 and 55% in month 9 | Yearly, months 7 and 9 | $12,000 | $12,000 | $12,000 | $12,000 | (b) published benchmark, assumed quantity | All |
| IRS exemption application fee (Form 1023 or 1023-EZ) (Ohio values shown) | N09 | Form 1023 fee, $600; the cheaper 1023-EZ needs receipts at or under USD 50,000 in each year | One time, Year 1 month 3 | $600 | $0 | $0 | $0 | (a) published fee; form follows receipts | Own (OH), Own (NV) |
| Annual IRS return preparation (Ohio values shown) | N09 | Form 990-EZ: 8 h × $58.76 an hour = $470.08 a year (990-EZ also needs year-end assets under USD 500,000, which are Unknown; Form 990 would take 20 h) | Yearly from Year 2, month 5 | $0 | $470 | $470 | $470 | (b) published benchmark; form follows receipts | Own (OH), Own (NV) |
| Ohio Attorney General charitable registration (Ohio values shown) | N09 | Fee follows the prior year's contributions (under $5,000 $0; under $25,000 $50; under $50,000 $100; above that $200): $200 a year at this tier | Yearly from Year 2, month 5 | $0 | $200 | $200 | $200 | (b) published fee; bracket follows receipts | Own (OH) |

#### Inside the bundled lines

Each bundled line above, item by item, in the expected scenario. Usage lines show the base amount; lean halves it and stress doubles it.

| Line | Item | Unit price | Quantity | Amount |
| --- | --- | ---: | --- | ---: |
| Leaderboard hosting, staging and production | Virtual machines | $48 | 1 a month | $48 |
| Leaderboard hosting, staging and production | Managed databases | $30.30 | 1 a month | $30.30 |
| Leaderboard hosting, staging and production | Backups | $14.40 | 1 a month | $14.40 |
| Leaderboard hosting, staging and production | Data exports | $20 | 1 a month | $20 |
| Leaderboard hosting, staging and production | **Planned total a month** |  |  | **$112.70** |
| Leaderboard hosting, staging and production | Stress: #20's all-in ceiling replaces the four | $200 | 1 a month | $200 |
| Cloud device minutes on Developer Device Platform | Physical device minutes | $0.20 | 300 a month | $60 |
| Cloud device minutes on Developer Device Platform | Emulator minutes | $0.06 | 600 a month | $36 |
| Cloud device minutes on Developer Device Platform | **Total a month, before the scenario multiplier** |  |  | **$96** |
| #49 evaluation study runs | Mid rate point, one attempt: 3,000 input tokens at $2 per million + 1,500 output tokens at $10 per million | $0.021 | 288 attempts | $6.05 |
| #49 evaluation study runs | High rate point, one attempt: 3,000 input tokens at $5 per million + 1,500 output tokens at $30 per million | $0.06 | 288 attempts | $17.28 |
| #49 evaluation study runs | **Total per study, before the scenario multiplier** |  |  | **$23.33** |
| #61 empirical GPU measurement campaigns | A100-80GB GPU hours: Four named OLMoE-1B-7B MoE cases (M1-M4) and the 8,192-position boundary case: five single-GPU cells named in #61, three runs each at one modeled GPU-hour per run | $2.09 | 15 h | $31.35 |
| #61 empirical GPU measurement campaigns | A100-80GB GPU hours: Multi-GPU G1 cell named in #61: three runs at two modeled GPU-hours per run (two GPUs assumed) | $2.09 | 6 h | $12.54 |
| #61 empirical GPU measurement campaigns | A100-80GB GPU hours: Planning allowance for two assumed single-GPU cases, not cells specified by #61: three runs each at one modeled GPU-hour per run | $2.09 | 6 h | $12.54 |
| #61 empirical GPU measurement campaigns | Storage, per GB-month | $0.07 | 50 GB × 1 month | $3.50 |
| #61 empirical GPU measurement campaigns | **Total per campaign, before the scenario multiplier** |  |  | **$59.93** |
| Nevada articles and initial list | Articles of incorporation | $50 | 1 | $50 |
| Nevada articles and initial list | Initial list of officers | $50 | 1 | $50 |
| Nevada articles and initial list | **Total** |  |  | **$100** |
| Catalog pipeline worker and artifact storage | Small worker, 0.5 CPU / 512 MB | $7 | 1 | $7 |
| Catalog pipeline worker and artifact storage | Object storage, 250 GiB with 1 TiB transfer | $5 | 1 | $5 |
| Catalog pipeline worker and artifact storage | **Total a month** |  |  | **$12** |
| Yearly in-person meetup | Round-trip airfare, average fare | $549 | 6 attendees | $3,294 |
| Yearly in-person meetup | Lodging and meals: GSA FY2027 standard per diem for three nights (low) to a planning scenario of four nights at the top GSA meals rate (high), not a confirmed cost ($3,258 to $4,920; expected uses the midpoint, $4,089) | $4,089 | 1 group | $4,089 |
| Yearly in-person meetup | **Total per meetup** |  |  | **$7,383** |

#### Year 1 by month

Expected scenario under a 501(c)(3) fiscal sponsor (SPI, or SFC once eligible; the net is the same): every line item with Year 1 cash on this route, then the totals. Blank cells are months with no payment. Cells are rounded to whole dollars; totals use exact cents. Unknown lines are listed under (c).

| Net cash, SPI | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 | M9 | M10 | M11 | M12 | Year 1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Leaderboard hosting, staging and production | $113 | $113 | $113 | $113 | $113 | $113 | $113 | $113 | $113 | $113 | $113 | $113 | $1,352 |
| Existing GoDaddy cPanel shared hosting for the static site | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $144 |
| Apple Developer Program membership | $99 |  |  |  |  |  |  |  |  |  |  |  | $99 |
| Google Play developer registration | $25 |  |  |  |  |  |  |  |  |  |  |  | $25 |
| Cloud device minutes on Developer Device Platform | $96 | $96 | $96 | $96 | $96 | $96 | $96 | $96 | $96 | $96 | $96 | $96 | $1,152 |
| #49 evaluation study runs |  |  | $23 |  |  | $23 |  |  | $23 |  |  | $23 | $93 |
| #61 empirical GPU measurement campaigns |  |  |  |  |  |  |  | $60 |  |  |  |  | $60 |
| Independent security or accessibility review, alternating yearly |  |  |  |  |  |  |  |  |  | $3,629 |  |  | $3,629 |
| Legal review of the host or sponsor agreement | $448 |  |  |  |  |  |  |  |  |  |  |  | $448 |
| Shared planner API and database on Render | $150 | $150 | $150 | $150 | $150 | $150 | $150 | $150 | $150 | $150 | $150 | $150 | $1,800 |
| Catalog pipeline worker and artifact storage | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $144 |
| Education pilot preparation and delivery |  |  |  |  |  |  |  |  | $1,862 |  |  |  | $1,862 |
| Live captioning (CART) for education sessions |  |  |  |  |  |  |  |  | $1,088 |  |  |  | $1,088 |
| Yearly in-person meetup |  |  |  |  |  |  |  |  |  |  |  | $7,383 | $7,383 |
| Project T-shirts, one per meetup attendee |  |  |  |  |  |  |  |  |  |  | $70 |  | $70 |
| Program coordinator (charter role) |  |  | $5,332 | $5,332 | $5,332 | $5,332 | $5,332 | $5,332 | $5,332 | $5,332 | $5,332 | $5,332 | $53,317 |
| Contributor stipends |  |  |  |  |  |  | $5,400 |  | $6,600 |  |  |  | $12,000 |
| Recurring (b) | $482 | $383 | $5,738 | $5,714 | $5,714 | $5,738 | $11,114 | $5,774 | $15,288 | $9,343 | $5,784 | $13,121 | $84,194 |
| One-time (b) | $473 | $0 | $0 | $0 | $0 | $0 | $0 | $0 | $0 | $0 | $0 | $0 | $473 |
| **Total (b)** | $955 | $383 | $5,738 | $5,714 | $5,714 | $5,738 | $11,114 | $5,774 | $15,288 | $9,343 | $5,784 | $13,121 | $84,667 |
| Of which (a) | $399 | $275 | $275 | $275 | $275 | $275 | $275 | $275 | $275 | $275 | $275 | $275 | $3,420 |

#### Totals (a), (b) and (c)

Net cash under a 501(c)(3) fiscal sponsor (SPI, or SFC once eligible; the net is the same). (a) is lines with a real price or existing estimate; (b) adds planning assumptions.

| Scenario | (a) Year 1 | (b) Year 1 | of which one-time | (b) Year 2 | (b) Year 3 | (b) Ongoing/yr |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Lean | $2,820 | $82,584 | $473 | $92,984 | $92,774 | $92,879 |
| Expected | $3,420 | $84,667 | $473 | $95,067 | $94,857 | $94,962 |
| Stress | $5,068 | $88,451 | $473 | $98,851 | $98,641 | $98,746 |

**(c) Unknown, never counted as zero:** Leaderboard usage, monitoring, taxes and restore overlap; Migration, return or exit work; Paid source or evidence licensing; Insurance for project activities and events without our own entity (Community, OSC, SFC, SPI only); Host payout and outgoing transaction costs (OSC, SFC, SPI only); Sales and use taxes on purchases; Income and self-employment tax on money received personally (Community only); Catalog release signing; Communications kit beyond apparel.

#### Operating budget by category

Expected scenario under a 501(c)(3) fiscal sponsor (SPI, or SFC once eligible; the net is the same). Every line item above sits in one category. Unknown lines are counted beside their category, never added. Fees and gross depend on the host, so those rows name it: SPI (5% host fee), then SFC (10% host fee).

| Category | Year 1 | Year 2 | Year 3 | Full year | Share of full year | Unknown lines |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Paid roles | $53,317 | $63,981 | $63,981 | $63,981 | 67.4% |  |
| Contributor stipends | $12,000 | $12,000 | $12,000 | $12,000 | 12.6% |  |
| Professional services by the hour | $7,028 | $6,579 | $6,579 | $6,579 | 6.9% |  |
| Hosting, software and cloud services | $3,440 | $3,440 | $3,440 | $3,440 | 3.6% | 3 |
| Device testing | $1,152 | $1,152 | $1,152 | $1,152 | 1.2% |  |
| Research compute | $153 | $153 | $153 | $153 | 0.2% |  |
| Domain and developer memberships | $124 | $309 | $99 | $204 | 0.2% |  |
| Meetups and travel | $7,383 | $7,383 | $7,383 | $7,383 | 7.8% |  |
| Communications and apparel | $70 | $70 | $70 | $70 | 0.1% | 1 |
| Insurance | Unknown | Unknown | Unknown | Unknown | — | 1 |
| Bookkeeping, payroll and payment services | Unknown | Unknown | Unknown | Unknown | — | 1 |
| Data and evidence licensing | Unknown | Unknown | Unknown | Unknown | — | 1 |
| Taxes | Unknown | Unknown | Unknown | Unknown | — | 1 |
| **Operating cost (net)** | **$84,667** | **$95,067** | **$94,857** | **$94,962** | 100.0% | 8 |
| Host fee, SPI (5%) | $4,540 | $5,097 | $5,086 | $5,092 |  |  |
| Card processing, SPI | $1,589 | $1,784 | $1,780 | $1,782 |  |  |
| **Funding to raise (gross), SPI** | **$90,796** | **$101,949** | **$101,724** | **$101,836** |  |  |
| Funding to raise (gross), SFC (10%) | $95,940 | $107,725 | $107,487 | $107,606 |  |  |

#### Budget by function

Expected scenario under a 501(c)(3) fiscal sponsor (SPI, or SFC once eligible; the net is the same). Each line is assigned to the function it serves, as a nonprofit's Form 990 statement of functional expenses does. The coordinator is split evenly between program work and management. These are my planning assumptions, for the team to adjust. Overhead is management and general plus fundraising. Fees and gross depend on the host, so those rows name it: SPI (5% host fee), then SFC (10% host fee).

| Function | Year 1 | Full year | Share of full year |
| --- | ---: | ---: | ---: |
| Program | $57,560 | $62,972 | 66.3% |
| Management and general | $27,107 | $31,990 | 33.7% |
| Fundraising | $0 | $0 | 0.0% |
| **Operating cost (net)** | **$84,667** | **$94,962** | 100.0% |
| Host fee and card processing, on top, SPI (5%) | $6,129 | $6,874 | 6.8% of gross |
| The same at SFC (10%), instead | $11,273 | $12,644 | 11.8% of gross |

#### Funding plan

Expected scenario, raised through SPI (5% host fee). Through SFC (10% host fee), a full year needs $107,606 instead. Small gifts pay card fees and grants arrive by bank transfer, as the gross-up assumes. At a $50 average gift, a full year takes about 85 small gifts a month. The candidates below say who might give.

| Source | Year 1 | Year 2 | Year 3 | Full year | A month, full year |
| --- | ---: | ---: | ---: | ---: | ---: |
| Small online gifts (50% of receipts) | $45,398 | $50,974 | $50,862 | $50,918 | $4,243 |
| Grants and large gifts | $45,398 | $50,974 | $50,862 | $50,918 | $4,243 |
| **Total to raise (gross), SPI** | **$90,796** | **$101,949** | **$101,724** | **$101,836** | **$8,486** |

#### Cash flow, Year 1

Expected scenario under a 501(c)(3) fiscal sponsor (SPI, or SFC once eligible; the net is the same). Money comes in evenly through the year, net of any host fee and of card processing; costs go out in the months the line items say. Cash never goes below zero, so Year 1 needs no starting cash before any reserve.

| Year 1 cash | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 | M9 | M10 | M11 | M12 | Year 1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Money in, after fees | $7,056 | $7,056 | $7,056 | $7,056 | $7,056 | $7,056 | $7,056 | $7,056 | $7,056 | $7,056 | $7,056 | $7,056 | $84,667 |
| Money out | $955 | $383 | $5,738 | $5,714 | $5,714 | $5,738 | $11,114 | $5,774 | $15,288 | $9,343 | $5,784 | $13,121 | $84,667 |
| Net for the month | $6,100 | $6,673 | $1,318 | $1,341 | $1,341 | $1,318 | −$4,059 | $1,281 | −$8,233 | −$2,288 | $1,271 | −$6,065 | $0 |
| **Cash position** | **$6,100** | **$12,773** | **$14,091** | **$15,432** | **$16,774** | **$18,092** | **$14,033** | **$15,314** | **$7,081** | **$4,794** | **$6,065** | **$0** | **$0** |

#### Years 2 and 3 with raises and inflation

Expected scenario under a 501(c)(3) fiscal sponsor (SPI, or SFC once eligible; the net is the same). Wage-linked lines rise with civilian total compensation in the Employment Cost Index (3.4% over the year to September 2026); other purchases rise with all-items CPI-U (3.7% over the year to September 2026, raised by energy; the index less food and energy rose 2.6%). Stipends and government fees stay as set. Year 1 is at today's prices, Year 2 one year of growth, Year 3 two. The core plan stays in today's prices. Fees and gross depend on the host, so those rows name it: SPI (5% host fee), then SFC (10% host fee).

|  | Year 2, today's prices | Year 2, with raises and inflation | Year 3, today's prices | Year 3, with raises and inflation |
| --- | ---: | ---: | ---: | ---: |
| Paid roles and hourly services (+3.4% a year) | $70,560 | $72,959 | $70,560 | $75,440 |
| Other purchases (+3.7% a year) | $12,507 | $12,970 | $12,297 | $13,224 |
| Stipends and government fees (unchanged) | $12,000 | $12,000 | $12,000 | $12,000 |
| **Operating cost (net)** | **$95,067** | **$97,929** | **$94,857** | **$100,664** |
| Funding to raise (gross), SPI | $101,949 | $105,018 | $101,724 | $107,951 |
| Funding to raise (gross), SFC (10%) | $107,725 | $110,968 | $107,487 | $114,067 |

#### Gross funding needed by route

Expected scenario. Gross is the smallest amount that still covers net cash (b) after the host fee and payment processing. It excludes Unknown lines, so it is a floor.

| Route | Net Year 1 (b) | Host fee | Processing | Gross Year 1 | Gross Year 2 | Gross Year 3 | Gross ongoing/yr | Unknown lines |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Community (before income tax) | $86,547 | $0 | $1,542 | **$88,089** | $99,214 | $99,000 | $99,107 | 8 |
| OSC | $84,667 | $9,594 | $1,679 | **$95,940** | $107,725 | $107,487 | $107,606 | 8 |
| SFC | $84,667 | $9,594 | $1,679 | **$95,940** | $107,725 | $107,487 | $107,606 | 8 |
| SPI | $84,667 | $4,540 | $1,589 | **$90,796** | $101,949 | $101,724 | $101,836 | 8 |
| Own (OH) | $89,934 | $0 | $1,602 | **$91,536** | $101,519 | $101,305 | $101,412 | 6 |
| Own (NV) | $89,935 | $0 | $1,602 | **$91,537** | $101,366 | $101,152 | $101,259 | 6 |

#### IRS thresholds

These bind only if we form our own nonprofit; under a host, the host files and our receipts count toward its totals.

| Route | Exemption application | Gross receipts Y1 / Y2 / Y3 | Return for Y1 | Return for Y2 | Return for Y3 | Ongoing return |
| --- | --- | --- | --- | --- | --- | --- |
| Own (OH) | Form 1023 ($600) | $91,536 / $101,519 / $101,305 | 990-EZ | 990-EZ | 990-EZ | 990-EZ |
| Own (NV) | Form 1023 ($600) | $91,537 / $101,366 / $101,152 | 990-EZ | 990-EZ | 990-EZ | 990-EZ |

Forms are chosen from receipts alone, so the cheaper ones are assumptions. Form 1023-EZ also needs assets of USD 250,000 or less and a clean eligibility worksheet, and Form 990-EZ needs year-end assets under USD 500,000. Assets and the worksheet are Unknown: Form 1023 would cost USD 325 more, and a full Form 990 takes longer to prepare.

If the headline route's gross were our own nonprofit's receipts, they would cross the Form 1023-EZ USD 50,000 receipts limit.

#### Paid roles

Roles only: every role is unfilled, with no names and no commitments. The loaded rate is the BLS median wage times the BLS employer-cost ratio for the schedule.

| Role | Need | Hours | FTE | Median wage (BLS, May 2025) | Cost ratio | Loaded rate | Year 1 | Ongoing/yr |
| --- | --- | --- | ---: | --- | --- | ---: | ---: | ---: |
| Program coordinator (charter role) | N09, N15 | 1 × 20 h/week from month 3 | 0.50 | Project Management Specialists (13-1082): $49.19 | part-time | $61.52 | $53,317 | $63,981 |
| Contributor stipends | N15 | 4 stipends a year |  | GSoC medium base $3,000 | not wages | fixed amount | $12,000 | $12,000 |
| **Total** |  |  | **0.50** |  |  |  | **$65,317** | **$75,981** |

#### Reserve and contingency options

Choices for the team, not adopted. Each cell shows the amount and, in brackets, the extra gross funding needed to raise it on that route. Contingency is an allowance on (b), excluding the N01 ceiling in stress. A reserve is a cash stock built once from ongoing recurring cost; it is never added to the monthly or yearly totals.

| Route | 5% contingency, Year 1 | 10% contingency, Year 1 | 3-month reserve, cash on hand | 6-month reserve, cash on hand |
| --- | ---: | ---: | ---: | ---: |
| Community (before income tax) | $4,327 ($4,404 gross) | $8,655 ($8,809 gross) | $24,343 ($24,777 gross) | $48,686 ($49,554 gross) |
| OSC | $4,233 ($4,797 gross) | $8,467 ($9,594 gross) | $23,741 ($26,902 gross) | $47,481 ($53,803 gross) |
| SFC | $4,233 ($4,797 gross) | $8,467 ($9,594 gross) | $23,741 ($26,902 gross) | $47,481 ($53,803 gross) |
| SPI | $4,233 ($4,540 gross) | $8,467 ($9,080 gross) | $23,741 ($25,459 gross) | $47,481 ($50,918 gross) |
| Own (OH) | $4,497 ($4,577 gross) | $8,993 ($9,154 gross) | $24,909 ($25,353 gross) | $49,819 ($50,706 gross) |
| Own (NV) | $4,497 ($4,577 gross) | $8,993 ($9,154 gross) | $24,872 ($25,315 gross) | $49,744 ($50,630 gross) |

#### Candidate funding sources

Candidates from `data/opportunities.json`, not income.

| Source | Type | Currency | Need | Routes | Route and gates |
| --- | --- | --- | --- | --- | --- |
| Sponsors for organizations — GitHub | donation_channel | USD | N09 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Works for an individual or through a fiscal host; organization sponsors pay up to 6% in GitHub fees. Setup is on hold until the recipient, authority and payout route are settled. |
| Secure Open Source Fund — GitHub | cash_grant_and_security_support | USD | N08 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | USD 10,000 per project in tranches to invited maintainers; maintainer and project fit unverified. Fits the review lines. |
| CodeSupply — NLnet | cash_grant | EUR | N06, N08 | Community, Own (OH), Own (NV) | EUR range; individuals or organizations may apply. The second call is open until 2027-01-03 at 12:00 CET (register date, checked 2026-12-14); scope, European-dimension and conflict rules unverified. |
| PESOSE (NSF 26-506) — National Science Foundation | cash_grant | not stated | N06, N15 | Own (OH), Own (NV) | Deadline 2027-03-02, 17:00 in the submitting organization's time zone. Needs an eligible institution or our own recognized nonprofit; an informal applicant is ineligible. |
| Open Source in Science — Alfred P. Sloan Foundation | cash_grant | not stated | N06, N15 | SFC, SPI, Own (OH), Own (NV) | Discretionary, letter-of-inquiry route; amount, currency and applicant terms not established. |
| New Media — Alfred P. Sloan Foundation | cash_grant | USD | N12 | SFC, SPI, Own (OH), Own (NV) | Restricted public-engagement grant; the form asks about a fiscal agent. Grantee and scope unverified. |
| Causes Portal / workplace giving channel — Benevity | workplace_giving_channel | not stated | N09 | SFC, SPI, Own (OH), Own (NV) | Workplace giving; needs a registered charitable recipient. Applicant validation unknown. |
| Certified nonprofit donation fundraiser — GoFundMe | Donations administered through the actual certified nonprofit/partner route; no PYA charitable or fund entitlement established | not stated | N09, N13 | SFC, SPI, Own (OH), Own (NV) | Needs a recognized nonprofit or host as beneficiary; certification and agreement unverified. |

#### Could lower cash needs if awarded

Credits, waivers, donated tools and services. Never subtracted from any total.

| Source | Type | Currency | Need | Routes | Route and gates |
| --- | --- | --- | --- | --- | --- |
| Free product access for public repositories — CodeRabbit | software_access | not stated | N08 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Free review for public repositories; quotas vary. Complements, but doesn't replace, an independent review. |
| Open Source plan — Netlify | cloud_service | not stated | N02 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Free plan for qualifying noncommercial project sites; would replace GoDaddy hosting only if we migrate. |
| Project Alexandria (formerly OSS Sponsorship) — Cloudflare | cloud_credit | not stated | N02, N11 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Discretionary yearly credits (Workers, Pages, R2); applicant, rights and account authority unverified. |
| Cloud Credits for Open Source — AWS | cloud_credit | not stated | N01, N10, N11 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Discretionary credits; amount and term unknown. Using them would mean moving hosting off the current providers. |
| Fast Forward — Fastly | cloud_service | not stated | N01, N02 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Free or discounted delivery services for selected projects; only for an evidenced content-delivery gap. |
| Researcher Access Program — OpenAI | api_credit | not stated | N06 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Up to USD 1,000 in one-year API credits for a qualifying study; applicant and study gates open. |
| External Researcher Access Program — Anthropic | api_credit | not stated | N06 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Typically about USD 1,000 in API credit; investigator, scope and terms gates open. |
| Public free-plan inference allowance — Groq | api_free_tier | not stated | N06 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Free-plan rate limits for open-weight models; publication of comparison results deferred. |
| Sponsored security review facilitation — OSTIF | security_service | not stated | N08 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Facilitated security engagements, case by case; funding not guaranteed. |
| AMD Developer Cloud complimentary credit — AMD | gpu_credit | not stated | N06 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Initial USD 100 GPU credit for matching developer work. |
| Community GPU Grants for Spaces — Hugging Face | in_kind_compute | not stated | N06 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Hardware upgrades for a specific Space; needs an evidenced Space and GPU need. |
| Gemini Academic Program — Google | api_credit | not stated | N06 | Own (OH), Own (NV) | Needs an academic affiliation; a fiscal host doesn't supply one. |
| Apple Developer Program fee waiver — Apple | software_fee_waiver | USD | N04 | Own (OH), Own (NV) | Waives the USD 99 membership for a qualifying nonprofit with its own legal entity. |
| Annual Azure nonprofit grant — Microsoft | cloud_credit | USD | N01, N10 | Own (OH), Own (NV) | USD 2,000 yearly credit headline; needs our own recognized nonprofit and validation. |
| Google for Nonprofits — United States — Google | nonprofit_product_access | not stated | N09 | Own (OH), Own (NV) | Product access only after our own 501(c)(3) recognition and validation. |
| Taproot Plus pro bono matching — Taproot Foundation | professional_service | not stated | N09, N16 | SFC, SPI, Own (OH), Own (NV) | Pro bono professional matching; explicitly includes fiscally sponsored organizations. |
| FOSS legal and governance services — Software Freedom Law Center | legal_service | not stated | N09 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Specialist legal help if accepted; intake unassessed. |
| Summer of Code mentoring organization — Google | mentorship_program | not stated | N15 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Google pays contributor stipends directly if we're accepted as a mentoring organization; intake is annual. |
<!-- generated:tier:moderate:end -->

## Substantial

**Pays for:** Moderate plus three part-time core maintainers (15 hours a week each), a part-time fundraiser and grant writer, two independent reviews a year (security and accessibility), a shared device lab, AI-assisted development seats, eight stipends, three education pilots, bimonthly #49 runs, two #61 campaigns and a ten-person meetup with a T-shirt each.

**Leaves out:** the remaining charter roles (financial authority, legal reviewer, independent research reviewer and operating owner) as paid positions, full-time staff and reserves beyond the team's choice.

**What it means:** the core repositories get steady paid maintenance and the project can raise money on purpose rather than by chance. Receipts pass USD 200,000, so an own nonprofit files the full Form 990. The device lab holds owned devices for interactive and release testing; automated runs stay on hosted device minutes, which is a different scope.

**Risks** (qualitative): *ownership continuity* improves but five paid people still lack the charter roles that approve spending and review research; *restricted-fund exposure* grows with program grants; *cash concentration* needs at least two independent funders; *exit cost* now includes contracts and owned equipment.

<!-- generated:tier:substantial:start -->
#### Cost lines

Expected scenario, whole US dollars (the JSON and the line-item CSV keep exact cents). "How it's built" shows the arithmetic, with Year 1 under lean and stress where they differ. The Routes column says which legal routes carry a line.

| Line | Need | How it's built | When | Year 1 | Year 2 | Year 3 | Ongoing/yr | Basis | Routes |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| Leaderboard hosting, staging and production | N01 | #20's four planned components = $112.70 a month; stress uses #20's $200 ceiling instead (itemized below) (Year 1: lean $1,352, stress $2,400) | Monthly from month 1 | $1,352 | $1,352 | $1,352 | $1,352 | (a) repository estimate | All |
| Leaderboard usage, monitoring, taxes and restore overlap | N01 | Not priced in the hosting plan; #20 keeps it Unknown. The USD 200 stress ceiling already includes it, so it is zero only in stress. (Year 1: lean Unknown, stress $0) | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | All |
| pickyour.ai domain renewal (two-year term) | N02 | $209.98 for a two-year term, paid in Year 2; ongoing shows $104.99 a year | Every two years; next in Year 2 month 11, if month 1 is December 2026 | $0 | $210 | $0 | $105 | (a) repository estimate | All |
| Existing GoDaddy cPanel shared hosting for the static site | N02 | $11.99 a month | Monthly from month 1 | $144 | $144 | $144 | $144 | (a) published price | All |
| CI on GitHub's standard runners in public repositories | N03 | No cash cost | No cash cost | $0 | $0 | $0 | $0 | (a) published price | All |
| Apple Developer Program membership | N04 | $99 a year | Yearly, month 1 | $99 | $99 | $99 | $99 | (a) published price | All |
| Google Play developer registration | N05 | $25 once | One time, Year 1 month 1 | $25 | $0 | $0 | $0 | (a) published price | All |
| Cloud device minutes on Developer Device Platform | N04, N05 | 600 physical min × $0.20 + 1,200 emulator min × $0.06 = $192 a month (itemized below) (Year 1: lean $1,152, stress $4,608) | Monthly from month 1 (usage) | $2,304 | $2,304 | $2,304 | $2,304 | (b) published price, assumed quantity | All |
| Shared device lab: two Android and two Apple test devices plus a Mac build host | N04, N05 | 5 items totalling $2,845, once (itemized below) | One time, Year 1 month 2 | $2,845 | $0 | $0 | $0 | (b) published price, assumed quantity | All |
| #49 evaluation study runs | N06 | $23.33 a study; 6 a year = $139.98 (itemized below) (Year 1: lean $70, stress $280) | 6 times a year, months 2, 4, 6, 8, 10 and 12 (usage) | $140 | $140 | $140 | $140 | (b) published price, assumed quantity | All |
| #61 empirical GPU measurement campaigns | N06 | $59.93 a campaign; 2 a year = $119.86 (itemized below) (Year 1: lean $60, stress $240) | Twice a year, months 4 and 10 (usage) | $120 | $120 | $120 | $120 | (b) published price, assumed quantity | All |
| Migration, return or exit work | N01, N02, N04, N05, N06, N07, N09 | #20 keeps one finite migration, return or portability scope as an Unknown one-time cost. It excludes N01's recurring exports and restore overlap, which hosting already covers, and anything already in equipment estimates. | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | All |
| Paid source or evidence licensing | N07 | No paid source has been admitted, so there is nothing to price; #20 keeps it Unknown. | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | All |
| Independent security review | N08 | 60 h × $90.72 an hour = $5,443.20 a year | Yearly, month 4 | $5,443 | $5,443 | $5,443 | $5,443 | (b) published benchmark, assumed quantity | All |
| Independent accessibility review | N08 | 60 h × $95.50 an hour = $5,730 a year | Yearly, month 10 | $5,730 | $5,730 | $5,730 | $5,730 | (b) published benchmark, assumed quantity | All |
| Bookkeeping software | N09 | $38 a month | Monthly from month 1 | $456 | $456 | $456 | $456 | (a) published price | Community, Own (OH), Own (NV) |
| Bookkeeping hours | N09 | 8 h × $30.47 an hour = $243.76 a month | Monthly from month 1 | $2,925 | $2,925 | $2,925 | $2,925 | (b) published benchmark, assumed quantity | Community, Own (OH), Own (NV) |
| Payroll service for our own employees | N09 | $49 a month + $6 for each paid person that month; at 5 people, $79 a month | Monthly while paid roles are active | $827 | $948 | $948 | $948 | (b) published price, assumed quantity | Own (OH), Own (NV) |
| Contractor payment service without a host | N09 | $35 a month + $6 for each paid person that month; at 5 people, $65 a month | Monthly while paid roles are active | $673 | $780 | $780 | $780 | (b) published price, assumed quantity | Community |
| Ohio nonprofit articles of incorporation | N09 | $99 once | One time, Year 1 month 1 | $99 | $0 | $0 | $0 | (a) published price | Own (OH) |
| Nevada articles and initial list | N09 | 2 items totalling $100, once (itemized below) | One time, Year 1 month 1 | $100 | $0 | $0 | $0 | (a) published price | Own (NV) |
| Nevada annual list of officers | N09 | $50 a year | Yearly, month 1, from Year 2 | $0 | $50 | $50 | $50 | (a) published price | Own (NV) |
| Nevada charitable solicitation registration | N09 | No cash cost | No cash cost | $0 | $0 | $0 | $0 | (a) published price | Own (NV) |
| Registered (statutory) agent service | N09 | $125 a year | Yearly, month 1 | $125 | $125 | $125 | $125 | (b) published price, assumed quantity | Own (OH), Own (NV) |
| Legal review of articles, bylaws, policies and the exemption application | N09 | 10 h × $112.12 an hour = $1,121.20, once | One time, Year 1 month 1 | $1,121 | $0 | $0 | $0 | (b) published benchmark, assumed quantity | Own (OH), Own (NV) |
| Legal review of the host or sponsor agreement | N09 | 4 h × $112.12 an hour = $448.48, once | One time, Year 1 month 1 | $448 | $0 | $0 | $0 | (b) published benchmark, assumed quantity | OSC, SFC, SPI |
| General liability insurance | N09, N13 | $500 a year | Yearly, month 1 | $500 | $500 | $500 | $500 | (b) published benchmark | Own (OH), Own (NV) |
| Directors and officers (D&O) insurance | N09 | $801 a year | Yearly, month 1 | $801 | $801 | $801 | $801 | (b) published benchmark | Own (OH), Own (NV) |
| Insurance for project activities and events without our own entity | N09, N13 | Whether a host's policy covers our activities and meetups, or what a personal or event policy would cost, is unconfirmed. | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | Community, OSC, SFC, SPI |
| Host payout and outgoing transaction costs | N09 | Paying contractors through a host carries per-payment costs that vary by method, currency and country. | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | OSC, SFC, SPI |
| Sales and use taxes on purchases | N02, N04, N05, N06, N09, N10, N11, N14, N17 | Depends on jurisdiction, vendor and any exemption; #20 keeps non-N01 taxes Unknown. N01 taxes stay inside the N01 extras line. | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | All |
| Income and self-employment tax on money received personally | N09 | Without an entity, whoever receives the money reports it. Whether a payment is a gift or taxable income, and the tax due, depend on that person's situation; #20 leaves taxes on the community route unresolved. | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | Community |
| Shared planner API and database on Render | N10 | $100 to $200 a month; expected uses the midpoint, $150 (Year 1: lean $1,200, stress $2,400) | Monthly from month 1 (range) | $1,800 | $1,800 | $1,800 | $1,800 | (a) repository estimate | All |
| Catalog pipeline worker and artifact storage | N11 | $7 + $5 = $12 a month (itemized below) | Monthly from month 1 | $144 | $144 | $144 | $144 | (b) published price, assumed quantity | All |
| Catalog release signing | N11 | The signing design (key custody, rotation, revocation) hasn't been chosen, so its cost can't be priced. | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | All |
| Education pilot preparation and delivery | N12 | 40 h × $46.56 an hour = $1,862.40 each time, 3 times a year = $5,587.20 | 3 times a year, months 3, 6 and 9 | $5,587 | $5,587 | $5,587 | $5,587 | (b) published benchmark, assumed quantity | All |
| Live captioning (CART) for education sessions | N12, N08 | 8 × $136 = $1,088 each time, 3 times a year = $3,264 | 3 times a year, months 3, 6 and 9 | $3,264 | $3,264 | $3,264 | $3,264 | (b) published price, assumed quantity | All |
| Yearly in-person meetup | N13 | 10 attendees × $549 airfare = $5,490, plus group costs of $5,430 to $8,200 (expected uses the midpoint, $6,815) = $12,305 (itemized below) (Year 1: lean $10,920, stress $13,690) | Yearly, month 12 (range) | $12,305 | $12,305 | $12,305 | $12,305 | (b) published benchmark, assumed quantity | All |
| Project T-shirts, one per meetup attendee | N14 | 10 × $11.65 = $116.50 a year | Yearly, month 11 | $117 | $117 | $117 | $117 | (b) published price, assumed quantity | All |
| Communications kit beyond apparel | N14 | The kit's contents live in .github #35, which this session couldn't read. | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | All |
| Program coordinator (charter role) | N09, N15 | 1 × 20 h a week × 52 weeks ÷ 12 months × $61.52 an hour = $5,331.73 a month | Monthly from month 2 | $58,649 | $63,981 | $63,981 | $63,981 | (b) published benchmark, assumed quantity | All |
| Part-time core maintainers | N15 | 3 × 15 h a week × 52 weeks ÷ 12 months × $81.77 an hour = $15,945.15 a month | Monthly from month 4 | $143,506 | $191,342 | $191,342 | $191,342 | (b) published benchmark, assumed quantity | All |
| Contributor stipends | N15 | 8 × $3,000 = $24,000 a year, paid 45% in month 7 and 55% in month 9 | Yearly, months 7 and 9 | $24,000 | $24,000 | $24,000 | $24,000 | (b) published benchmark, assumed quantity | All |
| Fundraising and grant writing | N16, N15 | 1 × 15 h a week × 52 weeks ÷ 12 months × $43.62 an hour = $2,835.30 a month | Monthly from month 3 | $28,353 | $34,024 | $34,024 | $34,024 | (b) published benchmark, assumed quantity | All |
| AI-assisted development seats for paid developers | N17 | 4 × $25 = $100 a month | Monthly from month 4 | $900 | $1,200 | $1,200 | $1,200 | (b) published price, assumed quantity | All |
| IRS exemption application fee (Form 1023 or 1023-EZ) (Ohio values shown) | N09 | Form 1023 fee, $600; the cheaper 1023-EZ needs receipts at or under USD 50,000 in each year | One time, Year 1 month 3 | $600 | $0 | $0 | $0 | (a) published fee; form follows receipts | Own (OH), Own (NV) |
| Annual IRS return preparation (Ohio values shown) | N09 | Form 990: 20 h × $58.76 an hour = $1,175.20 a year | Yearly from Year 2, month 5 | $0 | $1,175 | $1,175 | $1,175 | (b) published benchmark; form follows receipts | Own (OH), Own (NV) |
| Ohio Attorney General charitable registration (Ohio values shown) | N09 | Fee follows the prior year's contributions (under $5,000 $0; under $25,000 $50; under $50,000 $100; above that $200): $200 a year at this tier | Yearly from Year 2, month 5 | $0 | $200 | $200 | $200 | (b) published fee; bracket follows receipts | Own (OH) |

#### Inside the bundled lines

Each bundled line above, item by item, in the expected scenario. Usage lines show the base amount; lean halves it and stress doubles it.

| Line | Item | Unit price | Quantity | Amount |
| --- | --- | ---: | --- | ---: |
| Leaderboard hosting, staging and production | Virtual machines | $48 | 1 a month | $48 |
| Leaderboard hosting, staging and production | Managed databases | $30.30 | 1 a month | $30.30 |
| Leaderboard hosting, staging and production | Backups | $14.40 | 1 a month | $14.40 |
| Leaderboard hosting, staging and production | Data exports | $20 | 1 a month | $20 |
| Leaderboard hosting, staging and production | **Planned total a month** |  |  | **$112.70** |
| Leaderboard hosting, staging and production | Stress: #20's all-in ceiling replaces the four | $200 | 1 a month | $200 |
| Cloud device minutes on Developer Device Platform | Physical device minutes | $0.20 | 600 a month | $120 |
| Cloud device minutes on Developer Device Platform | Emulator minutes | $0.06 | 1,200 a month | $72 |
| Cloud device minutes on Developer Device Platform | **Total a month, before the scenario multiplier** |  |  | **$192** |
| Shared device lab: two Android and two Apple test devices plus a Mac build host | Pixel 10a | $599 | 1 | $599 |
| Shared device lab: two Android and two Apple test devices plus a Mac build host | Pixel Tablet, 128 GB, tablet only | $399 | 1 | $399 |
| Shared device lab: two Android and two Apple test devices plus a Mac build host | iPhone 17e | $599 | 1 | $599 |
| Shared device lab: two Android and two Apple test devices plus a Mac build host | iPad (A16) | $449 | 1 | $449 |
| Shared device lab: two Android and two Apple test devices plus a Mac build host | Mac mini (M4) build host | $799 | 1 | $799 |
| Shared device lab: two Android and two Apple test devices plus a Mac build host | **Total** |  |  | **$2,845** |
| #49 evaluation study runs | Mid rate point, one attempt: 3,000 input tokens at $2 per million + 1,500 output tokens at $10 per million | $0.021 | 288 attempts | $6.05 |
| #49 evaluation study runs | High rate point, one attempt: 3,000 input tokens at $5 per million + 1,500 output tokens at $30 per million | $0.06 | 288 attempts | $17.28 |
| #49 evaluation study runs | **Total per study, before the scenario multiplier** |  |  | **$23.33** |
| #61 empirical GPU measurement campaigns | A100-80GB GPU hours: Four named OLMoE-1B-7B MoE cases (M1-M4) and the 8,192-position boundary case: five single-GPU cells named in #61, three runs each at one modeled GPU-hour per run | $2.09 | 15 h | $31.35 |
| #61 empirical GPU measurement campaigns | A100-80GB GPU hours: Multi-GPU G1 cell named in #61: three runs at two modeled GPU-hours per run (two GPUs assumed) | $2.09 | 6 h | $12.54 |
| #61 empirical GPU measurement campaigns | A100-80GB GPU hours: Planning allowance for two assumed single-GPU cases, not cells specified by #61: three runs each at one modeled GPU-hour per run | $2.09 | 6 h | $12.54 |
| #61 empirical GPU measurement campaigns | Storage, per GB-month | $0.07 | 50 GB × 1 month | $3.50 |
| #61 empirical GPU measurement campaigns | **Total per campaign, before the scenario multiplier** |  |  | **$59.93** |
| Nevada articles and initial list | Articles of incorporation | $50 | 1 | $50 |
| Nevada articles and initial list | Initial list of officers | $50 | 1 | $50 |
| Nevada articles and initial list | **Total** |  |  | **$100** |
| Catalog pipeline worker and artifact storage | Small worker, 0.5 CPU / 512 MB | $7 | 1 | $7 |
| Catalog pipeline worker and artifact storage | Object storage, 250 GiB with 1 TiB transfer | $5 | 1 | $5 |
| Catalog pipeline worker and artifact storage | **Total a month** |  |  | **$12** |
| Yearly in-person meetup | Round-trip airfare, average fare | $549 | 10 attendees | $5,490 |
| Yearly in-person meetup | Lodging and meals: GSA FY2027 standard per diem for three nights (low) to a planning scenario of four nights at the top GSA meals rate (high), not a confirmed cost ($5,430 to $8,200; expected uses the midpoint, $6,815) | $6,815 | 1 group | $6,815 |
| Yearly in-person meetup | **Total per meetup** |  |  | **$12,305** |

#### Year 1 by month

Expected scenario under a 501(c)(3) fiscal sponsor (SPI, or SFC once eligible; the net is the same): every line item with Year 1 cash on this route, then the totals. Blank cells are months with no payment. Cells are rounded to whole dollars; totals use exact cents. Unknown lines are listed under (c).

| Net cash, SPI | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 | M9 | M10 | M11 | M12 | Year 1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Leaderboard hosting, staging and production | $113 | $113 | $113 | $113 | $113 | $113 | $113 | $113 | $113 | $113 | $113 | $113 | $1,352 |
| Existing GoDaddy cPanel shared hosting for the static site | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $144 |
| Apple Developer Program membership | $99 |  |  |  |  |  |  |  |  |  |  |  | $99 |
| Google Play developer registration | $25 |  |  |  |  |  |  |  |  |  |  |  | $25 |
| Cloud device minutes on Developer Device Platform | $192 | $192 | $192 | $192 | $192 | $192 | $192 | $192 | $192 | $192 | $192 | $192 | $2,304 |
| Shared device lab: two Android and two Apple test devices plus a Mac build host |  | $2,845 |  |  |  |  |  |  |  |  |  |  | $2,845 |
| #49 evaluation study runs |  | $23 |  | $23 |  | $23 |  | $23 |  | $23 |  | $23 | $140 |
| #61 empirical GPU measurement campaigns |  |  |  | $60 |  |  |  |  |  | $60 |  |  | $120 |
| Independent security review |  |  |  | $5,443 |  |  |  |  |  |  |  |  | $5,443 |
| Independent accessibility review |  |  |  |  |  |  |  |  |  | $5,730 |  |  | $5,730 |
| Legal review of the host or sponsor agreement | $448 |  |  |  |  |  |  |  |  |  |  |  | $448 |
| Shared planner API and database on Render | $150 | $150 | $150 | $150 | $150 | $150 | $150 | $150 | $150 | $150 | $150 | $150 | $1,800 |
| Catalog pipeline worker and artifact storage | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $144 |
| Education pilot preparation and delivery |  |  | $1,862 |  |  | $1,862 |  |  | $1,862 |  |  |  | $5,587 |
| Live captioning (CART) for education sessions |  |  | $1,088 |  |  | $1,088 |  |  | $1,088 |  |  |  | $3,264 |
| Yearly in-person meetup |  |  |  |  |  |  |  |  |  |  |  | $12,305 | $12,305 |
| Project T-shirts, one per meetup attendee |  |  |  |  |  |  |  |  |  |  | $117 |  | $117 |
| Program coordinator (charter role) |  | $5,332 | $5,332 | $5,332 | $5,332 | $5,332 | $5,332 | $5,332 | $5,332 | $5,332 | $5,332 | $5,332 | $58,649 |
| Part-time core maintainers |  |  |  | $15,945 | $15,945 | $15,945 | $15,945 | $15,945 | $15,945 | $15,945 | $15,945 | $15,945 | $143,506 |
| Contributor stipends |  |  |  |  |  |  | $10,800 |  | $13,200 |  |  |  | $24,000 |
| Fundraising and grant writing |  |  | $2,835 | $2,835 | $2,835 | $2,835 | $2,835 | $2,835 | $2,835 | $2,835 | $2,835 | $2,835 | $28,353 |
| AI-assisted development seats for paid developers |  |  |  | $100 | $100 | $100 | $100 | $100 | $100 | $100 | $100 | $100 | $900 |
| Recurring (b) | $578 | $5,834 | $11,596 | $30,217 | $24,691 | $27,665 | $35,491 | $24,714 | $40,841 | $30,504 | $24,807 | $37,019 | $293,957 |
| One-time (b) | $473 | $2,845 | $0 | $0 | $0 | $0 | $0 | $0 | $0 | $0 | $0 | $0 | $3,318 |
| **Total (b)** | $1,051 | $8,679 | $11,596 | $30,217 | $24,691 | $27,665 | $35,491 | $24,714 | $40,841 | $30,504 | $24,807 | $37,019 | $297,276 |
| Of which (a) | $399 | $275 | $275 | $275 | $275 | $275 | $275 | $275 | $275 | $275 | $275 | $275 | $3,420 |

#### Totals (a), (b) and (c)

Net cash under a 501(c)(3) fiscal sponsor (SPI, or SFC once eligible; the net is the same). (a) is lines with a real price or existing estimate; (b) adds planning assumptions.

| Scenario | (a) Year 1 | (b) Year 1 | of which one-time | (b) Year 2 | (b) Year 3 | (b) Ongoing/yr |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Lean | $2,820 | $294,009 | $3,318 | $350,038 | $349,828 | $349,933 |
| Expected | $3,420 | $297,276 | $3,318 | $353,305 | $353,095 | $353,200 |
| Stress | $5,068 | $302,872 | $3,318 | $358,902 | $358,692 | $358,797 |

**(c) Unknown, never counted as zero:** Leaderboard usage, monitoring, taxes and restore overlap; Migration, return or exit work; Paid source or evidence licensing; Insurance for project activities and events without our own entity (Community, OSC, SFC, SPI only); Host payout and outgoing transaction costs (OSC, SFC, SPI only); Sales and use taxes on purchases; Income and self-employment tax on money received personally (Community only); Catalog release signing; Communications kit beyond apparel.

#### Operating budget by category

Expected scenario under a 501(c)(3) fiscal sponsor (SPI, or SFC once eligible; the net is the same). Every line item above sits in one category. Unknown lines are counted beside their category, never added. Fees and gross depend on the host, so those rows name it: SPI (5% host fee), then SFC (10% host fee).

| Category | Year 1 | Year 2 | Year 3 | Full year | Share of full year | Unknown lines |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Paid roles | $230,508 | $289,346 | $289,346 | $289,346 | 81.9% |  |
| Contributor stipends | $24,000 | $24,000 | $24,000 | $24,000 | 6.8% |  |
| Professional services by the hour | $20,473 | $20,024 | $20,024 | $20,024 | 5.7% |  |
| Hosting, software and cloud services | $4,340 | $4,640 | $4,640 | $4,640 | 1.3% | 3 |
| Device testing | $2,304 | $2,304 | $2,304 | $2,304 | 0.7% |  |
| Research compute | $260 | $260 | $260 | $260 | 0.1% |  |
| Equipment | $2,845 | $0 | $0 | $0 | 0.0% |  |
| Domain and developer memberships | $124 | $309 | $99 | $204 | 0.1% |  |
| Meetups and travel | $12,305 | $12,305 | $12,305 | $12,305 | 3.5% |  |
| Communications and apparel | $117 | $117 | $117 | $117 | 0.0% | 1 |
| Insurance | Unknown | Unknown | Unknown | Unknown | — | 1 |
| Bookkeeping, payroll and payment services | Unknown | Unknown | Unknown | Unknown | — | 1 |
| Data and evidence licensing | Unknown | Unknown | Unknown | Unknown | — | 1 |
| Taxes | Unknown | Unknown | Unknown | Unknown | — | 1 |
| **Operating cost (net)** | **$297,276** | **$353,305** | **$353,095** | **$353,200** | 100.0% | 8 |
| Host fee, SPI (5%) | $15,821 | $18,803 | $18,792 | $18,797 |  |  |
| Card processing, SPI | $3,322 | $3,949 | $3,946 | $3,947 |  |  |
| **Funding to raise (gross), SPI** | **$316,419** | **$376,057** | **$375,833** | **$375,945** |  |  |
| Funding to raise (gross), SFC (10%) | $334,206 | $397,195 | $396,959 | $397,077 |  |  |

#### Budget by function

Expected scenario under a 501(c)(3) fiscal sponsor (SPI, or SFC once eligible; the net is the same). Each line is assigned to the function it serves, as a nonprofit's Form 990 statement of functional expenses does. The coordinator is split evenly between program work and management. These are my planning assumptions, for the team to adjust. Overhead is management and general plus fundraising. Fees and gross depend on the host, so those rows name it: SPI (5% host fee), then SFC (10% host fee).

| Function | Year 1 | Full year | Share of full year |
| --- | ---: | ---: | ---: |
| Program | $239,150 | $287,186 | 81.3% |
| Management and general | $29,773 | $31,990 | 9.1% |
| Fundraising | $28,353 | $34,024 | 9.6% |
| **Operating cost (net)** | **$297,276** | **$353,200** | 100.0% |
| Host fee and card processing, on top, SPI (5%) | $19,143 | $22,745 | 6.0% of gross |
| The same at SFC (10%), instead | $36,930 | $43,877 | 11.0% of gross |

#### Funding plan

Expected scenario, raised through SPI (5% host fee). Through SFC (10% host fee), a full year needs $397,077 instead. Small gifts pay card fees and grants arrive by bank transfer, as the gross-up assumes. At a $50 average gift, a full year takes about 188 small gifts a month. The candidates below say who might give.

| Source | Year 1 | Year 2 | Year 3 | Full year | A month, full year |
| --- | ---: | ---: | ---: | ---: | ---: |
| Small online gifts (30% of receipts) | $94,926 | $112,817 | $112,750 | $112,783 | $9,399 |
| Grants and large gifts | $221,493 | $263,240 | $263,083 | $263,161 | $21,930 |
| **Total to raise (gross), SPI** | **$316,419** | **$376,057** | **$375,833** | **$375,945** | **$31,329** |

#### Cash flow, Year 1

Expected scenario under a 501(c)(3) fiscal sponsor (SPI, or SFC once eligible; the net is the same). Money comes in evenly through the year, net of any host fee and of card processing; costs go out in the months the line items say. Cash never goes below zero, so Year 1 needs no starting cash before any reserve.

| Year 1 cash | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 | M9 | M10 | M11 | M12 | Year 1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Money in, after fees | $24,773 | $24,773 | $24,773 | $24,773 | $24,773 | $24,773 | $24,773 | $24,773 | $24,773 | $24,773 | $24,773 | $24,773 | $297,276 |
| Money out | $1,051 | $8,679 | $11,596 | $30,217 | $24,691 | $27,665 | $35,491 | $24,714 | $40,841 | $30,504 | $24,807 | $37,019 | $297,276 |
| Net for the month | $23,722 | $16,094 | $13,177 | −$5,444 | $82 | −$2,892 | −$10,718 | $59 | −$16,068 | −$5,731 | −$34 | −$12,246 | $0 |
| **Cash position** | **$23,722** | **$39,816** | **$52,993** | **$47,549** | **$47,631** | **$44,739** | **$34,021** | **$34,080** | **$18,012** | **$12,281** | **$12,246** | **$0** | **$0** |

#### Years 2 and 3 with raises and inflation

Expected scenario under a 501(c)(3) fiscal sponsor (SPI, or SFC once eligible; the net is the same). Wage-linked lines rise with civilian total compensation in the Employment Cost Index (3.4% over the year to September 2026); other purchases rise with all-items CPI-U (3.7% over the year to September 2026, raised by energy; the index less food and energy rose 2.6%). Stipends and government fees stay as set. Year 1 is at today's prices, Year 2 one year of growth, Year 3 two. The core plan stays in today's prices. Fees and gross depend on the host, so those rows name it: SPI (5% host fee), then SFC (10% host fee).

|  | Year 2, today's prices | Year 2, with raises and inflation | Year 3, today's prices | Year 3, with raises and inflation |
| --- | ---: | ---: | ---: | ---: |
| Paid roles and hourly services (+3.4% a year) | $309,371 | $319,889 | $309,371 | $330,765 |
| Other purchases (+3.7% a year) | $19,935 | $20,672 | $19,725 | $21,211 |
| Stipends and government fees (unchanged) | $24,000 | $24,000 | $24,000 | $24,000 |
| **Operating cost (net)** | **$353,305** | **$364,561** | **$353,095** | **$375,977** |
| Funding to raise (gross), SPI | $376,057 | $388,038 | $375,833 | $400,188 |
| Funding to raise (gross), SFC (10%) | $397,195 | $409,850 | $396,959 | $422,683 |

#### Gross funding needed by route

Expected scenario. Gross is the smallest amount that still covers net cash (b) after the host fee and payment processing. It excludes Unknown lines, so it is a floor.

| Route | Net Year 1 (b) | Host fee | Processing | Gross Year 1 | Gross Year 2 | Gross Year 3 | Gross ongoing/yr | Unknown lines |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Community (before income tax) | $300,882 | $0 | $3,193 | **$304,074** | $361,260 | $361,047 | $361,153 | 8 |
| OSC | $297,276 | $33,421 | $3,509 | **$334,206** | $397,195 | $396,959 | $397,077 | 8 |
| SFC | $297,276 | $33,421 | $3,509 | **$334,206** | $397,195 | $396,959 | $397,077 | 8 |
| SPI | $297,276 | $15,821 | $3,322 | **$316,419** | $376,057 | $375,833 | $375,945 | 8 |
| Own (OH) | $304,282 | $0 | $3,229 | **$307,511** | $364,260 | $364,048 | $364,154 | 6 |
| Own (NV) | $304,283 | $0 | $3,229 | **$307,512** | $364,109 | $363,896 | $364,003 | 6 |

#### IRS thresholds

These bind only if we form our own nonprofit; under a host, the host files and our receipts count toward its totals.

| Route | Exemption application | Gross receipts Y1 / Y2 / Y3 | Return for Y1 | Return for Y2 | Return for Y3 | Ongoing return |
| --- | --- | --- | --- | --- | --- | --- |
| Own (OH) | Form 1023 ($600) | $307,511 / $364,260 / $364,048 | 990 | 990 | 990 | 990 |
| Own (NV) | Form 1023 ($600) | $307,512 / $364,109 / $363,896 | 990 | 990 | 990 | 990 |

Forms are chosen from receipts alone, so the cheaper ones are assumptions. Form 1023-EZ also needs assets of USD 250,000 or less and a clean eligibility worksheet, and Form 990-EZ needs year-end assets under USD 500,000. Assets and the worksheet are Unknown: Form 1023 would cost USD 325 more, and a full Form 990 takes longer to prepare.

If the headline route's gross were our own nonprofit's receipts, they would cross the Form 1023-EZ USD 50,000 receipts limit and the USD 200,000 line that requires the full Form 990.

#### Paid roles

Roles only: every role is unfilled, with no names and no commitments. The loaded rate is the BLS median wage times the BLS employer-cost ratio for the schedule.

| Role | Need | Hours | FTE | Median wage (BLS, May 2025) | Cost ratio | Loaded rate | Year 1 | Ongoing/yr |
| --- | --- | --- | ---: | --- | --- | ---: | ---: | ---: |
| Program coordinator (charter role) | N09, N15 | 1 × 20 h/week from month 2 | 0.50 | Project Management Specialists (13-1082): $49.19 | part-time | $61.52 | $58,649 | $63,981 |
| Part-time core maintainers | N15 | 3 × 15 h/week from month 4 | 1.13 | Software Developers (15-1252): $65.38 | part-time | $81.77 | $143,506 | $191,342 |
| Contributor stipends | N15 | 8 stipends a year |  | GSoC medium base $3,000 | not wages | fixed amount | $24,000 | $24,000 |
| Fundraising and grant writing | N16, N15 | 1 × 15 h/week from month 3 | 0.38 | Fundraisers (13-1131): $34.88 | part-time | $43.62 | $28,353 | $34,024 |
| **Total** |  |  | **2.00** |  |  |  | **$254,508** | **$313,346** |

#### Reserve and contingency options

Choices for the team, not adopted. Each cell shows the amount and, in brackets, the extra gross funding needed to raise it on that route. Contingency is an allowance on (b), excluding the N01 ceiling in stress. A reserve is a cash stock built once from ongoing recurring cost; it is never added to the monthly or yearly totals.

| Route | 5% contingency, Year 1 | 10% contingency, Year 1 | 3-month reserve, cash on hand | 6-month reserve, cash on hand |
| --- | ---: | ---: | ---: | ---: |
| Community (before income tax) | $15,044 ($15,204 gross) | $30,088 ($30,407 gross) | $89,340 ($90,288 gross) | $178,681 ($180,577 gross) |
| OSC | $14,864 ($16,710 gross) | $29,728 ($33,421 gross) | $88,300 ($99,269 gross) | $176,600 ($198,539 gross) |
| SFC | $14,864 ($16,710 gross) | $29,728 ($33,421 gross) | $88,300 ($99,269 gross) | $176,600 ($198,539 gross) |
| SPI | $14,864 ($15,821 gross) | $29,728 ($31,642 gross) | $88,300 ($93,986 gross) | $176,600 ($187,972 gross) |
| Own (OH) | $15,214 ($15,376 gross) | $30,428 ($30,751 gross) | $90,083 ($91,039 gross) | $180,165 ($182,077 gross) |
| Own (NV) | $15,214 ($15,376 gross) | $30,428 ($30,751 gross) | $90,045 ($91,001 gross) | $180,090 ($182,001 gross) |

#### Candidate funding sources

Candidates from `data/opportunities.json`, not income.

| Source | Type | Currency | Need | Routes | Route and gates |
| --- | --- | --- | --- | --- | --- |
| Sponsors for organizations — GitHub | donation_channel | USD | N09 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Works for an individual or through a fiscal host; organization sponsors pay up to 6% in GitHub fees. Setup is on hold until the recipient, authority and payout route are settled. |
| Secure Open Source Fund — GitHub | cash_grant_and_security_support | USD | N08 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | USD 10,000 per project in tranches to invited maintainers; maintainer and project fit unverified. Fits the review lines. |
| PESOSE (NSF 26-506) — National Science Foundation | cash_grant | not stated | N06, N15 | Own (OH), Own (NV) | Deadline 2027-03-02, 17:00 in the submitting organization's time zone. Needs an eligible institution or our own recognized nonprofit; an informal applicant is ineligible. |
| Open Source in Science — Alfred P. Sloan Foundation | cash_grant | not stated | N06, N15 | SFC, SPI, Own (OH), Own (NV) | Discretionary, letter-of-inquiry route; amount, currency and applicant terms not established. |
| New Media — Alfred P. Sloan Foundation | cash_grant | USD | N12 | SFC, SPI, Own (OH), Own (NV) | Restricted public-engagement grant; the form asks about a fiscal agent. Grantee and scope unverified. |
| Causes Portal / workplace giving channel — Benevity | workplace_giving_channel | not stated | N09 | SFC, SPI, Own (OH), Own (NV) | Workplace giving; needs a registered charitable recipient. Applicant validation unknown. |
| Certified nonprofit donation fundraiser — GoFundMe | Donations administered through the actual certified nonprofit/partner route; no PYA charitable or fund entitlement established | not stated | N09, N13 | SFC, SPI, Own (OH), Own (NV) | Needs a recognized nonprofit or host as beneficiary; certification and agreement unverified. |

#### Could lower cash needs if awarded

Credits, waivers, donated tools and services. Never subtracted from any total.

| Source | Type | Currency | Need | Routes | Route and gates |
| --- | --- | --- | --- | --- | --- |
| Free product access for public repositories — CodeRabbit | software_access | not stated | N08 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Free review for public repositories; quotas vary. Complements, but doesn't replace, an independent review. |
| Open Source plan — Netlify | cloud_service | not stated | N02 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Free plan for qualifying noncommercial project sites; would replace GoDaddy hosting only if we migrate. |
| Project Alexandria (formerly OSS Sponsorship) — Cloudflare | cloud_credit | not stated | N02, N11 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Discretionary yearly credits (Workers, Pages, R2); applicant, rights and account authority unverified. |
| Cloud Credits for Open Source — AWS | cloud_credit | not stated | N01, N10, N11 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Discretionary credits; amount and term unknown. Using them would mean moving hosting off the current providers. |
| Fast Forward — Fastly | cloud_service | not stated | N01, N02 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Free or discounted delivery services for selected projects; only for an evidenced content-delivery gap. |
| Researcher Access Program — OpenAI | api_credit | not stated | N06 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Up to USD 1,000 in one-year API credits for a qualifying study; applicant and study gates open. |
| External Researcher Access Program — Anthropic | api_credit | not stated | N06 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Typically about USD 1,000 in API credit; investigator, scope and terms gates open. |
| Public free-plan inference allowance — Groq | api_free_tier | not stated | N06 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Free-plan rate limits for open-weight models; publication of comparison results deferred. |
| Sponsored security review facilitation — OSTIF | security_service | not stated | N08 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Facilitated security engagements, case by case; funding not guaranteed. |
| AMD Developer Cloud complimentary credit — AMD | gpu_credit | not stated | N06 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Initial USD 100 GPU credit for matching developer work. |
| Community GPU Grants for Spaces — Hugging Face | in_kind_compute | not stated | N06 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Hardware upgrades for a specific Space; needs an evidenced Space and GPU need. |
| Gemini Academic Program — Google | api_credit | not stated | N06 | Own (OH), Own (NV) | Needs an academic affiliation; a fiscal host doesn't supply one. |
| Apple Developer Program fee waiver — Apple | software_fee_waiver | USD | N04 | Own (OH), Own (NV) | Waives the USD 99 membership for a qualifying nonprofit with its own legal entity. |
| Annual Azure nonprofit grant — Microsoft | cloud_credit | USD | N01, N10 | Own (OH), Own (NV) | USD 2,000 yearly credit headline; needs our own recognized nonprofit and validation. |
| Google for Nonprofits — United States — Google | nonprofit_product_access | not stated | N09 | Own (OH), Own (NV) | Product access only after our own 501(c)(3) recognition and validation. |
| Taproot Plus pro bono matching — Taproot Foundation | professional_service | not stated | N09, N16 | SFC, SPI, Own (OH), Own (NV) | Pro bono professional matching; explicitly includes fiscally sponsored organizations. |
| FOSS legal and governance services — Software Freedom Law Center | legal_service | not stated | N09 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Specialist legal help if accepted; intake unassessed. |
| Summer of Code mentoring organization — Google | mentorship_program | not stated | N15 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Google pays contributor stipends directly if we're accepted as a mentoring organization; intake is annual. |
| Licenses for Open Source Development — JetBrains | software_license | not stated | N17 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Free IDE licenses for noncommercial open-source development. |
| Refurbished Hardware (RHW) — TechSoup | Conditional refurbished equipment access with fees; no verified loan offer or received gift | not stated | N04, N05 | Own (OH), Own (NV) | Refurbished hardware with fees; the U.S. fiscally sponsored route is ineligible. |
| Get Computers — organizational equipment distribution — Computer Aid International | Conditional refurbished equipment access with fees; no verified loan offer or received gift | not stated | N04, N05 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Conditional refurbished equipment with fees; beneficiary fit unverified. |
<!-- generated:tier:substantial:end -->

## Fully funded

**Pays for:** every charter role (a full-time program coordinator, plus a part-time financial authority, legal reviewer, independent research reviewer and operating owner), five part-time maintainers, a research engineer, an education lead, a fundraiser, a 20-hour-a-week paid position for each remaining account that could be assigned work in this repository on 2026-12-01 (28 paid positions in all; a planning proxy, not a roster), twelve stipends, monthly #49 runs, four #61 campaigns, six captioned education pilots, two longer reviews a year, a fourteen-person meetup with a T-shirt each and the device lab. Reserve and contingency are shown as options.

**Leaves out:** nothing the current repositories, roadmaps and charter ask for. New scope would need its own need ID.

**What it means:** 28 paid people, about 13 full-time equivalents, run the project with clear separation between operating, finance, legal and research review, and there is a paid position for each of the 28 accounts that could be assigned work in this repository today (a planning proxy, not a roster; every position is unfilled). Once it is running, host fees alone are about USD 250,000 a year at OSC or SFC against about USD 118,000 at SPI, so the route decision is worth more than USD 130,000 a year at this size.

**Risks** (qualitative): *cash concentration* and *restricted-fund exposure* are the main threats to a payroll this size; a six-month reserve is about USD 1.1 million; *ownership continuity* is finally covered by named roles, though they are still unfilled; *sponsor influence* needs active review because larger funders bring larger asks.

<!-- generated:tier:full:start -->
#### Cost lines

Expected scenario, whole US dollars (the JSON and the line-item CSV keep exact cents). "How it's built" shows the arithmetic, with Year 1 under lean and stress where they differ. The Routes column says which legal routes carry a line.

| Line | Need | How it's built | When | Year 1 | Year 2 | Year 3 | Ongoing/yr | Basis | Routes |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| Leaderboard hosting, staging and production | N01 | #20's four planned components = $112.70 a month; stress uses #20's $200 ceiling instead (itemized below) (Year 1: lean $1,352, stress $2,400) | Monthly from month 1 | $1,352 | $1,352 | $1,352 | $1,352 | (a) repository estimate | All |
| Leaderboard usage, monitoring, taxes and restore overlap | N01 | Not priced in the hosting plan; #20 keeps it Unknown. The USD 200 stress ceiling already includes it, so it is zero only in stress. (Year 1: lean Unknown, stress $0) | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | All |
| pickyour.ai domain renewal (two-year term) | N02 | $209.98 for a two-year term, paid in Year 2; ongoing shows $104.99 a year | Every two years; next in Year 2 month 11, if month 1 is December 2026 | $0 | $210 | $0 | $105 | (a) repository estimate | All |
| Existing GoDaddy cPanel shared hosting for the static site | N02 | $11.99 a month | Monthly from month 1 | $144 | $144 | $144 | $144 | (a) published price | All |
| CI on GitHub's standard runners in public repositories | N03 | No cash cost | No cash cost | $0 | $0 | $0 | $0 | (a) published price | All |
| Apple Developer Program membership | N04 | $99 a year | Yearly, month 1 | $99 | $99 | $99 | $99 | (a) published price | All |
| Google Play developer registration | N05 | $25 once | One time, Year 1 month 1 | $25 | $0 | $0 | $0 | (a) published price | All |
| Cloud device minutes on Developer Device Platform | N04, N05 | 1,200 physical min × $0.20 + 2,400 emulator min × $0.06 = $384 a month (itemized below) (Year 1: lean $2,304, stress $9,216) | Monthly from month 1 (usage) | $4,608 | $4,608 | $4,608 | $4,608 | (b) published price, assumed quantity | All |
| Shared device lab: two Android and two Apple test devices plus a Mac build host | N04, N05 | 5 items totalling $2,845, once (itemized below) | One time, Year 1 month 2 | $2,845 | $0 | $0 | $0 | (b) published price, assumed quantity | All |
| #49 evaluation study runs | N06 | $23.33 a study; 12 a year = $279.96 (itemized below) (Year 1: lean $140, stress $560) | Every month (usage) | $280 | $280 | $280 | $280 | (b) published price, assumed quantity | All |
| #61 empirical GPU measurement campaigns | N06 | $59.93 a campaign; 4 a year = $239.72 (itemized below) (Year 1: lean $120, stress $479) | 4 times a year, months 3, 6, 9 and 12 (usage) | $240 | $240 | $240 | $240 | (b) published price, assumed quantity | All |
| Migration, return or exit work | N01, N02, N04, N05, N06, N07, N09 | #20 keeps one finite migration, return or portability scope as an Unknown one-time cost. It excludes N01's recurring exports and restore overlap, which hosting already covers, and anything already in equipment estimates. | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | All |
| Paid source or evidence licensing | N07 | No paid source has been admitted, so there is nothing to price; #20 keeps it Unknown. | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | All |
| Independent security review | N08 | 80 h × $90.72 an hour = $7,257.60 a year | Yearly, month 4 | $7,258 | $7,258 | $7,258 | $7,258 | (b) published benchmark, assumed quantity | All |
| Independent accessibility review | N08 | 80 h × $95.50 an hour = $7,640 a year | Yearly, month 10 | $7,640 | $7,640 | $7,640 | $7,640 | (b) published benchmark, assumed quantity | All |
| Bookkeeping software | N09 | $38 a month | Monthly from month 1 | $456 | $456 | $456 | $456 | (a) published price | Community, Own (OH), Own (NV) |
| Payroll service for our own employees | N09 | $49 a month + $6 for each paid person that month; at 28 people, $217 a month | Monthly while paid roles are active | $2,255 | $2,604 | $2,604 | $2,604 | (b) published price, assumed quantity | Own (OH), Own (NV) |
| Contractor payment service without a host | N09 | $35 a month + $6 for each paid person that month; at 28 people, $203 a month | Monthly while paid roles are active | $2,101 | $2,436 | $2,436 | $2,436 | (b) published price, assumed quantity | Community |
| Ohio nonprofit articles of incorporation | N09 | $99 once | One time, Year 1 month 1 | $99 | $0 | $0 | $0 | (a) published price | Own (OH) |
| Nevada articles and initial list | N09 | 2 items totalling $100, once (itemized below) | One time, Year 1 month 1 | $100 | $0 | $0 | $0 | (a) published price | Own (NV) |
| Nevada annual list of officers | N09 | $50 a year | Yearly, month 1, from Year 2 | $0 | $50 | $50 | $50 | (a) published price | Own (NV) |
| Nevada charitable solicitation registration | N09 | No cash cost | No cash cost | $0 | $0 | $0 | $0 | (a) published price | Own (NV) |
| Registered (statutory) agent service | N09 | $125 a year | Yearly, month 1 | $125 | $125 | $125 | $125 | (b) published price, assumed quantity | Own (OH), Own (NV) |
| Legal review of articles, bylaws, policies and the exemption application | N09 | 10 h × $112.12 an hour = $1,121.20, once | One time, Year 1 month 1 | $1,121 | $0 | $0 | $0 | (b) published benchmark, assumed quantity | Own (OH), Own (NV) |
| Legal review of the host or sponsor agreement | N09 | 4 h × $112.12 an hour = $448.48, once | One time, Year 1 month 1 | $448 | $0 | $0 | $0 | (b) published benchmark, assumed quantity | OSC, SFC, SPI |
| General liability insurance | N09, N13 | $500 a year | Yearly, month 1 | $500 | $500 | $500 | $500 | (b) published benchmark | Own (OH), Own (NV) |
| Directors and officers (D&O) insurance | N09 | $801 a year | Yearly, month 1 | $801 | $801 | $801 | $801 | (b) published benchmark | Own (OH), Own (NV) |
| Insurance for project activities and events without our own entity | N09, N13 | Whether a host's policy covers our activities and meetups, or what a personal or event policy would cost, is unconfirmed. | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | Community, OSC, SFC, SPI |
| Host payout and outgoing transaction costs | N09 | Paying contractors through a host carries per-payment costs that vary by method, currency and country. | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | OSC, SFC, SPI |
| Sales and use taxes on purchases | N02, N04, N05, N06, N09, N10, N11, N14, N17 | Depends on jurisdiction, vendor and any exemption; #20 keeps non-N01 taxes Unknown. N01 taxes stay inside the N01 extras line. | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | All |
| Income and self-employment tax on money received personally | N09 | Without an entity, whoever receives the money reports it. Whether a payment is a gift or taxable income, and the tax due, depend on that person's situation; #20 leaves taxes on the community route unresolved. | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | Community |
| Shared planner API and database on Render | N10 | $100 to $200 a month; expected uses the midpoint, $150 (Year 1: lean $1,200, stress $2,400) | Monthly from month 1 (range) | $1,800 | $1,800 | $1,800 | $1,800 | (a) repository estimate | All |
| Catalog pipeline worker and artifact storage | N11 | $7 + $5 = $12 a month (itemized below) | Monthly from month 1 | $144 | $144 | $144 | $144 | (b) published price, assumed quantity | All |
| Catalog release signing | N11 | The signing design (key custody, rotation, revocation) hasn't been chosen, so its cost can't be priced. | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | All |
| Live captioning (CART) for education sessions | N12, N08 | 8 × $136 = $1,088 each time, 6 times a year = $6,528 | 6 times a year, months 2, 4, 6, 8, 10 and 12 | $6,528 | $6,528 | $6,528 | $6,528 | (b) published price, assumed quantity | All |
| Yearly in-person meetup | N13 | 14 attendees × $549 airfare = $7,686, plus group costs of $7,602 to $11,480 (expected uses the midpoint, $9,541) = $17,227 (itemized below) (Year 1: lean $15,288, stress $19,166) | Yearly, month 12 (range) | $17,227 | $17,227 | $17,227 | $17,227 | (b) published benchmark, assumed quantity | All |
| Project T-shirts, one per meetup attendee | N14 | 14 × $11.65 = $163.10 a year | Yearly, month 11 | $163 | $163 | $163 | $163 | (b) published price, assumed quantity | All |
| Communications kit beyond apparel | N14 | The kit's contents live in .github #35, which this session couldn't read. | Unpriced | Unknown | Unknown | Unknown | Unknown | Unknown | All |
| Program coordinator (charter role) | N09, N15 | 1 × 40 h a week × 52 weeks ÷ 12 months × $71.85 an hour = $12,454 a month | Monthly from month 2 | $136,994 | $149,448 | $149,448 | $149,448 | (b) published benchmark, assumed quantity | All |
| Part-time core maintainers | N15 | 5 × 20 h a week × 52 weeks ÷ 12 months × $81.77 an hour = $35,433.67 a month | Monthly from month 3 | $354,337 | $425,204 | $425,204 | $425,204 | (b) published benchmark, assumed quantity | All |
| Paid positions sized from the assignable-account count | N15 | 15 × 20 h a week × 52 weeks ÷ 12 months × $81.77 an hour = $106,301 a month | Monthly from month 3 | $1,063,010 | $1,275,612 | $1,275,612 | $1,275,612 | (b) published benchmark, assumed quantity | All |
| Contributor stipends | N15 | 12 × $3,000 = $36,000 a year, paid 45% in month 7 and 55% in month 9 | Yearly, months 7 and 9 | $36,000 | $36,000 | $36,000 | $36,000 | (b) published benchmark, assumed quantity | All |
| Financial authority (charter role) | N09, N15 | 1 × 10 h a week × 52 weeks ÷ 12 months × $50.31 an hour = $2,180.10 a month | Monthly from month 2 | $23,981 | $26,161 | $26,161 | $26,161 | (b) published benchmark, assumed quantity | All |
| Legal reviewer (charter role) | N09, N15 | 1 × 4 h a week × 52 weeks ÷ 12 months × $96 an hour = $1,664 a month | Monthly from month 2 | $18,304 | $19,968 | $19,968 | $19,968 | (b) published benchmark, assumed quantity | All |
| Independent research reviewer (charter role) | N06, N15 | 1 × 8 h a week × 52 weeks ÷ 12 months × $84.35 an hour = $2,924.13 a month | Monthly from month 2 | $32,165 | $35,090 | $35,090 | $35,090 | (b) published benchmark, assumed quantity | All |
| Operating owner (charter role) | N01, N10, N15 | 1 × 20 h a week × 52 weeks ÷ 12 months × $59.60 an hour = $5,165.33 a month | Monthly from month 2 | $56,819 | $61,984 | $61,984 | $61,984 | (b) published benchmark, assumed quantity | All |
| Research engineer | N06, N15 | 1 × 20 h a week × 52 weeks ÷ 12 months × $72.29 an hour = $6,265.13 a month | Monthly from month 3 | $62,651 | $75,182 | $75,182 | $75,182 | (b) published benchmark, assumed quantity | All |
| Education program lead | N12, N15 | 1 × 10 h a week × 52 weeks ÷ 12 months × $46.56 an hour = $2,017.60 a month | Monthly from month 3 | $20,176 | $24,211 | $24,211 | $24,211 | (b) published benchmark, assumed quantity | All |
| Fundraising and grant writing | N16, N15 | 1 × 20 h a week × 52 weeks ÷ 12 months × $43.62 an hour = $3,780.40 a month | Monthly from month 2 | $41,584 | $45,365 | $45,365 | $45,365 | (b) published benchmark, assumed quantity | All |
| AI-assisted development seats for paid developers | N17 | 22 × $25 = $550 a month | Monthly from month 3 | $5,500 | $6,600 | $6,600 | $6,600 | (b) published price, assumed quantity | All |
| IRS exemption application fee (Form 1023 or 1023-EZ) (Ohio values shown) | N09 | Form 1023 fee, $600; the cheaper 1023-EZ needs receipts at or under USD 50,000 in each year | One time, Year 1 month 3 | $600 | $0 | $0 | $0 | (a) published fee; form follows receipts | Own (OH), Own (NV) |
| Annual IRS return preparation (Ohio values shown) | N09 | Form 990: 20 h × $58.76 an hour = $1,175.20 a year | Yearly from Year 2, month 5 | $0 | $1,175 | $1,175 | $1,175 | (b) published benchmark; form follows receipts | Own (OH), Own (NV) |
| Ohio Attorney General charitable registration (Ohio values shown) | N09 | Fee follows the prior year's contributions (under $5,000 $0; under $25,000 $50; under $50,000 $100; above that $200): $200 a year at this tier | Yearly from Year 2, month 5 | $0 | $200 | $200 | $200 | (b) published fee; bracket follows receipts | Own (OH) |

#### Inside the bundled lines

Each bundled line above, item by item, in the expected scenario. Usage lines show the base amount; lean halves it and stress doubles it.

| Line | Item | Unit price | Quantity | Amount |
| --- | --- | ---: | --- | ---: |
| Leaderboard hosting, staging and production | Virtual machines | $48 | 1 a month | $48 |
| Leaderboard hosting, staging and production | Managed databases | $30.30 | 1 a month | $30.30 |
| Leaderboard hosting, staging and production | Backups | $14.40 | 1 a month | $14.40 |
| Leaderboard hosting, staging and production | Data exports | $20 | 1 a month | $20 |
| Leaderboard hosting, staging and production | **Planned total a month** |  |  | **$112.70** |
| Leaderboard hosting, staging and production | Stress: #20's all-in ceiling replaces the four | $200 | 1 a month | $200 |
| Cloud device minutes on Developer Device Platform | Physical device minutes | $0.20 | 1,200 a month | $240 |
| Cloud device minutes on Developer Device Platform | Emulator minutes | $0.06 | 2,400 a month | $144 |
| Cloud device minutes on Developer Device Platform | **Total a month, before the scenario multiplier** |  |  | **$384** |
| Shared device lab: two Android and two Apple test devices plus a Mac build host | Pixel 10a | $599 | 1 | $599 |
| Shared device lab: two Android and two Apple test devices plus a Mac build host | Pixel Tablet, 128 GB, tablet only | $399 | 1 | $399 |
| Shared device lab: two Android and two Apple test devices plus a Mac build host | iPhone 17e | $599 | 1 | $599 |
| Shared device lab: two Android and two Apple test devices plus a Mac build host | iPad (A16) | $449 | 1 | $449 |
| Shared device lab: two Android and two Apple test devices plus a Mac build host | Mac mini (M4) build host | $799 | 1 | $799 |
| Shared device lab: two Android and two Apple test devices plus a Mac build host | **Total** |  |  | **$2,845** |
| #49 evaluation study runs | Mid rate point, one attempt: 3,000 input tokens at $2 per million + 1,500 output tokens at $10 per million | $0.021 | 288 attempts | $6.05 |
| #49 evaluation study runs | High rate point, one attempt: 3,000 input tokens at $5 per million + 1,500 output tokens at $30 per million | $0.06 | 288 attempts | $17.28 |
| #49 evaluation study runs | **Total per study, before the scenario multiplier** |  |  | **$23.33** |
| #61 empirical GPU measurement campaigns | A100-80GB GPU hours: Four named OLMoE-1B-7B MoE cases (M1-M4) and the 8,192-position boundary case: five single-GPU cells named in #61, three runs each at one modeled GPU-hour per run | $2.09 | 15 h | $31.35 |
| #61 empirical GPU measurement campaigns | A100-80GB GPU hours: Multi-GPU G1 cell named in #61: three runs at two modeled GPU-hours per run (two GPUs assumed) | $2.09 | 6 h | $12.54 |
| #61 empirical GPU measurement campaigns | A100-80GB GPU hours: Planning allowance for two assumed single-GPU cases, not cells specified by #61: three runs each at one modeled GPU-hour per run | $2.09 | 6 h | $12.54 |
| #61 empirical GPU measurement campaigns | Storage, per GB-month | $0.07 | 50 GB × 1 month | $3.50 |
| #61 empirical GPU measurement campaigns | **Total per campaign, before the scenario multiplier** |  |  | **$59.93** |
| Nevada articles and initial list | Articles of incorporation | $50 | 1 | $50 |
| Nevada articles and initial list | Initial list of officers | $50 | 1 | $50 |
| Nevada articles and initial list | **Total** |  |  | **$100** |
| Catalog pipeline worker and artifact storage | Small worker, 0.5 CPU / 512 MB | $7 | 1 | $7 |
| Catalog pipeline worker and artifact storage | Object storage, 250 GiB with 1 TiB transfer | $5 | 1 | $5 |
| Catalog pipeline worker and artifact storage | **Total a month** |  |  | **$12** |
| Yearly in-person meetup | Round-trip airfare, average fare | $549 | 14 attendees | $7,686 |
| Yearly in-person meetup | Lodging and meals: GSA FY2027 standard per diem for three nights (low) to a planning scenario of four nights at the top GSA meals rate (high), not a confirmed cost ($7,602 to $11,480; expected uses the midpoint, $9,541) | $9,541 | 1 group | $9,541 |
| Yearly in-person meetup | **Total per meetup** |  |  | **$17,227** |

#### Year 1 by month

Expected scenario under a 501(c)(3) fiscal sponsor (SPI, or SFC once eligible; the net is the same): every line item with Year 1 cash on this route, then the totals. Blank cells are months with no payment. Cells are rounded to whole dollars; totals use exact cents. Unknown lines are listed under (c).

| Net cash, SPI | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 | M9 | M10 | M11 | M12 | Year 1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Leaderboard hosting, staging and production | $113 | $113 | $113 | $113 | $113 | $113 | $113 | $113 | $113 | $113 | $113 | $113 | $1,352 |
| Existing GoDaddy cPanel shared hosting for the static site | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $144 |
| Apple Developer Program membership | $99 |  |  |  |  |  |  |  |  |  |  |  | $99 |
| Google Play developer registration | $25 |  |  |  |  |  |  |  |  |  |  |  | $25 |
| Cloud device minutes on Developer Device Platform | $384 | $384 | $384 | $384 | $384 | $384 | $384 | $384 | $384 | $384 | $384 | $384 | $4,608 |
| Shared device lab: two Android and two Apple test devices plus a Mac build host |  | $2,845 |  |  |  |  |  |  |  |  |  |  | $2,845 |
| #49 evaluation study runs | $23 | $23 | $23 | $23 | $23 | $23 | $23 | $23 | $23 | $23 | $23 | $23 | $280 |
| #61 empirical GPU measurement campaigns |  |  | $60 |  |  | $60 |  |  | $60 |  |  | $60 | $240 |
| Independent security review |  |  |  | $7,258 |  |  |  |  |  |  |  |  | $7,258 |
| Independent accessibility review |  |  |  |  |  |  |  |  |  | $7,640 |  |  | $7,640 |
| Legal review of the host or sponsor agreement | $448 |  |  |  |  |  |  |  |  |  |  |  | $448 |
| Shared planner API and database on Render | $150 | $150 | $150 | $150 | $150 | $150 | $150 | $150 | $150 | $150 | $150 | $150 | $1,800 |
| Catalog pipeline worker and artifact storage | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $12 | $144 |
| Live captioning (CART) for education sessions |  | $1,088 |  | $1,088 |  | $1,088 |  | $1,088 |  | $1,088 |  | $1,088 | $6,528 |
| Yearly in-person meetup |  |  |  |  |  |  |  |  |  |  |  | $17,227 | $17,227 |
| Project T-shirts, one per meetup attendee |  |  |  |  |  |  |  |  |  |  | $163 |  | $163 |
| Program coordinator (charter role) |  | $12,454 | $12,454 | $12,454 | $12,454 | $12,454 | $12,454 | $12,454 | $12,454 | $12,454 | $12,454 | $12,454 | $136,994 |
| Part-time core maintainers |  |  | $35,434 | $35,434 | $35,434 | $35,434 | $35,434 | $35,434 | $35,434 | $35,434 | $35,434 | $35,434 | $354,337 |
| Paid positions sized from the assignable-account count |  |  | $106,301 | $106,301 | $106,301 | $106,301 | $106,301 | $106,301 | $106,301 | $106,301 | $106,301 | $106,301 | $1,063,010 |
| Contributor stipends |  |  |  |  |  |  | $16,200 |  | $19,800 |  |  |  | $36,000 |
| Financial authority (charter role) |  | $2,180 | $2,180 | $2,180 | $2,180 | $2,180 | $2,180 | $2,180 | $2,180 | $2,180 | $2,180 | $2,180 | $23,981 |
| Legal reviewer (charter role) |  | $1,664 | $1,664 | $1,664 | $1,664 | $1,664 | $1,664 | $1,664 | $1,664 | $1,664 | $1,664 | $1,664 | $18,304 |
| Independent research reviewer (charter role) |  | $2,924 | $2,924 | $2,924 | $2,924 | $2,924 | $2,924 | $2,924 | $2,924 | $2,924 | $2,924 | $2,924 | $32,165 |
| Operating owner (charter role) |  | $5,165 | $5,165 | $5,165 | $5,165 | $5,165 | $5,165 | $5,165 | $5,165 | $5,165 | $5,165 | $5,165 | $56,819 |
| Research engineer |  |  | $6,265 | $6,265 | $6,265 | $6,265 | $6,265 | $6,265 | $6,265 | $6,265 | $6,265 | $6,265 | $62,651 |
| Education program lead |  |  | $2,018 | $2,018 | $2,018 | $2,018 | $2,018 | $2,018 | $2,018 | $2,018 | $2,018 | $2,018 | $20,176 |
| Fundraising and grant writing |  | $3,780 | $3,780 | $3,780 | $3,780 | $3,780 | $3,780 | $3,780 | $3,780 | $3,780 | $3,780 | $3,780 | $41,584 |
| AI-assisted development seats for paid developers |  |  | $550 | $550 | $550 | $550 | $550 | $550 | $550 | $550 | $550 | $550 | $5,500 |
| Recurring (b) | $793 | $29,950 | $179,489 | $187,775 | $179,429 | $180,577 | $195,629 | $180,517 | $199,289 | $188,157 | $179,592 | $197,804 | $1,899,004 |
| One-time (b) | $473 | $2,845 | $0 | $0 | $0 | $0 | $0 | $0 | $0 | $0 | $0 | $0 | $3,318 |
| **Total (b)** | $1,267 | $32,795 | $179,489 | $187,775 | $179,429 | $180,577 | $195,629 | $180,517 | $199,289 | $188,157 | $179,592 | $197,804 | $1,902,323 |
| Of which (a) | $399 | $275 | $275 | $275 | $275 | $275 | $275 | $275 | $275 | $275 | $275 | $275 | $3,420 |

#### Totals (a), (b) and (c)

Net cash under a 501(c)(3) fiscal sponsor (SPI, or SFC once eligible; the net is the same). (a) is lines with a real price or existing estimate; (b) adds planning assumptions.

| Scenario | (a) Year 1 | (b) Year 1 | of which one-time | (b) Year 2 | (b) Year 3 | (b) Ongoing/yr |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Lean | $2,820 | $1,897,220 | $3,318 | $2,223,414 | $2,223,204 | $2,223,309 |
| Expected | $3,420 | $1,902,323 | $3,318 | $2,228,517 | $2,228,307 | $2,228,412 |
| Stress | $5,068 | $1,911,037 | $3,318 | $2,237,231 | $2,237,021 | $2,237,126 |

**(c) Unknown, never counted as zero:** Leaderboard usage, monitoring, taxes and restore overlap; Migration, return or exit work; Paid source or evidence licensing; Insurance for project activities and events without our own entity (Community, OSC, SFC, SPI only); Host payout and outgoing transaction costs (OSC, SFC, SPI only); Sales and use taxes on purchases; Income and self-employment tax on money received personally (Community only); Catalog release signing; Communications kit beyond apparel.

#### Operating budget by category

Expected scenario under a 501(c)(3) fiscal sponsor (SPI, or SFC once eligible; the net is the same). Every line item above sits in one category. Unknown lines are counted beside their category, never added. Fees and gross depend on the host, so those rows name it: SPI (5% host fee), then SFC (10% host fee).

| Category | Year 1 | Year 2 | Year 3 | Full year | Share of full year | Unknown lines |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Paid roles | $1,810,022 | $2,138,224 | $2,138,224 | $2,138,224 | 96.0% |  |
| Contributor stipends | $36,000 | $36,000 | $36,000 | $36,000 | 1.6% |  |
| Professional services by the hour | $21,874 | $21,426 | $21,426 | $21,426 | 1.0% |  |
| Hosting, software and cloud services | $8,940 | $10,040 | $10,040 | $10,040 | 0.5% | 3 |
| Device testing | $4,608 | $4,608 | $4,608 | $4,608 | 0.2% |  |
| Research compute | $520 | $520 | $520 | $520 | 0.0% |  |
| Equipment | $2,845 | $0 | $0 | $0 | 0.0% |  |
| Domain and developer memberships | $124 | $309 | $99 | $204 | 0.0% |  |
| Meetups and travel | $17,227 | $17,227 | $17,227 | $17,227 | 0.8% |  |
| Communications and apparel | $163 | $163 | $163 | $163 | 0.0% | 1 |
| Insurance | Unknown | Unknown | Unknown | Unknown | — | 1 |
| Bookkeeping, payroll and payment services | Unknown | Unknown | Unknown | Unknown | — | 1 |
| Data and evidence licensing | Unknown | Unknown | Unknown | Unknown | — | 1 |
| Taxes | Unknown | Unknown | Unknown | Unknown | — | 1 |
| **Operating cost (net)** | **$1,902,323** | **$2,228,517** | **$2,228,307** | **$2,228,412** | 100.0% | 8 |
| Host fee, SPI (5%) | $100,865 | $118,161 | $118,150 | $118,155 |  |  |
| Card processing, SPI | $14,121 | $16,543 | $16,541 | $16,542 |  |  |
| **Funding to raise (gross), SPI** | **$2,017,309** | **$2,363,221** | **$2,362,998** | **$2,363,109** |  |  |
| Funding to raise (gross), SFC (10%) | $2,130,261 | $2,495,540 | $2,495,305 | $2,495,422 |  |  |

#### Budget by function

Expected scenario under a 501(c)(3) fiscal sponsor (SPI, or SFC once eligible; the net is the same). Each line is assigned to the function it serves, as a nonprofit's Form 990 statement of functional expenses does. The coordinator is split evenly between program work and management. These are my planning assumptions, for the team to adjust. Overhead is management and general plus fundraising. Fees and gross depend on the host, so those rows name it: SPI (5% host fee), then SFC (10% host fee).

| Function | Year 1 | Full year | Share of full year |
| --- | ---: | ---: | ---: |
| Program | $1,749,508 | $2,062,194 | 92.5% |
| Management and general | $111,231 | $120,853 | 5.4% |
| Fundraising | $41,584 | $45,365 | 2.0% |
| **Operating cost (net)** | **$1,902,323** | **$2,228,412** | 100.0% |
| Host fee and card processing, on top, SPI (5%) | $114,987 | $134,697 | 5.7% of gross |
| The same at SFC (10%), instead | $227,938 | $267,010 | 10.7% of gross |

#### Funding plan

Expected scenario, raised through SPI (5% host fee). Through SFC (10% host fee), a full year needs $2,495,422 instead. Small gifts pay card fees and grants arrive by bank transfer, as the gross-up assumes. At a $50 average gift, a full year takes about 788 small gifts a month. The candidates below say who might give.

| Source | Year 1 | Year 2 | Year 3 | Full year | A month, full year |
| --- | ---: | ---: | ---: | ---: | ---: |
| Small online gifts (20% of receipts) | $403,462 | $472,644 | $472,600 | $472,622 | $39,385 |
| Grants and large gifts | $1,613,847 | $1,890,576 | $1,890,398 | $1,890,487 | $157,541 |
| **Total to raise (gross), SPI** | **$2,017,309** | **$2,363,221** | **$2,362,998** | **$2,363,109** | **$196,926** |

#### Cash flow, Year 1

Expected scenario under a 501(c)(3) fiscal sponsor (SPI, or SFC once eligible; the net is the same). Money comes in evenly through the year, net of any host fee and of card processing; costs go out in the months the line items say. Cash never goes below zero, so Year 1 needs no starting cash before any reserve.

| Year 1 cash | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 | M9 | M10 | M11 | M12 | Year 1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Money in, after fees | $158,527 | $158,527 | $158,527 | $158,527 | $158,527 | $158,527 | $158,527 | $158,527 | $158,527 | $158,527 | $158,527 | $158,527 | $1,902,323 |
| Money out | $1,267 | $32,795 | $179,489 | $187,775 | $179,429 | $180,577 | $195,629 | $180,517 | $199,289 | $188,157 | $179,592 | $197,804 | $1,902,323 |
| Net for the month | $157,260 | $125,732 | −$20,962 | −$29,248 | −$20,902 | −$22,050 | −$37,102 | −$21,990 | −$40,762 | −$29,630 | −$21,066 | −$39,277 | $0 |
| **Cash position** | **$157,260** | **$282,992** | **$262,030** | **$232,782** | **$211,879** | **$189,829** | **$152,726** | **$130,736** | **$89,973** | **$60,343** | **$39,277** | **$0** | **$0** |

#### Years 2 and 3 with raises and inflation

Expected scenario under a 501(c)(3) fiscal sponsor (SPI, or SFC once eligible; the net is the same). Wage-linked lines rise with civilian total compensation in the Employment Cost Index (3.4% over the year to September 2026); other purchases rise with all-items CPI-U (3.7% over the year to September 2026, raised by energy; the index less food and energy rose 2.6%). Stipends and government fees stay as set. Year 1 is at today's prices, Year 2 one year of growth, Year 3 two. The core plan stays in today's prices. Fees and gross depend on the host, so those rows name it: SPI (5% host fee), then SFC (10% host fee).

|  | Year 2, today's prices | Year 2, with raises and inflation | Year 3, today's prices | Year 3, with raises and inflation |
| --- | ---: | ---: | ---: | ---: |
| Paid roles and hourly services (+3.4% a year) | $2,159,650 | $2,233,078 | $2,159,650 | $2,309,003 |
| Other purchases (+3.7% a year) | $32,867 | $34,083 | $32,657 | $35,118 |
| Stipends and government fees (unchanged) | $36,000 | $36,000 | $36,000 | $36,000 |
| **Operating cost (net)** | **$2,228,517** | **$2,303,161** | **$2,228,307** | **$2,380,121** |
| Funding to raise (gross), SPI | $2,363,221 | $2,442,377 | $2,362,998 | $2,523,988 |
| Funding to raise (gross), SFC (10%) | $2,495,540 | $2,579,128 | $2,495,305 | $2,665,309 |

#### Gross funding needed by route

Expected scenario. Gross is the smallest amount that still covers net cash (b) after the host fee and payment processing. It excludes Unknown lines, so it is a floor.

| Route | Net Year 1 (b) | Host fee | Processing | Gross Year 1 | Gross Year 2 | Gross Year 3 | Gross ongoing/yr | Unknown lines |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Community (before income tax) | $1,904,431 | $0 | $13,425 | **$1,917,856** | $2,247,139 | $2,246,927 | $2,247,033 | 8 |
| OSC | $1,902,323 | $213,026 | $14,912 | **$2,130,261** | $2,495,540 | $2,495,305 | $2,495,422 | 8 |
| SFC | $1,902,323 | $213,026 | $14,912 | **$2,130,261** | $2,495,540 | $2,495,305 | $2,495,422 | 8 |
| SPI | $1,902,323 | $100,865 | $14,121 | **$2,017,309** | $2,363,221 | $2,362,998 | $2,363,109 | 8 |
| Own (OH) | $1,907,831 | $0 | $13,449 | **$1,921,280** | $2,250,129 | $2,249,918 | $2,250,023 | 6 |
| Own (NV) | $1,907,832 | $0 | $13,449 | **$1,921,281** | $2,249,978 | $2,249,767 | $2,249,872 | 6 |

#### IRS thresholds

These bind only if we form our own nonprofit; under a host, the host files and our receipts count toward its totals.

| Route | Exemption application | Gross receipts Y1 / Y2 / Y3 | Return for Y1 | Return for Y2 | Return for Y3 | Ongoing return |
| --- | --- | --- | --- | --- | --- | --- |
| Own (OH) | Form 1023 ($600) | $1,921,280 / $2,250,129 / $2,249,918 | 990 | 990 | 990 | 990 |
| Own (NV) | Form 1023 ($600) | $1,921,281 / $2,249,978 / $2,249,767 | 990 | 990 | 990 | 990 |

Forms are chosen from receipts alone, so the cheaper ones are assumptions. Form 1023-EZ also needs assets of USD 250,000 or less and a clean eligibility worksheet, and Form 990-EZ needs year-end assets under USD 500,000. Assets and the worksheet are Unknown: Form 1023 would cost USD 325 more, and a full Form 990 takes longer to prepare.

If the headline route's gross were our own nonprofit's receipts, they would cross the Form 1023-EZ USD 50,000 receipts limit and the USD 200,000 line that requires the full Form 990.

#### Paid roles

Roles only: every role is unfilled, with no names and no commitments. The loaded rate is the BLS median wage times the BLS employer-cost ratio for the schedule.

| Role | Need | Hours | FTE | Median wage (BLS, May 2025) | Cost ratio | Loaded rate | Year 1 | Ongoing/yr |
| --- | --- | --- | ---: | --- | --- | ---: | ---: | ---: |
| Program coordinator (charter role) | N09, N15 | 1 × 40 h/week from month 2 | 1.00 | Project Management Specialists (13-1082): $49.19 | full-time | $71.85 | $136,994 | $149,448 |
| Part-time core maintainers | N15 | 5 × 20 h/week from month 3 | 2.50 | Software Developers (15-1252): $65.38 | part-time | $81.77 | $354,337 | $425,204 |
| Paid positions sized from the assignable-account count | N15 | 15 × 20 h/week from month 3 | 7.50 | Software Developers (15-1252): $65.38 | part-time | $81.77 | $1,063,010 | $1,275,612 |
| Contributor stipends | N15 | 12 stipends a year |  | GSoC medium base $3,000 | not wages | fixed amount | $36,000 | $36,000 |
| Financial authority (charter role) | N09, N15 | 1 × 10 h/week from month 2 | 0.25 | Accountants and Auditors (13-2011): $40.23 | part-time | $50.31 | $23,981 | $26,161 |
| Legal reviewer (charter role) | N09, N15 | 1 × 4 h/week from month 2 | 0.10 | Lawyers (23-1011): $76.76 | part-time | $96.00 | $18,304 | $19,968 |
| Independent research reviewer (charter role) | N06, N15 | 1 × 8 h/week from month 2 | 0.20 | Computer and Information Research Scientists (15-1221): $67.45 | part-time | $84.35 | $32,165 | $35,090 |
| Operating owner (charter role) | N01, N10, N15 | 1 × 20 h/week from month 2 | 0.50 | Network and Computer Systems Administrators (15-1244): $47.66 | part-time | $59.60 | $56,819 | $61,984 |
| Research engineer | N06, N15 | 1 × 20 h/week from month 3 | 0.50 | Data Scientists (15-2051): $57.80 | part-time | $72.29 | $62,651 | $75,182 |
| Education program lead | N12, N15 | 1 × 10 h/week from month 3 | 0.25 | Instructional Coordinators (25-9031): $37.23 | part-time | $46.56 | $20,176 | $24,211 |
| Fundraising and grant writing | N16, N15 | 1 × 20 h/week from month 2 | 0.50 | Fundraisers (13-1131): $34.88 | part-time | $43.62 | $41,584 | $45,365 |
| **Total** |  |  | **13.30** |  |  |  | **$1,846,022** | **$2,174,224** |

#### Reserve and contingency options

Choices for the team, not adopted. Each cell shows the amount and, in brackets, the extra gross funding needed to raise it on that route. Contingency is an allowance on (b), excluding the N01 ceiling in stress. A reserve is a cash stock built once from ongoing recurring cost; it is never added to the monthly or yearly totals.

| Route | 5% contingency, Year 1 | 10% contingency, Year 1 | 3-month reserve, cash on hand | 6-month reserve, cash on hand |
| --- | ---: | ---: | ---: | ---: |
| Community (before income tax) | $95,222 ($95,893 gross) | $190,443 ($191,786 gross) | $557,826 ($561,758 gross) | $1,115,652 ($1,123,517 gross) |
| OSC | $95,116 ($106,513 gross) | $190,232 ($213,026 gross) | $557,103 ($623,856 gross) | $1,114,206 ($1,247,711 gross) |
| SFC | $95,116 ($106,513 gross) | $190,232 ($213,026 gross) | $557,103 ($623,856 gross) | $1,114,206 ($1,247,711 gross) |
| SPI | $95,116 ($100,865 gross) | $190,232 ($201,731 gross) | $557,103 ($590,777 gross) | $1,114,206 ($1,181,555 gross) |
| Own (OH) | $95,392 ($96,064 gross) | $190,783 ($192,128 gross) | $558,568 ($562,506 gross) | $1,117,137 ($1,125,012 gross) |
| Own (NV) | $95,392 ($96,064 gross) | $190,783 ($192,128 gross) | $558,531 ($562,468 gross) | $1,117,062 ($1,124,936 gross) |

#### Candidate funding sources

Candidates from `data/opportunities.json`, not income.

| Source | Type | Currency | Need | Routes | Route and gates |
| --- | --- | --- | --- | --- | --- |
| Sponsors for organizations — GitHub | donation_channel | USD | N09 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Works for an individual or through a fiscal host; organization sponsors pay up to 6% in GitHub fees. Setup is on hold until the recipient, authority and payout route are settled. |
| Secure Open Source Fund — GitHub | cash_grant_and_security_support | USD | N08 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | USD 10,000 per project in tranches to invited maintainers; maintainer and project fit unverified. Fits the review lines. |
| PESOSE (NSF 26-506) — National Science Foundation | cash_grant | not stated | N06, N15 | Own (OH), Own (NV) | Deadline 2027-03-02, 17:00 in the submitting organization's time zone. Needs an eligible institution or our own recognized nonprofit; an informal applicant is ineligible. |
| Open Source in Science — Alfred P. Sloan Foundation | cash_grant | not stated | N06, N15 | SFC, SPI, Own (OH), Own (NV) | Discretionary, letter-of-inquiry route; amount, currency and applicant terms not established. |
| New Media — Alfred P. Sloan Foundation | cash_grant | USD | N12 | SFC, SPI, Own (OH), Own (NV) | Restricted public-engagement grant; the form asks about a fiscal agent. Grantee and scope unverified. |
| Causes Portal / workplace giving channel — Benevity | workplace_giving_channel | not stated | N09 | SFC, SPI, Own (OH), Own (NV) | Workplace giving; needs a registered charitable recipient. Applicant validation unknown. |
| Certified nonprofit donation fundraiser — GoFundMe | Donations administered through the actual certified nonprofit/partner route; no PYA charitable or fund entitlement established | not stated | N09, N13 | SFC, SPI, Own (OH), Own (NV) | Needs a recognized nonprofit or host as beneficiary; certification and agreement unverified. |

#### Could lower cash needs if awarded

Credits, waivers, donated tools and services. Never subtracted from any total.

| Source | Type | Currency | Need | Routes | Route and gates |
| --- | --- | --- | --- | --- | --- |
| Free product access for public repositories — CodeRabbit | software_access | not stated | N08 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Free review for public repositories; quotas vary. Complements, but doesn't replace, an independent review. |
| Open Source plan — Netlify | cloud_service | not stated | N02 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Free plan for qualifying noncommercial project sites; would replace GoDaddy hosting only if we migrate. |
| Project Alexandria (formerly OSS Sponsorship) — Cloudflare | cloud_credit | not stated | N02, N11 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Discretionary yearly credits (Workers, Pages, R2); applicant, rights and account authority unverified. |
| Cloud Credits for Open Source — AWS | cloud_credit | not stated | N01, N10, N11 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Discretionary credits; amount and term unknown. Using them would mean moving hosting off the current providers. |
| Fast Forward — Fastly | cloud_service | not stated | N01, N02 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Free or discounted delivery services for selected projects; only for an evidenced content-delivery gap. |
| Researcher Access Program — OpenAI | api_credit | not stated | N06 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Up to USD 1,000 in one-year API credits for a qualifying study; applicant and study gates open. |
| External Researcher Access Program — Anthropic | api_credit | not stated | N06 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Typically about USD 1,000 in API credit; investigator, scope and terms gates open. |
| Public free-plan inference allowance — Groq | api_free_tier | not stated | N06 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Free-plan rate limits for open-weight models; publication of comparison results deferred. |
| Sponsored security review facilitation — OSTIF | security_service | not stated | N08 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Facilitated security engagements, case by case; funding not guaranteed. |
| AMD Developer Cloud complimentary credit — AMD | gpu_credit | not stated | N06 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Initial USD 100 GPU credit for matching developer work. |
| Community GPU Grants for Spaces — Hugging Face | in_kind_compute | not stated | N06 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Hardware upgrades for a specific Space; needs an evidenced Space and GPU need. |
| Gemini Academic Program — Google | api_credit | not stated | N06 | Own (OH), Own (NV) | Needs an academic affiliation; a fiscal host doesn't supply one. |
| Apple Developer Program fee waiver — Apple | software_fee_waiver | USD | N04 | Own (OH), Own (NV) | Waives the USD 99 membership for a qualifying nonprofit with its own legal entity. |
| Annual Azure nonprofit grant — Microsoft | cloud_credit | USD | N01, N10 | Own (OH), Own (NV) | USD 2,000 yearly credit headline; needs our own recognized nonprofit and validation. |
| Google for Nonprofits — United States — Google | nonprofit_product_access | not stated | N09 | Own (OH), Own (NV) | Product access only after our own 501(c)(3) recognition and validation. |
| Taproot Plus pro bono matching — Taproot Foundation | professional_service | not stated | N09, N16 | SFC, SPI, Own (OH), Own (NV) | Pro bono professional matching; explicitly includes fiscally sponsored organizations. |
| FOSS legal and governance services — Software Freedom Law Center | legal_service | not stated | N09 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Specialist legal help if accepted; intake unassessed. |
| Summer of Code mentoring organization — Google | mentorship_program | not stated | N15 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Google pays contributor stipends directly if we're accepted as a mentoring organization; intake is annual. |
| Licenses for Open Source Development — JetBrains | software_license | not stated | N17 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Free IDE licenses for noncommercial open-source development. |
| Refurbished Hardware (RHW) — TechSoup | Conditional refurbished equipment access with fees; no verified loan offer or received gift | not stated | N04, N05 | Own (OH), Own (NV) | Refurbished hardware with fees; the U.S. fiscally sponsored route is ineligible. |
| Get Computers — organizational equipment distribution — Computer Aid International | Conditional refurbished equipment access with fees; no verified loan offer or received gift | not stated | N04, N05 | Community, OSC, SFC, SPI, Own (OH), Own (NV) | Conditional refurbished equipment with fees; beneficiary fit unverified. |
<!-- generated:tier:full:end -->

## Risk indicators

Measured with the method in [`risk-indicators.md`](../risk-indicators.md), under each tier's headline route in the expected scenario. The method calculates an indicator only from actual records: receipts, activated benefits, and accepted lists of workloads and operations. The project has none of these yet, so every indicator is Unknown in every tier. Unknown is neither zero nor a pass.

<!-- generated:risks:start -->
| Indicator | Result in every tier | Why |
| --- | --- | --- |
| Cash concentration | Unknown | No cash has been received or committed, so there is no denominator. |
| Essential-resource dependence | Unknown | No accepted essential-workload list or review of viable alternatives ([#50](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/50)). |
| Expiring support | Unknown | No activated-benefit inventory ([#69](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/69)). The totals never count a credit or free quota. |
| Restricted-fund exposure | Unknown | No cash balances, restrictions or obligations are recorded. |
| Exit cost | Unknown | #20's migration and exit line is still unpriced, and no export or replacement has been tested. |
| Sponsor influence | Unknown | No candidate's terms have had the clause-level review, and none have been accepted. Any term touching rankings, results or editorial control blocks acceptance. |
| Overage and renewal | Unknown | No spend caps, actual limits or renewal authority are recorded for any service. |
| Ownership continuity | Unknown | No accepted list of critical operations or continuity arrangements ([#69](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/69)). A funded role is not a filled one. |
<!-- generated:risks:end -->

The method keeps known subtotals beside an Unknown result. These come from the plan itself, and none of them is a lower-risk result. The [charter](../charter.md)'s five required roles are the program coordinator, financial authority, legal reviewer, independent research reviewer and operating owner.

<!-- generated:risk-subtotals:start -->
| Indicator: what the plan already shows | Bootstrap | Light | Moderate | Substantial | Fully funded |
| --- | --- | --- | --- | --- | --- |
| Essential-resource dependence: hosting and device-testing services, by the provider they're priced on | GoDaddy (1) | DigitalOcean (2), Render (2), GoDaddy (1), Google (1) | DigitalOcean (2), Render (2), GoDaddy (1), Google (1) | DigitalOcean (2), Render (2), GoDaddy (1), Google (1) | DigitalOcean (2), Render (2), GoDaddy (1), Google (1) |
| Expiring support: listed benefits with an end date | Test Lab no-cost testing allowance, ends 2027-09-30 | Test Lab no-cost testing allowance, ends 2027-09-30 | None | None | None |
| Overage and renewal: the stress scenario's increase in ongoing cost | None | 33.4% ($2,823 a year) | 4.0% ($3,784 a year) | 1.6% ($5,596 a year) | 0.4% ($8,714 a year) |
| Ownership continuity: paid positions funded and filled | None | None | 1 funded, 0 filled | 5 funded, 0 filled | 28 funded, 0 filled |
| Ownership continuity: the charter's five required roles with funding | 0 of 5 | 0 of 5 | 1 of 5 | 1 of 5 | 5 of 5 |
<!-- generated:risk-subtotals:end -->

## Proposed three-year path

This is a proposal, not an adopted plan. Each step happens only when its trigger is met. The project steps back down a tier when committed funding for the next twelve months falls below the current tier's ongoing gross on the route in use, at three monthly reviews in a row.

| When (relative) | Tier | Trigger to move up |
| --- | --- | --- |
| Year 1, from month 1 | Bootstrap | Starts now. Record what the domain and hosting actually cost and who pays. |
| Year 1, around month 4-6 | Light | The leaderboard's deployment gates ([leaderboard #25](https://github.com/Pick-Your-AI/pick-your-ai-leaderboard/issues/25)) and the planner API's service-baseline gates pass; a host (OSC or SPI) accepts us, or another route is settled; and committed money covers Light's Year 1 gross on that route plus the chosen reserve. |
| Year 2 | Moderate | A 501(c)(3) sponsor agreement (SPI, or SFC once eligible) is signed, or our own nonprofit is formed and its Form 1023 filed; at least twelve months of Moderate's ongoing gross is committed, for example from a grant award; and the coordinator's role description is accepted under the charter. |
| Year 3, if triggered | Substantial | Moderate has run at least six months; at least two independent funders supply the cash, none more than half; twelve months of Substantial's ongoing gross and a three-month reserve are committed; and the device-lab need is evidenced by the Android and Apple device matrices. |
| After Year 3 | Fully funded | Multi-year commitments cover twelve months of the full tier's ongoing gross plus a six-month reserve, and the charter roles have accepted mandates. |

Candidate sources with near dates: NSF PESOSE's deadline is 2027-03-02 at 17:00 in the submitting organization's time zone and needs an eligible institution or our own recognized nonprofit. NLnet's second call is open until 2027-01-03 at 12:00 CET (11:00 UTC), per the NLNET-CODESUPPLY record in `data/opportunities.json` (checked 2026-12-14).

## Price rechecks

Prices recorded in the repositories in October, rechecked on 2026-12-01.

<!-- generated:rechecks:start -->
| Item | Recorded in the repositories | Checked 2026-12-01 | Changed | Sources |
| --- | --- | --- | --- | --- |
| DigitalOcean Basic droplet, 2 vCPU / 4 GiB | USD 24.00/month (leaderboard plan, 2026-10-19) | USD 24.00/month; billing became per-second on 2026-01-01 | No | DO-DROPLETS |
| DigitalOcean Managed PostgreSQL, 1 GiB | USD 15.15/month | USD 15.15/month | No | DO-DATABASES |
| DigitalOcean daily droplet backups | 30% of droplet cost | 30% of droplet cost | No | DO-BACKUPS |
| Render (planner API) | USD 100-200/month provisional envelope (2026-10-18) | Pro workspace USD 25/month flat (replaced Professional at USD 19 per member on 2026-04-23) plus compute; 1 CPU / 2 GB service USD 25/month. A production build-up is about USD 77/month and about USD 124 with continuous staging, so the envelope still holds. | Yes | RENDER-PRICING, RENDER-CHANGELOG |
| IRS Form 1023 / 1023-EZ user fees | USD 600 / USD 275 (Rev. Proc. 2026-5) | USD 600 / USD 275 | No | SHARED-20 |
| Apple Developer Program | USD 99/year | USD 99/year | No | APPLE-DEVELOPER |
| Firebase Test Lab | No-cost daily quota; USD 1 per virtual and USD 5 per physical device-hour | Deprecated; shuts down 2027-09-30. Developer Device Platform matches Test Lab rates through 2027-04-30, then USD 0.20 per physical and USD 0.06 per emulator device-minute (USD 12 and USD 3.60 an hour) and requires billing. | Yes | TEST-LAB-FAQ, DDP-PRICING |
| Google Play registration | USD 25 one time | USD 25 one time | No | GOOGLE-PLAY |
| Fiscal host fees | OSC 10%, SFC 10%, SPI 5% | Unchanged | No | OSC-FEES-RECHECK, SFC-RECHECK, SPI-RECHECK |
| GitHub Actions, public repositories | Standard runners free | Standard runners free; larger runners billed | No | GITHUB-ACTIONS |
<!-- generated:rechecks:end -->

## Method

**Source order.** Each number comes from, in order: actual costs we supply (none yet), estimates already in the repositories, current published prices with a link and check date, and published benchmarks such as wages. Every line carries its basis and source IDs in the JSON. "Unknown" is used only where there is no public basis at all, or the scope hasn't been defined.

**Shared inputs.** The calculator reads N01 hosting, the USD 200 ceiling, legal-route host fees, the Form 1023 and 1023-EZ fees and the lean, expected and stress multipliers from [`operating-budget.json`](../../data/budget/operating-budget.json). It never copies or edits the accepted #20 files.

**Scenarios.** Lean, expected and stress keep #20's meaning inside every tier; they are not tiers. Usage lines (device minutes, #49 runs and #61 campaigns) scale by 0.5, 1 and 2. In stress, the USD 200 N01 ceiling replaces the USD 112.70 planned components and their Unknown extras; it is never added to them. Two provisional ranges keep both ends visible instead of scaling: the planner API's USD 100-200 a month and the meetup's lodging range use the low end in lean, the midpoint in expected and the high end in stress.

**Arithmetic.** Integer cents and #20's rounding rule throughout: nearest cent, exact halves upward, rounded once per line and month, with yearly sums built from the rounded months. Years 2 and 3 use today's prices; no inflation is added.

**People.** A role's loaded hourly rate is the May 2025 BLS median wage times the June 2026 BLS employer-cost ratio for private industry: 1.25 for roles under 30 hours a week and 1.46 for full-time roles and one-off professional services. Monthly cost is the loaded rate × people × weekly hours × 52 ÷ 12. Stipends follow Google Summer of Code's medium base amount.

**Research compute.** The synthetic controls in the compute model (USD 4.70, 9.40 and 18.80) are not used. A #49 study is 288 attempts on each of two routes at an assumed 3,000 input and 1,500 output tokens per attempt, priced at a mid and a higher published per-token rate; those rate points are not route or model choices. A #61 campaign assumes about 27 A100-80GB GPU-hours at three runs per cell: 15 modeled hours for the five single-GPU cells that #61's research notes name (the four OLMoE-1B-7B MoE cases M1-M4 and the 8,192-position boundary case), 6 modeled hours for the two-GPU G1 cell, and a 6-hour planning allowance for two assumed single-GPU cases that #61 does not specify (the named cells and the run count come from #61's research notes; run length, G1's two GPUs and the allowance are planning assumptions) and a month of 50 GB storage at published rates.

**Gross-up.** For each route and year, gross funding is the smallest integer-cent amount G for which G − round(G × h) − round(G × s × (p + f ÷ a)) is at least the net cash need. Here h is the route's host fee from #20, s the share of receipts arriving as small online gifts (100% in Bootstrap and Light, 50% in Moderate, 30% in Substantial and 20% in Fully funded), p and f Stripe's 2.9% + 30 cents, and a an assumed USD 50 average gift. Grants are assumed to arrive by bank transfer with no fee. Gross is calculated per year, so monthly fee rounding could differ by a few cents.

**Fee bases.** #20 records two unresolved fee-base questions that this plan keeps: OSC's fees page charges 10% on external funds entering the project, while its agreement's Exhibit A says all deposits regardless of source; SFC's application FAQ describes 10% of revenue it processes, while its template agreement describes project gross revenue. For outside grants and gifts the bases agree; they differ for internal transfers and revenue that doesn't pass through the host, which this plan doesn't model.

**IRS thresholds.** Gross receipts are gross funding. Form 1023-EZ applies only if receipts are at or under USD 50,000 in each of Years 1 to 3 (and assets at or under USD 250,000); otherwise the USD 600 Form 1023 applies. A year's return follows IRS tests: Form 990-N if receipts are normally USD 50,000 or less (first year at most USD 75,000; two-year average at most USD 60,000; three-year average at most USD 50,000), otherwise Form 990-EZ below USD 200,000 and Form 990 at or above it. The plan picks forms from receipts alone: Form 1023-EZ also needs a clean eligibility worksheet, and Form 990-EZ needs year-end assets under USD 500,000. Assets are Unknown, so the cheaper forms are assumptions. The return is prepared in month 5 of the next year, so Year 1 carries none. Three missed returns in a row cost the exemption automatically.

**Reserve and contingency.** Following #20, contingency is an allowance on the net need, excluding the stress ceiling, which carries its own. A reserve is a cash stock equal to three or six months of ongoing recurring cost, built once and never added to the yearly totals. Both are options for the team, not adopted policy.

**Reproducing the numbers.** `python scripts/tiered_funding_plan.py --check` verifies the JSON, both CSVs and every generated table here. `--write` renders and checks all four outputs before replacing any file, refuses to write over its inputs, the opportunity register or the accepted #20 files, and replaces each file atomically. The four files are not replaced as one transaction: if a write is interrupted, the error names the files already replaced, and rerunning `--write` fixes them.

**Double counting.** The needs ledger's rules hold: the N01 ceiling replaces its allocation; CI is counted once, at zero; hosting backups and exports stay inside N01 while catalog storage is a separate scope; credits, waivers and donated tools are listed but never subtracted; the device lab appears once for both platforms; and Research #39 user-build costs stay out. Host-included accounting is never charged again.

**Business view.** Every line item, including the own-nonprofit filing lines, carries one budget category and one function, so the category and function tables add up to the operating cost (net) exactly; the calculator refuses to render them otherwise. Funding to raise is the route's gross, split into small online gifts and grants or large gifts by the same share the gross-up uses. The Year 1 cash flow spreads that year's net income evenly over twelve months against the months the line items fall in; the low point is the cash to hold at the start. Full-time equivalents count 40 hours a week as one. Raises and inflation are applied only in the escalated Years 2 and 3 tables: wage-linked lines (paid roles and hourly services) grow with the ECI's civilian total compensation, other purchases with all-items CPI-U, and stipends and government fees not at all; growth compounds once a year from today's prices. The rest of the plan stays in today's prices.

## Caveats

- This is a planning model, not legal, tax or financial advice. It doesn't decide a route, state, tier or role.
- Prices were checked on 2026-12-01 (GSA per diem on 2026-12-15 and the domain's prepaid term on 2026-12-08) and will move. Several come from secondary sources (GoDaddy hosting, device prices, Nevada fees and the gift benchmark), the domain's prepaid term and last price come from a joint lead's statement in review, and two BTS pages disagree on the second-quarter 2026 fare.
- Wage-based rates are national medians. Firms usually quote more than a wage-equivalent rate, especially for security and legal work.
- Unknown lines stay outside every total, so gross figures are floors. The largest Unknowns are leaderboard usage and monitoring, insurance off the own-nonprofit routes, purchase taxes and host payout costs.
- I couldn't read Research #61, Education #2, Apple #107 or .github #35 in this session. The #61 campaign size, the education pilot's shape and the communications kit's contents are my assumptions or Unknown until those are read.
- Non-USD amounts, such as NLnet's euro range, stay in their own currency and are never converted or added.
- The accepted #20 files are unchanged. #20's evidence classes have no slot for published prices or planning assumptions; [#193](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/193) proposes adding them rather than editing #20 here.

## Decisions this plan leaves open

- What we actually pay for GoDaddy hosting, the registrar and price for the domain's next two-year term, and any other project costs paid personally.
- When each tier actually starts. Only the domain renewal depends on it, and the plan assumes month 1 is December 2026 until a start date is chosen.
- Which legal route and, for an own nonprofit, which state.
- Whether and when we release the apps (Apple's USD 99 a year and Google Play's USD 25).
- The hours, headcount and stipend sizes for paid roles, including whether Fully funded should fund a position for each of today's 28 assignable accounts and for how many hours a week, and the share of money expected from grants versus small gifts.
- Meetup size and venue, and the reserve and contingency the team wants.
- How each line splits across program, management and fundraising, when grant money would actually arrive, and whether to plan Years 2 and 3 with the BLS raise and inflation rates or others.

## Sources

<!-- generated:sources:start -->
| ID | Publisher | Link | Checked | Evidence | What it supports |
| --- | --- | --- | --- | --- | --- |
| SHARED-20 | Pick Your AI | [Pick Your AI, SHARED-20](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/blob/main/data/budget/operating-budget.json) | 2026-12-01 | accepted repository evidence, read at run time | N01 hosting components and the USD 200 ceiling, legal-route host fees and federal application fees, and the lean/expected/stress multipliers are read from this file, not copied. |
| NEEDS-19 | Pick Your AI | [Pick Your AI, NEEDS-19](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/blob/main/docs/funding/needs-assessment.md) | 2026-12-01 | accepted repository evidence | N01-N09 needs ledger of 2026-10-19 and its double-count rules. |
| HOSTING-LEADERBOARD | Pick Your AI leaderboard | [Pick Your AI leaderboard, HOSTING-LEADERBOARD](https://github.com/Pick-Your-AI/pick-your-ai-leaderboard/blob/main/docs/hosting-architecture.md) | 2026-12-01 | repository estimate | Two droplets, two PostgreSQL clusters, 30% daily backups and a USD 20 export allowance: USD 112.70/month, with a USD 200 same-scope ceiling. |
| ANDROID-SERVICE | Pick Your AI Android | [Pick Your AI Android, ANDROID-SERVICE](https://github.com/Pick-Your-AI/pick-your-ai-android/blob/main/docs/SERVICE_BASELINE.md) | 2026-12-01 | repository estimate | Provisional USD 100-200/month planning envelope for the shared planner API and database on Render; not a quote and not in the needs ledger. |
| ANDROID-ACCEPTANCE | Pick Your AI Android | [Pick Your AI Android, ANDROID-ACCEPTANCE](https://github.com/Pick-Your-AI/pick-your-ai-android/blob/main/docs/ACCEPTANCE_BASELINE.md) | 2026-12-01 | repository evidence | Device matrix: a physical Pixel 6a and Pixel Tablet plus emulators. |
| APPLE-REPO | Pick Your AI Apple | [Pick Your AI Apple, APPLE-REPO](https://github.com/Pick-Your-AI/pick-your-ai-apple) | 2026-12-01 | repository evidence | iPhone and adaptive iPad targets on iOS 17; the physical-device matrix is tracked in Apple #107, which I could not read. |
| WEBSITE-ARCH | Pick Your AI website | [Pick Your AI website, WEBSITE-ARCH](https://github.com/Pick-Your-AI/pick-your-ai-website/blob/main/docs/ARCHITECTURE.md) | 2026-12-01 | repository evidence | Static single-page site on GoDaddy cPanel shared hosting, with no Node runtime. |
| CATALOG-PLANNING | Pick Your AI catalog pipeline | [Pick Your AI catalog pipeline, CATALOG-PLANNING](https://github.com/Pick-Your-AI/pick-your-ai-catalog-pipeline/blob/main/planning/issues/CP-01.04.md) | 2026-12-01 | repository evidence | Defers large-object storage, worker provisioning and secrets until measured need; release signing is designed separately (CP-13.03). |
| EVAL-49 | Pick Your AI | [Pick Your AI, EVAL-49](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/blob/main/research/compute/evaluation-proposal.md) | 2026-12-01 | repository evidence | 144 logical slots per route, at most 288 attempts per route and two routes (576 attempts). Token quantities and rates are left null. |
| RESEARCH-61 | Pick Your AI research | [Pick Your AI research, RESEARCH-61](https://github.com/Pick-Your-AI/pick-your-ai-research/blob/main/research/market/sizing-validation.md) | 2026-12-01 | repository evidence | Remaining #61 cells: OLMoE-1B-7B M1-M4, the 8,192-position boundary, multi-GPU G1 and matched estimator pairs, with three fresh-process runs per cell. The #61 issue itself could not be read in this session. |
| EDUCATION-REPO | Pick Your AI education | [Pick Your AI education, EDUCATION-REPO](https://github.com/Pick-Your-AI/pick-your-ai-education/issues/2) | 2026-12-01 | not read | Education #2 holds the pilot plan; this session couldn't read it, so the pilot's shape here is my assumption. |
| GITHUB-35 | Pick Your AI | [Pick Your AI, GITHUB-35](https://github.com/Pick-Your-AI/.github/issues/35) | 2026-12-01 | not read | Holds the apparel and communications kit plan; this session couldn't read it. |
| CHARTER | Pick Your AI | [Pick Your AI, CHARTER](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/blob/main/docs/charter.md) | 2026-12-01 | repository evidence | Program coordinator, financial authority, legal reviewer, independent research reviewer and operating owner are required and currently unassigned. |
| GSA-PERDIEM | U.S. General Services Administration | [U.S. General Services Administration, GSA-PERDIEM](https://www.gsa.gov/policy-regulations/regulations/federal-travel-regulation/ftr-and-related-files/gsa-per-diem-bulletin-ftr-2701) | 2026-12-15 | official fee schedule | Per Diem Bulletin FTR 27-01, for travel from 2026-10-01 to 2027-09-30: standard CONUS lodging USD 113 a night and standard meals and incidentals USD 68 a day, with meals tiers from USD 68 to USD 92. |
| DO-DROPLETS | DigitalOcean | [DigitalOcean, DO-DROPLETS](https://www.digitalocean.com/pricing/droplets) | 2026-12-01 | current published price | Basic droplet, 2 vCPU / 4 GiB: USD 24.00/month; per-second billing since 2026-01-01. |
| DO-DATABASES | DigitalOcean | [DigitalOcean, DO-DATABASES](https://www.digitalocean.com/pricing/managed-databases) | 2026-12-01 | current published price | Managed PostgreSQL, 1 GiB / 1 vCPU: USD 15.15/month. |
| DO-BACKUPS | DigitalOcean | [DigitalOcean, DO-BACKUPS](https://docs.digitalocean.com/products/backups/details/pricing/) | 2026-12-01 | current published price | Daily backups add 30% of the droplet cost; weekly add 20%. |
| DO-SPACES | DigitalOcean | [DigitalOcean, DO-SPACES](https://www.digitalocean.com/products/spaces) | 2026-12-01 | current published price | Spaces object storage from USD 5/month for 250 GiB with 1 TiB outbound transfer. |
| RENDER-PRICING | Render | [Render, RENDER-PRICING](https://render.com/pricing) | 2026-12-01 | current published price | Pro workspace USD 25/month plus compute; 0.5 CPU / 512 MB service USD 7/month; 1 CPU / 2 GB USD 25/month. |
| RENDER-CHANGELOG | Render | [Render, RENDER-CHANGELOG](https://render.com/changelog/updated-plans-for-render-workspaces) | 2026-12-01 | current published price | Pro at USD 25/month flat replaced Professional at USD 19 per member when new workspace plans launched on 2026-04-23. |
| DOMAIN-PREPAID | Pick Your AI joint lead, in review of #194 | [Pick Your AI joint lead, in review of #194, DOMAIN-PREPAID](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/pull/194#pullrequestreview-6141374279) | 2026-12-08 | maintainer statement in review; no receipt in the repository | pickyour.ai is prepaid through 2028-10-16; the last payment was USD 209.98 for two years, with Cloudflare's free DNS and CDN. |
| DOMAIN-AI | Porkbun (comparison citing tldes.com) | [Porkbun (comparison citing tldes.com), DOMAIN-AI](https://porkbun.com/about/domain-cost-calculator/ai) | 2026-12-01 | published price, secondary comparison | GoDaddy .ai renewal USD 159.99/year; Cloudflare at cost USD 80/year (competitor prices checked 2026-11-01). The .ai registry requires two-year terms. |
| GODADDY-HOSTING | iTechGuides | [iTechGuides, GODADDY-HOSTING](https://itechguides.com/godaddy-pricing-guide-2026-plans-features-and-costs) | 2026-12-01 | published price, secondary | GoDaddy Web Hosting Economy renews at USD 11.99/month. |
| GITHUB-ACTIONS | GitHub | [GitHub, GITHUB-ACTIONS](https://docs.github.com/en/actions/concepts/billing-and-usage) | 2026-12-01 | current published terms | Standard GitHub-hosted runners are free in public repositories; larger runners are billed. |
| GITHUB-SPONSORS-FEES | GitHub | [GitHub, GITHUB-SPONSORS-FEES](https://docs.github.com/en/billing/concepts/third-party-payments/github-sponsors) | 2026-12-01 | current published terms | No fees on sponsorships from personal accounts; up to 6% on sponsorships from organization accounts. |
| STRIPE | Stripe | [Stripe, STRIPE](https://stripe.com/pricing) | 2026-12-01 | current published price | 2.9% + 30 cents per successful domestic card transaction; 1.5% more for international cards. |
| MR-BENCHMARKS | BetterWorld (summarizing M+R Benchmarks) | [BetterWorld (summarizing M+R Benchmarks), MR-BENCHMARKS](https://betterworld.org/blog/fundraising-ideas/2026-fundraising-benchmarks-what-the-data-says-about-donor-behavior-and-growth/) | 2026-12-01 | published benchmark, secondary | Average one-time online gift about USD 126 and average monthly gift about USD 24. |
| APPLE-DEVELOPER | Apple | [Apple, APPLE-DEVELOPER](https://developer.apple.com/programs/whats-included/) | 2026-12-01 | current published price | Apple Developer Program: USD 99 per membership year. |
| APPLE-ENROLLMENT | Apple | [Apple, APPLE-ENROLLMENT](https://developer.apple.com/help/account/membership/program-enrollment/) | 2026-12-01 | current published terms | Organization enrollment requires a legal entity and a D-U-N-S number. |
| GOOGLE-PLAY | Google | [Google, GOOGLE-PLAY](https://support.google.com/googleplay/android-developer/answer/6112435) | 2026-12-01 | current published price | One-time USD 25 registration fee. |
| TEST-LAB-FAQ | Google Firebase | [Google Firebase, TEST-LAB-FAQ](https://firebase.google.com/docs/test-lab/migrate-faq) | 2026-12-01 | current published terms | Test Lab shuts down on 2027-09-30. Developer Device Platform matches Test Lab rates through 2027-04-30 and requires billing. |
| DDP-PRICING | Google Cloud | [Google Cloud, DDP-PRICING](https://cloud.google.com/products/developer-device-platform) | 2026-12-01 | current published price | From April 2027: USD 0.20 per physical and USD 0.06 per emulator device-minute pay-per-use, or USD 250 / USD 200 per device slot per month. Preview rates are USD 0.083 and USD 0.017. |
| DEVICE-PIXEL10A | Android Authority | [Android Authority, DEVICE-PIXEL10A](https://androidauthority.com/pixel-10a-price-hike-google-11a-3718576) | 2026-12-01 | published price, secondary | Google raised the Pixel 10a's US price to USD 599 (reported 2026-10-02). |
| DEVICE-PIXEL-TABLET | iTechGuides | [iTechGuides, DEVICE-PIXEL-TABLET](https://www.itechguides.com/the-google-pixel-tablet-is-399-with-no-dock-heres-what-you-actually-get/) | 2026-12-01 | published price, secondary | Pixel Tablet, 128 GB, tablet only: USD 399 on the US Google Store (seen 2026-08-16). |
| DEVICE-IPHONE17E | Fortune | [Fortune, DEVICE-IPHONE17E](https://fortune.com/2026/03/06/apple-big-week-new-products-iphone-17e-cheaper-budget/) | 2026-12-01 | published price, secondary | iPhone 17e starts at USD 599. |
| DEVICE-APPLE-JUNE-2026 | Macworld | [Macworld, DEVICE-APPLE-JUNE-2026](https://www.macworld.com/article/3176418/ugh-apples-price-hikes-are-brutal.html) | 2026-12-01 | published price, secondary | June 2026 increases: A16 iPad from USD 449 and M4 Mac mini from USD 799. Apple's site now shows newer Mac mini models whose price wasn't confirmed; recheck before buying. |
| ANTHROPIC-API | Anthropic | [Anthropic, ANTHROPIC-API](https://platform.claude.com/docs/en/about-claude/pricing) | 2026-12-01 | current published price | Claude Sonnet 5.5: USD 2 input and USD 10 output per million tokens; batch processing is 50% off. |
| OPENAI-API | OpenAI | [OpenAI, OPENAI-API](https://developers.openai.com/api/docs/models/gpt-5.5) | 2026-12-01 | current published price | GPT-5.5: USD 5 input and USD 30 output per million tokens. |
| RUNPOD | Runpod | [Runpod, RUNPOD](https://www.runpod.io/pricing) | 2026-12-01 | current published price | A100 PCIe 80 GB on Secure Cloud USD 2.09/hour; network storage USD 0.07/GB-month under 1 TB. |
| BLS-OEWS | U.S. Bureau of Labor Statistics | [U.S. Bureau of Labor Statistics, BLS-OEWS](https://www.bls.gov/news.release/ocwage.t01.htm) | 2026-12-01 | published benchmark | May 2025 national median hourly wages by occupation (released 2026-05-15). |
| BLS-ECEC | U.S. Bureau of Labor Statistics | [U.S. Bureau of Labor Statistics, BLS-ECEC](https://www.bls.gov/news.release/ecec.t05.htm) | 2026-12-01 | published benchmark | June 2026, private industry: full-time total compensation USD 54.00/hour against wages of USD 36.97; part-time USD 25.20 against USD 20.15 (released 2026-09-09). |
| BLS-ECI-2026Q3 | U.S. Bureau of Labor Statistics | [U.S. Bureau of Labor Statistics, BLS-ECI-2026Q3](https://www.bls.gov/news.release/archives/eci_10302026.htm) | 2026-12-01 | published benchmark | Employment Cost Index, September 2026 (released 2026-10-30): civilian total compensation rose 3.4% over 12 months, not seasonally adjusted; wages and salaries 3.1%, benefits 3.9%. |
| BLS-CPI-2026-09 | U.S. Bureau of Labor Statistics | [U.S. Bureau of Labor Statistics, BLS-CPI-2026-09](https://www.bls.gov/news.release/archives/cpi_10142026.htm) | 2026-12-01 | published benchmark | CPI-U, September 2026 (released 2026-10-14): all items rose 3.7% over 12 months before seasonal adjustment; all items less food and energy rose 2.6%. BLS could not publish most October 2026 12-month changes because October 2025 data were not collected. |
| GSOC-STIPENDS | Google Summer of Code | [Google Summer of Code, GSOC-STIPENDS](https://developers.google.com/open-source/gsoc/help/student-stipends/) | 2026-12-01 | published benchmark | Base stipends before purchasing-power adjustment: small USD 1,500 (about 90 hours), medium USD 3,000 (about 175 hours), large USD 6,000 (about 350 hours); paid 45% midway and 55% at the end. |
| INSUREON-NONPROFIT | Insureon | [Insureon, INSUREON-NONPROFIT](https://www.insureon.com/nonprofit-business-insurance/cost) | 2026-12-01 | published benchmark | Nonprofit directors and officers insurance averages USD 67/month (USD 801/year). |
| INSUREON-GL | Insureon | [Insureon, INSUREON-GL](https://www.insureon.com/nonprofit-insurance/cost) | 2026-12-01 | published benchmark | Nonprofit general liability averages USD 42/month (USD 500/year). |
| QBO | Intuit | [Intuit, QBO](https://quickbooks.intuit.com/pricing/) | 2026-12-01 | current published price | QuickBooks Online Simple Start USD 38/month list price. |
| GUSTO | Gusto | [Gusto, GUSTO](https://gusto.com/product/pricing) | 2026-12-01 | current published price | Simple payroll USD 49/month plus USD 6 per person; contractor-only USD 35/month plus USD 6 per person at list price. |
| NORTHWEST-RA | Northwest Registered Agent | [Northwest Registered Agent, NORTHWEST-RA](https://www.northwestregisteredagent.com/registered-agent.html) | 2026-12-01 | current published price | Registered agent service USD 125/year. |
| OHIO-SOS-FEES | Ohio Secretary of State | [Ohio Secretary of State, OHIO-SOS-FEES](https://www.ohiosos.gov/globalassets/business/forms/526a.pdf) | 2026-12-01 | official fee schedule | Form 532B nonprofit initial articles of incorporation: USD 99. |
| OHIO-AG-FEES | Ohio Administrative Code | [Ohio Administrative Code, OHIO-AG-FEES](https://codes.ohio.gov/ohio-administrative-code/rule-109:1-2-02) | 2026-12-01 | official fee schedule | Charitable registration fee by prior-year contributions: under USD 5,000 none; USD 5,000-24,999 USD 50; USD 25,000-49,999 USD 100; USD 50,000 or more USD 200. |
| OHIO-PR-146 | Pick Your AI | [Pick Your AI, OHIO-PR-146](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/pull/146) | 2026-12-01 | open, unaccepted repository proposal | Ohio addendum: USD 99 articles, a USD 25 statement of continued existence every five years, and Attorney General registration conditions. |
| NEVADA-NRS-82-531 | Justia (Nevada Revised Statutes) | [Justia (Nevada Revised Statutes), NEVADA-NRS-82-531](https://law.justia.com/codes/nevada/2022/chapter-82/statute-82-531/) | 2026-12-01 | statute, secondary host | USD 50 to file nonprofit articles of incorporation. |
| NEVADA-NRS-76 | Nevada Legislature (NRS chapter 76) | [Nevada Legislature (NRS chapter 76), NEVADA-NRS-76](https://www.leg.state.nv.us/nrs/nrs-076.html) | 2026-12-01 | statute | NRS 76.020(2)(e): a business organized under NRS chapter 82 or 84 is not a business that needs a state business license. NRS 76.105(6): the yearly exemption claim does not apply to it. |
| NEVADA-COMPLIANCE | Harbor Compliance | [Harbor Compliance, NEVADA-COMPLIANCE](https://harborcompliance.com/nevada-nonprofit-compliance) | 2026-12-01 | published price, secondary | Initial and annual list of officers USD 50. Its USD 200 business license, unless the corporation holds 501(c) exemption, conflicts with NRS 76.020(2)(e) for chapter 82 corporations; the plan follows the statute. |
| NEVADA-CHARITABLE | Northwest Registered Agent | [Northwest Registered Agent, NEVADA-CHARITABLE](https://www.northwestregisteredagent.com/nevada-nonprofit.html) | 2026-12-01 | published terms, secondary | Charitable solicitation registration is filed with the initial and annual lists and has no registration fee. |
| IRS-990N | Internal Revenue Service | [Internal Revenue Service, IRS-990N](https://www.irs.gov/charities-non-profits/annual-electronic-filing-requirement-for-small-exempt-organizations-form-990-n-e-postcard) | 2026-12-01 | official guidance | Receipts are normally USD 50,000 or less if: first year USD 75,000 or less; between one and three years, an average of USD 60,000 or less over the first two years; three years or older, an average of USD 50,000 or less. |
| IRS-990EZ | Internal Revenue Service | [Internal Revenue Service, IRS-990EZ](https://www.irs.gov/instructions/i990ez) | 2026-12-01 | official instructions | Form 990-EZ needs gross receipts under USD 200,000 and year-end assets under USD 500,000; otherwise Form 990. |
| IRS-1023EZ | Internal Revenue Service | [Internal Revenue Service, IRS-1023EZ](https://www.irs.gov/instructions/i1023ez) | 2026-12-01 | official instructions | Form 1023-EZ is unavailable if projected gross receipts exceed USD 50,000 in this year or either of the next two, past receipts exceeded USD 50,000, or assets exceed USD 250,000. |
| CUSTOMINK | Custom Ink | [Custom Ink, CUSTOMINK](https://www.customink.com/ink/psr/custom-t-shirts) | 2026-12-01 | current published price | Gildan Softstyle T-shirt USD 11.65 each for 25, one ink color on one side, delivery included. |
| CART-MN | Minnesota Department of Administration | [Minnesota Department of Administration, CART-MN](https://mn.gov/admin/assets/Cost%20Data%20Viscardi%20Center_tcm36-569458.pdf) | 2026-12-01 | published price (state contract cost data) | Remote real-time CART captioning USD 136/hour. |
| BTS-AIRFARE | U.S. Bureau of Transportation Statistics | [U.S. Bureau of Transportation Statistics, BTS-AIRFARE](https://www.bts.gov/newsroom/second-quarter-2026-average-air-fare-increased-20-first-quarter-2026) | 2026-12-01 | published benchmark | Q2 2026 average domestic itinerary fare USD 445, with round trips averaging USD 549 (release 26-73, 2026-09-29). Another BTS newsroom page reports USD 436.36 for the same quarter; recheck before booking. |
| CHATGPT-BUSINESS | OpenAI | [OpenAI, CHATGPT-BUSINESS](https://help.openai.com/en/articles/8792828-chatgpt-business-overview) | 2026-12-01 | current published price | Standard seat USD 25 per user per month billed monthly, or USD 20 billed annually; two-seat minimum. |
| CLAUDE-TEAM | Anthropic | [Anthropic, CLAUDE-TEAM](https://support.claude.com/en/articles/9266767-what-is-the-team-plan) | 2026-12-01 | current published price | Standard seat USD 25 per member per month billed monthly, or USD 20 billed annually; two-member minimum. |
| OSC-FEES-RECHECK | Open Source Collective | [Open Source Collective, OSC-FEES-RECHECK](https://docs.oscollective.org/welcome-and-introduction-to-osc/fees.md) | 2026-12-01 | current published terms | 10% host fee unchanged since #20 recorded it; fee read from #20 at run time. |
| SFC-RECHECK | Software Freedom Conservancy | [Software Freedom Conservancy, SFC-RECHECK](https://sfconservancy.org/projects/apply/) | 2026-12-01 | current published terms | 10% of revenue processed unchanged; maturity expectations unchanged. |
| SPI-RECHECK | Software in the Public Interest | [Software in the Public Interest, SPI-RECHECK](https://www.spi-inc.org/projects/associated-project-howto/) | 2026-12-01 | current published terms | 5% of donated amounts plus attributable transaction costs, unchanged. |
| OPPORTUNITIES | Pick Your AI | [Pick Your AI, OPPORTUNITIES](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/blob/main/data/opportunities.json) | 2026-12-01 | repository register, read at run time | Candidate support types, currencies, deadlines and dispositions are read from the register; none is counted as income. |
| GITHUB-PEOPLE | GitHub | [GitHub, GITHUB-PEOPLE](https://api.github.com/repos/Pick-Your-AI/pick-your-ai-sustainability/assignees) | 2026-12-01 | repository evidence | 28 accounts can be assigned issues in pick-your-ai-sustainability on 2026-12-01. Used as a dated planning proxy for headcount, not a contributor roster; no names carried over. |
<!-- generated:sources:end -->
