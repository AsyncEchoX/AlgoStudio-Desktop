"""Join completed exercise, debugger and parity results with the exact exported bytes.

Run with trusted 1.2.0 and 1.3.0 exercise ZIPs after the Windows and Linux reports
have been merged. This generates a reproducible archive. It does not run solutions.
"""
import argparse
from collections import Counter
import csv
from hashlib import file_digest, sha256
import io
from pathlib import Path
import runpy
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

TOOLS = Path(__file__).resolve().parent
evidence = runpy.run_path(str(TOOLS / "check-reports.py"))
REPORTS = evidence["REPORTS"]
RES = evidence["RESOURCES"]
require = evidence["require"]
PREVIOUS = "4564895ecb817d069e2037e868d31f952275cffee8a1b3494b5d4f09e1c3e371"
PREFIX = "AlgoStudio-Exercises/"
SOURCES = {"java": ("Main", "java"), "cpp": ("main", "cpp"), "python": ("main", "py")}


def digest(data):
    return sha256(data).hexdigest()


def table(rows):
    rows = list(rows)
    require(rows, "empty table")
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=tuple(rows[0]), delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buffer.getvalue().encode("utf8")


def standalone():
    lessons = {}
    for row in evidence["report"]("exercises"):
        lesson = row["lesson"]
        require(lesson not in lessons and list(row.values())[2:] == ["PASS"] * 9, lesson)
        lessons[lesson] = int(row["cases"])
    return lessons


def fingerprints(previous, archive, lessons):
    totals = evidence["trace_totals"]()
    sources, delta = [], []
    prior = set(previous.namelist())
    names = set(archive.namelist())
    require(len(names) == len(archive.namelist()) and prior <= names, "repeated or missing paths")
    previous_ids = {path.split("/")[1] for path in prior if path.count("/") == 4}
    require(len(previous_ids) == 368, "previous course count")
    require(all(set(items) == lessons.keys() for items in totals.values()), "debugger course set")
    for lesson, samples in sorted(lessons.items()):
        prefix = PREFIX + lesson + "/"
        cases = sha256()
        for i in range(1, samples + 1):
            for suffix in ("in", "out"):
                path = f"cases/{i:02d}.{suffix}"
                cases.update(path.encode("ascii") + b"\0" + sha256(archive.read(prefix + path)).digest())
        handout = digest(archive.read(prefix + "README.md"))
        for lang, (entry, ext) in SOURCES.items():
            row = dict(lesson=lesson, language=lang, samples=samples,
                       trace_hits=totals[lang][lesson], handout_sha256=handout, cases_sha256=cases.hexdigest())
            changed = []
            for part in ("solution", "acm", "template"):
                base = entry if part == "acm" else "Solution"
                path = f"{prefix}{lang}/{part}/{base}.{ext}"
                current = row[part + "_sha256"] = digest(archive.read(path))
                if lesson in previous_ids:
                    original = digest(previous.read(path))
                    if original != current:
                        changed.append(part)
                        delta.append(dict(file=path, before_sha256=original, after_sha256=current,
                                          samples=samples if part == "acm" else 0, status="PASS"))
            row.update(standalone_delta=",".join(changed), status="PASS")
            sources.append(row)
    return sources, delta


def comparisons(lessons):
    fixtures = {}
    source = RES.parents[1] / "test/resources/cn/algostudio/library/cpp-parity.tsv"
    for line in source.read_text("utf8").splitlines():
        if line and not line.startswith("#"):
            lesson, kind, _ = line.split("\t")
            fixtures.setdefault(lesson, Counter())[kind.lower()] += 1
    require(fixtures.keys() == lessons.keys(), "boundary inputs")
    compared = {}
    for language in ("cpp", "python"):
        rows = list(evidence["report"](language + "-parity"))
        total = rows.pop()
        require(total["lesson"] == "TOTAL", language)
        by_id = {r["lesson"]: r for r in rows}
        require(len(rows) == len(by_id) and by_id.keys() == lessons.keys(), (language, "coverage"))
        for group in ("boundary", "unicode", "empty", "reject", "sample", "template", "random"):
            require(sum(int(r[group]) for r in rows) == int(total[group]), (language, group))
        for lesson, r in by_id.items():
            require(int(r["sample"]) == int(r["template"]) == lessons[lesson], (language, lesson))
            require(int(r["random"]) == 112, (language, lesson, "random"))
            for group in ("boundary", "unicode", "empty", "reject"):
                require(int(r[group]) == fixtures[lesson][group], (language, lesson, group))
        compared[language] = by_id
    require(compared["cpp"] == compared["python"], "parity input sets")
    # Both real compiler suites first execute Java, including the rejecting fixtures.
    reports = {}
    for language in SOURCES:
        selected = compared["python" if language == "python" else "cpp"]
        reports[language + "-boundaries"] = table(
            {name: selected[lesson][name] for name in ("lesson", "boundary", "unicode", "empty", "reject", "status")}
            for lesson in sorted(lessons))
    added = set()
    ranked = set()
    for row in (RES / "solutions.tsv").read_text("utf8").splitlines():
        rank, lesson, _ = row.split("\t")
        ranked.add(lesson)
        if int(rank) > 500:
            added.add(lesson)
    for language, inputs in compared.items():
        reports[language + "-parity-delta"] = table(inputs[k] for k in sorted(added))
    reports["python-unranked"] = table(compared["python"][k] for k in sorted(lessons.keys() - ranked))
    return reports


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("previous", type=Path, help="Official 1.2.0 exercise ZIP")
    parser.add_argument("current", type=Path, help="Verified 1.3.0 exercise ZIP")
    parser.add_argument("manifest", type=Path, help="exercise-files.tsv from the same Windows package")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    with args.previous.open("rb") as f:
        require(file_digest(f, "sha256").hexdigest() == PREVIOUS, "1.2.0 SHA-256")
    lessons = standalone()
    require(dict(Counter(k for k, _ in evidence["check_native"]())) == lessons, "debugged examples")
    checked = comparisons(lessons)
    audit = runpy.run_path(str(TOOLS / "installer/audit-release.py"))
    with ZipFile(args.previous) as previous, ZipFile(args.current) as current:
        require(audit["exercise_manifest"](current) == args.manifest.read_text("utf-8-sig"), "Windows export")
        evidence["python_lab"](lessons, current)
        sources, delta = fingerprints(previous, current, lessons)
        checked["sources"] = table(sources)
        checked["standalone-delta"] = table(delta)
    with ZipFile(args.output, "x") as z:
        for name, content in sorted(checked.items()):
            z.writestr(ZipInfo(name + ".tsv"), content, compress_type=ZIP_DEFLATED, compresslevel=9)
    print(args.output, len(sources), "course-language pairs,", len(delta), "revised files")


if __name__ == "__main__":
    main()
