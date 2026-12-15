#!/usr/bin/env python3
"""Compares sets of KHIS data elements month by month, read straight from KHIS (DHIS2). Totals only.

A KHIS form is revised now and then, and its figures move to new data elements. A count that seems to
start in one month may only have changed elements that month. This script puts the old and the new
elements side by side, so the question "does the form really start then?" is answered from KHIS itself
and not from what the lake happens to hold.

Three commands, run from the explorer folder:

    # 1. find data elements by words in their name (every word must be there), with the form each is on
    uv run python scripts/khis_compare.py find 731 "on art"

    # 2. list every data element of a form, with its categories (the form's name must hold every word)
    uv run python scripts/khis_compare.py form "MOH 740" --csv out/moh740_elements.csv

    # 3. compare the sets written in a definition file, month by month
    uv run python scripts/khis_compare.py compare queries/khis_api/moh731_on_art.toml
    uv run python scripts/khis_compare.py compare queries/khis_api/moh731_on_art.toml --from 2024-01 --to 2025-06
    uv run python scripts/khis_compare.py compare queries/khis_api/moh731_tested.toml --csv out/moh731_tested.csv

A definition file names the sets (see queries/khis_api/):

    title = "People on ART: MOH 731 Revision 2018 against Revision 2023"
    first_month = "2023-01"          # last_month is optional: the last complete month when left out
    note = "printed under the table"
    add_sets = false                 # leave out the "all sets" column, where the sets count different things

    [[set]]
    name = "revision_2018"
    elements = ["PUrg2dmCjGI"]       # a data element takes every category; "element.category" takes one

Settings: HIS_KENYA_URL, HIS_KENYA_USERNAME and HIS_KENYA_PASSWORD, from the project's .env (or poc/.env),
or from another file named with --env-file. --settings HIS_TRACKER reads the tracker instead.

Things to know:
  - Read-only: every call is a GET. The user name is never printed.
  - Figures come from KHIS analytics, so they are as fresh as its last analytics run.
  - The default is the whole country as the account sees it. --ou takes one organisation unit id.
  - A large request times out at KHIS's gateway (error 524), so the script asks for a few elements and
    months at a time, says where it is, and cuts a request in two when it fails.
  - Where a category carries meaning (MOH 706 tests examined and tests positive, MOH 705 under and over
    five), name the category in the file: a bare data element adds all its categories together.
"""
import argparse
import csv
import json
import os
import shutil
import subprocess
import sys
import time
import tomllib
import urllib.parse
from pathlib import Path

from dotenv import dotenv_values

EXPLORER = Path(__file__).resolve().parent.parent
PROJECT = EXPLORER.parent
ELEMENTS_AT_A_TIME = 4      # a request of 18 elements by 36 months timed out on 15 December 2026;
MONTHS_AT_A_TIME = 12       # 4 by 13 came back in one to four seconds


def say(message):
    print(f"[{time.strftime('%H:%M:%S')}] {message}", file=sys.stderr, flush=True)


class Refused(Exception):
    """KHIS answered, and the answer was no: a request it cannot serve as asked."""


class Unreachable(Exception):
    """No usable answer after several tries: a timeout or a gateway error."""


class Dhis2:
    """GET-only client, through curl. The sign-in is handed to curl on standard input: it is never on the command
    line and never printed. curl is used because Cloudflare, in front of DHA's DHIS2 servers, can refuse Python's
    own client (error 1010); poc/source-sample/checks/tracker_mpdsr_structure.py reads the tracker the same way."""

    def __init__(self, url, user, password):
        self.base = url.rstrip("/")
        if not self.base.endswith("/api"):
            self.base += "/api"
        if not shutil.which("curl"):
            raise SystemExit("curl is not installed, and this script reads KHIS through it.")
        quoted = f"{user}:{password}".replace("\\", "\\\\").replace('"', '\\"')
        self._signin = f'user = "{quoted}"\n'

    def get(self, path, params, tries=3):
        url = f"{self.base}/{path}?{urllib.parse.urlencode(params)}"
        config = (f'url = "{url}"\n' + self._signin + 'header = "Accept: application/json"\n'
                  'silent\nshow-error\ngloboff\nmax-time = 110\nwrite-out = "\\n%{http_code}"\n')
        last = None
        for attempt in range(tries):
            done = subprocess.run(["curl", "--config", "-"], input=config, capture_output=True, text=True)
            body, _, status = done.stdout.rpartition("\n")
            if done.returncode == 0 and status == "200":
                return json.loads(body)
            if status == "401":
                raise SystemExit("KHIS refused the sign-in (401). Check the user name and password in the settings.")
            if status == "403" and "1010" in body and "cloudflare" in body.lower():
                raise SystemExit("Cloudflare refused this client before the sign-in was looked at (error 1010). "
                                 "Nothing was read.")
            if status in ("400", "403", "404", "409"):
                raise Refused(f"HTTP {status} on {path}: {message_in(body)}")
            last = f"HTTP {status}" if done.returncode == 0 else f"curl error {done.returncode}"
            if attempt + 1 < tries:
                time.sleep(3 * (attempt + 1))
        raise Unreachable(f"{path}: {last} after {tries} tries")


def message_in(body):
    try:
        return json.loads(body).get("message") or body[:200]
    except (ValueError, AttributeError):
        return body[:200]


def sign_in(prefix, env_file):
    """The three settings, from the real environment first, then the file named, or the project's .env and poc/.env."""
    names = [f"{prefix}_{part}" for part in ("URL", "USERNAME", "PASSWORD")]
    if env_file:
        if not Path(env_file).is_file():
            raise SystemExit(f"There is no file {env_file}.")
        files = [Path(env_file)]
    else:
        files = [PROJECT / ".env", PROJECT / "poc" / ".env"]
    found = {}
    for file in reversed(files):
        if file.is_file():
            found.update({k: v for k, v in dotenv_values(file).items() if k in names and v})
    found.update({k: os.environ[k] for k in names if os.environ.get(k)})
    missing = [name for name in names if name not in found]
    if missing:
        where = env_file or f"{PROJECT / '.env'}"
        raise SystemExit(f"Add to {where} first: {', '.join(missing)}. Or name another file with --env-file.")
    return Dhis2(*(found[name] for name in names))


# ----------------------------------------------------------------------------------------------- find

def find(api, words):
    params = [("filter", f"name:ilike:{word}") for word in words]
    params += [("fields", "id,name,created,dataSetElements[dataSet[name]]"), ("order", "name:asc"),
               ("pageSize", "500"), ("page", "1")]
    answer = api.get("dataElements.json", params)
    rows = answer.get("dataElements", [])
    total = answer.get("pager", {}).get("total", len(rows))
    if not rows:
        print("No data element has all of these words in its name: " + ", ".join(words))
        return
    width = max(len(" ".join(row["name"].split())) for row in rows)
    print(f"{'id':<11}  {'created':<10}  {'name':<{width}}  form")
    for row in rows:
        forms = sorted({" ".join(link["dataSet"]["name"].split()) for link in row.get("dataSetElements", [])})
        name = " ".join(row["name"].split())
        print(f"{row['id']:<11}  {row.get('created', '')[:10]:<10}  {name:<{width}}  {'; '.join(forms) or '(on no form)'}")
    count = f"{len(rows):,} data element{'s' if len(rows) != 1 else ''}"
    print(f"\n{count}" + (f" shown of {total:,}. Add a word to narrow it." if total > len(rows) else "."))


# ----------------------------------------------------------------------------------------------- form

def form(api, words, csv_path=None):
    """The data elements of every form (data set) whose name holds every word given, with each element's categories."""
    params = [("filter", f"name:ilike:{word}") for word in words]
    params += [("fields", "id,name,periodType,dataSetElements[dataElement[id,name,created,valueType,"
                          "categoryCombo[name,categoryOptionCombos[id,name]]]]"), ("paging", "false")]
    sets = api.get("dataSets.json", params).get("dataSets", [])
    if not sets:
        print("No form has all of these words in its name: " + ", ".join(words))
        return
    written = []
    for data_set in sorted(sets, key=lambda d: d["name"]):
        elements = sorted((link["dataElement"] for link in data_set.get("dataSetElements", [])), key=lambda e: e["name"])
        print(f"\n{' '.join(data_set['name'].split())}  ({data_set['id']}, {data_set.get('periodType', '')}, {len(elements):,} data elements)")
        width = max((len(" ".join(e["name"].split())) for e in elements), default=4)
        print(f"{'id':<11}  {'created':<10}  {'name':<{width}}  categories")
        for e in elements:
            combo = e.get("categoryCombo", {})
            options = sorted(combo.get("categoryOptionCombos", []), key=lambda o: o["name"])
            name = " ".join(e["name"].split())
            print(f"{e['id']:<11}  {e.get('created', '')[:10]:<10}  {name:<{width}}  "
                  f"{combo.get('name', '')}: {'; '.join(o['name'] for o in options)}")
            for o in options:
                written.append([" ".join(data_set["name"].split()), e["id"], name, combo.get("name", ""), o["id"], o["name"]])
    if csv_path:
        Path(csv_path).parent.mkdir(parents=True, exist_ok=True)
        with open(csv_path, "w", newline="") as out:
            writer = csv.writer(out)
            writer.writerow(["form", "data_element_id", "data_element", "category_combo", "category_option_combo_id", "category_option_combo"])
            writer.writerows(written)
        say(f"Wrote {len(written):,} lines (one per data element and category) to {csv_path}")


# -------------------------------------------------------------------------------------------- compare

def month_range(first, last):
    """Every month from first to last, both as YYYY-MM."""
    def parts(text, what):
        try:
            year, month = (int(part) for part in text.split("-"))
            if not (1990 <= year <= 2100 and 1 <= month <= 12):
                raise ValueError
            return year, month
        except ValueError:
            raise SystemExit(f"{what} must look like 2025-01. It is '{text}'.")
    (year, month), end = parts(first, "The first month"), parts(last, "The last month")
    if (year, month) > end:
        raise SystemExit(f"The first month ({first}) is after the last ({last}).")
    out = []
    while (year, month) <= end:
        out.append(f"{year}{month:02d}")
        year, month = (year + 1, 1) if month == 12 else (year, month + 1)
    return out


def last_complete_month():
    now = time.localtime()
    year, month = (now.tm_year - 1, 12) if now.tm_mon == 1 else (now.tm_year, now.tm_mon - 1)
    return f"{year}-{month:02d}"


def read_definition(path):
    if not Path(path).is_file():
        raise SystemExit(f"There is no definition file {path}.")
    try:
        definition = tomllib.loads(Path(path).read_text())
    except tomllib.TOMLDecodeError as problem:
        raise SystemExit(f"{path} cannot be read: {problem}")
    sets = definition.get("set") or []
    if not sets:
        raise SystemExit(f"{path} has no [[set]]. Each set needs a name and a list of elements.")
    seen = set()
    for one in sets:
        name, elements = one.get("name"), one.get("elements")
        if not name or not isinstance(elements, list) or not elements:
            raise SystemExit(f"{path}: every [[set]] needs a name and a list of elements.")
        if name in seen:
            raise SystemExit(f"{path}: two sets are called '{name}'.")
        if len(set(elements)) != len(elements):
            raise SystemExit(f"{path}: set '{name}' lists an element twice, which would count it twice.")
        seen.add(name)
    return definition


def element_names(api, ids):
    """Name of each data element, so the reader sees what is compared and a wrong id is caught before any figure."""
    names = {}
    ids = sorted(ids)
    for start in range(0, len(ids), 50):
        answer = api.get("dataElements.json", [("filter", f"id:in:[{','.join(ids[start:start + 50])}]"),
                                               ("fields", "id,name"), ("paging", "false")])
        names.update({row["id"]: " ".join(row["name"].split()) for row in answer.get("dataElements", [])})
    return names


class Pull:
    """Reads the monthly totals a few elements and months at a time, and says how far it has got."""

    def __init__(self, api, unit, requests):
        self.api, self.unit, self.planned, self.done, self.values = api, unit, requests, 0, {}

    def read(self, elements, months):
        params = [("dimension", "dx:" + ";".join(elements)), ("dimension", "pe:" + ";".join(months)),
                  ("filter", f"ou:{self.unit}"), ("skipMeta", "true")]
        started = time.time()
        try:
            answer = self.api.get("analytics.json", params)
        except Unreachable as problem:
            # KHIS took too long: ask for half as much, twice
            if len(elements) > 1:
                halves = [(elements[:len(elements) // 2], months), (elements[len(elements) // 2:], months)]
            elif len(months) > 1:
                halves = [(elements, months[:len(months) // 2]), (elements, months[len(months) // 2:])]
            else:
                raise SystemExit(f"KHIS gave no answer for {elements[0]} in {months[0]} ({problem}). Try again later.")
            self.planned += 1
            say(f"  no answer for {len(elements)} elements by {len(months)} months; asking again in two parts")
            for part in halves:
                self.read(*part)
            return
        columns = [header["name"] for header in answer["headers"]]
        dx, pe, value = columns.index("dx"), columns.index("pe"), columns.index("value")
        for row in answer.get("rows", []):
            self.values[(row[dx], row[pe])] = float(row[value])
        self.done += 1
        say(f"  request {self.done} of {self.planned}: {len(elements)} elements, {months[0]} to {months[-1]} "
            f"({time.time() - started:.0f}s)")


def shown(number):
    if number is None:
        return "-"
    return f"{number:,.0f}" if float(number).is_integer() else f"{number:,.1f}"


def compare(api, a):
    definition = read_definition(a.definition)
    sets = definition["set"]
    first = a.first or definition.get("first_month")
    if not first:
        raise SystemExit("Give the first month: first_month in the definition file, or --from 2024-01.")
    months = month_range(first, a.last or definition.get("last_month") or last_complete_month())
    elements = list(dict.fromkeys(element for one in sets for element in one["elements"]))

    say(f"Step 1 of 3: names of the {len(elements)} data elements")
    names = element_names(api, {element.split(".")[0] for element in elements})
    unknown = sorted({element for element in elements if element.split(".")[0] not in names})
    if unknown:
        raise SystemExit("KHIS has no data element with this id, or the account cannot see it: " + ", ".join(unknown))

    element_chunks = [elements[i:i + ELEMENTS_AT_A_TIME] for i in range(0, len(elements), ELEMENTS_AT_A_TIME)]
    month_chunks = [months[i:i + MONTHS_AT_A_TIME] for i in range(0, len(months), MONTHS_AT_A_TIME)]
    pull = Pull(api, a.ou, len(element_chunks) * len(month_chunks))
    say(f"Step 2 of 3: monthly totals, {months[0]} to {months[-1]}, in {pull.planned} requests")
    try:
        for element_chunk in element_chunks:
            for month_chunk in month_chunks:
                pull.read(element_chunk, month_chunk)
    except Refused as problem:
        raise SystemExit(f"KHIS would not serve the request. {problem}")

    say("Step 3 of 3: the table")
    add_up = len(sets) > 1 and definition.get("add_sets", True)
    header = ["month"] + [one["name"] for one in sets] + (["all sets"] if add_up else [])
    table = []
    for month in months:
        totals = []
        for one in sets:
            reported = [pull.values[(element, month)] for element in one["elements"] if (element, month) in pull.values]
            totals.append(sum(reported) if reported else None)
        row = [f"{month[:4]}-{month[4:]}"] + totals
        if add_up:
            row.append(sum(t for t in totals if t is not None) if any(t is not None for t in totals) else None)
        table.append(row)

    print()
    print(definition.get("title") or Path(a.definition).stem)
    place = "the whole country as the account sees it" if a.ou == "USER_ORGUNIT" else f"organisation unit {a.ou}"
    print(f"KHIS analytics, {place}, read {time.strftime('%Y-%m-%d %H:%M')}. A dash is a month with nothing reported.")
    print()
    for one in sets:
        print(f"{one['name']}: {len(one['elements'])} data element{'s' if len(one['elements']) != 1 else ''}")
        for element in one["elements"]:
            category = f" (category {element.split('.')[1]} only)" if "." in element else ""
            print(f"  {element.split('.')[0]}  {names[element.split('.')[0]]}{category}")
    print()
    cells = [header] + [[row[0]] + [shown(number) for number in row[1:]] for row in table]
    widths = [max(len(line[i]) for line in cells) for i in range(len(header))]
    for line in cells:
        print("  ".join([f"{line[0]:<{widths[0]}}"] + [f"{cell:>{widths[i]}}" for i, cell in enumerate(line) if i]))
    if definition.get("note"):
        print()
        print(definition["note"].strip())

    if a.csv:
        out = Path(a.csv)
        out.parent.mkdir(parents=True, exist_ok=True)
        with out.open("w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(header)
            writer.writerows([row[0]] + ["" if n is None else (int(n) if float(n).is_integer() else n) for n in row[1:]]
                             for row in table)
        say(f"Wrote {out} ({len(table)} months)")


def main():
    ap = argparse.ArgumentParser(description="Find KHIS data elements, and compare sets of them month by month. Totals only.")
    ap.add_argument("--settings", default="HIS_KENYA", help="start of the three setting names (default HIS_KENYA)")
    ap.add_argument("--env-file", help="read the settings from this file, not the project's .env")
    commands = ap.add_subparsers(dest="command", required=True)
    f = commands.add_parser("find", help="data elements whose name holds every word given")
    f.add_argument("words", nargs="+")
    m = commands.add_parser("form", help="the data elements of the forms whose name holds every word given")
    m.add_argument("words", nargs="+")
    m.add_argument("--csv", help="also write one line per data element and category to this file")
    c = commands.add_parser("compare", help="monthly totals of the sets in a definition file")
    c.add_argument("definition", help="a file such as queries/khis_api/moh731_on_art.toml")
    c.add_argument("--from", dest="first", help="first month, as 2024-01 (overrides the file)")
    c.add_argument("--to", dest="last", help="last month, as 2025-12 (default: the file's, or the last complete month)")
    c.add_argument("--ou", default="USER_ORGUNIT", help="one organisation unit id (default: the whole country)")
    c.add_argument("--csv", help="also write the table to this file, for example out/moh731_on_art.csv")
    a = ap.parse_args()
    api = sign_in(a.settings, a.env_file)
    try:
        if a.command == "find":
            find(api, a.words)
        elif a.command == "form":
            form(api, a.words, a.csv)
        else:
            compare(api, a)
    except Unreachable as problem:
        raise SystemExit(f"KHIS gave no answer ({problem}). Is the address right, and is it up?")
    except Refused as problem:
        raise SystemExit(f"KHIS would not serve the request. {problem}")


if __name__ == "__main__":
    main()
