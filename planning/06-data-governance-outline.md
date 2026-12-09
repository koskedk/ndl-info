# Data governance: outline of the framework

The outline for a data governance document that DHA owns, built on one lake and many hubs, with stewards managing access. The draft itself is in [data-governance/NHAI-data-governance-framework.md](data-governance/NHAI-data-governance-framework.md).

**Status:** outline agreed 9 December 2026. The draft is a first version and nothing in it is approved by DHA.

## In brief

- **Working title:** National Health Analytics and Intelligence (NHAI) Data Governance Framework.
- **One lake, one set of rules.** Classification, personal data, shared lists and intake are decided once.
- **Many hubs, each with an owner and a steward.** The steward decides who gets into the hub, inside the rules set for the lake.
- **DHA owns it.** The body rests on Kenyan law and DHA's mandate. The Health Cooperation Framework appears in one annex only.
- **Most of the rules already exist.** They are spread through papers 01 to 05 and the proof-of-concept plan. The framework writes them down and names who decides.

## Where it comes from

| Source | What it gives |
|---|---|
| DHA's concept note for the NHAI governance workshop (Data Analytics and Intelligence division) | The set of instruments DHA wants: a governance framework, three procedures, platform guidelines, county sharing protocols, a compliance position |
| Papers 01 to 05 and `poc/PLAN.md` | The rules already in use: access by layer, the personal-data list, the restricted identity area, shared lists, the Indicator Registry |
| `resources/Data_Governance_Cheat_Sheet.pdf` | A coverage check: five pillars, eight roles, six framework parts, six principles. Its table of foreign regulations is replaced by Kenyan law. |
| The KEN02 scope plan and workshop review | The dataset register, the tiered access model and the Framework paragraphs for the alignment annex |

## The central idea

| Decided once, for the whole lake | Decided by each hub |
|---|---|
| Data classes and access tiers | Who gets access to the hub, within the tiers |
| The personal-data rules and the restricted identity area | The hub's indicator definitions and targets |
| Shared lists: Master Facility List, Master Patient Index, Indicator Registry | Which source a dashboard shows for each indicator |
| How a new source is brought in | Sign-off before a dashboard or extract is released |
| Tools, audit trail, security | Follow-up on quality problems with source owners |

- **The steward approves, the platform team grants, and nobody does both.** This is a proposal for DHA to confirm.
- **Two kinds of steward.** A hub steward looks after access and quality for one hub. An identity steward reviews uncertain patient matches. Papers 02 and 03 use "data steward" for the second only.

## Sections

| # | Section | What it covers |
|---|---|---|
| 1 | Purpose, scope and authority | Why the framework exists, what it covers, what it leaves to others, the laws it rests on |
| 2 | Principles | Eight short rules that settle a question when the text is silent |
| 3 | The model: one lake, many hubs | The layers, what a hub is, what is shared, what each hub decides |
| 4 | Roles and accountability | The governance committee, owners, hub stewards, identity stewards, the custodian, users |
| 5 | Data classes and access tiers | Four tiers tied to the layers, from counts to identified data |
| 6 | Access management | Request, approve, grant, review, remove; who approves which tier |
| 7 | Personal data protection | The managed list of personal fields, sensitive records, small numbers, retention, breaches |
| 8 | Bringing data in | The dataset register and the steps before a source is picked up |
| 9 | Data quality | The five measures, the rules catalogue, coverage statements, the issue log |
| 10 | Shared lists, indicators and data products | Who owns and changes the facility list, the patient index and the Indicator Registry; release sign-off |
| 11 | Sharing and release | Counties, programmes, partners, researchers, KHIS and the public |
| 12 | Running the framework | Catalog and change control, security duties, measures, exceptions, training, roll-out, review |

Annexes: A terms, B committee terms of reference, C hub charter template, D procedures, E forms, F personal-data list, G legal crosswalk, H alignment with the Health Cooperation Framework.

## Decisions still open

1. **Did the governance workshop planned for 21 to 25 September 2026 take place?** If it produced drafts, they become the base.
2. **Where hub stewards sit.** The draft assumes a named officer in the owning programme.
3. **One document or a set.** The draft is one framework with the procedures as annexes.
4. **County access.** Whether a county sees its own de-identified records or counts only.
5. **Scope.** Whether intake into DHA's own staging store falls under this framework or under a separate DHA instrument.

The draft marks every other open point with **[To be decided]** and lists them all at the end.
