"""Run all companion SQL statements on actual lesson examples, each in a fresh in-memory SQLite DB."""
from collections import Counter
from contextlib import closing
from pathlib import Path
import sqlite3

from references.database import FIXTURES

ROOT = Path(__file__).resolve().parents[1]
RESOURCES = ROOT / "algo-library/src/main/resources"


def checked_result(rank, query, data):
    with closing(sqlite3.connect(":memory:")) as db:
        db.set_authorizer(lambda op, *_: sqlite3.SQLITE_DENY if op in
                          (sqlite3.SQLITE_ATTACH, sqlite3.SQLITE_DETACH) else sqlite3.SQLITE_OK)
        return FIXTURES[rank](db, query, data)


def check():
    ranks = {int(row.split("\t", 1)[0]) for row in
             (ROOT / "docs/codetop-database.tsv").read_text(encoding="utf-8").splitlines()[1:]}
    methods = {}
    for row in (RESOURCES / "solutions.tsv").read_text(encoding="utf-8").splitlines():
        rank, lesson, _ = row.split("\t")
        if int(rank) in ranks:
            methods[lesson] = int(rank)
    found = {path.stem for path in (RESOURCES / "sql").glob("*.sql")}
    if found != methods.keys():
        raise ValueError(f"Incomplete SQL coverage: {sorted(found ^ methods.keys())}")
    checked = Counter()
    for lesson, rank in methods.items():
        query = (RESOURCES / "sql" / (lesson + ".sql")).read_text(encoding="utf-8")
        source = (RESOURCES / "lessons" / (lesson + ".algo")).read_text(encoding="utf-8")
        for line in source.split("\n%%\n", 1)[0].splitlines():
            if not line.startswith("case="):
                continue
            data, expected = line[5:].split(" => ", 1)
            try:
                got = checked_result(rank, query, data)
            except (KeyError, ValueError, sqlite3.Error) as error:
                raise ValueError((rank, lesson, data)) from error
            if got != expected:
                raise ValueError((lesson, data, expected, got))
            checked[lesson] += 1
        if checked[lesson] < 3:
            raise ValueError(f"Missing query examples for {lesson}")
    if checked["exams-aggregate"] + checked["exams-correlated"] != 10:
        raise ValueError("Expected 10 original query examples")
    print(f"Passed {checked.total()} SQL query examples across {len(methods)} methods.")


if __name__ == "__main__":
    check()
