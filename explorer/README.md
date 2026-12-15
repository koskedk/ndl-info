# lake-explorer

A read-only command-line tool for exploring the data lake: what is in it, how it changes from one day to the next, and ad-hoc SQL over its tables. It never writes to the lake.

It reads two places: DHA's lake, straight from its files, and bronze, through the external Trino (see [Bronze, through Trino](#bronze-through-trino)).

It exists because the lake keeps being loaded and new sources will be added. The questions asked during the first exploration (what tables are there, how fresh are they, which have repeated rows, where is the maternal health data) need to be repeatable.

## Setup

Requires [uv](https://docs.astral.sh/uv/). DHA's lake needs the VPN; bronze does not.

```bash
cd explorer
uv sync
uv run lake-explorer sources
```

Connection details come from the `.env` file in the project root (see `.env.example`). Nothing else needs configuring.

**If package downloads fail with the VPN on.** On this network the VPN blocks the Python package index. Run `uv sync` once with the VPN off, then connect the VPN and add `--offline` so uv does not try to check for packages:

```bash
uv run --offline lake-explorer sources
```

## Commands

| Command | What it does |
|---|---|
| `sources` | List the sources defined in `sources.toml` |
| `ls [path] [--sizes]` | List one folder of the bucket; `--sizes` totals each sub-folder |
| `tables <source>` | Tables in a source with rows, size and last load date |
| `schema <source> <table>` | A table's columns, size and load history |
| `find <text>` | Search table and column names across all sources |
| `inventory` | Record today's state of every table under `snapshots/`. `--on bronze` or `--on dha` records one place only |
| `changes` | Compare two inventories, and list tables that have stopped loading |
| `sql "<query>"` | Run SQL; name tables as `source.table`. DuckDB SQL for the lake's sources, Trino SQL for bronze |
| `ui [source ...]` | Open a web page for browsing tables and running SQL (DuckDB's local UI). Name the sources on the real lake; preparing every table there is slow. Not for bronze |
| `profile <source> <table>` | Per column: share missing, distinct values, smallest and largest. Not for bronze |
| `dupes <source> <table> --key a,b` | Check for repeated rows on a key. Not for bronze |

Add `--help` to any command for its options.

### Examples

```bash
# What is in Tiberbu, largest tables first
uv run lake-explorer tables tiberbu

# Which tables anywhere have a column about diagnosis
uv run lake-explorer find diagnos

# Columns of one table
uv run lake-explorer schema kenyaemr encounter_diagnosis

# A query, shown on screen
uv run lake-explorer sql "select program, count(distinct patient) as patients from tiberbu.health_program_enrollment where docstatus <> 2 group by 1 order by 2 desc"

# A saved query, written to a file as well
uv run lake-explorer sql -f queries/tiberbu_forms.sql --csv out/tiberbu_forms.csv

# Does the table repeat rows?
uv run lake-explorer dupes kenyaemr encounter_type --key source_schema,encounter_type_id

# Missing values and ranges for a few columns
uv run lake-explorer profile tiberbu patient --columns sex,dob,custom_county --where "status <> 'Disabled'"
```

## Keeping track of a lake that keeps changing

Run this regularly, for example once a week:

```bash
uv run lake-explorer inventory
uv run lake-explorer changes
```

`inventory` saves two small files under `snapshots/<date>/`: one row per table (rows, size, files, last load) and one row per column. An inventory can cover one place only (`--on bronze` needs no VPN), so `changes` compares each source with the last earlier inventory that holds it, and `find` searches each source's newest record. `changes` reports:

- new tables and tables that have disappeared
- columns added or removed
- how much each table grew, and any that shrank
- per source, how many tables have not been loaded for three or more days (add `--stale-detail` to list them)

The snapshot files hold table statistics only, no data, and are meant to be committed so the history builds up.

## Long counts over an unreliable connection

A count over a table made of thousands of small files can take 20 minutes or more, and one dropped VPN connection loses the whole run. `scripts/batched_count.py` runs the same count over 250 files at a time and saves each batch's totals, so a drop costs only the batch in flight. It waits for the connection to come back, and running it again carries on where it stopped.

```bash
uv run --offline python scripts/batched_count.py tiberbu form_data_repository \
    queries/batched/tiberbu_form_fields.sql out/tiberbu_form_fields
```

The SQL file reads from a table called `batch`. Batch results land in `out/<name>.parts/` and are then added together. Use it only for counts that add up across batches (`count(*)`, sums), not for `count(DISTINCT ...)`. No rows of the table are kept on disk.

## Bronze, through Trino

Bronze is kept in a catalog that only its own server can reach, so its files cannot be read the way the lake's are. The external Trino is the one way in, and the bronze schemas are listed in `sources.toml` as sources of kind `trino`, named as the schema is (`bronze_tiberbu`, `bronze_khis_analytics` and so on).

Put the Trino sign-in in the project's `.env`. It is the same four lines as in `ndl-poc-transform/.env`: `EXT_TRINO_HOST`, `EXT_TRINO_PORT`, `EXT_TRINO_USER`, `EXT_TRINO_PASSWORD`. No VPN is needed.

```bash
uv run lake-explorer tables bronze_khis_analytics
uv run lake-explorer schema bronze_khis_analytics data_value
uv run lake-explorer sql "select period, count(*) from bronze_khis_analytics.data_value where period >= '202601' group by 1 order by 1"
uv run lake-explorer sql -f queries/bronze/khis_moh731_on_art_by_month.sql --limit 100
uv run lake-explorer sql --on bronze "show schemas"          # a query that names no source
uv run lake-explorer inventory --on bronze                   # record bronze only; about a minute
uv run lake-explorer find death_notif                        # looks in the lake and in bronze
```

What is different from the lake's sources:

- **Trino SQL, not DuckDB SQL.** One query cannot use a lake source and a bronze source together. Run two queries with `--csv` and join the files.
- **The Trino is shared and has fallen over under a heavy read.** So the explorer sends one query at a time, never sends a query a second time after an error, and gives every query a time limit that the server enforces (two minutes; `--time-limit 30s` to change it). When Trino does not answer, wait, then check it with `sql --on bronze "select 1"` before anything else.
- **Large tables need a filter.** A table listed under `needs_filter` in `sources.toml` is not queried without a `WHERE` that names the column given there (`bronze_khis.data_value` needs `period`). It is a reminder, not a lock: `--force` sends the query anyway.
- **Only reading statements are sent.** The account the transform project uses can write to its own schemas, so the explorer refuses anything that is not a `SELECT`, `WITH`, `SHOW`, `DESCRIBE`, `VALUES` or `EXPLAIN` of one of those.
- **Rows, size and loads come from each table's own load records** (`"table$snapshots"`), not from a count, so `tables`, `schema` and `inventory` cost almost nothing. Rows are the rows written less the rows marked deleted; for `bronze_khis_analytics.data_value` that figure equalled `count(*)` exactly on 15 December 2026.
- **`profile`, `dupes`, `ui` and `ls` are not offered for bronze.** The first two read a whole table; the last two read files.

Any other schema of that Trino can be added the same way, for example your own `dev_<name>_gold`.

## Checking a figure against KHIS itself

`scripts/khis_compare.py` reads KHIS (DHIS2) through its API, not the lake. It answers three questions: which data elements carry a figure, what a form is made of, and how sets of data elements compare month by month. It was written when MOH 731 seemed to "start" in January 2025: the form had only moved from its 2018 version to its 2023 version, on new data elements.

```bash
# Data elements with every word in their name, and the form each is on
uv run python scripts/khis_compare.py find 731 "on art"

# Every data element of a form, with its categories (the form's name must hold every word)
uv run python scripts/khis_compare.py form "MOH 740" --csv out/moh740_elements.csv

# The sets in a definition file, side by side, month by month
uv run python scripts/khis_compare.py compare queries/khis_api/moh731_on_art.toml
uv run python scripts/khis_compare.py compare queries/khis_api/moh731_tested.toml --from 2024-01 --csv out/moh731_tested.csv
```

A definition file in `queries/khis_api/` names each set and lists its data elements; copy one to start another. The sign-in is `HIS_KENYA_URL`, `HIS_KENYA_USERNAME` and `HIS_KENYA_PASSWORD` in the project's `.env`, or in another file named with `--env-file`. No VPN is needed.

It makes GET calls only and prints totals only. It asks KHIS for a few elements and months at a time and says how far it has got, because one large request times out at KHIS's gateway. Where one data element reports two things as categories (MOH 706 tests examined and tests positive), write the entry as `element.category`.

## Adding a new source

Add a block to `sources.toml`. No code change is needed.

A schema behind the Trino (see the end of `sources.toml` for `needs_filter`):

```toml
[[source]]
name = "bronze_echis"
trino = "bronze"
kind = "trino"
description = "Bronze: community health information system"
```

A folder of Iceberg tables (one sub-folder per table):

```toml
[[source]]
name = "echis"
store = "dha"
kind = "iceberg"
path = "iceberg/echis"
description = "Community health information system"
```

Plain Parquet files, where each table is a file pattern:

```toml
[[source]]
name = "lmis"
store = "dha"
kind = "parquet"
path = "lmis/exports"
description = "Commodity stock reports"

  [source.tables]
  stock = "**/stock_*.parquet"
```

A source in a different bucket or object store needs its own store block and matching `.env` settings:

```toml
[store.bronze]
env_prefix = "BRONZE_S3"   # reads BRONZE_S3_ENDPOINT, BRONZE_S3_ACCESS_KEY, BRONZE_S3_SECRET_KEY, BRONZE_S3_BUCKETS
```

## Things to know

- **The first query on a large table is slow.** The lake has no table catalog, and some tables are made of thousands of small files. To read a table correctly the tool first works out which files belong to its current state. For a table loaded about 7,000 times this takes four to five minutes, with progress shown. The answer is cached in `.cache/`, so the next query on the same table starts straight away until the table is loaded again.
- **The connection drops now and then.** Every request is retried several times with a growing pause, so a long run survives a brief loss of the VPN.
- **Only current rows are counted.** Some table folders hold files that are no longer part of the table. The tool reads the table definition and ignores those, so its counts can be lower than a count of everything in the folder. For Tiberbu's `form_data_repository` the difference is large: the current table has 8 million rows, while the folder holds 31 million.
- **Query output can contain personal data.** The source tables hold names, phone numbers, national IDs and clinical notes. `out/` is ignored by git for that reason. Prefer totals over row listings, and do not paste row-level output into documents or chats.
- **`profile` shows the smallest and largest value of each column**, which for a name or ID column is a real person's value. Pick columns with `--columns` when profiling a table that holds personal details.
- **Memory.** Queries are capped at 4 GB and spill to disk beyond that. Raise it with `--memory 8GB` if the machine has room. Spill space under `.cache/duckdb_tmp` is capped at 20 GB: a query that needs more stops with an error instead of filling the disk. If a query is killed part-way, delete what it left in that folder.

## How it works

- `sources.toml` lists the sources; `.env` holds the credentials.
- For an Iceberg source, each table is a folder with `metadata/` and `data/`. The tool finds the newest metadata file by probing version numbers (a folder can hold tens of thousands of files, so listing it is slow), and uses PyIceberg to list the data files in the current snapshot.
- Those files are handed to DuckDB as a dataset, so a query reads only the columns and rows it needs.
- Inventory figures (rows, size, last load) come from the metadata file alone, without reading data.

## Layout

```
explorer/
  sources.toml          the sources
  queries/              saved SQL (queries/bronze/ is Trino SQL)
  queries/khis_api/     sets of KHIS data elements to compare (read by khis_compare.py)
  scripts/              batched_count.py, for long counts that must survive a dropped connection;
                        khis_compare.py, to check a figure against KHIS itself
  snapshots/<date>/     inventory history (commit these)
  out/                  query output (ignored by git)
  .cache/               file lists and DuckDB spill space (ignored by git)
  src/lake_explorer/
    config.py           reads .env and sources.toml
    store.py            lists and opens files in the object store
    iceberg.py          reads Iceberg tables without a catalog
    engine.py           DuckDB over the current files of each table
    trino_source.py     bronze and other schemas behind a Trino: reading statements only, one at a time
    cli.py              the commands
```
