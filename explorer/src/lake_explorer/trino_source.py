"""Reads tables that sit behind a Trino: bronze, and any other schema of that Trino.

Bronze is kept in a catalog that only its own server can reach, so its files cannot be read the way the
lake's are. Trino is the one way in. That Trino is shared with the pipelines, the dbt builds and Metabase,
and it has fallen over under a heavy read, so everything here is careful with it:

  - one query at a time, and never the same query twice after an error
  - every query carries a time limit that the server enforces
  - only statements that read are sent
  - what a table holds (rows, size, loads) comes from the table's own load records, not from a count
"""

from __future__ import annotations

import re
from dataclasses import replace

import trino
from trino.exceptions import HttpError, TrinoConnectionError, TrinoQueryError, TrinoUserError

from .config import ConfigError, Source, TrinoServer
from .iceberg import Column, TableInfo

DEFAULT_TIME_LIMIT = "2m"
READING = {"select", "with", "show", "describe", "desc", "values", "table"}
_OPEN: dict[tuple[str, str], "trino.dbapi.Connection"] = {}


class TrinoError(Exception):
    """A problem the person can act on: a refused statement, a failed query, a server that is not answering."""


# -- what may be sent ---------------------------------------------------------

def strip_comments(sql: str) -> str:
    sql = re.sub(r"/\*.*?\*/", " ", sql, flags=re.S)
    return re.sub(r"--[^\n]*", " ", sql)


def check_reads_only(sql: str) -> str:
    """The statement, without a closing semicolon. Raises TrinoError unless it only reads."""
    text = strip_comments(sql).strip().rstrip(";").strip()
    if not text:
        raise TrinoError("There is no SQL to run.")
    if ";" in re.sub(r"'(?:[^']|'')*'", "''", text):
        raise TrinoError("Send one statement at a time.")
    words = re.findall(r"[A-Za-z_]+", text.lower())
    first = words[0] if words else ""
    if first == "explain":
        # EXPLAIN ANALYZE runs the statement it explains, so that statement must read too
        inner = re.sub(r"^explain\s+(analyze\s+)?(verbose\s+)?(\([^)]*\)\s*)?", "", text, flags=re.I)
        first = (re.findall(r"[A-Za-z_]+", inner.lower()) or [""])[0]
    if first not in READING:
        raise TrinoError(f"The explorer only reads. A statement that starts with '{first.upper() or text[:20]}' is not sent.")
    return text


def _pattern(names: list[str]) -> str:
    listed = "|".join(re.escape(n) for n in sorted(names, key=len, reverse=True))
    return rf'(?<![\w."])({listed})\.(?:"([^"]+)"|([A-Za-z_][A-Za-z0-9_]*))'


def referenced(sql: str, sources: dict[str, Source]) -> list[tuple[str, str]]:
    """source.table names used in a query, for the Trino sources given."""
    if not sources:
        return []
    seen: list[tuple[str, str]] = []
    for match in re.finditer(_pattern(list(sources)), strip_comments(sql)):
        key = (match.group(1), match.group(2) or match.group(3))
        if key not in seen:
            seen.append(key)
    return seen


def with_full_names(sql: str, sources: dict[str, Source]) -> str:
    """The query with each source.table written as "catalog"."schema"."table"."""
    if not sources:
        return sql

    def full(match: re.Match) -> str:
        source = sources[match.group(1)]
        return f'"{source.trino.catalog}"."{source.schema}"."{match.group(2) or match.group(3)}"'

    return re.sub(_pattern(list(sources)), full, sql)


def filter_reminders(sql: str, sources: dict[str, Source]) -> list[str]:
    """Tables in the query that sources.toml says must be filtered, where the query has no WHERE naming the column.

    A reminder, not a lock: it looks for the column's name after a WHERE, anywhere in the query."""
    text = strip_comments(sql)
    problems = []
    for source_name, table in referenced(sql, sources):
        column = sources[source_name].needs_filter.get(table.split("$")[0])
        if "$" in table or not column:
            continue  # a table's load records ("table$snapshots") are small
        if not re.search(rf"\bwhere\b.*\b{re.escape(column)}\b", text, flags=re.I | re.S):
            problems.append(f"{source_name}.{table} is large: filter it on {column} (a WHERE that names {column}).")
    return problems


# -- running ------------------------------------------------------------------

def _connection(server: TrinoServer, time_limit: str):
    server.check()
    if not re.fullmatch(r"\d+(\.\d+)?(s|m|h)", time_limit):
        raise TrinoError(f"A time limit looks like 30s, 2m or 1h. It is '{time_limit}'.")
    key = (server.name, time_limit)
    if key not in _OPEN:
        _OPEN[key] = trino.dbapi.connect(
            host=server.host,
            port=server.port,
            user=server.user,
            http_scheme="https",
            auth=trino.auth.BasicAuthentication(server.user, server.password),
            catalog=server.catalog,
            source="lake-explorer",
            session_properties={"query_max_execution_time": time_limit},
            request_timeout=60,
            max_attempts=1,  # the client would otherwise send a statement again after a gateway error
        )
    return _OPEN[key]


def run(server: TrinoServer, sql: str, time_limit: str = DEFAULT_TIME_LIMIT) -> tuple[list[str], list[tuple]]:
    """Run one reading statement. Stops the query on the server if the person presses Ctrl+C."""
    statement = check_reads_only(sql)
    cursor = _connection(server, time_limit).cursor()
    try:
        cursor.execute(statement)
        rows = [tuple(row) for row in cursor.fetchall()]
        columns = [d[0] for d in cursor.description] if cursor.description else []
        return columns, rows
    except KeyboardInterrupt:
        try:
            cursor.cancel()
        except Exception:
            pass
        raise
    except TrinoQueryError as exc:
        if "EXCEEDED_TIME_LIMIT" in str(getattr(exc, "error_name", "")):
            raise TrinoError(f"Stopped by the {time_limit} time limit. Narrow the query (a month, a few columns), "
                             "or raise the limit with --time-limit if you are sure the server can take it.") from None
        if isinstance(exc, TrinoUserError):
            raise TrinoError(f"Trino refused the query: {exc.message}") from None
        raise TrinoError(f"The query failed on Trino: {exc.message}") from None
    except (HttpError, TrinoConnectionError, OSError) as exc:
        first_line = (str(exc).splitlines() or [type(exc).__name__])[0][:200]
        raise TrinoError(f"Trino '{server.name}' did not answer properly ({first_line}). It may be restarting. "
                         f"Do not send the query again straight away: wait, then check it with "
                         f"lake-explorer sql --on {server.name} \"select 1\".") from None


# -- what a source holds --------------------------------------------------------

def _quote(value: str) -> str:
    return "'" + value.replace("'", "''") + "'"


def list_tables(source: Source) -> list[str]:
    _, rows = run(source.trino, "select table_name from information_schema.tables "
                                f"where table_schema = {_quote(source.schema)} order by 1")
    return [row[0] for row in rows]


def columns_of(source: Source, table: str | None = None) -> dict[str, tuple[Column, ...]]:
    """Columns of every table in the source (or of one), from one query."""
    only = f" and table_name = {_quote(table)}" if table else ""
    _, rows = run(source.trino, "select table_name, ordinal_position, column_name, data_type from information_schema.columns "
                                f"where table_schema = {_quote(source.schema)}{only} order by 1, 2")
    found: dict[str, list[Column]] = {}
    for name, position, column, data_type in rows:
        found.setdefault(name, []).append(Column(int(position), column, data_type))
    return {name: tuple(columns) for name, columns in found.items()}


def _split_by(source: Source, table: str) -> list[str]:
    """The fields a table is split by, read from the shape of its partition records.

    The account may not read a table's definition (SHOW CREATE TABLE is refused), but it may describe the
    partition records, which have a `partition` column only when the table is split."""
    try:
        _, rows = run(source.trino, f'describe "{source.trino.catalog}"."{source.schema}"."{table}$partitions"')
    except TrinoError:
        return []
    shape = next((row[1] for row in rows if row[0] == "partition"), "")
    inside = shape[shape.find("(") + 1:shape.rfind(")")] if "(" in shape else ""
    fields, depth, start = [], 0, 0
    for i, char in enumerate(inside + ","):
        depth += (char == "(") - (char == ")")
        if char == "," and depth == 0:
            field = inside[start:i].strip()
            if field:
                fields.append(field.split()[0].strip('"'))
            start = i + 1
    return fields


def table_info(source: Source, table: str, columns: tuple[Column, ...] | None = None, detail: bool = False) -> TableInfo | None:
    """Rows, size and load dates from the table's own load records. No data is read.

    Rows are the rows written less the rows marked deleted, as the newest load records them: close to a
    count, and free. `detail` adds the fields the table is split by, which costs one more small query."""
    if columns is None:
        columns = columns_of(source, table).get(table)
        if columns is None:
            return None
    full = f'"{source.trino.catalog}"."{source.schema}"."{table}$snapshots"'
    _, rows = run(source.trino, f"select count(*), min(committed_at), max(committed_at), max_by(summary, committed_at) from {full}")
    loads, first, last, summary = rows[0]
    summary = summary or {}
    number = lambda key: int(summary.get(key) or 0)
    info = TableInfo(
        source=source.name,
        table=table,
        rows=max(number("total-records") - number("total-position-deletes"), 0),
        data_files=number("total-data-files"),
        size_bytes=number("total-files-size"),
        delete_files=number("total-delete-files"),
        snapshots=int(loads),
        partitioned_by="",
        first_load=f"{first:%Y-%m-%d}" if first else "",
        last_load=f"{last:%Y-%m-%d}" if last else "",
        metadata_file="",
        columns=columns,
    )
    if detail:
        info = replace(info, partitioned_by=", ".join(_split_by(source, table)))
    return info


def source_inventory(source: Source, on_start=None, on_done=None, on_failed=None) -> list[TableInfo]:
    """table_info for every table of a source, one small query after another (never in parallel)."""
    columns = columns_of(source)
    names = list_tables(source)
    if on_start:
        on_start(len(names))
    infos = []
    for name in names:
        try:
            info = table_info(source, name, columns.get(name, ()))
            if info is not None:
                infos.append(info)
        except TrinoError as exc:
            if "did not answer properly" in str(exc):
                raise  # the server is in trouble: stop, do not try the remaining tables
            if on_failed:
                on_failed(name, str(exc).splitlines()[0][:200])
        finally:
            if on_done:
                on_done()
    return infos


__all__ = ["TrinoError", "ConfigError", "DEFAULT_TIME_LIMIT", "check_reads_only", "referenced", "with_full_names",
           "filter_reminders", "run", "list_tables", "columns_of", "table_info", "source_inventory"]
