# Recount of `iceberg/` and `khis/`: tables and sizes on 9 December 2026

A second count of the two folders of `s3://dha-analytics` that matter for clinical products, four weeks after the first exploration of 11 November 2026. It covers every folder under `iceberg/`, where the first count covered only the five EMR folders, and every folder under `khis/`.

This page does not replace [01-bucket-map.md](01-bucket-map.md) and [02-source-table-inventory.md](02-source-table-inventory.md). Those stay as the record of 11 November. Where the two differ, this page is the newer one. The same figures, with the column names of every table, are in [table_inventory_2026-12-09.csv](table_inventory_2026-12-09.csv).

## The short answer

- **`iceberg/` holds 13 folders and 353 Iceberg tables**, with 7.76 billion rows and 432 GB of current data. Four folders are new since 11 November: `hmis_kenya_emr_conso_by_month`, `hmis_tiberbu_ingestion_by_month`, `nlmis` and `P360`.
- **`khis/` has not changed since 8 July 2026.** It is still 165 MB in 308 files. The national KHIS figures that the proof of concept reads (`bronze_khis` and `bronze_khis_analytics`) are not in this folder; they are in the proof of concept's own bronze.
- **KenyaEMR has swapped over.** The consolidated copy, `hmis_kenya_emr_conso`, has not been loaded since 27 November. The older per-facility copy, `hmis_kenya_emr`, which had stopped in October, was loaded today. A third copy, split by month, has appeared for five tables.
- **The hole in KenyaEMR's `orders` is filled.** The consolidated copy now holds 18.3 million orders where it held 27,811.
- **Tiberbu and AMRS are still loading**, to 8 and 9 December. Tiberbu has grown from 479 to 599 million rows.
- **The client registry is still frozen** at 31 August 2026.
- **`nlmis` is new, and too thin for the malaria stock-out indicator today:** stock reports from 449 facilities in six counties, for one programme, loaded once on 17 November. Only 53 of its 102,964 stock lines are an antimalarial.

## How to read the figures

- **An Iceberg table's rows, size and file count** come from its newest metadata file: the summary of the current snapshot. That is the table as a reader sees it today. Older files that are still in the folder are not counted.
- **"First load"** is the oldest snapshot the table still records, and **"last load"** is the current one. A table that was restarted, or whose old snapshots were removed, shows a late first load.
- **A folder that is not an Iceberg table** (Parquet files, bookkeeping) is sized by adding up every object in it. Its dates are those of its oldest and newest file. Rows were not counted, because that means opening the files.
- **No row of data was read.** Only folder listings and table metadata.

## `iceberg/` at a glance

| Folder | What it holds | Tables | Rows | Current size | Last load | State | On 11 November |
|---|---|---:|---:|---:|---|---|---|
| `hmis_kenya_emr_conso` | KenyaEMR, consolidated copy | 53 | 1,151,213,333 | 27.7 GB | 2026-11-27 | Stopped on 27 November | 53 tables, 864,257,404 rows |
| `hmis_kenya_emr` | KenyaEMR, per-facility copy | 72 | 1,445,187,772 | 34.6 GB | 2026-12-09 | Loading again | 72 tables, 1,263,293,871 rows |
| `hmis_kenya_emr_conso_by_month` | KenyaEMR, five large tables split by month | 5 | 815,701,167 | 24.2 GB | 2026-12-08 | New since 26 November | not counted by table |
| `hmis_ampath_prod` | AMPATH AMRS, production | 41 | 544,903,718 | 12.7 GB | 2026-12-09 | Loading | 41 tables, 531,516,625 rows |
| `hmis_ampath_uat` | AMPATH AMRS, test copy | 44 | 642,190,667 | 15.1 GB | 2026-08-27 | Unchanged since August | 44 tables, 642,190,667 rows |
| `hmis_tiberbu_ingestion` | Tiberbu HMIS | 59 | 598,765,796 | 40.3 GB | 2026-12-08 | Loading | 57 tables, 478,557,669 rows |
| `hmis_tiberbu_ingestion_by_month` | Tiberbu, 15 large tables split by month | 15 | 369,878,715 | 25.3 GB | 2026-12-09 | New since 27 November | not counted by table |
| `facility_safaricom` | Facility registry | 1 | 199,812 | 0.1 GB | 2026-12-09 | Loading | not counted by table |
| `hie_tiberbu_iceberg` | Client registry and two related tables | 3 | 54,505,657 | 6.8 GB | 2026-08-31 | Unchanged since August | not counted by table |
| `nlmis` | Stock reports from facilities, six counties (new) | 8 | 154,684 | under 0.1 GB | 2026-11-17 | One load, 17 November | not counted by table |
| `P360` | Health worker registry extracts and pre-authorisation records (new) | 4, as Parquet | not counted | 0.1 GB | 2026-12-09 | Loading since 26 November | not counted by table |
| `hmis_provider_portal` | Insurance claims summaries | 47 | 2,018,852,678 | 237.2 GB | 2026-12-07 | A few tables still loading | not counted by table |
| `prescription_and_dispensing` | Prescription and authorisation summaries | 5 | 117,825,856 | 8.1 GB | 2026-07-12 | Unchanged since July | not counted by table |

Besides the tables, 9 bookkeeping folders (`_run_manifests`, `_watermarks`, `_control`) sit inside these folders. They are listed in the CSV and left out of the tables below.

## What changed in the EMR folders

### KenyaEMR

- **`hmis_kenya_emr_conso` stopped.** All 53 tables were last loaded between 22 and 27 November. It grew from 864 million to 1.15 billion rows before that.
- **Most of that growth is reference tables, not clinical records.** `concept_reference_map` went from 2,658 rows to 131 million and `concept_reference_term` from 2,658 to 110 million. `obs` grew by 8 million and `encounter` by 0.7 million.
- **`orders` was filled in:** 18,323,663 rows, loaded between 12 and 23 November. The first exploration found 27,811.
- **`hmis_kenya_emr` is loading again.** 53 of its 72 tables were loaded on 9 December. It holds 1.45 billion rows, up from 1.26 billion. The other 19 tables are still the partial August load: `patient` still has 99,639 rows.
- **`hmis_kenya_emr_conso_by_month` is new:** `obs`, `encounter`, `visit`, `orders` and `encounter_diagnosis`, first loaded on 26 and 27 November and last on 8 December. Four of the five hold exactly the rows of the consolidated copy, and `visit` holds four fewer. So this is the consolidated copy laid out again, not new data.
- **Which copy is current is no longer clear.** On 11 November the consolidated copy looked like the replacement for the per-facility one. Today the per-facility copy is the one being loaded. This needs asking: it is question 1 of the first exploration, and the answer may have changed.

### AMRS

- **41 tables, 545 million rows**, up from 532 million. 28 tables were loaded on 9 December.
- **`drug_order` grew from 21.4 to 32.7 million rows** while `orders` grew from 890,096 to 901,163. The mismatch between the two, question 3 of the first exploration, is wider.
- **`pre_auth_requests` has no data.** Six tables were last loaded between 11 September and 16 November.
- **`hmis_ampath_uat`, the test copy, is untouched** since 27 August.

### Tiberbu

- **59 table folders, 599 million rows, 40 GB**, up from 57 folders, 479 million rows and 33 GB. 46 tables were loaded on 8 December.
- **One table is new:** `blood_storage_equipment`, with 3 rows. The other extra folder is `hmis_tiberbu_ingestion.db/drug_prescription`, the old June copy the first exploration said to ignore.
- **48 tables record no snapshot before 2 or 3 December.** Either they were restarted then, or their older snapshots were removed. `patient` (11.5 million rows), `patient_encounter` (33.7 million) and `form_data_repository` (10.4 million) are among them.
- **The small files are still piling up:** about 310,000 data files, where there were 243,000.
- **`hmis_tiberbu_ingestion_by_month` is new:** 15 of the large tables, first loaded on 27 and 28 November and still loading. **Nine of them hold one and a half to three times the rows of the main table of the same name**, and the reason is not known:

| Table | Rows, split by month | Rows, main table |
|---|---:|---:|
| `patient_encounter` | 91,892,877 | 33,660,983 |
| `normal_test_result` | 56,483,994 | 56,477,408 |
| `patient_appointment` | 36,891,397 | 16,118,905 |
| `form_data_repository` | 33,212,608 | 10,404,032 |
| `doctors_notes` | 30,969,334 | 30,970,749 |
| `scheme_claim` | 27,452,275 | 28,181,592 |
| `drug_prescription` | 25,500,132 | 16,280,938 |
| `diagnosis_entry` | 25,329,527 | 25,480,050 |
| `vital_signs` | 19,690,074 | 10,159,608 |
| `lab_test` | 13,012,020 | 5,031,478 |
| `health_program_enrollment` | 2,993,247 | 2,991,746 |
| `inpatient_occupancy` | 2,787,066 | 1,797,594 |
| `custom_lab_results` | 2,634,910 | 2,634,047 |
| `inpatient_record` | 1,017,474 | 531,679 |
| `death_notification` | 11,780 | 6,862 |

Do not treat the two Tiberbu copies as the same data until the lake's owners say what the split copy holds.

## The registries and the new folders

- **`facility_safaricom/facility_registry`:** 199,812 rows and 70 columns, loaded up to 9 December.
- **`hie_tiberbu_iceberg`:** `client_registry` has 31,810,655 rows and 100 columns. It and its two neighbours were last loaded on 31 August. Question 9 of the first exploration still stands.
- **`nlmis`** and **`P360`** are new. Each was opened on 9 December, for totals and column names only; the next two sections say what was found.

## A first look inside `nlmis`

Eight tables from one load on 17 November 2026, 154,684 rows in all. Counted as totals with the explorer.

| Table | Rows | What it is |
|---|---:|---|
| `facility_stock_submissions` | 8,689 | One stock report from one facility on one day |
| `facility_stock_submission_lines` | 102,964 | One product on one report: stock on hand, received, dispensed, expired |
| `facilities` | 6,647 | The facility list of the stock system |
| `dim_product` | 464 | A product list with categories |
| `mv_stock_visibility_line_facts` | 27,542 | A summary by facility, product and month, with stock-out days and months of stock |
| `mv_facility_stock_last_reported` | 6,647 | When each facility last reported |
| `mv_facility_stock_reporting_days` | 1,088 | Days reported by facility and month |
| `mv_facility_product_fulfillment` | 643 | Quantity requested against quantity fulfilled |

- **Reach: 449 facilities in six counties.** Kericho has 158, Kajiado 111, Nairobi 108 and Kirinyaga 67. Kisii has 3 and Kiambu 1. None of the lake-region counties with the most malaria is covered beyond Kisii's three.
- **Period: 20 August to 17 November 2026**, and growing: 72 facilities in the August summary, 256 in September, 327 in October and 432 in November.
- **One programme only:** code `PHAR017`, named "Essential Medicines" in the summary.
- **Antimalarials are almost absent.** 53 stock lines are artemether-lumefantrine, from at most 24 facilities, and two of them show zero stock. No line is artesunate, sulfadoxine-pyrimethamine, a malaria rapid test or a net.
- **The product list does not match the reports.** The reports use 2,254 product codes, mostly starting `PH`. Only 44 of them are in `dim_product`, whose codes start `PM`. The summary table carries its own product names for 2,078 of them, so use those.
- **Facilities carry a code.** Each report has an `hfrcode`, and it matches `facilities.code` for all 449 reporting facilities; 454 different codes appear on the reports. Whether it is the Master Facility List code was not checked.
- **Verdict for malaria:** not a source for the stock-out indicator yet. It would become one if it reached the malaria counties and carried the programme's commodities. It is a ready-made source for essential-medicine stock in four counties.

## A first look inside `P360`

`iceberg/P360/F360_ingestion/` holds four tables as plain Parquet batches, not Iceberg, arriving since 26 November and still arriving on 9 December. Only file listings were read, and the column names of one table.

| Table | Parquet files | Size (MB) |
|---|---:|---:|
| `v_preauth_record_shared` | 136 | 110.8 |
| `hwr_p360_professional` | 83 | 4.4 |
| `hwr_p360_affiliation` | 73 | 1.7 |
| `hwr_p360_login_day` | 70 | 0.8 |

- **`hwr_p360_professional` is a health worker registry extract:** cadre, specialty, licence type and dates, county, primary facility, and a client registry identifier. It describes named staff, so treat it as personal data.
- **`v_preauth_record_shared` is by its name insurance pre-authorisation records.** Its columns were not read.
- **Each table has a `bootstrap` folder and daily `incremental` folders.** A record can therefore appear more than once. Rows were not counted.
- **Not needed for the clinical products so far.** The health worker tables could matter later for staffing indicators.

## `khis/`

Nothing here is an Iceberg table. Each folder holds Parquet files under a `run_id=` folder, split by `api_id=` (one per KHIS indicator) or by `date=`.

| Folder | Runs | Files | Size (MB) | Loaded |
|---|---:|---:|---:|---|
| `analytics_fact_mart_insert_table_v2` | 2 | 58 | 26.7 | 2026-06-21 to 2026-07-08 |
| `facility_details_v2` | 1 | 34 | 21.0 | 2026-07-08 |
| `khis.analytics_fact_mart_insert_table_v2` | 1 | 114 | 75.6 | 2026-06-11 |
| `khis.facility_details_table` | 1 | 1 | 0.6 | 2026-06-11 |
| `khis.facility_details_v2` | 1 | 5 | 4.5 | 2026-06-11 |
| `khis.khis_data_table` | 1 | 16 | 9.9 | 2026-06-11 |
| `khis_apis_v2` | 1 | 68 | 26.6 | 2026-07-08 |
| `_manifests` |  | 4 | 0.1 | 2026-06-11 to 2026-07-08 |
| `_progress` |  | 4 | 0.0 | 2026-06-11 |
| `_schemas` |  | 4 | 0.0 | 2026-06-11 |
| **All of `khis/`** | | **308** | **164.9** | 2026-06-11 to 2026-07-08 |

- **Loaded on three days, the last on 8 July 2026.** The folders whose names start with `khis.` are from 11 June, one run of `analytics_fact_mart_insert_table_v2` is from 21 June, and the rest are from 8 July.
- **`khis_apis_v2` is the folder the explorer reads.** It holds 23 `api_id` folders, the 23 indicators described in the bucket map.
- **`analytics_fact_mart_insert_table_v2` and `facility_details_v2` hold 34 `api_id` folders each** in their July run, eleven more than `khis_apis_v2`. Those eleven have not been opened.
- **Rows were not counted.** The first exploration's description still holds: a value per facility per month for July 2025 to June 2026.
- **The national KHIS figures are elsewhere.** `bronze_khis_analytics` (32.2 million values, pulled on 6 December) and `bronze_khis` are in the proof of concept's bronze, which is filled by its own pulls from KHIS. See [07-malaria-khis-analytics.md](07-malaria-khis-analytics.md).

## Financing folders

Not needed for clinical products. Counted here because they are under `iceberg/`.

- **`hmis_provider_portal`: 47 Iceberg tables, 2.02 billion rows, 237 GB of current data.** Most were loaded once in October. Thirteen were loaded in November or later, the last on 7 December.
- **The folder holds much more than its current tables.** The bucket map gave it 801 GB by adding up every object. Three of its sub-folders alone hold these totals, against the current data of the tables inside them:

| Sub-folder | All objects | Current data of its tables |
|---|---:|---:|
| `claims_funnel` | 184.1 GB | 59.0 GB |
| `sha_marts/Bootstrap` | 155.5 GB | 58.8 GB |
| `sha_marts/Incremental` | 31.8 GB | 0.8 GB |

- **`claims_funnel/` and `sha_marts/` hold the same three tables twice**, with nearly equal row counts.
- **`prescription_and_dispensing`: 5 tables, 118 million rows, 8 GB**, unchanged since 12 July.

## Questions this raises for the lake's owners

1. Which KenyaEMR copy is current now: `hmis_kenya_emr`, which is being loaded, or `hmis_kenya_emr_conso`, which stopped on 27 November?
2. What are the `_by_month` folders for, and will they replace the main tables?
3. Why do nine Tiberbu tables hold one and a half to three times as many rows in the split copy as in the main one?
4. Were the Tiberbu tables restarted on 2 December, or were old snapshots removed?
5. In `P360`, how is a record in the bootstrap load told apart from a later copy of it in an incremental batch?
6. Will `nlmis` be loaded again after 17 November, and will it reach the malaria counties and carry antimalarials, rapid tests and nets?
7. Will the KHIS folder be refreshed, or is the direct pull into bronze the way KHIS arrives from now on?

## Every table, by folder

Largest first. "Rows on 11 Nov" is from the first inventory, for the five folders it covered.

### `iceberg/hmis_kenya_emr_conso`

| Table | Rows | Size (MB) | Data files | Columns | First load | Last load | Rows on 11 Nov |
|---|---:|---:|---:|---:|---|---|---:|
| `obs` | 698,055,353 | 16,643.3 | 2,279 | 33 | 2026-10-19 | 2026-11-23 | 689,590,829 |
| `concept_reference_map` | 131,429,126 | 1,367.4 | 667 | 10 | 2026-11-19 | 2026-11-22 | 2,658 |
| `concept_reference_term` | 110,414,613 | 2,653.5 | 646 | 16 | 2026-11-19 | 2026-11-22 | 2,658 |
| `encounter` | 75,735,214 | 2,345.7 | 1,165 | 18 | 2026-10-19 | 2026-11-23 | 74,990,769 |
| `visit_attribute` | 35,984,060 | 997.5 | 1,100 | 14 | 2026-10-19 | 2026-11-22 | 35,196,582 |
| `visit` | 22,120,038 | 771.9 | 1,058 | 18 | 2026-10-19 | 2026-11-23 | 21,887,033 |
| `orders` | 18,323,663 | 761.5 | 544 | 34 | 2026-11-12 | 2026-11-23 | 27,811 |
| `patient_identifier` | 10,671,043 | 326.6 | 1,051 | 17 | 2026-10-19 | 2026-11-23 | 10,431,742 |
| `drug` | 9,331,116 | 73.7 | 545 | 20 | 2026-11-19 | 2026-11-22 | 3,204 |
| `drug_order` | 8,100,243 | 38.8 | 838 | 19 | 2026-10-19 | 2026-11-23 | 8,078,900 |
| `location` | 7,419,681 | 203.1 | 1,076 | 37 | 2026-10-19 | 2026-11-22 | 7,401,414 |
| `person` | 5,392,411 | 155.9 | 1,066 | 22 | 2026-10-19 | 2026-11-23 | 5,309,913 |
| `concept_set` | 2,901,759 | 19.6 | 1,071 | 8 | 2026-10-19 | 2026-11-22 | 2,859,015 |
| `concept_name` | 2,134,023 | 80.3 | 1,070 | 16 | 2026-11-06 | 2026-11-22 | 367,842 |
| `concept` | 1,664,803 | 50.5 | 1,068 | 18 | 2026-11-07 | 2026-11-22 | 5,357 |
| `medication_dispense` | 1,622,606 | 88.5 | 799 | 35 | 2026-10-19 | 2026-11-23 | 1,484,059 |
| `encounter_diagnosis` | 1,466,903 | 54.8 | 968 | 20 | 2026-10-19 | 2026-11-23 | 1,293,219 |
| `stockmgmt_stock_item_transaction` | 1,302,366 | 57.0 | 906 | 18 | 2026-10-19 | 2026-11-23 | 1,186,132 |
| `iclm_virtual_claim` | 1,192,999 | 1,181.0 | 886 | 79 | 2026-10-19 | 2026-11-23 | 813,273 |
| `stockmgmt_stock_item_packaging_uom` | 1,185,615 | 36.2 | 1,054 | 14 | 2026-11-07 | 2026-11-22 | 591,211 |
| `stockmgmt_stock_item` | 1,131,502 | 64.1 | 1,053 | 33 | 2026-11-07 | 2026-11-22 | 562,286 |
| `iclm_vc_intervention` | 782,509 | 61.6 | 857 | 46 | 2026-10-19 | 2026-11-23 | 564,724 |
| `encounter_type` | 688,712 | 17.3 | 1,069 | 15 | 2026-10-19 | 2026-11-23 | 578,124 |
| `global_property` | 553,104 | 49.5 | 532 | 14 | 2026-10-19 | 2026-11-22 | 544,511 |
| `cashier_bill_line_item` | 488,943 | 25.1 | 871 | 21 | 2026-11-07 | 2026-11-23 | 36,968 |
| `form` | 285,180 | 9.8 | 537 | 19 | 2026-11-19 | 2026-11-23 | 106,106 |
| `cashier_bill_payment` | 159,719 | 10.3 | 827 | 16 | 2026-11-07 | 2026-11-23 | 10,623 |
| `iclm_vc_bill_line` | 159,020 | 34.1 | 822 | 33 | 2026-11-07 | 2026-11-23 | 9,803 |
| `cashier_bill` | 134,701 | 14.7 | 870 | 26 | 2026-11-07 | 2026-11-23 | 9,594 |
| `patient_identifier_type` | 98,769 | 10.2 | 1,021 | 20 | 2026-10-19 | 2026-11-23 | 86,124 |
| `bed_patient_assignment_map` | 69,464 | 5.9 | 353 | 16 | 2026-10-19 | 2026-11-23 | 59,165 |
| `location_tag` | 28,719 | 5.1 | 1,020 | 13 | 2026-10-27 | 2026-11-23 | 27,308 |
| `visit_attribute_type` | 26,827 | 8.0 | 1,020 | 19 | 2026-10-19 | 2026-11-23 | 23,432 |
| `procedures` | 26,814 | 4.8 | 179 | 46 | 2026-10-19 | 2026-11-23 | 24,331 |
| `bed_location_map` | 22,074 | 1.0 | 342 | 6 | 2026-10-19 | 2026-11-23 | 15,702 |
| `bed` | 21,288 | 3.1 | 483 | 14 | 2026-10-24 | 2026-11-23 | 18,524 |
| `stockmgmt_stock_operation` | 19,735 | 14.4 | 923 | 42 | 2026-11-07 | 2026-11-23 | 4,267 |
| `location_tag_map` | 18,428 | 0.0 | 10 | 3 | 2026-10-27 | 2026-11-23 | 18,403 |
| `visit_type` | 14,471 | 5.4 | 1,021 | 13 | 2026-10-19 | 2026-11-23 | 12,527 |
| `stockmgmt_stock_batch` | 10,073 | 6.6 | 911 | 20 | 2026-11-07 | 2026-11-23 | 3,956 |
| `relationship_type` | 5,330 | 3.7 | 533 | 16 | 2026-11-26 | 2026-11-27 | 5,340 |
| `stockmgmt_stock_operation_type` | 3,039 | 10.5 | 1,020 | 29 | 2026-11-07 | 2026-11-23 | 1,590 |
| `bed_type` | 2,954 | 5.2 | 1,017 | 14 | 2026-11-07 | 2026-11-23 | 1,547 |
| `concept_map_type` | 2,038 | 5.2 | 1,019 | 14 | 2026-11-07 | 2026-11-23 | 1,068 |
| `order_type` | 2,036 | 6.1 | 1,019 | 15 | 2026-11-07 | 2026-11-23 | 1,067 |
| `stockmgmt_party` | 1,877 | 4.7 | 1,015 | 13 | 2026-11-07 | 2026-11-23 | 978 |
| `stockmgmt_stock_source` | 1,655 | 5.3 | 1,012 | 14 | 2026-11-07 | 2026-11-23 | 861 |
| `iclm_claim_intervention` | 1,384 | 0.2 | 39 | 13 | 2026-10-19 | 2026-11-23 | 1,309 |
| `relationship` | 1,279 | 2.2 | 374 | 16 | 2026-11-26 | 2026-11-27 | 1,154 |
| `cashier_payment_mode` | 1,245 | 5.1 | 1,001 | 14 | 2026-11-07 | 2026-11-23 | 646 |
| `iclm_packages` | 1,068 | 11.4 | 1,068 | 31 | 2026-11-07 | 2026-11-22 | 534 |
| `concept_reference_source` | 1,020 | 5.7 | 1,020 | 16 | 2026-11-07 | 2026-11-23 | 534 |
| `iclm_claim` | 721 | 0.8 | 41 | 55 | 2026-10-19 | 2026-11-23 | 677 |

### `iceberg/hmis_kenya_emr`

| Table | Rows | Size (MB) | Data files | Columns | First load | Last load | Rows on 11 Nov |
|---|---:|---:|---:|---:|---|---|---:|
| `obs` | 675,538,195 | 15,752.1 | 2,548 | 33 | 2026-08-20 | 2026-12-09 | 674,348,728 |
| `concept_reference_map` | 192,207,753 | 2,409.3 | 2,711 | 10 | 2026-08-24 | 2026-12-09 | 130,942,870 |
| `concept_reference_term` | 144,964,840 | 3,957.6 | 2,627 | 16 | 2026-08-24 | 2026-12-09 | 110,849,275 |
| `concept_name` | 137,759,293 | 3,471.9 | 2,711 | 16 | 2026-08-20 | 2026-12-09 | 92,925,705 |
| `encounter` | 78,908,232 | 2,418.1 | 2,378 | 18 | 2026-08-20 | 2026-12-09 | 73,633,704 |
| `concept` | 60,466,698 | 1,166.1 | 2,589 | 18 | 2026-08-20 | 2026-12-09 | 48,478,747 |
| `visit_attribute` | 40,589,459 | 1,355.3 | 2,573 | 14 | 2026-08-26 | 2026-12-09 | 33,830,604 |
| `visit` | 24,492,471 | 889.7 | 2,401 | 18 | 2026-08-20 | 2026-12-09 | 21,458,446 |
| `orders` | 21,631,638 | 923.0 | 2,328 | 34 | 2026-08-20 | 2026-12-09 | 17,327,542 |
| `drug_order` | 11,201,839 | 62.5 | 1,512 | 19 | 2026-08-20 | 2026-12-09 | 8,062,380 |
| `drug` | 11,172,580 | 339.8 | 2,563 | 20 | 2026-08-20 | 2026-12-09 | 9,320,972 |
| `patient_identifier` | 10,420,924 | 356.3 | 2,424 | 17 | 2026-08-20 | 2026-12-09 | 9,988,323 |
| `location` | 8,959,218 | 374.9 | 2,575 | 37 | 2026-08-20 | 2026-12-09 | 7,384,171 |
| `person` | 5,236,623 | 174.4 | 2,507 | 22 | 2026-08-20 | 2026-12-09 | 5,152,337 |
| `concept_set` | 3,422,551 | 79.3 | 2,568 | 8 | 2026-08-20 | 2026-12-09 | 2,853,661 |
| `stockmgmt_stock_item_packaging_uom` | 2,670,967 | 73.4 | 619 | 14 | 2026-10-31 | 2026-12-09 | 2,209,613 |
| `cashier_bill_line_item` | 2,547,517 | 116.0 | 1,836 | 21 | 2026-08-26 | 2026-12-09 | 2,391,088 |
| `stockmgmt_stock_item` | 1,872,094 | 90.5 | 627 | 33 | 2026-10-31 | 2026-12-09 | 1,592,925 |
| `medication_dispense` | 1,440,064 | 97.0 | 1,714 | 35 | 2026-08-24 | 2026-12-09 | 1,248,980 |
| `cashier_bill_payment` | 1,075,906 | 46.5 | 1,768 | 16 | 2026-08-26 | 2026-12-09 | 1,051,567 |
| `stockmgmt_stock_item_transaction` | 1,023,781 | 57.5 | 2,010 | 18 | 2026-08-24 | 2026-12-09 | 992,887 |
| `encounter_diagnosis` | 999,216 | 51.4 | 2,232 | 20 | 2026-08-20 | 2026-12-09 | 987,821 |
| `cashier_bill` | 829,138 | 56.7 | 1,835 | 26 | 2026-08-26 | 2026-12-09 | 807,632 |
| `encounter_provider` | 809,729 | 27.1 | 14 | 14 | 2026-08-20 | 2026-08-23 | 809,729 |
| `iclm_packages` | 679,951 | 41.0 | 631 | 31 | 2026-10-13 | 2026-12-09 | 575,094 |
| `global_property` | 629,107 | 54.6 | 628 | 14 | 2026-08-20 | 2026-12-09 | 529,781 |
| `iclm_virtual_claim` | 563,369 | 586.8 | 1,784 | 81 | 2026-08-26 | 2026-12-09 | 557,622 |
| `encounter_type` | 491,699 | 37.9 | 2,530 | 15 | 2026-08-20 | 2026-12-09 | 476,124 |
| `relationship` | 382,692 | 17.0 | 374 | 16 | 2026-10-29 | 2026-12-09 | 375,261 |
| `iclm_vc_intervention` | 307,398 | 26.2 | 409 | 51 | 2026-10-13 | 2026-12-09 | 301,680 |
| `iclm_vc_bill_line` | 267,376 | 45.0 | 396 | 33 | 2026-10-13 | 2026-12-09 | 262,551 |
| `form` | 202,271 | 14.3 | 617 | 19 | 2026-08-20 | 2026-12-09 | 177,746 |
| `test_order` | 173,367 | 0.5 | 13 | 8 | 2026-08-20 | 2026-08-23 | 173,367 |
| `person_attribute` | 171,596 | 5.6 | 14 | 14 | 2026-08-20 | 2026-08-23 | 171,596 |
| `stockmgmt_stock_operation` | 127,463 | 13.9 | 481 | 42 | 2026-10-31 | 2026-12-09 | 122,037 |
| `concept_answer` | 125,825 | 2.3 | 14 | 9 | 2026-08-20 | 2026-08-23 | 125,825 |
| `person_name` | 102,378 | 4.3 | 14 | 21 | 2026-08-20 | 2026-08-23 | 102,378 |
| `person_address` | 102,236 | 4.1 | 14 | 37 | 2026-08-20 | 2026-08-23 | 102,236 |
| `patient` | 99,639 | 1.1 | 14 | 11 | 2026-08-20 | 2026-08-23 | 99,639 |
| `patient_identifier_type` | 73,808 | 24.7 | 2,507 | 20 | 2026-08-20 | 2026-12-09 | 72,232 |
| `stockmgmt_stock_batch` | 66,195 | 6.1 | 487 | 20 | 2026-10-31 | 2026-12-09 | 61,210 |
| `bed_patient_assignment_map` | 46,616 | 6.8 | 685 | 16 | 2026-08-20 | 2026-12-09 | 42,486 |
| `concept_map_type` | 44,874 | 13.6 | 2,513 | 14 | 2026-08-24 | 2026-12-09 | 41,094 |
| `patient_program` | 37,160 | 1.5 | 13 | 17 | 2026-08-20 | 2026-08-23 | 37,160 |
| `concept_reference_source` | 35,744 | 16.7 | 2,513 | 16 | 2026-08-24 | 2026-12-09 | 32,786 |
| `location_tag` | 27,914 | 13.7 | 2,505 | 13 | 2026-08-20 | 2026-12-09 | 26,240 |
| `concept_numeric` | 23,642 | 0.2 | 14 | 11 | 2026-08-20 | 2026-08-23 | 23,642 |
| `location_tag_map` | 21,234 | 1.0 | 669 | 3 | 2026-08-20 | 2026-12-09 | 18,381 |
| `visit_attribute_type` | 20,217 | 19.7 | 2,512 | 19 | 2026-08-26 | 2026-12-09 | 19,693 |
| `procedures` | 20,081 | 6.9 | 346 | 46 | 2026-08-24 | 2026-12-09 | 19,906 |
| `stockmgmt_party` | 16,742 | 3.0 | 588 | 13 | 2026-10-31 | 2026-12-09 | 15,267 |
| `bed` | 16,394 | 6.1 | 1,081 | 14 | 2026-08-20 | 2026-12-09 | 14,210 |
| `bed_location_map` | 15,422 | 1.8 | 645 | 6 | 2026-08-20 | 2026-12-09 | 14,740 |
| `visit_type` | 10,651 | 13.2 | 2,509 | 13 | 2026-08-20 | 2026-12-09 | 10,391 |
| `relationship_type` | 8,211 | 4.2 | 587 | 16 | 2026-10-29 | 2026-12-09 | 7,469 |
| `stockmgmt_stock_operation_type` | 8,186 | 6.4 | 588 | 29 | 2026-10-31 | 2026-12-09 | 7,435 |
| `bed_type` | 7,538 | 12.9 | 2,517 | 14 | 2026-08-20 | 2026-12-09 | 7,369 |
| `order_type` | 6,178 | 15.1 | 2,497 | 15 | 2026-08-20 | 2026-12-09 | 5,988 |
| `cashier_payment_mode` | 4,962 | 12.5 | 2,416 | 14 | 2026-08-26 | 2026-12-09 | 4,763 |
| `stockmgmt_stock_source` | 2,293 | 3.1 | 583 | 14 | 2026-10-31 | 2026-12-09 | 2,148 |
| `procedure_order` | 1,496 | 0.0 | 3 | 13 | 2026-08-20 | 2026-08-23 | 1,496 |
| `iclm_claim_intervention` | 1,234 | 0.1 | 19 | 13 | 2026-10-13 | 2026-12-09 | 1,234 |
| `provider` | 851 | 0.1 | 14 | 17 | 2026-08-20 | 2026-08-23 | 851 |
| `conditions` | 811 | 0.1 | 8 | 23 | 2026-08-20 | 2026-08-23 | 811 |
| `person_attribute_type` | 662 | 0.1 | 14 | 18 | 2026-08-20 | 2026-08-23 | 662 |
| `iclm_claim` | 633 | 1.7 | 95 | 55 | 2026-08-26 | 2026-12-09 | 633 |
| `concept_class` | 476 | 0.1 | 14 | 13 | 2026-08-20 | 2026-08-23 | 476 |
| `program` | 286 | 0.1 | 14 | 12 | 2026-08-20 | 2026-08-23 | 286 |
| `concept_datatype` | 168 | 0.1 | 14 | 12 | 2026-08-20 | 2026-08-23 | 168 |
| `patient_state` | 0 | 0.0 | 0 | 17 | 2026-08-20 | 2026-08-23 | 0 |
| `program_workflow` | 0 | 0.0 | 0 | 10 | 2026-08-20 | 2026-08-23 | 0 |
| `program_workflow_state` | 0 | 0.0 | 0 | 12 | 2026-08-20 | 2026-08-23 | 0 |

### `iceberg/hmis_kenya_emr_conso_by_month`

| Table | Rows | Size (MB) | Data files | Columns | First load | Last load |
|---|---:|---:|---:|---:|---|---|
| `obs` | 698,055,353 | 20,130.2 | 572 | 33 | 2026-11-27 | 2026-12-08 |
| `encounter` | 75,735,214 | 2,794.9 | 554 | 18 | 2026-11-26 | 2026-12-08 |
| `visit` | 22,120,034 | 905.0 | 544 | 18 | 2026-11-26 | 2026-12-08 |
| `orders` | 18,323,663 | 909.2 | 350 | 34 | 2026-11-27 | 2026-12-08 |
| `encounter_diagnosis` | 1,466,903 | 58.0 | 34 | 20 | 2026-11-26 | 2026-12-08 |

### `iceberg/hmis_ampath_prod`

| Table | Rows | Size (MB) | Data files | Columns | First load | Last load | Rows on 11 Nov |
|---|---:|---:|---:|---:|---|---|---:|
| `obs` | 454,034,782 | 10,676.0 | 2,332 | 30 | 2026-09-11 | 2026-12-09 | 452,340,173 |
| `drug_order` | 32,690,219 | 234.9 | 1,882 | 18 | 2026-09-11 | 2026-12-09 | 21,367,393 |
| `encounter_provider` | 16,858,886 | 498.0 | 1,377 | 13 | 2026-09-11 | 2026-12-09 | 16,789,200 |
| `visit` | 16,639,081 | 598.3 | 2,187 | 16 | 2026-09-11 | 2026-12-09 | 16,473,458 |
| `encounter` | 16,457,350 | 598.3 | 1,390 | 16 | 2026-09-11 | 2026-12-09 | 16,383,076 |
| `patient_identifier` | 2,163,479 | 88.4 | 1,007 | 16 | 2026-09-11 | 2026-12-09 | 2,154,901 |
| `encounter__change_date_v2` | 2,036,604 | 94.9 | 1,212 | 17 | 2026-09-29 | 2026-09-29 | 2,036,604 |
| `person` | 1,327,830 | 52.0 | 957 | 19 | 2026-09-11 | 2026-12-09 | 1,322,157 |
| `patient` | 1,320,323 | 20.8 | 956 | 10 | 2026-09-11 | 2026-12-09 | 1,314,743 |
| `orders` | 901,163 | 52.7 | 747 | 32 | 2026-09-11 | 2026-12-09 | 890,096 |
| `concept_name` | 124,157 | 5.4 | 30 | 15 | 2026-09-11 | 2026-12-01 | 124,041 |
| `pharmacy_drug_extra` | 92,080 | 3.7 | 1 | 35 | 2026-09-11 | 2026-12-09 | 92,080 |
| `concept_reference_term` | 56,155 | 2.4 | 1 | 15 | 2026-09-11 | 2026-12-09 | 56,144 |
| `concept` | 52,102 | 1.7 | 44 | 17 | 2026-09-11 | 2026-12-01 | 51,683 |
| `concept_reference_map` | 46,774 | 1.7 | 1 | 9 | 2026-09-11 | 2026-12-09 | 46,763 |
| `concept_set` | 40,083 | 1.2 | 27 | 7 | 2026-09-11 | 2026-12-01 | 25,904 |
| `bill_orders` | 19,560 | 5.0 | 574 | 18 | 2026-09-11 | 2026-12-09 | 15,819 |
| `encounter_diagnosis` | 11,764 | 3.7 | 494 | 19 | 2026-09-11 | 2026-12-09 | 9,192 |
| `claim_line` | 8,508 | 0.6 | 1 | 15 | 2026-09-11 | 2026-12-09 | 5,093 |
| `claims_queue` | 5,286 | 7.2 | 597 | 16 | 2026-09-11 | 2026-10-14 | 5,286 |
| `claim_visit` | 4,939 | 11.0 | 522 | 21 | 2026-09-11 | 2026-12-09 | 3,297 |
| `claim_diagnosis` | 4,885 | 0.3 | 1 | 12 | 2026-09-11 | 2026-12-09 | 2,963 |
| `drug` | 3,318 | 0.2 | 15 | 19 | 2026-09-11 | 2026-11-28 | 3,308 |
| `claim_interventions` | 2,488 | 0.1 | 1 | 13 | 2026-09-11 | 2026-12-09 | 1,428 |
| `location` | 574 | 0.2 | 10 | 36 | 2026-09-11 | 2026-12-07 | 563 |
| `encounter_type` | 356 | 0.0 | 4 | 14 | 2026-09-11 | 2026-11-16 | 354 |
| `bed_patient_assignment_map` | 229 | 0.0 | 1 | 15 | 2026-09-11 | 2026-12-09 | 169 |
| `facility_locations` | 203 | 0.0 | 1 | 19 | 2026-09-11 | 2026-12-09 | 202 |
| `visit_type` | 165 | 0.0 | 2 | 12 | 2026-09-11 | 2026-09-22 | 165 |
| `facilities` | 98 | 0.0 | 6 | 17 | 2026-09-11 | 2026-12-02 | 93 |
| `concept_map_type` | 70 | 0.0 | 1 | 13 | 2026-09-11 | 2026-12-09 | 70 |
| `patient_identifier_type` | 62 | 0.0 | 1 | 19 | 2026-09-11 | 2026-09-11 | 62 |
| `concept_reference_source` | 41 | 0.0 | 1 | 14 | 2026-09-11 | 2026-12-09 | 41 |
| `bed` | 36 | 0.0 | 1 | 13 | 2026-09-11 | 2026-12-09 | 36 |
| `bed_location_map` | 32 | 0.0 | 1 | 5 | 2026-09-11 | 2026-12-09 | 32 |
| `order_type` | 15 | 0.0 | 2 | 14 | 2026-09-11 | 2026-09-22 | 15 |
| `bed_type` | 12 | 0.0 | 1 | 13 | 2026-09-11 | 2026-12-09 | 12 |
| `encounter_to_interventions` | 5 | 0.0 | 1 | 2 | 2026-09-11 | 2026-12-09 | 5 |
| `fund_types` | 3 | 0.0 | 1 | 5 | 2026-09-11 | 2026-12-09 | 3 |
| `insurance_authority` | 1 | 0.0 | 1 | 6 | 2026-09-11 | 2026-12-09 | 1 |
| `pre_auth_requests` | 0 | 0.0 | 0 | 25 |  |  | 0 |

### `iceberg/hmis_ampath_uat`

| Table | Rows | Size (MB) | Data files | Columns | First load | Last load | Rows on 11 Nov |
|---|---:|---:|---:|---:|---|---|---:|
| `obs` | 532,733,636 | 11,810.6 | 2,906 | 30 | 2026-08-25 | 2026-08-26 | 532,733,636 |
| `encounter_provider` | 44,774,973 | 1,347.8 | 1,122 | 13 | 2026-08-25 | 2026-08-26 | 44,774,973 |
| `encounter` | 39,767,139 | 1,403.6 | 626 | 16 | 2026-08-25 | 2026-08-26 | 39,767,139 |
| `visit` | 14,857,463 | 525.6 | 743 | 16 | 2026-08-24 | 2026-08-24 | 14,857,463 |
| `patient_identifier` | 6,164,259 | 236.1 | 309 | 16 | 2026-08-26 | 2026-08-26 | 6,164,259 |
| `person` | 1,259,503 | 44.0 | 63 | 19 | 2026-08-25 | 2026-08-25 | 1,259,503 |
| `patient` | 1,252,833 | 16.9 | 63 | 10 | 2026-08-25 | 2026-08-25 | 1,252,833 |
| `orders` | 778,413 | 38.5 | 26 | 32 | 2026-08-25 | 2026-08-25 | 778,413 |
| `pharmacy_drug_extra` | 276,240 | 11.4 | 15 | 35 | 2026-08-26 | 2026-08-26 | 276,240 |
| `concept_name` | 130,725 | 5.1 | 7 | 15 | 2026-08-25 | 2026-08-25 | 130,725 |
| `concept` | 78,655 | 2.1 | 4 | 17 | 2026-08-25 | 2026-08-25 | 78,655 |
| `concept_reference_map` | 54,215 | 1.6 | 3 | 9 | 2026-08-25 | 2026-08-25 | 54,215 |
| `concept_reference_term` | 52,404 | 2.1 | 3 | 15 | 2026-08-25 | 2026-08-25 | 52,404 |
| `drug_order` | 3,170 | 0.0 | 1 | 18 | 2026-08-25 | 2026-08-25 | 3,170 |
| `concept_set` | 3,017 | 0.1 | 1 | 7 | 2026-08-25 | 2026-08-25 | 3,017 |
| `drug` | 782 | 0.0 | 1 | 19 | 2026-08-25 | 2026-08-25 | 782 |
| `facility_locations` | 760 | 0.1 | 4 | 19 | 2026-08-27 | 2026-08-27 | 760 |
| `location` | 552 | 0.0 | 1 | 36 | 2026-08-25 | 2026-08-25 | 552 |
| `encounter_type` | 353 | 0.0 | 1 | 14 | 2026-08-25 | 2026-08-25 | 353 |
| `bill_orders` | 313 | 0.0 | 1 | 18 | 2026-08-27 | 2026-08-27 | 313 |
| `encounter_diagnosis` | 215 | 0.0 | 1 | 19 | 2026-08-25 | 2026-08-25 | 215 |
| `claim_visit` | 164 | 0.1 | 1 | 21 | 2026-08-27 | 2026-08-27 | 164 |
| `visit_type` | 162 | 0.0 | 1 | 12 | 2026-08-25 | 2026-08-25 | 162 |
| `bed_patient_assignment_map` | 96 | 0.0 | 1 | 15 | 2026-08-25 | 2026-08-25 | 96 |
| `facilities` | 83 | 0.0 | 1 | 17 | 2026-08-27 | 2026-08-27 | 83 |
| `claim_line` | 80 | 0.0 | 1 | 15 | 2026-08-27 | 2026-08-27 | 80 |
| `claim_interventions` | 71 | 0.0 | 1 | 13 | 2026-08-27 | 2026-08-27 | 71 |
| `concept_map_type` | 70 | 0.0 | 1 | 13 | 2026-08-25 | 2026-08-25 | 70 |
| `patient_identifier_type` | 61 | 0.0 | 1 | 19 | 2026-08-25 | 2026-08-25 | 61 |
| `claim_diagnosis` | 51 | 0.0 | 1 | 12 | 2026-08-27 | 2026-08-27 | 51 |
| `claims_queue` | 41 | 0.0 | 1 | 16 | 2026-08-27 | 2026-08-27 | 41 |
| `concept_reference_source` | 40 | 0.0 | 1 | 14 | 2026-08-25 | 2026-08-25 | 40 |
| `bed` | 38 | 0.0 | 1 | 13 | 2026-08-25 | 2026-08-25 | 38 |
| `bed_location_map` | 29 | 0.0 | 1 | 5 | 2026-08-25 | 2026-08-25 | 29 |
| `claim_provider_state_trans` | 13 | 0.0 | 1 | 10 | 2026-08-27 | 2026-08-27 | 13 |
| `hie_interventions` | 10 | 0.0 | 1 | 28 | 2026-08-27 | 2026-08-27 | 10 |
| `bed_type` | 10 | 0.0 | 1 | 13 | 2026-08-25 | 2026-08-25 | 10 |
| `pre_auth_requests` | 9 | 0.0 | 1 | 25 | 2026-08-27 | 2026-08-27 | 9 |
| `order_type` | 8 | 0.0 | 1 | 14 | 2026-08-25 | 2026-08-25 | 8 |
| `claim_payer_state_trans` | 3 | 0.0 | 1 | 11 | 2026-08-27 | 2026-08-27 | 3 |
| `fund_types` | 3 | 0.0 | 1 | 5 | 2026-08-27 | 2026-08-27 | 3 |
| `preauth_provider_state_trans` | 2 | 0.0 | 1 | 11 | 2026-08-27 | 2026-08-27 | 2 |
| `encounter_to_interventions` | 2 | 0.0 | 1 | 2 | 2026-08-27 | 2026-08-27 | 2 |
| `insurance_authority` | 1 | 0.0 | 1 | 6 | 2026-08-27 | 2026-08-27 | 1 |

### `iceberg/hmis_tiberbu_ingestion`

| Table | Rows | Size (MB) | Data files | Columns | First load | Last load | Rows on 11 Nov |
|---|---:|---:|---:|---:|---|---|---:|
| `charge_sheet_item` | 66,001,199 | 2,768.4 | 9,215 | 31 | 2026-12-02 | 2026-12-08 | 52,122,536 |
| `normal_test_result` | 56,477,408 | 824.6 | 3,900 | 30 | 2026-12-02 | 2026-12-08 | 48,053,458 |
| `approval_log` | 46,576,010 | 1,164.3 | 7,995 | 17 | 2026-12-02 | 2026-12-08 | 39,956,567 |
| `patient_encounter` | 33,660,983 | 2,085.8 | 9,146 | 40 | 2026-12-02 | 2026-12-08 | 25,288,421 |
| `queue_state_movements` | 33,296,407 | 3,176.9 | 8,983 | 26 | 2026-12-02 | 2026-12-08 | 27,557,523 |
| `charge_sheet` | 31,646,085 | 2,071.2 | 9,100 | 55 | 2026-12-02 | 2026-12-08 | 24,565,770 |
| `doctors_notes` | 30,970,749 | 1,822.6 | 8,652 | 25 | 2026-12-02 | 2026-12-08 | 27,174,062 |
| `scheme_claim` | 28,181,592 | 4,226.0 | 8,339 | 46 | 2026-12-02 | 2026-12-08 | 24,204,138 |
| `diagnosis_entry` | 25,480,050 | 837.5 | 8,981 | 23 | 2026-12-02 | 2026-12-08 | 19,052,080 |
| `item` | 25,277,529 | 1,358.1 | 6,162 | 98 | 2026-12-02 | 2026-12-08 | 17,697,125 |
| `queue_state` | 25,266,483 | 2,619.3 | 9,006 | 39 | 2026-12-02 | 2026-12-08 | 20,710,846 |
| `patient_bill` | 21,233,134 | 1,023.5 | 8,903 | 41 | 2026-12-02 | 2026-12-08 | 16,370,822 |
| `doctor_drug_prescription` | 19,410,202 | 1,274.2 | 8,844 | 57 | 2026-12-02 | 2026-12-08 | 15,173,840 |
| `customer_insurance_schemes` | 17,501,706 | 849.0 | 8,477 | 37 | 2026-12-02 | 2026-12-08 | 13,367,146 |
| `drug_prescription` | 16,280,938 | 949.7 | 8,694 | 41 | 2026-12-02 | 2026-12-08 | 13,165,448 |
| `patient_appointment` | 16,118,905 | 1,433.4 | 9,017 | 78 | 2026-12-02 | 2026-12-08 | 13,260,171 |
| `stock_ledger_entry` | 12,271,745 | 818.9 | 8,965 | 43 | 2026-12-02 | 2026-12-08 | 9,834,927 |
| `patient` | 11,466,917 | 1,483.4 | 9,155 | 94 | 2026-12-02 | 2026-12-08 | 8,707,251 |
| `form_data_repository` | 10,404,032 | 986.0 | 8,540 | 24 | 2026-12-02 | 2026-12-08 | 7,931,765 |
| `vital_signs` | 10,159,608 | 1,027.8 | 8,681 | 63 | 2026-12-02 | 2026-12-08 | 8,049,816 |
| `stock_entry` | 8,646,348 | 496.4 | 3,907 | 72 | 2026-12-02 | 2026-12-08 | 7,574,402 |
| `biometric_transaction` | 7,824,517 | 1,903.9 | 8,249 | 38 | 2026-12-02 | 2026-12-08 | 6,063,450 |
| `prescription_mart_insert_table` | 7,272,291 | 398.6 | 8 | 26 | 2026-07-09 | 2026-07-09 | 7,272,291 |
| `lab_test` | 5,031,478 | 601.7 | 8,354 | 76 | 2026-12-02 | 2026-12-08 | 3,768,904 |
| `lab_prescription` | 4,938,262 | 314.3 | 8,441 | 32 | 2026-12-02 | 2026-12-08 | 3,734,322 |
| `bin` | 3,838,670 | 261.1 | 8,958 | 27 | 2026-12-02 | 2026-12-08 | 2,862,793 |
| `hmis_tiberbu_ingestion.db/drug_prescription` | 3,800,000 | 262.3 | 38 | 39 | 2026-06-29 | 2026-06-29 | |
| `health_program_enrollment` | 2,991,746 | 139.6 | 3,818 | 25 | 2026-12-02 | 2026-12-08 | 2,715,684 |
| `custom_lab_results` | 2,634,047 | 113.1 | 3,765 | 17 | 2026-12-02 | 2026-12-08 | 2,290,030 |
| `clinical_procedure` | 2,619,823 | 535.2 | 7,667 | 54 | 2026-12-02 | 2026-12-08 | 2,115,359 |
| `procedure_prescription` | 1,840,401 | 243.6 | 8,443 | 38 | 2026-12-02 | 2026-12-08 | 1,320,355 |
| `inpatient_occupancy` | 1,797,594 | 170.2 | 9,190 | 18 | 2026-12-02 | 2026-12-08 | 1,268,842 |
| `payment_entry` | 1,741,963 | 452.7 | 7,491 | 90 | 2026-12-02 | 2026-12-08 | 1,166,875 |
| `stock_reconciliation` | 1,100,650 | 60.1 | 3,225 | 26 | 2026-12-02 | 2026-12-08 | 1,058,202 |
| `codification_table` | 1,057,786 | 40.3 | 1,329 | 19 | 2026-12-02 | 2026-12-08 | 271,265 |
| `company_settings` | 1,004,231 | 920.6 | 8,338 | 133 | 2026-12-02 | 2026-12-08 | 778,775 |
| `inpatient_medication_order` | 903,990 | 147.0 | 7,147 | 31 | 2026-12-02 | 2026-12-08 | 564,880 |
| `inpatient_record` | 531,679 | 534.5 | 8,619 | 124 | 2026-12-02 | 2026-12-08 | 369,311 |
| `healthcare_service_unit` | 441,193 | 251.8 | 8,437 | 69 | 2026-12-02 | 2026-12-08 | 315,333 |
| `healthcare_practitioner` | 413,447 | 185.3 | 7,948 | 51 | 2026-12-02 | 2026-12-08 | 368,808 |
| `inpatient_medication_entry` | 276,001 | 43.6 | 3,958 | 28 | 2026-12-02 | 2026-12-08 | 156,046 |
| `clinical_procedure_template` | 139,026 | 18.3 | 454 | 46 | 2026-12-02 | 2026-12-08 | 125,995 |
| `inpatient_transfer` | 87,299 | 74.2 | 6,016 | 28 | 2026-12-02 | 2026-12-08 | 58,786 |
| `county_administrative_unit` | 62,856 | 2.6 | 35 | 23 | 2026-08-18 | 2026-08-18 | 12,571 |
| `patient_referral` | 22,270 | 104.4 | 3,611 | 42 | 2026-12-02 | 2026-12-08 | 18,079 |
| `item_group` | 18,779 | 1.6 | 99 | 23 | 2026-12-02 | 2026-12-05 | 18,680 |
| `warehouse` | 9,629 | 9.0 | 740 | 34 | 2026-12-02 | 2026-12-08 | 9,042 |
| `description_reports_mapping_procedures` | 8,457 | 0.4 | 45 | 12 | 2026-11-30 | 2026-11-30 | 8,450 |
| `sha_intervention` | 7,435 | 1.6 | 91 | 38 | 2026-08-19 | 2026-08-19 | 7,435 |
| `description_reports_mapping` | 6,913 | 1.0 | 60 | 29 | 2026-12-02 | 2026-12-04 | 6,809 |
| `death_notification` | 6,862 | 131.5 | 2,403 | 148 | 2026-12-02 | 2026-12-08 | 4,335 |
| `medical_department` | 3,556 | 0.6 | 73 | 20 | 2026-12-03 | 2026-12-08 | 3,487 |
| `description_reports_mapping_special_clinics` | 3,233 | 1.0 | 166 | 13 | 2026-12-02 | 2026-12-08 | 2,964 |
| `diagnosis` | 1,105 | 0.1 | 4 | 14 | 2026-08-04 | 2026-08-04 | 1,105 |
| `healthcare_service_unit_type` | 377 | 0.5 | 36 | 33 | 2026-08-18 | 2026-08-18 | 95 |
| `description_reports_mapping_forms` | 128 | 0.2 | 41 | 12 | 2026-11-05 | 2026-11-05 | 128 |
| `ward_well_persons` | 68 | 0.1 | 12 | 17 | 2026-11-05 | 2026-11-05 | 68 |
| `blood_storage_equipment` | 3 | 0.0 | 2 | 28 | 2026-11-29 | 2026-11-29 | |
| `description_reports_mapping_labs` | 1 | 0.0 | 1 | 12 | 2026-11-05 | 2026-11-05 | 1 |

### `iceberg/hmis_tiberbu_ingestion_by_month`

| Table | Rows | Size (MB) | Data files | Columns | First load | Last load |
|---|---:|---:|---:|---:|---|---|
| `patient_encounter` | 91,892,877 | 6,707.0 | 25 | 40 | 2026-11-27 | 2026-12-08 |
| `normal_test_result` | 56,483,994 | 889.2 | 25 | 30 | 2026-11-27 | 2026-12-08 |
| `patient_appointment` | 36,891,397 | 3,080.6 | 96 | 78 | 2026-11-28 | 2026-12-09 |
| `form_data_repository` | 33,212,608 | 3,014.9 | 25 | 24 | 2026-11-27 | 2026-12-09 |
| `doctors_notes` | 30,969,334 | 2,031.6 | 25 | 25 | 2026-11-27 | 2026-12-08 |
| `scheme_claim` | 27,452,275 | 4,555.7 | 23 | 46 | 2026-11-28 | 2026-12-09 |
| `drug_prescription` | 25,500,132 | 1,609.1 | 25 | 41 | 2026-11-27 | 2026-12-08 |
| `diagnosis_entry` | 25,329,527 | 813.6 | 25 | 23 | 2026-11-27 | 2026-12-08 |
| `vital_signs` | 19,690,074 | 1,716.3 | 25 | 63 | 2026-11-27 | 2026-12-09 |
| `lab_test` | 13,012,020 | 1,036.1 | 25 | 76 | 2026-11-27 | 2026-12-08 |
| `health_program_enrollment` | 2,993,247 | 119.0 | 25 | 25 | 2026-11-27 | 2026-12-09 |
| `inpatient_occupancy` | 2,787,066 | 104.3 | 25 | 18 | 2026-11-27 | 2026-12-08 |
| `custom_lab_results` | 2,634,910 | 96.7 | 25 | 17 | 2026-11-27 | 2026-12-08 |
| `inpatient_record` | 1,017,474 | 174.7 | 25 | 124 | 2026-11-27 | 2026-12-08 |
| `death_notification` | 11,780 | 2.1 | 16 | 148 | 2026-11-27 | 2026-12-09 |

### `iceberg/facility_safaricom`

| Table | Rows | Size (MB) | Data files | Columns | First load | Last load |
|---|---:|---:|---:|---:|---|---|
| `facility_registry` | 199,812 | 148.3 | 4,102 | 70 | 2026-08-04 | 2026-12-09 |

### `iceberg/hie_tiberbu_iceberg`

| Table | Rows | Size (MB) | Data files | Columns | First load | Last load |
|---|---:|---:|---:|---:|---|---|
| `client_registry` | 31,810,655 | 5,859.3 | 4,328 | 100 | 2026-08-01 | 2026-08-31 |
| `nhif_migration_record` | 12,126,843 | 503.0 | 3,578 | 27 | 2026-08-01 | 2026-08-31 |
| `means_inference` | 10,568,159 | 603.3 | 4,026 | 24 | 2026-08-01 | 2026-08-31 |

### `iceberg/nlmis`

| Table | Rows | Size (MB) | Data files | Columns | First load | Last load |
|---|---:|---:|---:|---:|---|---|
| `facility_stock_submission_lines` | 102,964 | 2.9 | 1 | 9 | 2026-11-17 | 2026-11-17 |
| `mv_stock_visibility_line_facts` | 27,542 | 1.3 | 1 | 46 | 2026-11-17 | 2026-11-17 |
| `facility_stock_submissions` | 8,689 | 0.3 | 1 | 9 | 2026-11-17 | 2026-11-17 |
| `mv_facility_stock_last_reported` | 6,647 | 0.3 | 1 | 14 | 2026-11-17 | 2026-11-17 |
| `facilities` | 6,647 | 0.2 | 1 | 13 | 2026-11-17 | 2026-11-17 |
| `mv_facility_stock_reporting_days` | 1,088 | 0.0 | 1 | 18 | 2026-11-17 | 2026-11-17 |
| `mv_facility_product_fulfillment` | 643 | 0.0 | 1 | 14 | 2026-11-17 | 2026-11-17 |
| `dim_product` | 464 | 0.0 | 1 | 6 | 2026-11-17 | 2026-11-17 |

### `iceberg/P360`

| Table | Rows | Size (MB) | Data files | Columns | First load | Last load |
|---|---:|---:|---:|---:|---|---|
| `F360_ingestion` | not counted (parquet) | 117.7 | 375 |  | 2026-11-26 | 2026-12-09 |

### `iceberg/hmis_provider_portal`

| Table | Rows | Size (MB) | Data files | Columns | First load | Last load |
|---|---:|---:|---:|---:|---|---|
| `claims_funnel/Bootstrap/claims_funnel_summary_aging_mart` | 332,195,772 | 26,840.6 | 1,767 | 101 | 2026-10-24 | 2026-10-28 |
| `sha_marts/Bootstrap/claims_funnel_summary_aging_mart` | 331,675,639 | 26,818.4 | 1,765 | 101 | 2026-10-24 | 2026-10-28 |
| `Bootstrap/claims_funnel_summary_aging_mart` | 244,721,657 | 19,636.1 | 1,311 | 101 | 2026-10-16 | 2026-10-19 |
| `Bootstrap/sms_mart` | 155,855,999 | 7,299.8 | 723 | 9 | 2026-10-08 | 2026-10-09 |
| `sha_marts/Bootstrap/funnel_staging` | 89,690,257 | 20,192.3 | 754 | 97 | 2026-10-24 | 2026-10-25 |
| `claims_funnel/Bootstrap/funnel_staging` | 89,689,414 | 20,192.5 | 754 | 97 | 2026-10-24 | 2026-10-25 |
| `Bootstrap/provider_is_staging` | 88,748,418 | 14,348.3 | 740 | 64 | 2026-10-16 | 2026-10-17 |
| `Bootstrap/claims_funnel_funnel_staging` | 88,721,902 | 19,975.9 | 746 | 97 | 2026-10-16 | 2026-10-17 |
| `Bootstrap/funnel_staging` | 88,441,237 | 19,911.9 | 744 | 97 | 2026-10-14 | 2026-10-15 |
| `Bootstrap/authorizations_mart` | 82,931,050 | 11,167.1 | 740 | 65 | 2026-10-14 | 2026-10-15 |
| `claims_funnel/Bootstrap/provider_edi_staging` | 67,879,325 | 12,641.6 | 748 | 53 | 2026-10-24 | 2026-10-25 |
| `sha_marts/Bootstrap/provider_edi_staging` | 67,879,226 | 12,641.6 | 748 | 53 | 2026-10-24 | 2026-10-25 |
| `Bootstrap/provider_edi_staging` | 66,924,280 | 12,465.1 | 738 | 53 | 2026-10-14 | 2026-10-14 |
| `Bootstrap/provider_is_claims_staging` | 45,735,474 | 7,549.9 | 745 | 40 | 2026-10-16 | 2026-10-17 |
| `Bootstrap/claims_funnel_provider_edi_remittance_staging` | 40,961,345 | 3,051.8 | 715 | 29 | 2026-10-16 | 2026-10-16 |
| `Bootstrap/prescriptions_dispense_dosage_mart` | 29,179,795 | 1,710.1 | 438 | 32 | 2026-10-14 | 2026-10-14 |
| `sha_marts/Bootstrap/claims_funnel_summary_mart` | 28,405,595 | 570.3 | 755 | 24 | 2026-10-24 | 2026-10-24 |
| `Bootstrap/claims_funnel_summary_mart` | 27,999,792 | 562.2 | 745 | 24 | 2026-10-14 | 2026-10-14 |
| `Bootstrap/prescriptions_mart` | 9,482,735 | 796.5 | 438 | 30 | 2026-10-14 | 2026-10-14 |
| `Bootstrap/claims_funnel_partition_mart` | 8,759,158 | 183.0 | 389 | 22 | 2026-10-16 | 2026-10-16 |
| `Incremental/sms_mart` | 6,315,442 | 284.9 | 16 | 9 | 2026-10-09 | 2026-10-23 |
| `Incremental/provider_is_staging` | 4,035,305 | 654.7 | 35 | 64 | 2026-10-17 | 2026-11-10 |
| `Incremental/provider_is_claims_staging` | 2,247,645 | 383.2 | 35 | 40 | 2026-10-17 | 2026-11-10 |
| `claims_funnel/Incremental/funnel_staging` | 2,204,188 | 489.3 | 19 | 97 | 2026-10-25 | 2026-11-10 |
| `sha_marts/Incremental/funnel_staging` | 2,176,560 | 483.7 | 19 | 97 | 2026-10-25 | 2026-11-10 |
| `sha_marts/Incremental/claims_funnel_summary_mart` | 2,105,327 | 37.6 | 46 | 24 | 2026-10-25 | 2026-12-07 |
| `Incremental/authorizations_mart` | 2,004,768 | 248.5 | 11 | 65 | 2026-10-15 | 2026-10-23 |
| `Bootstrap/remittance_staging` | 1,814,631 | 90.7 | 22 | 16 | 2026-11-15 | 2026-11-25 |
| `claims_funnel/Incremental/provider_edi_staging` | 1,567,154 | 291.1 | 19 | 53 | 2026-10-25 | 2026-11-10 |
| `sha_marts/Incremental/provider_edi_staging` | 1,561,337 | 290.1 | 19 | 53 | 2026-10-25 | 2026-11-10 |
| `Incremental/funnel_staging` | 1,383,948 | 295.1 | 11 | 97 | 2026-10-15 | 2026-10-23 |
| `Bootstrap/preauths_mart` | 1,110,048 | 182.9 | 163 | 53 | 2026-10-14 | 2026-10-14 |
| `Incremental/claims_funnel_funnel_staging` | 1,093,116 | 230.0 | 9 | 97 | 2026-10-17 | 2026-10-23 |
| `Incremental/provider_edi_staging` | 955,919 | 173.8 | 11 | 53 | 2026-10-14 | 2026-10-23 |
| `Incremental/prescriptions_dispense_dosage_mart` | 849,714 | 46.3 | 11 | 32 | 2026-10-15 | 2026-10-23 |
| `Incremental/claims_funnel_summary_mart` | 437,956 | 8.2 | 11 | 24 | 2026-10-15 | 2026-10-23 |
| `Incremental/prescriptions_mart` | 252,557 | 20.9 | 10 | 30 | 2026-10-14 | 2026-10-23 |
| `Bootstrap/ahn_funnel_staging` | 227,965 | 50.1 | 724 | 46 | 2026-10-16 | 2026-10-16 |
| `sha_marts/user_activation_mart` | 224,994 | 26.2 | 76 | 27 | 2026-10-23 | 2026-11-25 |
| `user_activation_mart` | 162,107 | 18.5 | 42 | 27 | 2026-10-07 | 2026-10-23 |
| `Bootstrap/ahn_claims_funnel_summary` | 76,289 | 7.6 | 735 | 18 | 2026-10-16 | 2026-10-16 |
| `bed_occupancy_mart` | 57,101 | 2.7 | 1 | 24 | 2026-11-10 | 2026-11-25 |
| `Bootstrap/sha_remittance_staging` | 53,730 | 0.4 | 8 | 11 | 2026-11-15 | 2026-11-15 |
| `Bootstrap/angelica_funnel_staging` | 35,795 | 19.3 | 342 | 60 | 2026-10-16 | 2026-10-16 |
| `Bootstrap/angelica_claims_funnel_summary` | 16,049 | 2.5 | 340 | 15 | 2026-10-16 | 2026-10-16 |
| `Incremental/ahn_funnel_staging` | 4,033 | 0.8 | 13 | 46 | 2026-10-16 | 2026-11-10 |
| `Incremental/ahn_claims_funnel_summary` | 930 | 0.1 | 13 | 18 | 2026-10-16 | 2026-11-10 |
| `Bootstrap/bed_occupancy_mart` | not counted (parquet) | 4.4 | 1 |  | 2026-11-25 | 2026-11-25 |

### `iceberg/prescription_and_dispensing`

| Table | Rows | Size (MB) | Data files | Columns | First load | Last load |
|---|---:|---:|---:|---:|---|---|
| `authorization_mart_insert_table` | 62,028,587 | 4,735.3 | 124 | 59 | 2026-07-09 | 2026-07-09 |
| `claims_funnel_summary_aging_mart_insert_table` | 27,095,165 | 1,917.4 | 109 | 90 | 2026-07-12 | 2026-07-12 |
| `prescriptions_dispense_dosage_mart_insert_table` | 21,395,852 | 1,239.5 | 26 | 28 | 2026-07-11 | 2026-07-11 |
| `prescription_mart_insert_table` | 7,295,668 | 415.8 | 8 | 26 | 2026-07-12 | 2026-07-12 |
| `provider_portal_unified_facilities` | 10,584 | 0.4 | 1 | 15 | 2026-07-03 | 2026-07-03 |

## How this was counted

- Read-only, with the S3 credentials in `.env`, over the VPN, on 9 December 2026. Nothing in the bucket was changed.
- Every folder under `iceberg/` and `khis/` was listed. For each Iceberg table the newest metadata file was downloaded and its current snapshot summary read, as in the first exploration. 353 tables were read and none failed.
- Folders that are not Iceberg tables were sized by listing every object in them.
- The count was done with a short script on the `aws` tool's own Python, because the explorer tool was not yet installed on this machine. It was installed afterwards, and its `tables facility` gives the same figures for the facility registry: 199,812 rows, 148.3 MB, 4,102 files.
- Four sources were then added to `explorer/sources.toml`: `nlmis`, `kenyaemr_by_month`, `tiberbu_by_month` and `p360`. The descriptions of `kenyaemr` and `kenyaemr_old` now say when each was last loaded, and no longer call one of them current.
- The first look inside `nlmis` was run with the explorer's `sql` command, as totals. The first look inside `P360` used file listings and the explorer's `schema` command on one table.
