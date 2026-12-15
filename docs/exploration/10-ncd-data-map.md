# NCD priority indicators: what bronze holds on 15 December 2026

This page records what was found when the non-communicable disease (NCD) priority indicators were built. It is the NCD companion of [07-malaria-khis-analytics.md](07-malaria-khis-analytics.md) and [08-hcf-khis-analytics.md](08-hcf-khis-analytics.md).

**The short answer:** the workbook has 34 indicators. 27 have a table in gold and 24 have figures. Most come from patient records in Tiberbu (Taifa Care, the workbook's own source), with KenyaEMR beside it. KHIS answers two outpatient indicators only, because its diabetes and hypertension form, MOH 740, is not in bronze. Seven indicators are not built: the lake does not hold what they need.

**What has been checked.** Everything below was read from bronze on the Trino that holds it, on 15 December 2026, as totals, with the explorer. No patient row was viewed or saved. MOH 740 was read from KHIS itself, as national totals. The indicators are built in `ndl-poc-transform` (branch `feat/ncds`) and described one by one in its `docs/indicators-ncd.md`; the dashboards are described in `ndl-poc-consumption/docs/metabase-ncd.md`.

## The inputs

In `planning/NCDs/`:

| File | What it is |
|---|---|
| `NCD_Priority_Indicator.xlsx` | 34 indicators, NCD-01 to NCD-34, in 14 thematic areas, with definitions, numerators and denominators, reporting frequency, colour bands, disaggregations and notes. Every one names "Taifa Care" as its source. Baselines read "to confirm from Taifa Care" and targets "proposed" |
| `Kenya_NCD_Dashboard_Mockup_v7.html` | An eight-page mock-up, "Kenya NCD Programme Intelligence", version 7 of 12 December 2026. Its values are made up. It offers three sources (EMR, KHIS, LMIS) and marks each indicator as EMR only, EMR or KHIS, or LMIS. It differs from the workbook in one place that matters: NCD-01 and NCD-04 need a visit and a prescription, where the workbook's wording is a visit alone |

## What each source holds

### Tiberbu (`bronze_tiberbu`)

| Table | Rows | What it gives |
|---|---:|---|
| `diagnosis_entry` | 25.1 million | Diagnoses on doctors' notes, as an ICD-11 code with its title. 1.26 million are hypertension (`BA00` to `BA04`), 637,000 diabetes (`5A10` to `5A14`). About three in four carry the "suspected" mark |
| `doctors_notes` | about 30 million | The note a diagnosis sits on: the patient, the day, the facility, the encounter. About 5,000 facilities by November 2026 |
| `vital_signs` | 10.1 million | Blood pressure, as two number columns. About 5,100 facilities from October 2026 |
| `doctor_drug_prescription`, `drug_prescription` | 15.3 and 15.5 million | Medicines prescribed, by name. The first was last loaded on 24 November 2026; the second is current |
| `lab_test` and its result tables | 4.7 million | Random blood sugar 527,000 tests, fasting 26,000, HbA1c 29,000, sickling test and haemoglobin electrophoresis 3,400. Results are typed by hand: about half of the HbA1c results are a usable number |
| `inpatient_record` | 243,000 | Admissions, with up to five diagnoses and whether the patient died |
| `clinical_procedure` | 2.3 million | About 250 completed amputations |
| `health_program_enrollment` | 2.9 million | "Diabetes and Hypertension" 45,700 enrolments, "Hypertension" 28,600, "Diabetes" 8,200. Not used: the diagnoses reach far more patients |
| `form_data_repository` | 10.3 million | The programme's own forms (patient details, history, examination, interventions) have under 1,000 records each. Not used |
| `patient_appointment` | 12.8 million | Nearly all are the day's queue: of about 8 million rows from August to November 2026, about 13,000 were booked for a later day |
| `patient_referral` | 20,000 | Referrals of every kind; does not say what for |
| `customer_insurance_schemes` | 9.8 million | Each patient's insurance schemes, with no history. Not read yet |

Counted through the lake's register rule: 284,000 patients with hypertension recorded (201,000 confirmed), 110,000 with diabetes (81,000 confirmed), 4,000 with sickle cell disease.

### KenyaEMR (`bronze_kenyaemr`)

| Table | Rows | What it gives |
|---|---:|---|
| `encounter_diagnosis` | 1.4 million | Coded diagnoses at about 490 facilities. Essential hypertension is its sixth most common diagnosis. The concepts carry no ICD code in bronze, so they are matched by name |
| `orders` | 16.8 million | Medicine orders: nifedipine, hydrochlorothiazide, amlodipine, metformin, losartan. Almost no insulin and no hydroxyurea |
| `obs` | 607 million | Blood pressure and laboratory answers are in here. Not read yet: it is the largest table on a Trino that falls over under heavy reads |
| `encounter` | 60 million | "NCD enrollment" 10,500 encounters, "NCD followup" 6,500. Not used |

Its register: 29,500 patients with hypertension, 7,800 with diabetes, 1,900 with sickle cell disease. Loaded to 22 November 2026.

### KHIS (`bronze_khis_analytics`)

31 forms, January 2024 to November 2026. **MOH 740 is not one of them.**

| Form | NCD lines | Used |
|---|---|---|
| MOH 705 A and B (outpatient) | Hypertension, diabetes, asthma, cardiovascular conditions, rheumatic fever, epilepsy, mental disorders, neoplasms, overweight, road traffic injuries and deaths from them | Asthma (NCD-22) and road traffic injuries (NCD-34), with first attendances and population |
| MOH 706 (laboratory) | Blood sugar total, high and low; HbA1c | Not used: tests, not people. "Blood sugar high" holds an impossible value |
| MOH 515 (community) | Hypertension and diabetes lines | Not used: what they count needs confirming |
| Population estimates | Total, under 5, under 15, 15 to 24, 25 to 59, over 60 | Total only. There is no 18-and-over line |

**MOH 740 in KHIS itself** (data set `yTwWwGnydsq`, 51 data elements), national, September 2026: 59,000 diabetes patients in care, 159,000 hypertension, 42,000 with both; 5,300 newly diagnosed; 58,000 revisits; 9,200 screened for diabetic foot; 26,000 screened for TB; 14,000 with insurance. Its admission and death lines are empty. For the element list, run `uv run python scripts/khis_compare.py form "MOH 740" --csv out/moh740_elements.csv` in `explorer/`; the monthly figures come from `explorer/queries/khis_api/moh740_ncd.toml`.

### Others

- **AMRS (`bronze_ampath`):** about 1,800 chronic disease screening encounters and 2,000 NCD initial and follow-up encounters since 2024. No diagnosis or order table. Not read.
- **LMIS (`bronze_nlmis`):** new on 8 December 2026. 8,700 stock submissions, 103,000 lines, 464 products, among them amlodipine, losartan, hydrochlorothiazide, metformin, insulin and atorvastatin. Not staged yet.
- **eCHIS:** not in bronze.

## Which indicators stand on what

| Indicators | Source | Standing |
|---|---|---|
| NCD-01, 02, 04, 05, 09, 10, 11, 12 | Tiberbu, KenyaEMR | Built |
| NCD-03, 06, 07, 08, 18, 23, 26, 29, 30 | Tiberbu | Built. KenyaEMR needs its `obs` read |
| NCD-16, 17, 19 | Tiberbu, KenyaEMR | Built. KHIS will join NCD-16 with MOH 740 |
| NCD-22, 34 | KHIS, Tiberbu, KenyaEMR | Built. KHIS is asthma alone for NCD-22, and the only rate for NCD-34 |
| NCD-27, 28 | Tiberbu, KenyaEMR | Built. KHIS has no line |
| NCD-15, 20, 21 | KHIS, MOH 740 | Ready and empty |
| NCD-13 | eCHIS | Not built |
| NCD-14 | Booked appointments | Not built: not recorded |
| NCD-24, 25 | Coded genotype | Not built: not recorded |
| NCD-31, 32 | Adult catchment population | Not built: none for the EMR facilities |
| NCD-33 | LMIS | Not built yet |

## What to ask for

1. **MOH 740 in the KHIS pull:** one line in `dha-lake/config/khis_analytics/tables.yml` of the ingestion pipelines, `MOH740_DM_HTN: { id: yTwWwGnydsq, period_type: monthly, start: 2025-07 }`. Five indicators then gain KHIS rows with no change to the models.
2. **Tiberbu's `doctor_drug_prescription` loaded again:** it stopped on 24 November 2026.
3. **The programme's word on 17 rules** this build had to choose, listed at the end of `ndl-poc-transform/docs/indicators-ncd.md`. The three that move figures most: what counts as a confirmed diagnosis, whether diabetes with no stated type is type 2, and whether NCD-01 and NCD-04 need a prescription as well as a visit.
4. **eCHIS and catchment populations,** for the screening and referral indicators.
