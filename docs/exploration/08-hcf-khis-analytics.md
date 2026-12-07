# HCF metrics on the national KHIS figures: what bronze holds on 7 December 2026

This page records what was found when the Health Cooperation Framework (HCF) metrics were built from the national KHIS figures. It is the HCF companion of [07-malaria-khis-analytics.md](07-malaria-khis-analytics.md), and reads the same bronze schema.

**The short answer:** the mapping workbook marks 28 of the 46 HCF metrics as matched to KHIS. 27 are built. 17 of them stand on national data, 5 are thin (a few facilities, or nothing) and 5 are stand-ins for something KHIS does not hold. One matched metric and the 18 others still need a source that is not in bronze.

**What has been checked.** Everything below was read from bronze on the Trino that holds it, on 7 December 2026, as totals. No patient row was viewed or saved. The indicators are built in `ndl-poc-transform` (branch `malaria-indicators`, uncommitted) and described one by one in its `docs/indicators-hcf.md`. The dashboard guide is `ndl-poc-consumption/docs/metabase-hcf.md`.

## The inputs

In `resources/HCF Metrics/`:

| File | What it is |
|---|---|
| `indicator_data_element_mapping_HCF.xlsx` | 46 metrics set against KHIS data elements: 28 matched (132 lines, 124 data elements), 15 partial, 3 with no match |
| `HCF_Executive_Dashboard_Mockup_Kenya_formatted.html` | A three-page mock-up, "KHIS-first design", version 3 of 4 December 2026. 15 metrics by month and county, age and sex for four of them. No targets, no bands, no data-quality panel. Its values are made up |
| `raw/` | The HCF reporting templates, version 1.5.1. Their sheet `Indicator Collection Frequency` gives the official references (`HIV 1.6`, `MCH 6.1`) that the mock-up and the built codes (`HCF-1.6`, `HCF-6.1`) follow |

## What `bronze_khis_analytics` holds for HCF

The pull of 6 December 2026 lists 27 KHIS data sets. Monthly values run from July 2025 to September 2026; population estimates are for 2025.

| Data set | In bronze | Used for |
|---|---|---|
| MOH 731-1, 731-2 and 731-3, Revision 2023 | National: 4,000 to 9,500 facilities | People on ART, tests, positive tests, PMTCT, TPT |
| MoH 729B (F-MAPS) | 3,929 facilities | Lenacapavir for PrEP, from January 2026 |
| MOH 705 A and B, 706, 710, 711, 717, 743 | National | Malaria, immunisation, maternal and child lines, measles and AFP as outpatient tallies |
| Population estimates | 7,942 facilities, 2025 | Surviving infants, pregnant women, deliveries, live births |
| MOH 731 older revisions (2018 and before) | One to a few hundred facilities | Not read: the Revision 2023 lines replace them |
| MOH 711 TB & STI | 36 facilities | TB deaths, notifications, completion: thin |
| Viral Load | 5 reporting units | Viral suppression: thin |
| Annual people with HIV, Annual Estimate GF, HIV Population Estimates | Listed, no values | ART coverage has no denominator |
| County EWENE RRI tool; AWP Monthly Service Delivery | Almost no values for the mapped lines | Skilled birth attendance is not built |
| MOH 515 community summary | National, 15,416 units | Not read: each mapped line is a second count of something already counted |

**Not in the pull at all:** MOH 505 (IDSR weekly surveillance), the TIBU data sets, the OPV summary. The workbook maps AFP, measles and TB to these first.

Five things that shaped the build:

1. **The workbook's first-choice HIV elements are empty.** "Total currently on ART", "Total received HIV+ results" and "Total Tested HIV" belong to the older MOH 731 and hold one or no value. The Revision 2023 form reports the same things as separate data elements for each age group and sex, and those are national. So people on ART is fourteen elements added up and positive tests ten.
2. **People on ART is a stock.** September 2026 has 1,357,237 people on ART; adding July to September gives 4,056,977, which is the same people three times. The indicator list now says which indicators are stocks, and a quarter table applies the rule.
3. **KHIS gives age and sex for these HIV lines,** in the data element itself, not in a category. The managed list of KHIS lines gained two columns for it.
4. **Several elements carry stock lines as categories.** MOH 743's LLIN element has eleven (balance, received, dispensed, days out of stock…). Only "Total Quantity dispensed" is a count of nets given out, and it is a cross-check: the nets indicator uses MOH 711's two channel lines, as the HCF targets workbook says.
5. **One KHIS list now serves two programmes.** Each line says whether malaria or HCF reads it. The malaria tables were compared before and after: every one has the same rows.

## The 28 matched metrics

Figures are KHIS, July to September 2026.

| HCF reference | Metric | Built as | Figure | Standing |
|---|---|---|---:|---|
| HIV 1.2.2 | ART coverage | HCF-1.2.2 | 1,363,853 on ART, no percentage | Count only |
| HIV 1.4 | New HIV diagnoses | HCF-1.4 | 17,725 | Full |
| HIV 1.5 | Infant HIV diagnoses | HCF-1.5 | none | Thin: the mapped line is empty |
| HIV 1.6 | People on ART | HCF-1.6 | 1,363,853 | Full. A stock |
| HIV 1.7 | ART in pregnancy | HCF-1.7 | 91.6% | Full |
| HIV 1.8 | People tested | HCF-1.8 | 1,744,484 tests | Full |
| HIV 1.9 | Tested positive | HCF-1.9 | 17,725 | Full. The same count as 1.4 |
| HIV 1.10 | Infants tested (EID) | HCF-1.10 | 16,900 specimens | Stand-in: laboratory specimens on MOH 706 |
| HIV 1.11 | HIV positive at ANC | HCF-1.11 | 2.6% | Full |
| HIV 1.14 | Viral suppression | HCF-1.14 | 93.0% | Thin: five units |
| HIV 1.15 | Lenacapavir for PrEP | HCF-1.15 | 17,678 clients | Full. May be a stock |
| Malaria 2.2 | Nets distributed | HCF-2.2 | 204,519 | Full |
| Malaria 2.3 | First-line treatment | HCF-2.3 | 107.9% | Full. Facilities only |
| Malaria 2.5 | IPTp three doses | HCF-2.5 | 61,496 women | Full |
| TB 3.1 | TB deaths | HCF-3.1 | 65 | Thin |
| TB 3.2 | TB notifications | HCF-3.2 | 110 | Thin |
| TB 3.3 | TB treatment completion | HCF-3.3 | 498% | Thin, and not a cohort |
| TB 3.5 | Started TPT | HCF-3.5 | 11,906 | Full, people in HIV care |
| Polio 4.2 | IPV coverage | HCF-4.2 | 92.8% | Full |
| Polio 4.3 | AFP cases | HCF-4.3 | 301 | Stand-in: outpatient tallies |
| Measles 5.1 | Measles cases | HCF-5.1 | 1,804 | Stand-in: outpatient tallies, not confirmed cases |
| MCH 6.1 | Facility maternal mortality | HCF-6.1 | 83 per 100,000 live births | Stand-in for the population ratio, as the mock-up labels it |
| MCH 6.2 | Four ANC visits | HCF-6.2 | 56.0% | Full |
| MCH 6.3 | Births in a facility | HCF-6.3 | 81.0% | Full |
| MCH 6.4 | Skilled birth attendance | not built | | The mapped lines have no values |
| Infant Health 7.1 | Under-five deaths | HCF-7.1 | 3.4 per 1,000 live births (947 deaths) | Stand-in: facility deaths |
| Infant Health 7.2 | Newborn PNC in two days | HCF-7.2 | 203,624 | Full |
| Infant Health 7.3 | Pneumonia treated | HCF-7.3 | 86,091 | Full |

The EMRs have rows for six of these (nets, first-line treatment, IPTp, maternal mortality, facility births, newborn PNC). They are the counts the malaria and RMNCAH-N tables already hold. Nothing new was read from the EMRs.

## What is still missing from bronze

| Missing | What it would add |
|---|---|
| The HIV estimates (Spectrum; the data sets are listed in KHIS and empty) | ART coverage as a percentage; people who know their status (HIV 1.1, 1.2.1) |
| The viral load and early infant diagnosis system's data | Viral suppression (HIV 1.3.1, 1.3.2, 1.13, 1.14); infant diagnoses and infants tested (HIV 1.5, 1.10) |
| TIBU | TB deaths, notifications, treatment outcomes and drug-resistant TB (TB 3.1 to 3.4) |
| MOH 505 (IDSR) and the surveillance laboratory results | Measles and AFP as surveillance counts; confirmed polio; non-polio AFP (Polio 4.1, 4.3, 4.4; Measles 5.1) |
| The outbreak register | The three outbreak metrics (GHS 9.1 to 9.3) |
| eCHIS | SMC (Malaria 2.4) |
| A KHIS malaria death line with age | Malaria deaths under five (Malaria 2.1) |
| KHIS before July 2025 | The mock-up's comparison with the same months a year earlier, which today works for July to September 2026 only |
| KenyaEMR's HIV care tables | Patient-level HIV rows beside KHIS |

## What the programmes need to decide

The full list of 22 choices made in the build is in `ndl-poc-transform/docs/indicators-hcf.md`. The ones that matter most:

1. **Whether the thin indicators are shown at all** before their source arrives. TB completion reads 498%.
2. **Whether the stand-ins are acceptable,** each under its own label: specimens for infants tested, outpatient tallies for measles and AFP, facility deaths for under-five mortality.
3. **Whether Lenacapavir is a flow or a stock.** The form's line is a "patient summary".
4. **The denominator of HIV positive at ANC:** MOH 711's first ANC attendances, as built, or the MOH 731 line that few facilities fill.
5. **Whether first-line malaria treatment should count community units,** as the malaria indicator MAL-07 does. HCF-2.3 is facilities only, as the workbook defines it.
6. **Targets.** The HCF targets workbook has a 2025 baseline and targets to 2030 for nine outcome metrics. None is loaded, because the mock-up shows none.

## How this was checked

- Read-only queries on the Trino that holds bronze, and on the gold tables built from it, on 7 December 2026.
- For each of the 42 KHIS measures HCF reads, the national total in gold equals the total in bronze.
- Every malaria and RMNCAH-N gold table (30 tables) has the same row count and the same checksum of its rows as before the HCF build. The 21,988 reporting units that existed are unchanged; 111 were added.
- Only totals were read. No patient row was viewed or saved, and none is on this page.
