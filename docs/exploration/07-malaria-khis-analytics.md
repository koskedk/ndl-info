# Malaria on the national KHIS figures and the EMRs: what bronze holds on 7 December 2026

This page updates [06-malaria-priority-indicators.md](06-malaria-priority-indicators.md) for two changes since 19 November: the national KHIS figures are now in bronze, and the EMRs' bronze has grown from a few counties to most of the country. It records what was found when the malaria indicators were built on 7 December 2026.

**The short answer:** 18 of the 25 indicators on the programme's Epi sheet can now be built, 15 of them in full and 3 in part. All 18 are built, as 20 indicator codes. Seven still need a source that is not in bronze.

**What has been checked.** Everything below was read from bronze on the Trino that holds it, on 7 December 2026, as totals. No patient row was viewed or saved. The indicators are built in `ndl-poc-transform` (branch `malaria-indicators`) and described one by one in its `docs/indicators-malaria.md`. The programme has not reviewed them.

## The national KHIS figures

Schema `bronze_khis_analytics`, one pull on 6 December 2026.

| Table | Rows | What it is |
|---|---:|---|
| `data_value` | 32,199,306 | One row per reported value: data element, period, organisation unit, category option combination |
| `organisation_unit` | 32,743 | Kenya, 47 counties, 331 sub-counties, 1,455 wards, 17,942 facilities (level 5) and 12,967 community units (level 6), each with its county and sub-county |
| `data_element` | 1,665 | Name and value type |
| `data_set_element` | 1,822 | Which form a data element is on |
| `category_option_combo` | 275 | The categories of a data element: under and over five, examined and positive, and so on |

- **Months:** July 2025 to September 2026, 15 months. Population estimates are yearly and only 2025 is there.
- **Reach:** all 47 counties. 12,583 facilities and 9,880 community units have at least one value.
- **No repeated rows** on data element, period, unit and the two category combinations.
- **No reporting rates.** The table of expected and received reports that the bridge brief describes is not there.

The forms that matter for malaria, with the values each holds:

| Form | Values | Facilities | What malaria takes from it |
|---|---:|---:|---|
| MOH 705 A and B, outpatients | 7.8 million | 11,961 | Suspected, tested and confirmed malaria, by under and over five; first attendances |
| MOH 706, laboratory | 2.2 million | 5,443 | Rapid tests and blood slides, examined and positive |
| MOH 710, immunisation | 5.6 million | 9,206 | First measles-rubella doses |
| MOH 711 | 6.6 million | 10,160 | IPTp doses one to three, nets to ANC clients and to children under one, new ANC clients |
| MOH 717, service workload | 4.5 million | 11,961 | Admissions with severe malaria, deaths due to confirmed malaria |
| MOH 743, malaria commodities | 1.7 million | 6,322 | Patients on AL by weight band; stock lines for AL, artesunate, rapid tests, SP and nets |
| MOH 748, community malaria commodities | 1.2 million | 3,789 | Community suspected, tested and positive; patients on AL |
| Population estimates | 0.4 million | 7,828 | Total population, under five, estimated pregnant women |

MOH 515 (community health summary), the HIV forms (MOH 731) and others are also there and are not read for malaria.

### What to watch for in it

1. **A data element's categories carry meaning.** MOH 706 gives "Total Exam" and "Number Positive" as two categories of one element. Adding a data element's values up without looking at the category, as the RMNCAH-N staging does for MOH 711, would be wrong here.
2. **The community form arrives under two kinds of unit.** MOH 748 is reported under a community unit in some places and under the link facility in others. The form, not the unit's level, says a count is a community one.
3. **Some values cannot be true.** One MOH 706 element holds 9,223,372,036,854,775,807 and another a 52-digit number. "Days out of stock" reaches 3,000. A value is cast with a guard and set aside above a limit; 161 stock values were set aside.
4. **Some values are merely unlikely.** Malaria deaths are 21 to 108 in most months, 189 in February 2026 and 442 in May 2026. Nothing removes these.
5. **August 2026 is under-reported.** 4,944 facilities reported a malaria outpatient value, against about 6,800 in other months.
6. **The population is incomplete.** 45.4 million people over 7,828 facilities, and none for Mombasa county.
7. **Many units are not on the Master Facility List.** KHIS is matched on the MFL code, and only 8,464 of the list's 18,887 facilities carry one. 7,449 of the 16,124 reporting units with malaria figures do not match, and they hold 44% of the confirmed cases. Their county comes from KHIS's own hierarchy.
8. **KHIS's outpatient positivity is far above its laboratory positivity.** MOH 705 gives 37.5% (confirmed over tested); MOH 706 gives 16.4% for slides and 24.6% for rapid tests. The EMRs give 17 to 20%. This needs the programme's view.

## The EMRs, re-profiled

Page 06 described Tiberbu for Kakamega only (196 facilities) and KenyaEMR for three facilities. Bronze is now much larger.

| | 19 November | 7 December |
|---|---|---|
| Tiberbu malaria tests | About 67,000, three test names | About 700,000 under 23 test names, in 42 counties |
| Tiberbu facilities with a malaria test in the month | 196 | 916 in July 2026, 2,646 in October 2026 |
| Tiberbu outpatient attendances | 813,000 visits | 2.3 million patient-days in October 2026 alone, at about 5,000 facilities |
| KenyaEMR | 3 facilities, about 23,000 test results | 515 facility databases, about 290,000 malaria test results |
| AMRS | A few hundred tests | Unchanged: 477 test results since July 2025, 21 positive, at 3 facilities; about 600 nets issued at ANC and immunisation visits. It is read for these only: the lake holds no AMRS medicine orders, IPTp doses, visits or admissions |

What the build relies on in each:

- **Tiberbu test results are clean.** Both result tables mark each line POSITIVE, NEGATIVE or INDETERMINATE. About 114,000 tests have no result line; most are drafts.
- **Tiberbu test names vary.** The 23 names are on a managed list that says which are rapid tests and which microscopy.
- **Tiberbu writes several encounter rows for one visit.** October 2026 has 6.5 million outpatient encounter rows and 2.3 million patients-at-a-facility-on-a-day. Attendance must be counted the second way.
- **Tiberbu antimalarial orders:** about 161,000 order lines, most of them artemether-lumefantrine. The order has a patient and no facility.
- **Tiberbu prevention forms:** Malaria Prophylaxis (119,000 forms, dose written out, at 988 facilities), Long Lasting Insecticidal Net (51,000, at 1,682 facilities) and Measles Vaccine (141,000). The measles form does not say which dose it is.
- **KenyaEMR tests** are coded answers to four questions (concepts 1643, 32, 2017901, 1366). Its outpatient visits are a visit type.
- **KenyaEMR medicine orders are complete now:** 5.5 million orders since July 2025 at 507 facilities, 44,511 of them for an ACT. In November the table held two days of loads.
- **KenyaEMR IPTp doses** are coded answers to "Dose given" (concept 2031577): about 18,000 since July 2025 at about 200 facilities. It records no net issued.
- **Admissions.** Tiberbu's `inpatient_record` holds about 216,000 admissions since July 2025 at 1,312 facilities, with ICD-11 diagnoses and a mark that the patient died; 6,383 are malaria admissions and 59 of those ended in death. KenyaEMR has 97,397 Inpatient visits at 374 facilities, 3,316 with malaria and 9 deaths, found from the person's date of death.
- **Sex and age come from the patient record.** The EMR rows carry cases, tests, attendances, admissions and deaths by sex and by six age groups (under 1, 1 to 4, 5 to 9, 10 to 14, 15 to 19, 20 and over), in a dashboard table of their own; KHIS cannot. In Tiberbu, positivity runs from 10.9% under one to 36.0% at 10 to 14.
- **The patient record is needed for age and sex,** so Tiberbu is used from August 2026, as before.
- **Stock.** Tiberbu's `stock_ledger_entry` holds 11.6 million movements at about 5,000 facilities, each with the item's balance in the store after it. 63,331 are malaria commodities: AL at 1,053 facilities and injectable artesunate at 570, but SP at 16, and almost nothing for rapid tests (189 movements, 5 of them issues) or nets (7). A facility's balance of a commodity is its items in all its stores added up, and a stock-out is a day that ends at zero or less. Each county names its own items, so the commodity is found from the text of the item's name, on a managed list.
- **KenyaEMR's stock tables cannot be used.** Of 1.23 million rows in `stockmgmt_stock_item_transaction`, 1.10 million name a stock item that `stockmgmt_stock_item` does not hold for that facility, and almost none tie to a row of `stockmgmt_stock_operation`. A balance cannot be worked out from what is left. The bridge's pull of these tables needs a look before they are of use.
- **Pregnancy status is worked out, not recorded.** Neither EMR writes "pregnant" on a test or an admission. A woman is taken as pregnant from an ANC enrolment to the first delivery recorded after it, or for 280 days where none is. That gives 787,484 such stretches for 763,140 women. Under it, 2,112 of Tiberbu's 50,358 confirmed cases in females are pregnant women, and 1,818 of KenyaEMR's 19,285. About eight in ten of KenyaEMR's tests on pregnant women are on the day of the ANC enrolment, so its positivity among them (5.7%) is a screening figure; Tiberbu's is 15.6%.

## The 25 Epi indicators, by source

| Epi row | Indicator | KHIS | EMRs | Built as |
|---:|---|---|---|---|
| 2 | Confirmed cases per 1,000 population | Yes | Count only | MAL-01 |
| 3 | Total confirmed cases | Yes | Yes | MAL-02 |
| 4 | Inpatient cases per 10,000 population | Yes | Count only | MAL-03 (count), MAL-11 (rate) |
| 5 | Malaria deaths per 100,000 population | Yes, no age | Count only, with age and sex | MAL-04 (count), MAL-12 (rate) |
| 6 | Confirmed cases who received ACT | Yes | Tiberbu, KenyaEMR | MAL-07 |
| 7, 8 | Managed to guidelines; correct dosage | No | No | Not built: no definition |
| 9 | IPTp three or more doses | Yes | Tiberbu, KenyaEMR | MAL-10 |
| 10 | Suspected cases tested | Yes | No: needs a rule for "suspected" | MAL-06 |
| 11 | ANC1 clients issued an ITN | Yes | Tiberbu | MAL-13 |
| 12 | Infants issued an ITN | Yes | Tiberbu | MAL-14 |
| 13 | Test positivity | Yes | Yes | MAL-05 |
| 14 | Confirmed malaria as share of outpatient attendance | Yes | Yes | MAL-15 |
| 15 | Blood slide positivity | Yes | Yes | MAL-16 |
| 16 | Blood examination rate | Yes | No population | MAL-17 |
| 17 | Public facilities with no stock-out | Partly | Tiberbu, for AL and artesunate. KenyaEMR's stock tables cannot be used | MAL-18 |
| 18 | Counties with zero indigenous cases | No | No | Not built: malaria tracker |
| 19 | Under-five malaria share in SMC areas | Yes | Tiberbu | MAL-19 |
| 20 | Case fatality rate | Yes | Yes | MAL-20 |
| 21 | Facilities sending outpatient data | Partly | Yes | MAL-09 |
| 22 | Admitting facilities reporting | Partly | Partly | MAL-21 |
| 23, 24, 25 | Notified in 24 hours; investigated in 72 hours; foci response | No | No | Not built: malaria tracker |

**Since 16 December 2026** the malaria tracker's events are in bronze (`bronze_khis_tracker`, programmes `MAL_CS` and `MAL_FOCI`), and rows 18, 23 and 24 are built as MAL-22, MAL-08 and MAL-23, for Kirinyaga, Laikipia, Nyandarua and Nyeri: 232 cases since July 2026. Row 25 is still not built: no foci response is recorded on the tracker. See `ndl-poc-transform/docs/indicators-malaria.md`.

| 26 | SMC coverage | No | No | Not built: eCHIS |

The codes MAL-01 to MAL-10 are the dashboard mock-up's (`resources/Malaria/Malaria_DHA_Programme_Mockup_v7.html`); MAL-11 to MAL-21 are the team's own.

## What is still missing from bronze

| Missing | What it would add |
|---|---|
| The malaria case-based surveillance tracker | Notification, investigation, foci response and zero-indigenous counties (Epi rows 18, 23, 24, 25; the mock-up's MAL-08) |
| eCHIS | SMC coverage (row 26), community IPTp |
| KHIS reporting rates | Completeness and timeliness by form, in place of the "has reported before" stand-in |
| County population projections (KNBS) | Sound denominators for the rates |
| MFL codes for the rest of the Master Facility List | Level and ownership for the 7,449 KHIS units that do not match |
| A list of facilities that admit | The denominator of row 22 |
| LMIS | Stock-outs from the system of record |
| KenyaEMR stock items and operations that match its transactions | KenyaEMR rows for stock-outs |
| The stratification workbook the mock-up cites | The programme's own strata and target counties, in place of the mock-up's illustration |

## What the programme needs to decide

The full list of 45 choices made in the build is in `ndl-poc-transform/docs/indicators-malaria.md`. The ones that change a headline figure most:

1. **Which positivity to show.** KHIS's outpatient form, its laboratory form and the EMRs disagree by a factor of two.
2. **Whether community cases are shown with facility cases.** They are 44% of KHIS's confirmed cases.
3. **The target counties** for IPTp, nets, SMC and elimination. IPTp three doses is 20.2% over all counties and 52.5% in the mock-up's 13.
4. **The denominator for IPTp and nets:** first ANC attendance, as built, or estimated pregnant women.
5. **What counts as a suspected case in the EMRs,** still open from page 06.
6. **A rule for outliers,** such as the 442 deaths of May 2026.
7. **How long after an ANC enrolment a woman is still counted as pregnant** where no delivery is recorded: 280 days as built. And whether ages 10 to 55 is the right range.
8. **Whether a ledger balance of zero is a stock-out.** Tiberbu shows AL out of stock in 13.7% of facility-months against KHIS's 3.8% on MOH 743. Either the form under-reports or receipts are not being written to the ledger.

## How this was checked

- Read-only queries on the Trino that holds bronze, and on the gold tables built from it, on 7 December 2026.
- The KHIS indicator tables were reconciled with bronze: for every mapped data element the national total in gold equals the total in bronze (for example 3,486,663 confirmed cases, 46,352,358 first attendances and 1,422 malaria deaths).
- Only totals were read. No patient row was viewed or saved, and none is on this page.
