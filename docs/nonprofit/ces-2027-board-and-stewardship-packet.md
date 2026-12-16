# CES 2027: founding board, decision rights and asset stewardship packet

Issue [#186](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/186) (CES 2027). Prepared 2026-12-01 from the accepted [entity baseline](entity-baseline.md) ([#11](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/11)), [formation checklist](formation-governance-checklist.md) ([#15](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/15)), [IP and asset stewardship register](ip-stewardship-register.md) ([#17](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/17)), the [charter](../charter.md), the [authorization workflow](../workflow-and-authorization.md) and the repository's CODEOWNERS.

**Status: discussion packet for private review.** It names no one and appoints no one. Every role below is unfilled. Expressions of interest go through the private route, never into this repository, and interest is not an appointment. A board exists only after an entity is formed and the board is constituted under the chosen state's law ([#185](ces-2027-jurisdiction-brief.md)); on a fiscal-host route, the host's own board holds legal authority and the project has an advisory structure instead ([#187](ces-2027-fiscal-host-fit.md)).

## 1. Competencies the board and officers need

| Competency | Why Pick Your AI needs it | What would show it (selection criteria) |
| --- | --- | --- |
| Nonprofit governance and fiduciary duty | Approving budgets, policies and conflicts, and overseeing paid roles | Prior board or committee service; understanding of duty of care and loyalty |
| Financial oversight (treasurer function) | Restricted funds, host or bank custody, payroll at higher tiers, and the plan's controls | Accounting or audit experience; no role as a payee it would approve |
| Legal and compliance | Formation, 501(c)(3) recognition, solicitation registrations, sponsor terms | Nonprofit or tech-law familiarity; ability to know when to refer to counsel |
| Research integrity and independence | The rule that no funding buys rankings, results or editorial control | Research or evaluation background; no financial tie to a ranked vendor, or a disclosed one with recusal |
| Open-source and technical stewardship | Repositories, licenses, releases and security | Maintainer experience; familiarity with licensing and supply-chain security |
| Accessibility and education | Captioned pilots, accessible apps and materials | Accessibility practice or education delivery |
| Fundraising and partnerships with conflict awareness | Grants, gifts and sponsorships under the neutrality rules | Grant or partnership experience; comfort with the [sponsor-term checklist](../sponsorship/ces-2027-conversation-card.md#sponsor-term-checklist) |

Criteria for any candidate: a signed conflict-of-interest disclosure and recusal commitment; a stated monthly time commitment; independence from paid staff for a majority of the board; and no candidate whose employer or investment is a product the project ranks unless disclosed and recused. Officer titles (chair or president, secretary, treasurer) follow the chosen state's law.

## 2. Draft organization and decision rights

```text
Board (oversight; fiduciary)
├── Officers: chair, secretary, treasurer (legal duties under state law)
├── Charter roles, all unassigned: program coordinator, financial authority,
│   legal reviewer, independent research reviewer, operating owner
└── Project teams: repository maintainers (CODEOWNERS), research, education, apps
    └── Volunteers and contributors
```

| Decision | Proposes | Reviews | Approves | Signs or executes | Recorded in |
| --- | --- | --- | --- | --- | --- |
| Yearly budget and tier | Program coordinator | Financial authority | Board | Treasurer | Board minutes; budget data |
| Spending inside an approved budget | Requesting team | Financial authority | Within a written limit set by the board | Treasurer or host | Ledger, with the approval |
| Spending above that limit, or unbudgeted | Requesting team | Financial authority and an independent reviewer | Board | Treasurer or host | Board minutes |
| Accepting a grant, gift or sponsorship | Fundraising role | Legal reviewer, plus the sponsor-term checklist | Board, with any conflicted member recused | Authorized signer or host | Opportunity register; minutes |
| Signing any contract | Requesting role | Legal reviewer | Board, or an officer under a written mandate | Named signatory under that mandate | Contract file (private) |
| Publishing research results and rankings | Research team | Independent research reviewer | Research team under the published method; **no funder or board veto on results** | Maintainers | Repository |
| Merging repository changes | Contributor | Code owners | Required reviewers under branch rules | Maintainer | Repository |
| Creating or transferring accounts, domains or assets | Operating owner | Financial authority (if paid) | Board for ownership changes | Account holder of record | Asset register (private evidence) |
| Conflicts of interest | Anyone, by disclosure | Chair or secretary | Board, without the conflicted person | Not applicable | Conflict log (private) |

GitHub roles route reviews but grant no legal or financial authority; CODEOWNERS says so itself. Today no one's authority to approve spending or sign for the project is verified. Authority is action-specific: each action needs the actual party, controls and mandate the [authorization workflow](../workflow-and-authorization.md) requires, and an entity or host wouldn't establish that mandate by itself.

## 3. Asset-control checklist

Administrative access is not ownership, and neither is transfer authority. For each asset, the evidence below must be held privately; this file records only whether it has been verified.

| Asset | Shows administrative access | Shows legal ownership | Shows transfer authority | Verified |
| --- | --- | --- | --- | --- |
| GitHub organization and all of its repositories, not only the six the [#17 register](ip-stewardship-register.md) reviewed | Organization owner list | The account terms the organization operates under, and who holds the owner accounts | Evidence of the rightsholding or contracting party and its written transfer mandate; an owner's technical ability to transfer isn't enough | Unknown |
| Domains (the website names `pickyour.ai`) | Registrar and DNS account access | Registrant of record at the registrar | Registrant authorization and registrar account control | Unknown |
| Name and brand ("Pick Your AI", logos) | Who controls the files and accounts that use them | No trademark registration has been verified; any common-law rights follow use | A written assignment once an owner exists | Unknown |
| Code and documentation | Repository write access | Contributor copyright under the MIT notices; the Sustainability repository has had an MIT license since [#198](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/pull/198), after the [#17](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/17) register found none; assignment chains Unknown ([#17](ip-stewardship-register.md)) | Contributor agreements or assignments, where needed | Unknown |
| Research data, catalogs and generated material | Repository and storage access | Source licenses and provenance per the research policies | The source terms themselves | Partly, per repository records |
| Provider, cloud and API accounts; app-store accounts | Console access | The account holder named in the provider's records | The provider's transfer process | Unknown; none verified |
| Devices and equipment | Physical possession | Title or loan documents | Owner's signature | None owned or loaned on record |

Before formation or hosting: list each asset's current holder privately, confirm two people can reach every critical account (without sharing credentials in public), and write down who would sign any transfer to the new entity or host.

## 4. Review and routing

- An independent volunteer reviewer still needs to review the decision table and this public-safe summary, as [#186](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/186) asks. As of 2026-12-16 that review hasn't happened.
- Open formation steps go to [#15](https://github.com/Pick-Your-AI/pick-your-ai-sustainability/issues/15). Organizational handoffs go to the existing governance records, including [organization issue #13](https://github.com/Pick-Your-AI/.github/issues/13).
- Thresholds, quorum, terms and officer duties are deliberately left blank. They belong in bylaws drafted with qualified review after the state and route are chosen.
