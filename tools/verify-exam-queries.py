"""Run all companion SQL statements on actual lesson examples, each in a fresh in-memory SQLite DB."""
from collections import Counter
from contextlib import closing
from importlib import import_module
from pathlib import Path
import runpy
import sqlite3

from references.database import FIXTURES

ROOT = Path(__file__).resolve().parents[1]
RESOURCES = ROOT / "algo-library/src/main/resources"


def checked_result(rank, query, data):
    with closing(sqlite3.connect(":memory:")) as db:
        db.set_authorizer(lambda op, *_: sqlite3.SQLITE_DENY if op in
                          (sqlite3.SQLITE_ATTACH, sqlite3.SQLITE_DETACH) else sqlite3.SQLITE_OK)
        return FIXTURES[rank](db, query, data)


def encode(value):
    """Use the lesson's compact notation for vectors, matrices and scalar values."""
    if not isinstance(value, (list, tuple)):
        return str(value)
    if not value:
        return "[]"
    if isinstance(value[0], (list, tuple)):
        return ";".join(encode(row) for row in value)
    return " ".join(map(str, value))


def verify_generated(methods):
    queries = {}
    for lesson, rank in methods.items():
        path = RESOURCES / "sql" / (lesson + ".sql")
        queries.setdefault(rank, {})[lesson] = path.read_text(encoding="utf-8")
    generated = Counter()

    def exercise(rank, inputs, method, reference, **options):
        if rank not in queries:
            return
        for args in inputs:
            data = "|".join(map(encode, args))
            result = reference(*args)
            expected = "[" + ", ".join(map(str, result)) + "]" if isinstance(result, list) else str(result)
            for lesson, query in queries[rank].items():
                try:
                    got = checked_result(rank, query, data)
                except (KeyError, ValueError, sqlite3.Error) as error:
                    raise ValueError((rank, lesson, data)) from error
                if got != expected:
                    raise ValueError((lesson, data, expected, got))
                generated[lesson] += 1

    old = runpy.run_path(str(ROOT / "tools/check-oracles.py"))
    exercise(421, old["exam_inputs"](), "studentExams", old["exam_counts"])
    for first in sorted({(rank - 1) // 10 * 10 + 1 for rank in queries if rank > 500}):
        import_module(f"references.ranks_{first}_{first + 9}").cases(exercise)
    if generated.keys() != methods.keys():
        raise ValueError(f"Missing SQL references: {sorted(methods.keys() - generated.keys())}")
    print(f"Passed {generated.total()} SQL comparisons against independent references.")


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
    verify_generated(methods)


if __name__ == "__main__":
    check()
