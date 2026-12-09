# Additional hubs: NCDs, health workforce, registrations and supply chain

A proposal for four more hubs after RMNCAH-N, malaria and the Health Cooperation Framework dashboard: how to choose their metrics, which metrics to build first for each audience, what the data can support today, and what is still missing.

**Status:** draft for review, 9 December 2026. Nothing here is built. The questions for reviewers are in [the last section](#questions-for-review).

## In brief

- **Two audiences, two different lists.** AFGHSP needs evidence that what the Health Cooperation Framework funds is working and moving to government. The Ministry of Health needs programme and directorate measures.
- **AFGHSP has firm metrics for three of the four hubs.** The signed Framework sets dated commitments on commodities, health workers and data systems. It says nothing on NCDs, so the NCD hub is for the Ministry only.
- **Every source is used.** The EMRs, the registries, NLMIS, the health worker registry extract and KHIS. KHIS means what is in Trino today, plus the forms listed in [What KHIS still needs to pull](#what-khis-still-needs-to-pull).
- **Proposed order:** supply chain, then registrations, then NCDs, then health workforce.
- **Two metrics cannot be built from any source we hold:** absorption of U.S.-funded health workers, and stock of HIV and TB commodities.

## Terms used here

| Term | Meaning |
|---|---|
| AFGHSP | The AFGHS-Palladium project in Kenya, which supports delivery of the Framework |
| The Framework | The Cooperation Framework on Health between Kenya and the United States, signed 4 December 2025, running to 2030 |
| Tracer item | One of a short agreed list of products whose availability stands for the whole supply chain |
| Unit | A KHIS reporting unit: a facility or a community unit |
| NLMIS | National Logistics Management Information System, the commodity system of record |

## What each audience needs

### AFGHSP

The parent strategy requires every country's monitoring to cover four areas: service delivery, epidemiology, supply chain and co-investment. The Framework then adds commitments with dates and numbers. Those commitments are what AFGHSP measures in these hubs.

| Framework paragraph | Commitment | Hub it lands in |
|---|---|---|
| 2.3 | Kenya takes over funding of commodities step by step to 2031; GS1 tracing; loss or diversion notified within 7 days | Supply chain |
| 2.3.3.5 | KEMSA takes over procurement, warehousing and distribution of U.S.-funded commodities by 31 December 2026 | Supply chain |
| 5.3 | The U.S. may audit supply-chain leakage | Supply chain |
| 2.4 and Appendix 3 | Kenya absorbs U.S.-funded frontline workers by 30 June 2028 | Health workforce |
| 2.4.2.3 | Services given by lay cadres are moved to government cadres | Health workforce |
| 2.5.8.1 | TaifaCare in 2,000 facilities by 2026, 4,000 by 2027 and 8,000 by 2028 | Registrations |
| 2.5.8.7 | Over 50% of clinical encounters in the electronic record within a year of rollout at a facility, 90% within two | Registrations |
| 2.5.8.10 | TaifaCare pharmacy module in 50% of public and faith-based facilities by end 2027, all by end 2028 | Supply chain |
| 2.5.8.14 | NLMIS is the commodity inventory system; KEMSA's system joined to it and in use across the government supply chain by end 2027 | Supply chain |
| 2.5.7 | All facility and community data held in the national and county data banks | Registrations |

Co-investment, the fourth required area, has no hub here. It belongs to the financing work (milestone KEN07).

### Ministry of Health

Only the NCD hub has an agreed list: the 20 routine core indicators (NCD-01 to NCD-20) in the Multi-Programme Core Indicator Framework of 30 October 2026. For workforce, registrations and supply chain, no Ministry list was found in the reference material. The Ministry metrics proposed below for those three are a starting draft for the owning directorate to correct.

## Approach

1. **Name the owner and the decision first.** One Ministry owner, one forum that already meets, and one AFGHSP review question for each hub, before any metric is listed.
2. **Start from an agreed list.** The Framework for AFGHSP. The core indicator framework for NCDs. The NLMIS minimum data elements for supply chain. A list to be agreed for workforce and registrations.
3. **Grade every candidate against the data.** Ready, buildable, needs a KHIS pull, or needs data nobody has staged.
4. **Keep five or six headline metrics per hub.** The rest go to the programme view.
5. **Reuse the pattern already built.** One row per facility, month and source system. Sources are never merged in the models; the source to show is chosen at display. The Master Facility List is the shared facility dimension.
6. **Show coverage on every hub.** None of these sources is national except KHIS, so each hub carries a tile saying how many facilities the figure rests on.

## Sources today

Read from Trino on 9 December 2026, as totals only. No person-level row was read.

| Source | Schema in Trino | What it holds for these hubs | Reach |
|---|---|---|---|
| KHIS monthly forms | `bronze_khis_analytics` | 27 forms, July 2025 to September 2026 | National |
| Tiberbu, KenyaEMR, AMRS | `bronze_tiberbu`, `bronze_kenyaemr`, `bronze_ampath` | Diagnoses, vital signs, laboratory results, prescriptions, encounters; Tiberbu's stock ledger | EMR sites; the stock ledger covers about 5,000 facilities |
| NLMIS | `bronze_nlmis` | 8,689 stock reports, with stock-out days, months of stock and order fulfilment | 449 facilities in six counties; one load on 17 November; essential medicines only |
| Health worker registry extract | `bronze_p360` | 24,268 health workers with cadre, licence, county and facility affiliation | 47 counties; pulled 8 December |
| Client registry | `bronze_hie` | 30.8 million registered people | National; the staged copy was last loaded on 31 August |
| Facility registry | `bronze_facility_safaricom` | 18,905 facilities | National; loading daily |

What KHIS holds for these hubs:

| Form | Used for | Units reporting |
|---|---|---:|
| MOH 705, outpatients | Hypertension, diabetes, asthma, cardiovascular conditions, road traffic injuries | 10,640 for hypertension; 9,082 for diabetes |
| MOH 515, community summary | Hypertension and diabetes found in the community | 14,722 and 14,328 |
| MOH 706, laboratory | HbA1c results | 1,187 |
| MOH 711 | Cervical cancer screening | 632 for HPV tests |
| MOH 717, service workload | Outpatient attendances and bed days | 12,189 |
| MOH 743, malaria commodities | Stock of AL, artesunate, rapid tests, SP and nets; patients on AL | 6,904 |
| MOH 748, community malaria commodities | Community stock of AL and rapid tests | 3,789 |
| MOH 710, immunisation | Vaccine doses in stock at the start of the month | 8,757 for polio vaccine |
| MOH 729B | People on HIV treatment by regimen (not stock) | 3,929 |
| Population estimates, 2025 and 2026 | Denominators | 331 sub-counties in `bronze_khis`, all 47 counties |

Population is held at three levels (sub-county, ward and facility) and must be read at one level only. The sub-county level is the complete one: 57.2 million people for 2025 and 59.1 million for 2026. The facility level has no figures for Mombasa, and the ward level covers about half the counties. DHA's own lake holds no population data.

## Supply chain

**What it answers.** Are tracer products on the shelf, is stock moving as it should, and is the country ready for KEMSA to take over on 31 December 2026?

The row labels (S1, W1 and so on) are for review comments only. They are not indicator codes.

| # | Metric | For | Rests on | Source | State |
|---|---|---|---|---|---|
| S1 | Facilities with a stock-out of a tracer item, and days out of stock | Both | Framework 2.3; NLMIS data element "days out of stock" | KHIS MOH 743; NLMIS; Tiberbu stock ledger | Ready for malaria and essential medicines |
| S2 | Months of stock by product and county: under-stocked and over-stocked | Both | NLMIS data elements | KHIS MOH 743; NLMIS | Ready for malaria and essential medicines |
| S3 | Leakage view: quantity received against quantity dispensed against patients treated | AFGHSP | Framework 5.3 | KHIS MOH 743 against MOH 705 | Buildable for malaria |
| S4 | Vaccine doses in stock for polio and measles | AFGHSP | Framework 2.3 | KHIS MOH 710 | Ready |
| S5 | Facilities reporting stock through NLMIS, and days reported | Both | Framework 2.5.8.14 | NLMIS | Ready; one load only |
| S6 | Order fill rate: quantity fulfilled against quantity requested | MOH | NLMIS data element | NLMIS | Ready but thin: 643 rows |
| S7 | Quantity expired, and stock expiring within 6 months | MOH | NLMIS data elements | NLMIS | Expired: ready. Near expiry: needs batch and expiry date |
| S8 | Order turnaround, from requisition to proof of delivery | MOH | NLMIS data element | NLMIS | Needs status dates and delivery records |
| S9 | Stock of HIV and TB tracer items | AFGHSP | Framework 2.3, Appendix 2 | None | Needs a KHIS pull |
| S10 | Stock-outs of maternal tracer items (oxytocin, carbetocin, tranexamic acid) | Both | EWENE plan | KHIS EWENE tool | In KHIS but empty in Trino |

- **HIV is the largest gap.** It is $57.2 million of the $74.8 million of commodities the U.S. funds in 2026, and no HIV stock form is in Trino.
- **The tracer list is not ours to write.** The planning register proposes adult and paediatric ARVs, HIV test kits, AL, malaria rapid tests, nets, TB first-line drugs and maternal items. The NLMIS and GS1 alignment consultancy is due to deliver validated identifiers by 30 December 2026.
- **Sources disagree, and that is shown, not hidden.** Tiberbu's ledger puts AL out of stock in 13.7% of facility-months; KHIS MOH 743 says 3.8%.
- **KenyaEMR's stock tables cannot be used** as they are staged today.
- **NLMIS staged data lacks what the API contract carries:** generic code, batch, expiry date, prices, requisition status dates and proof of delivery.

## Registrations

**What it answers.** For AFGHSP: are the national data systems rolled out and in use? For the Ministry: are people, facilities and health workers on the national registries?

This paper reads "registrations" as the three registries. Question 1 below asks whether that is right.

| # | Metric | For | Rests on | Source | State |
|---|---|---|---|---|---|
| R1 | Facilities live on TaifaCare against 2,000, 4,000 and 8,000 | AFGHSP | Framework 2.5.8.1 | Tiberbu; facility registry | Buildable |
| R2 | Share of clinical encounters in the electronic record, by time since rollout | AFGHSP | Framework 2.5.8.7 | EMR encounters over KHIS MOH 717 attendances | Buildable; not tested |
| R3 | Registered facilities that sent EMR data in the last 30 days | Both | Framework 2.5.7 | Facility registry with EMR loads | Buildable |
| R4 | Facilities registered and licensed, by level, owner and county | MOH | Proposed | Facility registry | Ready |
| R5 | People registered: total, new per month, by county, as a share of population | MOH | Proposed | Client registry; KHIS population estimates | Ready to August 2026 |
| R6 | Registry quality: records with a verified identifier; probable duplicates | Both | Proposed | Client registry | Buildable; also feeds the Master Patient Index |
| R7 | Deaths notified through facility systems against facility deaths | MOH | Proposed | Tiberbu death notifications; KHIS | Small: 6,862 notifications |

- **R2 is the metric the Framework states most exactly,** and it needs two sources side by side: the EMR for encounters and KHIS for total attendances.
- **People registered under SHA** has data elements in KHIS (the EWENE tool) but no values in Trino.

## NCDs

**What it answers.** For the Ministry: how many people with hypertension and diabetes are found, treated and controlled? AFGHSP has no NCD metric.

| Code | Metric | Source | State |
|---|---|---|---|
| NCD-03 | Active hypertension and diabetes patients on treatment | EMRs | Diagnosis and drug codes to confirm |
| NCD-08 | Hypertension control: blood pressure under 140/90 at last visit | EMR vital signs | Vital signs are stored as text |
| NCD-11 | Retained in care: a visit in the last 3 months | EMR encounters | Follows NCD-03 |
| NCD-10, NCD-13 | HbA1c testing and glycaemic control | EMR laboratory results; KHIS MOH 706 | KHIS counts ready; EMR test names to confirm |
| NCD-05 | Asthma and COPD cases attended | KHIS MOH 705 | Ready for asthma |
| NCD-18 | Road traffic injury cases attended | KHIS MOH 705 | Ready |
| NCD-14 | Facilities with no stock-out of tracer NCD medicines | NLMIS | Four counties today |
| Not in the framework | New hypertension and diabetes cases at outpatients and in the community | KHIS MOH 705 and MOH 515 | Ready, national |

- **KHIS counts cases seen; the EMRs follow people in care.** The care cascade (on treatment, retained, controlled) comes only from the EMRs, at EMR sites.
- **Left out:** screening coverage of the adult population and the survey indicators. They need community data and surveys.
- **Facility figures are not prevalence.** A rise in raised blood pressure among people screened can mean better screening.

## Health workforce

**What it answers.** For AFGHSP: are the workers the U.S. funds being absorbed, and do HIV and TB services keep their staff? For the Ministry: where are licensed workers, and where are they missing?

| # | Metric | For | Rests on | Source | State |
|---|---|---|---|---|---|
| W1 | U.S.-funded workers absorbed by government, by cadre and county | AFGHSP | Framework 2.4.2.2, Appendix 3 | None | No source records who funds a worker |
| W2 | Lay cadres moved to government cadres (HIV testing providers, mentor mothers, community health workers) | AFGHSP | Framework 2.4.2.3 | None | Not in the registry; KHIS worker counts are empty |
| W3 | HIV and TB sites with at least one licensed clinician, pharmacy worker and laboratory worker | AFGHSP | Framework 2.4 | Registry extract with KHIS MOH 731 sites | Buildable |
| W4 | Licensed workers by cadre and county, per 10,000 people | Both | Proposed | Registry extract; KHIS population estimates | Ready |
| W5 | Share of workers with a current licence, and licences ending within 90 days | MOH | Proposed | Registry extract | Ready |
| W6 | Facilities with no affiliated clinical worker | MOH | Proposed | Registry extract; facility registry | Buildable |
| W7 | Outpatient attendances per affiliated worker | MOH | Proposed | KHIS MOH 717; registry extract | Buildable; later |

- **The absorption target, as the Framework writes it:** 1,244 nurses, 1,428 clinical officers, 348 pharmacy workers and 515 laboratory workers by 30 June 2028, "including 2,591 HIV testing and counseling service providers". The Framework also gives 28,668 funded posts in 2026 and 13,293 taken on by Kenya from 2028. How these figures fit together needs confirming.
- **W1 needs a list we do not hold:** who the U.S.-funded workers are, by cadre and facility. Without it the registry shows the workforce but not the transition.
- **The registry extract is partial.** It has 6,114 medical practitioners, 5,377 pharmaceutical technologists, 3,392 clinical officers and 268 laboratory technologists. Only 1,952 people have an active full-time affiliation, at 1,055 facilities; 5,384 are pending.
- **It names people.** The extract carries names, registration numbers and licence details, so it is treated as personal data and only totals are served.

## What KHIS still needs to pull

KHIS will be pulled for what is missing. This is the list the four hubs need.

| # | What | Why | Note |
|---|---|---|---|
| 1 | October and November 2026, all forms | Trino stops at September 2026 | |
| 2 | The facility HIV commodity report (believed to be MOH 729A) and the HIV test kit report | S9 | Form numbers to confirm in KHIS |
| 3 | The TB commodity report, if KHIS holds one | S9 | The MOH 711 TB section reaches only 36 units |
| 4 | The EWENE monitoring tool's values | S10; people registered under SHA | 3 values in Trino; may be empty at source |
| 5 | A diabetes and hypertension reporting form, if KHIS holds one | NCD-03, NCD-08 at national level | To confirm it exists |
| 6 | Reporting rates by form | The coverage tile on every hub | Not in `bronze_khis_analytics` |
| 7 | Any form that counts staff in post | W2, W4 | The annual work plan elements for worker counts hold no values |

## What no source holds

| Needed | For | Who to ask |
|---|---|---|
| The list of U.S.-funded workers by cadre and facility, and who has been absorbed | W1 | AFGHSP; the Ministry's human resources directorate |
| KEMSA's central stock, orders and deliveries | S8 and the KEMSA transition | KEMSA; Health Products and Technologies |
| NLMIS loaded again, with the missing fields and with HIV, TB and malaria programmes | S5 to S9 | The lake's owners |
| A current client registry | R5, R6 | The lake's owners |
| The validated tracer list | S1, S2, S9 | The NLMIS and GS1 alignment consultancy |

## Proposed order

| Order | Hub | Why |
|---|---|---|
| 1 | Supply chain | A dated decision: KEMSA takes over on 31 December 2026. Malaria and vaccine stock are ready in KHIS. It also serves the supply-chain output that milestone KEN02 owes in December. |
| 2 | Registrations | Cheap to build, and it gives the other hubs their facility and population denominators. It carries the Framework's most exact data-systems targets. |
| 3 | NCDs | National counts are ready in KHIS and the list is agreed. No Framework date drives it. |
| 4 | Health workforce | Its headline AFGHSP metric waits on a list nobody has staged, and the registry extract is partial. |

The supply chain area of the Framework dashboard and this supply chain hub would show the same tables. They are built once.

## Not checked

- Which codes and drug names identify hypertension and diabetes in each EMR.
- Whether EMR encounters and KHIS MOH 717 attendances can be compared facility by facility (R2).
- Whether the health worker registry extract is the whole registry or only people onboarded so far.
- Whether the facility codes on NLMIS reports match the Master Facility List.
- The NASCOP workplans, the EWENE plan and the quarterly performance review guide were not read for this paper.

## Questions for review

1. **Registrations:** does it mean the three registries (people, facilities, health workers), SHA membership, or civil registration of births and deaths?
2. **Owners:** who is the Ministry owner, and which existing forum reviews each hub?
3. **Supply chain and the Framework dashboard:** is one build shown in both places acceptable?
4. **Tracer list:** do we wait for the consultancy's list, or start with the planning register's list?
5. **Health workforce:** can AFGHSP or the Ministry share the list of U.S.-funded workers and their absorption status?
6. **Health worker registry:** is the extract in the lake the whole registry?
7. **Encounters in the electronic record:** is KHIS MOH 717 an acceptable denominator, and how is a facility's rollout date fixed?
8. **NCDs:** is the core indicator framework's list of 20 the Ministry's final list?
9. **Workforce and registration metrics for the Ministry:** which directorate corrects the draft lists here?
10. **KHIS pull:** is the list of seven items complete, and are the form numbers right?
11. **The order:** supply chain, registrations, NCDs, workforce. Does any hub have a date that should move it up?
