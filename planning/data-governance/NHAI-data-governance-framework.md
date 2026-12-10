# National Health Analytics and Intelligence (NHAI) Data Governance Framework

Digital Health Agency

**Status:** draft 0.2, 10 December 2026, for review. Not approved.

| Version | Date | Change | Approved by |
|---|---|---|---|
| 0.1 | 9 December 2026 | First draft for review | Not yet approved |
| 0.2 | 10 December 2026 | A proposed position written in for each open decision | Not yet approved |

Points marked **[Proposed]** are positions taken on 10 December 2026 for DHA to confirm. They are listed together in [Decisions proposed](#decisions-proposed), with what is still to settle.

## 1. Purpose, scope and authority

### Purpose

NHAI brings health data from many institutions into one lake and serves it to many users through programme hubs. This framework sets out who owns that data, who may see it, how it is kept correct and safe, and who decides.

It replaces case-by-case decisions on access and sharing with rules that are written down and can be audited.

### What it covers

- **The lake.** The data NHAI picks up from the National Data Lake and from interim source bridges, and every layer built from it.
- **The hubs.** The dashboards, analysis tools, extracts and feeds each programme uses.
- **Data leaving NHAI.** Extracts, feeds to other systems, reports and publications.
- **Everyone who handles the data.** DHA staff, Ministry of Health programmes, counties, partners, researchers and automated tools.

### What it leaves to others

- **Source systems.** The owners of the medical record systems, KHIS, the registries and the logistics systems govern how data is collected and corrected there.
- **Exchange of clinical records for patient care.** The health information exchange has its own rules.
- **Information security in general.** DHA's security policy applies. This framework states only what is particular to NHAI.
- **Intake into the National Data Lake's staging store.** **[Proposed]** This framework starts where NHAI picks the data up. Intake into the staging store stays under a separate DHA instrument. The dataset register records what NHAI expects of that store: what is staged, how often, and who is told when it changes.

### Authority

The framework rests on DHA's mandate and on Kenyan law:

- The Constitution of Kenya, 2010: the right to privacy, and the division of health functions between national and county governments.
- The Digital Health Act, 2023, and its regulations.
- The Data Protection Act, 2019, and its regulations. Health data is sensitive personal data under the Act.
- The Health Act, 2017.

Annex G lists what each requires of NHAI. DHA's legal office confirms the sections cited before approval. Where this framework and the law differ, the law applies.

## 2. Principles

1. **The lake is the one source of truth.** Figures used for decisions come from the lake. Data not yet in it arrives through an interim bridge that has a stated condition for retiring it.
2. **One lake, many hubs.** Rules that protect people and keep figures consistent are set once, for everyone. Decisions about a programme's data are taken by that programme.
3. **Everything has a named owner.** Every dataset, indicator and hub has one person or office answerable for it.
4. **Least access.** People see what their work needs, at the lowest tier that serves it.
5. **Identified data never leaves the lake.** Patient-level data stays on infrastructure in Kenya under DHA's control.
6. **Defined once.** An indicator has one definition, and every dashboard uses it.
7. **Written down and checkable.** Rules, mappings and lineage are held in the tools that run them, so they cannot drift from what the system does.
8. **Flag, do not guess.** Where sources disagree or are silent, the question is recorded and both figures are kept. Nobody fills the gap with an assumption.

## 3. The model: one lake, many hubs

### The lake

| Layer | What it holds | Personal data |
|---|---|---|
| Bronze | Source tables exactly as picked up | In clear, as in the source |
| Silver | Cleaned data from every source in one shape, with patients, facilities and encounters linked across systems | A restricted identity area holds identifiers for patient matching. Everything else carries a person key only. |
| Gold | Facts, dimensions and indicator tables | A person key in the facts. Counts only in the indicator tables. |
| Serving and the Indicator Registry | A fast copy of gold and the definition of every indicator | None |

### A hub

A Programme Intelligence Hub is one programme's workspace: dashboards, maps, self-service analysis and governed extracts.

- **A hub reads gold and holds no data of its own.** Every hub draws on the same tables, so two hubs showing the same indicator show the same figure.
- **A programme that keeps its own tools takes a feed.** The figures still come from the same gold tables.
- **A hub is set up by a charter.** The charter names the owner, the steward, the forum that reviews the hub, its datasets, its indicators and its user roles. The template is annex C.

| Hub | Owner | Stage |
|---|---|---|
| Malaria | National Malaria Programme | First |
| RMNCAH-N | The Ministry's division for reproductive, maternal, newborn, child and adolescent health | First |
| HIV | National AIDS and STI Control Programme (NASCOP) | Later |
| TB | National Tuberculosis, Leprosy and Lung Disease Programme | Later |
| Supply chain | The Ministry's division for health products and technologies | Proposed |
| NCDs | The Ministry's division for non-communicable diseases | Proposed |
| Health workforce | The Ministry's human resources directorate | Proposed |
| Registrations | DHA, which runs the client, facility and health worker registries | Proposed |

**[Proposed]** Every owner above is a proposal for the Ministry and DHA to correct. The office names follow common usage and must be checked against the Ministry's current structure.

Views that cut across programmes need an owner in the same way. **[Proposed]** The National Health Intelligence Centre view is owned by DHA's Data Analytics and Intelligence division. The Health Cooperation Framework dashboard is owned by the Ministry office that coordinates the Framework.

### What is shared and what each hub decides

| Decided once, for the whole lake | Decided by each hub |
|---|---|
| Data classes and access tiers | Who gets access to the hub, within the tiers |
| The personal-data rules and the restricted identity area | The hub's indicator definitions and targets |
| Shared lists: Master Facility List, Master Patient Index, Indicator Registry | Which source a dashboard shows for each indicator |
| How a new source is brought in | Sign-off before a dashboard or extract is released |
| Tools, audit trail, security | Follow-up on quality problems with source owners |

## 4. Roles and accountability

| Role | Who | What they answer for |
|---|---|---|
| Executive sponsor | **[Proposed]** Director, Health Informatics Directorate. DHA's Chief Executive Officer approves the framework itself | Speaks for the framework to DHA's leadership and the Ministry. Settles what the committee cannot. |
| Governance lead | **[Proposed]** Head of the Data Analytics and Intelligence division | Runs the framework day to day. Keeps the registers. Acts as the committee's secretary. Reports on compliance. |
| NHAI Data Governance Committee | Chaired by DHA. Members from Ministry programmes, counties and DHA's lake, analytics, standards and exchange teams. The data protection officer and legal office advise. | Approves the lake-wide rules, new sources, hub charters, research releases and exceptions. Ratifies the indicator dictionary. |
| Source owner | The institution that runs a source system | Agrees what is picked up. Corrects errors at the source. |
| Hub owner | The Ministry programme or directorate the hub serves | Answers for the hub's indicators, targets and releases. Names the hub steward. |
| Hub steward | **[Proposed]** A named officer in the owning programme, with a named alternate | Approves access to the hub. Keeps its user list current. Follows up quality problems. First contact for the hub's users. |
| Identity steward | **[Proposed]** Two or three named DHA officers from the team that runs the client registry. They do not work as analysts | Accepts or rejects uncertain patient matches. The only people who work with identified data. |
| Custodian | DHA's platform team | Runs the lake. Grants and removes access on a recorded approval. Keeps backups and the audit trail. Responds first to incidents. |
| Data protection officer | DHA's data protection officer | Advises on the law. Leads impact assessments. Receives breach reports. Deals with the Office of the Data Protection Commissioner. |
| County health records and information officer | Each county | Speaks for the county's data. Endorses requests from county users. |
| User | Anyone given access | Uses the data for the stated purpose and follows the terms of use. |
| Partner | Organisations supporting DHA | Technical support under DHA's direction. Partners hold no role that decides. |

Two rules keep the roles apart:

- **The steward approves and the custodian grants.** The custodian acts only on a recorded approval, and a steward cannot change access directly.
- **Nobody approves their own access.** A steward's own access is approved by the hub owner.

### Who decides what

| Decision | Decides | Carries out | Consulted |
|---|---|---|---|
| A lake-wide rule or a change to one | Committee | Governance lead | Data protection officer |
| A new source | Committee | Custodian | Source owner, data protection officer |
| A new hub | Committee, by approving its charter | Governance lead | Hub owner |
| Access to a hub at tiers 1 and 2 | Hub steward | Custodian | Hub owner where the request is unusual |
| A research release (tier 3) | Committee | Custodian | Hub owner, data protection officer |
| An indicator definition | Hub owner | Hub steward | Committee, where more than one hub uses it |
| Which source a dashboard shows | Hub owner | Hub steward | Source owners |
| An uncertain patient match | Identity steward | Identity steward | None |
| Publication of figures to the public | Hub owner | Hub steward | Data protection officer; the committee where figures cut across programmes |
| An exception to this framework | Committee | Governance lead | Data protection officer |

## 5. Data classes and access tiers

Every table belongs to one tier. The tier is set when the data is brought in and is recorded in the data catalog.

| Tier | What it is | Where it sits | Who can read it |
|---|---|---|---|
| 1. Counts | Totals by month, place and group. No row describes a person. | Indicator tables, the serving copy, the Indicator Registry | Hub users, all dashboards, the Intelligence Centre |
| 2. De-identified records | One row per patient event, with a person key and no names or contacts | The canonical model and gold facts | Named analysts, by programme. Governed extracts. |
| 3. Research extracts | De-identified records with a new person key for each project, so two releases cannot be joined | Produced for an approved project | Approved researchers |
| 4. Identified | Names, phone numbers, identity numbers, clinical notes | Bronze, staging, the restricted identity area | Pipeline accounts, the matching job and identity stewards only |

- **Derived data takes the highest tier of its inputs**, unless the de-identification rules in section 7 have been applied.
- **Tier 1 is not the same as public.** Publication is a separate decision under section 11.
- **Counts can still point to a person.** The small-number rule in section 7 applies to tier 1.
- **Tier 4 is never granted to a person for analysis.** It exists so that records can be matched.

## 6. Access management

### The cycle

1. **Request.** The user fills in the access request (annex E): who they are, which hub, which tier, which geography, the purpose and the period. Their supervisor endorses it. A county user's request is endorsed by the county health records and information officer.
2. **Approve.** The hub steward checks the request against the hub's user roles and decides. **[Proposed]** A decision is due within five working days. The alternate decides when the steward is away.
3. **Grant.** The custodian gives the user a role that matches the approval and nothing wider.
4. **Record.** The request, the decision and the grant go into the access register.
5. **Review.** **[Proposed]** The hub steward reviews the hub's user list every six months, and whenever a user changes post.
6. **Remove.** Access ends when the period ends, when the user changes post, or when the steward withdraws it.

### Who approves which tier

| Tier | Approved by | Conditions |
|---|---|---|
| 1. Counts | Hub steward | A role in the programme, a county or a supporting office |
| 2. De-identified records | Hub steward, with the hub owner informed | A named analyst, a stated purpose, signed terms of use |
| 3. Research extracts | Committee, on the hub owner's recommendation | Ethics approval, a data sharing agreement, a fixed end date |
| 4. Identified | Committee names the identity stewards | No other grants are made |

Requests that span more than one hub go to each hub's steward. Requests from outside government go to the committee.

### Roles follow programme and geography

- **A role states a programme and a place.** A county analyst for malaria sees malaria data for that county.
- **Limits are applied in the database**, so they hold whichever tool the user opens.
- **Counties see their own data in detail.** **[Proposed]** Every county user sees counts for their own county down to facility, and for other counties at county level. A named county analyst can also be given de-identified records for their own county, through the same request and approval as any other analyst.

### Standing rules

- **No shared accounts.** Every login belongs to one person or one named service.
- **Service accounts are owned.** Each has a named owner and a single job.
- **Automated assistants read tier 1 only.** They run on infrastructure DHA controls and send nothing outside it.
- **Every query is logged.** The audit trail records who saw what and when.
- **The steward sees the hub's access report.** The custodian sends each steward a regular report of who used the hub and what they took out.
- **No row-level data in documents, chats or screenshots.** Totals only.

## 7. Personal data protection

### De-identification

- **One managed list.** Every personal field in the canonical model is on a single list that says what happens to it: hashed, dropped or kept. Annex F holds the list.
- **Changing a field's treatment is a change to the list**, approved by the committee. No model sets its own rule.
- **Hashes are keyed**, and the key is held by the custodian outside the code.
- **Hashes stop at silver.** Gold and everything after it carry the person key only.
- **A scan runs after every build.** It looks for clear names, phone numbers and identity numbers outside the restricted area and stops the release if it finds any.

### The restricted identity area

- **It holds what patient matching needs** and nothing else: identifiers, names and the record of which source records are the same person.
- **Only the matching job and identity stewards read it.**
- **Every decision an identity steward makes is recorded** and can be reversed.

### Sensitive records

Some records need more than the standard rules. Maternal and perinatal death reviews are the first case: their narrative fields never reach silver or gold, and a death at a named facility in a named month can point to a family.

- **Sensitive datasets are named in the dataset register**, with the extra rules that apply.
- **Small numbers.** **[Proposed]** In a dataset named as sensitive, a count under 5 is shown as "<5" or grouped whenever it is shown outside the owning programme. Programme staff see exact figures. County and national totals are not affected. The committee names the sensitive datasets; deaths, HIV and adolescent pregnancy are the first. The dashboards open today do not apply this yet.

### Duties under the Data Protection Act

- **Impact assessment.** The data protection officer leads one before a source with personal data is brought in.
- **Requests from data subjects.** They are received by the data protection officer and passed to the source owner, where the record is held. **[Proposed]** A correction or erasure is made at the source. The lake picks it up at the next load, rebuilds the tables it touches and removes the person's identifiers from the restricted identity area. Earlier copies drop away as their kept history expires. The custodian states the longest time this can take, from how long history is kept in each layer.
- **Retention.** **[Proposed]** Counts are kept without limit. De-identified records are kept while the hub that uses them is active. Identified data is kept only while the agreement with its source runs and matching needs it. The committee reviews all three every year. Fixed periods follow when DHA's records policy sets them.
- **Breaches.** Anyone who suspects a breach tells the custodian and the data protection officer at once. The custodian contains it. The data protection officer notifies the Data Protection Commissioner within the period the Act sets.
- **Copies outside the lake.** A working copy for development needs the committee's approval, an encrypted disk, a named holder and a way to clear it on demand, with a record that it was cleared.

## 8. Bringing data in

No source is picked up until it is on the dataset register and approved.

| Step | What happens | Who |
|---|---|---|
| 1. Propose | A hub owner or DHA names the source and the indicators that need it | Hub owner |
| 2. Agree | The source owner agrees what is picked up, how often and by what route | Source owner, governance lead |
| 3. Classify | Each table is given a tier. Personal fields are added to the managed list. | Custodian, data protection officer |
| 4. Specify | The mapping, the data contract and the quality rules are written | Platform team, hub steward |
| 5. Approve | The committee approves the entry in the dataset register | Committee |
| 6. Pick up | The source is brought into bronze, unchanged | Custodian |

- **The register entry records** the dataset's name, source system, owner, content, route, refresh, tier, and who approved it and when.
- **Only what is used.** A table is picked up when an indicator first needs it.
- **An interim bridge has an end.** Each bridge states the condition under which it is retired.

## 9. Data quality

Quality means the data is fit for the decision it supports. NHAI measures five things:

| Measure | The question |
|---|---|
| Accuracy | Does the value describe what it claims to? |
| Completeness | Is everything that should be there present? |
| Timeliness | Is it there when it is needed? |
| Consistency | Is it the same wherever it is read? |
| Integrity | Can we show it has not been altered? |

- **A rules catalogue.** Each rule has an identifier, a severity, a threshold and the indicators it protects. Rules run after every load.
- **Rules follow use.** They are written for the columns indicators depend on.
- **A coverage statement on every hub.** Each hub says how many facilities its figures rest on.
- **Nothing is corrected by hand in the lake.** Cleaning rules are written, tested and recorded. Errors of fact go back to the source owner.
- **An issue log.** The hub steward records each problem and its source owner, and follows it until it is closed. **[Proposed]** A failed check of high severity stops the release of the tables it protects, and the dashboards keep the last good figures. A lesser failure is shown as a warning. The source owner acknowledges a reported problem within 5 working days and corrects or explains it within 20.

## 10. Shared lists, indicators and data products

### Shared lists

| List | What it does | Owner | How it changes |
|---|---|---|---|
| Master Facility List | The one facility dimension for every hub | **[Proposed]** The Ministry of Health owns the list. DHA keeps NHAI's copy and sends corrections back to the Ministry | A managed list. Each change is dated and its origin recorded. |
| Master Patient Index | Says which records in which systems are the same person | DHA | Matching rules are approved by the committee. Uncertain matches go to identity stewards. |
| Code lists and mappings | Translate each system's codes to national code sets | DHA standards team | A code with no mapping fails a test and is not guessed |
| Indicator Registry | The definition of every indicator | Each indicator's hub owner | See below |

### Indicators

- **Each indicator is defined once**, with its numerator, denominator, target, breakdowns, frequency, owner and source documents.
- **Each indicator says what it counts**: records or persons.
- **Sources are stored side by side and never merged.** Where an indicator can come from two sources, both are kept and labelled.
- **The hub owner chooses which source a dashboard shows**, and the choice is recorded.
- **A change to a definition** is proposed by the hub owner and dated in the registry. The committee ratifies it where more than one hub uses the indicator or where it reports on a national commitment. **[Proposed]** Past months are recomputed under the new definition, so a trend never breaks. The earlier definition and the date of change stay on record in the registry, and the dashboard notes the change.

### Data products

- **A dashboard, extract or feed is released only after the hub owner signs it off.**
- **Each release states** its sources, its coverage and the date of the data.

## 11. Sharing and release

| Recipient | What they may receive | Approved by | Under |
|---|---|---|---|
| Ministry programmes | Tiers 1 and 2 for their own hub | Hub steward | Terms of use |
| Counties | Their own county's data, at the level decided in section 6 | Hub steward | Terms of use, and the national and county sharing protocol |
| Other government bodies | Tier 1 | Committee | A data sharing agreement |
| Partners | Tier 1. Tier 2 only when working inside DHA's infrastructure under DHA's direction. | Committee | A data sharing agreement |
| Researchers | Tier 3 | Committee | Ethics approval and a data sharing agreement |
| KHIS | Agreed aggregates | Hub owner | The exchange arrangement with KHIS |
| The public | Tier 1 figures cleared for publication | **[Proposed]** The hub owner, after the data protection officer has checked the small-number rule. The committee is told, and decides where figures cut across programmes | A publication decision |

- **Extracts are governed.** Each is scoped to the user's role, de-identified by default and logged.
- **Nothing at tier 2 or above leaves Kenya.** Tier 4 leaves the lake for nobody.
- **Each release is recorded** in the release register: what, to whom, for what purpose, until when.
- **Research ethics.** **[Proposed]** Approval from any ethics review committee accredited in Kenya is accepted, together with the national research licence. DHA's legal office confirms the names of the accrediting body and the licence.

## 12. Running the framework

### Catalog, lineage and change control

- **Every table and column is in the data catalog**, with its owner, tier and definition.
- **Lineage is generated from the code**, never drawn by hand.
- **Every change is reviewed and tested before release**, and the history is kept.

### Security and continuity

The custodian keeps backups, tests recovery, holds secrets outside the code, watches the pipelines and keeps the audit trail. DHA's security policy sets the standard.

### Measuring compliance

The governance lead reports these to the committee at each sitting:

| Measure | What it shows |
|---|---|
| Datasets with a named owner and an approved register entry | Ownership |
| Hubs with a charter and a named steward | Ownership |
| Access requests decided within the time allowed | Access is working |
| User lists reviewed on schedule | Access is kept current |
| Quality rules passing, and open issues by age | Quality |
| Builds stopped by the personal-data scan | Protection |
| Incidents and breaches, and time to contain them | Protection |
| Exceptions in force | Compliance |

### Exceptions

An exception is written, time-limited, approved by the committee and recorded.

### Training

A steward is trained before approving a first request. Every user accepts the terms of use before a first login.

### Roll-out

1. **First hubs.** Name the owners and stewards for malaria and RMNCAH-N. Seat the committee. Open the dataset, access and release registers.
2. **Procedures in use.** Access goes through stewards. The first access review and audit-trail review are done. The open dashboards are brought into line with the small-number rule.
3. **Further hubs.** Each new hub joins by charter.

### Review

The committee reviews the framework once a year, and sooner when the law or the platform changes.

## Annex A. Terms

| Term | Meaning |
|---|---|
| The lake | The National Data Lake and the layers NHAI builds from it |
| Hub | A Programme Intelligence Hub: one programme's dashboards, analysis tools, extracts and feeds. In this document the word is never used for a database table. |
| Bronze, silver, gold | The three layers of the lake: as picked up, cleaned and linked, ready for use |
| Restricted identity area | The part of silver that holds identifiers for patient matching |
| Person key | A number that stands for one person and carries no personal detail |
| Tier | One of the four access classes in section 5 |
| Governed extract | A patient-level download scoped to the user's role, de-identified by default and logged |
| Indicator Registry | The one place where each indicator is defined |
| Interim source bridge | A temporary feed for data not yet in the lake |
| Source owner | The institution that runs a source system |
| Hub owner | The programme or directorate a hub serves |
| Hub steward | The officer who approves access to a hub and follows up its quality problems |
| Identity steward | The officer who decides uncertain patient matches |
| Custodian | DHA's platform team, which runs the lake |

## Annex B. Terms of reference: NHAI Data Governance Committee

- **Purpose.** To decide the rules under which NHAI's data is brought in, kept, used and shared.
- **Chair.** DHA.
- **Members.** Hub owners or their delegates; county representatives; DHA's lake, analytics, standards and exchange leads. The data protection officer and the legal office attend as advisers. Partners attend when invited and do not vote.
- **Secretary.** The governance lead.
- **Decides.** Lake-wide rules; new sources; hub charters; research releases; requests from outside government; changes to the personal-data list; exceptions.
- **Ratifies.** The indicator dictionary and changes to indicators that more than one hub uses.
- **Meets.** **[Proposed]** Monthly for the first six months, then quarterly. Urgent decisions between sittings are taken by circulation.
- **Records.** Minutes, a decision log and an action tracker, kept by the secretary.
- **Reports to.** The executive sponsor.

## Annex C. Hub charter template

| Item | Entry |
|---|---|
| Hub name | |
| Hub owner (office and named officer) | |
| Hub steward (named officer and alternate) | |
| Forum that reviews the hub, and how often it meets | |
| Decisions the hub supports | |
| Datasets used (from the dataset register) | |
| Indicators (codes from the Indicator Registry) | |
| Source shown for each indicator that has more than one | |
| User roles, with tier and geography for each | |
| Sensitive data and the extra rules that apply | |
| Coverage: facilities the figures rest on | |
| Date approved by the committee | |

## Annex D. Procedures

Each procedure is kept short here and is expanded into a standard operating procedure once the roles are confirmed.

### D1. Data intake

1. The hub owner proposes the source and names the indicators that need it.
2. The governance lead agrees the route and refresh with the source owner.
3. The custodian and the data protection officer classify each table and list its personal fields.
4. The platform team writes the mapping, the data contract and the quality rules.
5. The committee approves the dataset register entry.
6. The custodian picks the source up into bronze and confirms the first load.

### D2. Quality and issue resolution

1. Quality rules run after every load.
2. A failed rule of high severity stops the release of the tables it protects.
3. The hub steward logs the issue with its source owner.
4. The source owner corrects the source or explains the value.
5. The steward closes the issue when the next load passes.
6. Issues open beyond the time allowed are reported to the committee.

### D3. Access request and release

1. The user submits the access request, endorsed by a supervisor.
2. The hub steward approves or refuses, and records the reason.
3. The custodian grants the matching role and confirms to the user and the steward.
4. The grant is entered in the access register with its end date.
5. For an extract, the custodian produces it through the governed extract service and enters it in the release register.
6. The steward reviews the user list at the set interval, and the custodian removes what is withdrawn.

## Annex E. Forms and registers

| Form or register | Fields |
|---|---|
| Access request | Name, office, supervisor, hub, tier, geography, purpose, period, endorsement, decision, decided by, date |
| Access register | User, role, hub, tier, geography, approved by, granted by, start, end, last reviewed |
| Dataset register | Dataset, source system, source owner, content, route, refresh, tier, sensitive or not, approved by, date |
| Release register | What was released, to whom, tier, purpose, agreement, approved by, date, end date |
| Issue log | Dataset, rule, severity, date found, source owner, action, date closed |

## Annex F. Personal-data list

The starting list. The live list is held with the code and changes only as section 7 describes.

| Treatment | Fields |
|---|---|
| Hash | National ID, UPI, birth certificate number, passport number, insurance number, patient number and other identifiers, phone number, email, user account, name parts |
| Drop | Village, landmark, street, next-of-kin details, consent-party details |
| Keep | Date of birth, sex, county, sub-county, ward |

Credentials and free-text clinical notes are not carried past bronze unless an indicator needs a listed field.

## Annex G. Legal crosswalk

For DHA's legal office to complete with section numbers.

| Instrument | What it asks of NHAI | Where this framework answers |
|---|---|---|
| Constitution of Kenya, 2010 | Privacy of personal information; health functions shared between national and county governments | Sections 5, 6, 7, 11 |
| Digital Health Act, 2023, and its regulations | DHA's mandate over health data and the systems that hold it | Sections 1, 3, 4 |
| Data Protection Act, 2019, and its regulations | Lawful processing; safeguards for sensitive personal data; impact assessments; breach notification; data subject rights; limits on transfer outside Kenya | Sections 5, 6, 7, 11 |
| Health Act, 2017 | Confidentiality of health information; health information systems | Sections 7, 11 |

## Annex H. Alignment with the Health Cooperation Framework

This annex is for information. The framework above does not depend on it.

| Framework provision | What it says | Where this framework answers |
|---|---|---|
| Paragraph 2.5.7 | Facility and community data held in the national and county data banks | Sections 1 and 3: NHAI is the analytics layer on the national lake, not a parallel store |
| Paragraph 4.3 | The joint steering committee meets at least quarterly | Annex C: it can be named as the review forum for the Health Cooperation Framework dashboard |
| Paragraph 5.7 and the separate Data Sharing Agreement | Audit data is subject to Kenyan law and the concurrence of the Data Protection Commissioner | Sections 7 and 11: partners receive counts, and nothing at tier 2 or above leaves Kenya |
| The parent strategy | Each country's performance monitoring has a data governance framework | This document |

The legal office confirms the current standing of the data-transfer provisions before this annex is circulated.

## Decisions proposed

Positions taken on 10 December 2026. Each is a proposal for DHA to confirm, and the last column says what is still to settle.

| # | Decision | Proposed position | Still to settle | Section |
|---|---|---|---|---|
| 1 | Whether an earlier governance document exists to build on | None exists. This draft is the starting point | Nothing | Whole document |
| 2 | Whether intake into the staging store falls under this framework | No. The framework starts at pick-up | The DHA instrument that covers the staging store | 1 |
| 3 | The owner of each hub and cross-programme view | An office proposed for each | The Ministry and DHA correct the list and the office names | 3 |
| 4 | Executive sponsor and governance lead | Director, Health Informatics Directorate; head of the Data Analytics and Intelligence division | Their agreement | 4 |
| 5 | Where hub stewards sit | A named officer in the owning programme, with an alternate | The names, hub by hub | 4 |
| 6 | Who the identity stewards are | Two or three DHA officers from the client registry team | The names | 4 |
| 7 | Time to decide an access request | Five working days | Nothing | 6 |
| 8 | Interval for reviewing each hub's user list | Every six months, and on a change of post | Nothing | 6 |
| 9 | What a county sees | Counts for its own county to facility level and other counties at county level; de-identified records for its own county by approval | How a county analyst's county is checked at sign-in | 6, 11 |
| 10 | Small numbers | Under 5 hidden or grouped, for sensitive datasets, outside the owning programme | The list of sensitive datasets; when the open dashboards comply | 7 |
| 11 | Corrections and erasure | Made at the source and carried through at the next load, within a stated window | The longest time, from how long history is kept in each layer | 7 |
| 12 | Retention | By rule for each tier, reviewed yearly | Fixed periods, when DHA's records policy sets them | 7 |
| 13 | Quality failures and response times | High severity blocks a release; acknowledge in 5 working days, resolve in 20 | Which rules are high severity | 9 |
| 14 | The owner of the Master Facility List | The Ministry owns it; DHA keeps NHAI's copy | The Ministry office that receives corrections | 10 |
| 15 | Past values when a definition changes | Recomputed, with the earlier definition kept on record | Nothing | 10 |
| 16 | Who approves publication to the public | The hub owner, after a privacy check | Nothing | 11 |
| 17 | Ethics approval for research releases | Any accredited ethics review committee in Kenya, with the national research licence | Legal office confirms the names of the body and the licence | 11 |
| 18 | How often the committee meets | Monthly for six months, then quarterly | Nothing | Annex B |
