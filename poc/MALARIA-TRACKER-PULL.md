# KHIS tracker: pulling malaria case-based surveillance

> **Where this stands, 16 December 2026.** The pull was changed that day, in a smaller way than this page asks:
>
> - **Done:** the two programmes are in the existing tracker pull, under the keys `MAL_CS` and `MAL_FOCI`, in `bronze_khis_tracker` (not a schema of their own). Every event of every stage is there with its answers and its status, dated or not, and `data_element` is keyed with the stage. On 16 December bronze held 559 `MAL_CS` events and 19 `MAL_FOCI` events.
> - **Not done, on purpose:** tracked entities, enrolments and attributes. The pipeline's note calls adding them a data-protection decision first, so bronze holds no patient name, address, age or sex. The guard still refuses `/api/tracker/trackedEntities`.
> - **Not done:** `scheduled_at` and `geometry` on `event`.
> - **What it was enough for:** the three indicators that need events only are built in `ndl-poc-transform`: MAL-08 (notified within 24 hours), MAL-23 (investigated within 72 hours) and MAL-22 (counties with zero indigenous cases).
> - **What still needs the rest of this page:** age and sex for those indicators (the attributes), telling an overdue investigation from one not yet due (`scheduled_at`), and a second enrolment of the same person (the enrolment table). Foci response needs nothing from the pull: no response is recorded on the tracker yet.

This page says what to pull from the KHIS tracker for malaria case-based surveillance, and what `pull_khis_tracker` in `dha-ingestion-pipelines` needs before it can pull it. It follows the [MPDSR tracker brief](MPDSR-TRACKER-BRIDGE.md) and reuses its choices wherever it can.

Everything here was read from the live tracker on 15 December 2026 with GET requests through `curl`. Definitions, record IDs, statuses, dates and totals were read. **No name, address, telephone number, answer or coordinate was read**, so anything about how the fields are filled in is not checked.

## What changed

Until 10 December every data read on these two programmes was refused with "Program does not exist". On 15 December all of them answer. The account reads both programmes and cannot write to either. It can still write to the MPDSR forms, so the GET-only rule stands.

## Why the present job cannot pull it

MPDSR is eight event programmes with one stage each: one form, one event, no person. The two malaria programmes are **tracker programmes with registration**:

- a **tracked entity** (a malaria case, or a focus area) with attributes such as name and date of birth;
- an **enrolment** of that entity in the programme;
- **events on several stages** under the enrolment, some of them repeatable.

The present job reads events only, and keys the field dictionary without the stage. Both have to change.

## What to pull

Two programmes, same server and same sign-in as MPDSR (`HIS_TRACKER_*`, DHIS2 2.36.13).

| Key | Programme | Programme ID | Entity type | Entity type ID |
|---|---|---|---|---|
| `MAL_CS` | MAL-CS- Malaria Case Notification, Investigation and Response | `qDkgAbB5Jlk` | MAL-CS- Malaria Case | `IjGPYyk56jz` |
| `MAL_FOCI` | MAL-FOCI- Malaria Foci Investigation | `M3xtLkYBlKI` | MAL-FOCI- Focus area | `We9I19a3vO1` |

The keys are proposed here, taken from the prefixes DHA uses in the programme names.

Stages, with the totals on 15 December:

| Key | Stage | Stage ID | Repeatable | Fields | Events | Events with a date |
|---|---|---|---|---:|---:|---:|
| `MAL_CS` | Diagnosis & treatment | `hYyB7FUS5eR` | No | 28 | 232 | 231 |
| `MAL_CS` | Case investigation & classification | `wYTF0YCHMWr` | No | 16 | 188 | 61 |
| `MAL_CS` | Travel history | `aPsCsTrip01` | Yes | 13 | 37 | 36 |
| `MAL_CS` | Neighbouring household investigation | `VgsOuy9mXyZ` | Yes | 12 | 19 | 19 |
| `MAL_CS` | Case outcome | `eHvTba5ijAh` | No | 3 | 80 | 80 |
| `MAL_CS` | Routine focus investigation & response | `KwrBvn1EJT3` | No | 16 | 0 | 0 |
| `MAL_FOCI` | Focus status, investigation and classification | `CWaAcQYKVpq` | Yes | 33 | 19 | 17 |
| `MAL_FOCI` | Foci response | `uvMKOn1oWvd` | Yes | 6 | 0 | 0 |

| | `MAL_CS` | `MAL_FOCI` |
|---|---:|---:|
| Tracked entities enrolled in the programme | 238 | 27 |
| Enrolments | 239 | 27 |
| Events | 556 | 19 |
| Attributes on the entity | 16 | 4 |

Pull, for each programme:

1. **Every tracked entity enrolled in it**, with its attribute values.
2. **Every enrolment.**
3. **Every event on every stage**, with every answer, whatever its status.
4. **The dictionary**: every field on every stage, every attribute, and every choice in each list of options.
5. **The places**: the organisation units, as now.

Things to know:

- **Keep events that have no date.** The investigation stage is created automatically when a case is registered, so 127 of its 188 events have no date. By status the stage holds 93 scheduled, 32 skipped and 3 overdue events. The indicators count only events with a date, and they need the status and the scheduled date to tell a pending investigation from one that was skipped.
- **One case can be enrolled twice.** One entity has two enrolments, which is why there are 239 enrolments for 238 entities.
- **Entities with no enrolment are left out.** Reading by entity type returns 282 cases and 33 focus areas; 44 and 6 of them have no enrolment and no events. Reading by programme leaves them out, which is what this brief asks for.
- **No relationship is recorded** between a case and a focus area. The server has no relationship types at all.
- **Volumes are tiny**, so a full reload on every run is right, as for MPDSR. No deleted record was seen.

### The places

Both programmes are assigned to the same 1,406 facilities, all at level 5, in four counties: Nyeri 545, Kirinyaga 368, Laikipia 273, Nyandarua 220. On 15 December the case events sat in 73 of them.

Read from the country root, `org_unit_root: all`, which resolves to `HfVjCurKxh2` (Kenya), with `ouMode=DESCENDANTS`. The account's capture, view and search scopes are all at that root and both programmes have access level `OPEN`, so nothing more is needed to read across the four counties.

### The calls

Three data calls and one definition call per programme. All four were run on 15 December with these exact field lists and answered 200.

```
GET /api/tracker/events
    ?program=<programme>&orgUnit=HfVjCurKxh2&ouMode=DESCENDANTS&page=<n>&pageSize=500
    &fields=event,program,programStage,orgUnit,orgUnitName,enrollment,trackedEntity,status,
            occurredAt,scheduledAt,completedAt,createdAt,updatedAt,storedBy,deleted,geometry,
            dataValues[dataElement,value]

GET /api/tracker/enrollments
    ?program=<programme>&orgUnit=HfVjCurKxh2&ouMode=DESCENDANTS&page=<n>&pageSize=500
    &fields=enrollment,program,trackedEntity,orgUnit,orgUnitName,status,enrolledAt,occurredAt,
            completedAt,createdAt,updatedAt,storedBy,followUp,deleted,geometry

GET /api/tracker/trackedEntities
    ?program=<programme>&orgUnit=HfVjCurKxh2&ouMode=DESCENDANTS&page=<n>&pageSize=500
    &fields=trackedEntity,trackedEntityType,orgUnit,inactive,deleted,createdAt,updatedAt,
            geometry,attributes[attribute,value]

GET /api/programs/<programme>
    ?fields=id,name,programType,trackedEntityType[id,name],
            programTrackedEntityAttributes[sortOrder,mandatory,trackedEntityAttribute[id,name,
              shortName,formName,valueType,unique,optionSet[id,options[code,name]]]],
            programStages[id,name,repeatable,programStageDataElements[sortOrder,compulsory,
              dataElement[id,name,shortName,formName,valueType,optionSet[id,options[code,name]]]]]
```

- **The events call is the one the client already makes**, with `scheduledAt` and `geometry` added. Given a tracker programme it returns the events of every stage: 556 for `MAL_CS`, the same set as the events nested under the entities.
- **Do not ask for `fields=*` on `/api/tracker/enrollments`.** It answers 500 on this server, with or without exclusions. The named list above works.
- **Rows come back under `instances`** on all three, and paging stops on the first short page, as the client already assumes.
- **The three routes agree.** Entities read by programme with enrolments and events nested gave the same 239 enrolments and 556 events as the two flat calls, with no ID on one side only. The flat calls fit the job's "one table, fetched whole, merged once" better, so they are what is asked for here.

## What the job needs

In `dha-ingestion-pipelines/dha-lake`:

1. **Guard** (`safety/dhis2_guard.py`): allow `/api/tracker/trackedEntities` and `/api/tracker/enrollments` for `kind: dhis2`, with tests beside the existing four paths. Nothing else widens.
2. **Client** (`resources/dhis2.py`): two new calls, `tracked_entities()` and `enrollments()`, shaped like `events()`. Add `scheduledAt` and `geometry` to the events field list, and the attribute and entity type blocks to `program()`.
3. **Shapes** (`catalog/dhis2_shape.py`): the new tables and columns below.
4. **Strategy** (`jobs/pull/tracker.py`): fill the three registration tables for a programme whose definition says `programType: WITH_REGISTRATION`. The MPDSR programmes say `WITHOUT_REGISTRATION` and stay as they are.
5. **Its own source file and schema.** A pull deletes the rows it did not write, and these records name people where MPDSR's do not, so the access rules differ. Proposed: `config/khis_tracker_malaria/tables.yml`, namespace `khis_tracker_malaria`, target `bronze_khis_tracker_malaria`.
6. **Masks**: a new file in `trino/security/rules.d/`, described under "Personal data".

## The tables

Existing tables, with what changes:

| Table | Change |
|---|---|
| `event` | Add `scheduled_at` and `geometry` (the GeoJSON as text, empty when none). `enrollment_id` and `tracked_entity_id` are already there and will now be filled. `event_date` stays empty for an event with no date |
| `event_data_value` | None. Key `(event_id, data_element_id)` holds |
| `data_element` | **Key becomes `(program_key, program_stage_id, data_element_id)`.** 21 of the 106 distinct fields sit on more than one stage: 15 on two stages of `MAL_CS`, 6 shared between the two programmes. Keyed without the stage, Trino will refuse the MERGE as it did for MPDSR before `program_key` was added |
| `option` | None. Still de-duplicated on `(data_element_id, code)` |
| `organisation_unit` | None |

New tables:

| Table | One row is | Columns | Key |
|---|---|---|---|
| `tracked_entity` | One case or one focus area | `tracked_entity_id`, `program_key`, `tracked_entity_type_id`, `organisation_unit_id`, `inactive`, `deleted`, `created_at`, `updated_at`, `geometry`, `loaded_at` | `(program_key, tracked_entity_id)` |
| `tracked_entity_attribute_value` | One attribute of one entity | `tracked_entity_id`, `program_key`, `attribute_id`, `value`, `value_label`, `loaded_at` | `(tracked_entity_id, attribute_id)` |
| `enrollment` | One enrolment | `enrollment_id`, `program_key`, `program_id`, `tracked_entity_id`, `organisation_unit_id`, `organisation_unit_name`, `status`, `enrolled_at`, `occurred_at`, `completed_at`, `created_at`, `updated_at`, `stored_by`, `follow_up`, `deleted`, `geometry`, `loaded_at` | `(program_key, enrollment_id)` |
| `attribute` | One attribute of one programme | `program_key`, `program_id`, `attribute_id`, `name`, `form_name`, `value_type`, `sort_order`, `mandatory`, `is_unique`, `has_options`, `restricted`, `loaded_at` | `(program_key, attribute_id)` |
| `attribute_option` | One choice of one attribute | `attribute_id`, `code`, `name`, `loaded_at` | `(attribute_id, code)` |

Partition the per-programme tables by `program_key`, as now. `value_label` is filled the same way as for answers: the option's name when the attribute has a list.

**Dates carry no time of day.** `occurredAt`, `scheduledAt` and `enrolledAt` all come back at midnight; only `createdAt` and `updatedAt` hold a real time. Keep the event and enrolment dates as dates and the two audit stamps in full.

## Personal data

Unlike MPDSR, these records name the patient. Bronze keeps every field, as agreed for MPDSR; the masks keep analysts from reading them.

**Attributes of a case.** The existing `is_restricted` rule (telephone, e-mail, and typed text with no list) marks nine of the sixteen:

| Attribute | ID | Type | Restricted |
|---|---|---|---|
| System Case ID | `HAZ7VQ730yn` | Text | Yes, by the rule |
| Malaria Local Case ID | `NXazwhBRpfA` | Text | Yes, by the rule |
| Given name | `sB1IHYu2xQT` | Text | Yes, by the rule |
| Middle name | `aTeaCsMidNm` | Text | Yes, by the rule |
| Last name | `ENRjVGxVL6l` | Text | Yes, by the rule |
| Date of birth | `NI0QRzJvQ0k` | Date | **Yes, to add.** The rule misses it |
| Age (years) | `B6TnnFMgmCk` | Whole number | No |
| Sex | `oindugucx72` | List of 2 | No |
| Pregnancy status | `sPDKWSQ2vKQ` | List of 2 | No |
| Pregnancy trimester | `LxWKvEYcc8J` | List of 3 | No |
| Occupation | `ZZmkcCkzzWr` | List of 15 | No |
| Occupation (specify other) | `aTeaCsOccO1` | Text | Yes, by the rule |
| Address (current) | `A6Hb0Kvg4vb` | Long text | Yes, by the rule |
| Address (permanent) | `XN0145qZ7kH` | Text | Yes, by the rule |
| Nationality | `spkM2E9dn2J` | List of 249 | No |
| Contact phone number (local) | `fctSQp5nAYl` | Telephone | Yes, by the rule |

For attributes, treat a `DATE` type as restricted as well. Age in years stays readable, which is what the indicators need.

**Attributes of a focus area.** Focus name `Kv4fmHVAzwX` and Focus ID `K9innmM1nuW` are restricted by the rule; Locality `phxAY4PQdsT` and Focus definition `cnXnFAStrrd` are lists and stay readable.

**Answers on the stages.** The rule marks 16 stage fields as free text: 13 across the `MAL_CS` stages and 3 on the focus status stage. No change to the rule is needed there.

**Coordinates.** Five stages can hold a point: case investigation, neighbouring household investigation, routine focus investigation, and both `MAL_FOCI` stages. 28 events carry one today (16 case investigations, 2 household investigations, 10 focus investigations), and on the first two that point is likely to be somebody's home. The focus area entity can hold a polygon; none has one yet.

**Masks to write** for `bronze_khis_tracker_malaria`, in the style of `30-masks-khis-tracker.yml`:

- `event_data_value.value` and `value_label`, where the field is restricted in `data_element`;
- `tracked_entity_attribute_value.value` and `value_label`, where the attribute is restricted in `attribute`;
- `event.geometry`, `enrollment.geometry` and `tracked_entity.geometry`;
- `event.stored_by` and `enrollment.stored_by`.

The same rule as for the lake applies in the job: log counts only, never a value.

## What the indicators will read

Three fields carry the case-based indicators on the malaria Epi sheet. All three are in `event_data_value` once the pull runs.

| Field | ID | Stage | Type |
|---|---|---|---|
| Notification date | `fPbtS7glDT2` | Diagnosis & treatment | Date |
| Preliminary case classification | `bcGuRgKDZei` | Diagnosis & treatment | List |
| Malaria Final case classification | `y3CG06h1Clh` | Case outcome | List |

Both classification lists hold the same three codes: `IMPORTED`, `INDIGENOUS_INTERCOUNTY`, `INDIGENOUS_LOCAL`.

Timeliness will be counted between the diagnosis event's date, the notification date and the investigation event's date. None of those carries a time of day, so "within 24 hours" can only be counted in whole days.

## Checking a load

After the first run, the totals should be close to these (the tracker is live, so they will have grown):

| Table | `MAL_CS` | `MAL_FOCI` |
|---|---:|---:|
| `tracked_entity` | 238 | 27 |
| `enrollment` | 239 | 27 |
| `event` | 556 | 19 |
| `attribute` | 16 | 4 |
| `data_element` | 88 | 39 |

- `event` by stage should match the stage table above, and 127 investigation events should have an empty `event_date`.
- Every `event.enrollment_id` should be found in `enrollment`, and every `enrollment.tracked_entity_id` in `tracked_entity`.
- Enrolment status on 15 December: `MAL_CS` 135 active, 102 completed, 2 cancelled; `MAL_FOCI` 27 active.
- `data_element` should have no duplicate on `(program_key, program_stage_id, data_element_id)`, and 106 distinct `data_element_id` across the two programmes.
- Signed in as an analyst, a name, an address, a date of birth and a `geometry` should all read as `***`.
- The MPDSR tables in `bronze_khis_tracker` should be unchanged in row count after the key change to `data_element`.

## Not covered here

- Silver and gold models for the case-based indicators. They are built in the transform project once bronze holds the tables.
- Whether the 44 cases and 6 focus areas with no enrolment matter. They were registered and hold attributes only; ask the malaria programme before pulling by entity type.
- A read-only service account. The present one belongs to a person, as noted in the MPDSR brief.
