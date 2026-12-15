# SHA registrations: what the client registry in bronze holds on 15 December 2026

This page records what was found when SHA registration cards were asked for on the landing page. It covers DHA's client registry as bronze holds it, and the population it is set against.

**The short answer:** the registry holds 30,768,728 people, one record each, registered from 20 February 2024 to 31 August 2026. Counts by month and county are built (SHA-01 to SHA-03 in `ndl-poc-transform`, branch `feat/ncds`). The copy is stale: nothing after August 2026.

**What has been checked.** Everything below was read from bronze on the Trino that holds it, on 15 December 2026, as totals, with the explorer. The registry holds names, identifiers and contacts: no row of a person was viewed or saved, and only counts were asked for.

## The tables in `bronze_hie`

| Table | Rows | What it is | Used |
|---|---:|---|---|
| `client_registry` | 30.8 million | One record a person: 102 columns, among them names, identification numbers, phone, date of birth, sex, county, and SHA account fields | The creation day, the county and the status only |
| `nhif_migration_record` | 12.1 million | People carried over from NHIF | No |
| `means_inference` | 10.6 million | Means testing: predicted income and contribution | No. Left out at the user's word |

All three were pulled on 8 December 2026 in one run.

## The registry

- **One record a person.** 30,768,728 rows and as many record names; none cancelled.
- **Created 20 February 2024 to 31 August 2026.** Fewer than 3,000 a month before June 2024; 4.4 million in October 2024, the peak; about 0.5 million a month through 2026; 419,662 in August 2026.
- **The copy is stale.** Its newest record and its newest change are both of 31 August 2026, though it was pulled in December. This is the staged copy the planning papers already ask DHA to refresh.

How full the fields are that a dashboard could use:

| Field | Filled | Note |
|---|---:|---|
| `county` | 26.95 million (88%) | Typed by hand: 152 spellings, which tidy to the 47 counties. 3.8 million empty, 88,000 "none" |
| `gender` | nearly all | Female 16.0 million, male 14.6 million, other 0.2 million |
| `date_of_birth` | nearly all | 9.2 million under 18; 2.9 million aged 60 and over |
| `identification_type` | all | National ID 20.3 million, birth certificate 7.8 million, temporary dependant ID 2.4 million |
| `identity_verified` | 12.2 million marked | 40% |
| `afyangu_account_status` | 30.2 million | Active 21.6 million, inactive 7.2 million, dormant 1.3 million. What the values mean is not confirmed |
| `employment_type` | 14.7 million (48%) | Self-employed 6.5 million, unemployed 4.0 million, employed 2.5 million, sponsored 1.7 million |
| `is_alive` | | 61,556 recorded as dead |
| `county_of_registration` | 1.8 million (6%) | Too thin to use |
| `facility_code` | 3 | Empty: the registry does not tie a person to a facility |
| `unique_patient_identifier` | none | Empty in this copy |

## The population to set it against

KHIS holds a yearly total population estimate (data element `NLKRV7bYbVy`) at three levels, which must not be added together:

| Schema | Year | Level | Units | Counties | Population |
|---|---|---|---:|---:|---:|
| `bronze_khis` | 2025 | Sub-county | 327 | 47 | 57.2 million |
| `bronze_khis` | 2026 | Sub-county | 331 | 47 | 59.1 million |
| `bronze_khis` | 2026 | Ward | 268 | 24 | 13.4 million |
| `bronze_khis` | 2026 | Facility | 8,602 | 46 | 51.2 million |
| `bronze_khis_analytics` | 2025 | Facility | 7,828 | 46 | 45.4 million |

Only the sub-county level covers every county, and only the older schema, `bronze_khis`, has it. So SHA coverage reads `bronze_khis`, filtered to that data element and to yearly periods. These are KHIS's own estimates and have not been checked against the KNBS projections.

## What comes out

At the end of August 2026: 30.8 million registered, 52.1% of the 2026 estimate; 7.75 million more than a year earlier (up 33.7%). By county, from Mombasa at 70.9% to Garissa at 17.6%; the north-eastern and northern counties are lowest. 12.7% of registered people have no county and count for the country only.

## What to ask for

1. **A refresh of the staged client registry.** Every SHA figure ends on 31 August 2026 until then.
2. **What `afyangu_account_status` means,** before "active cover" is shown anywhere.
3. **The sub-county population estimates in the national KHIS schema,** so that coverage does not depend on the older one.
4. **A check of KHIS's population against the KNBS projections.**
