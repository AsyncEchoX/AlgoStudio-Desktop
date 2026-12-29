"""Combine Windows playbacks recorded before the divider reset was added.

Use a separate output for each language. The JavaFX audit preserves the original
theme, size and speed and only replays records containing a gap above 50 ms.
"""
import argparse
import csv
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "docs/reports"
LIMITS = (520, 650, 780)
INDEX = runpy.run_path(str(ROOT / "tools/verify-replays.py"))["index"]
LABELS = {"java": "Java", "cpp": "C++", "python": "Python"}


def load(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def select(lang, baseline, methods, *reports):
    label = LABELS[lang]
    prior = {lesson for language, lesson in INDEX(baseline) if language == label}
    selected = [(rank, lesson) for rank, lesson in methods if rank <= LIMITS[-1]]
    if ({rank for rank, _ in selected} != set(range(1, LIMITS[-1] + 1))
            or len({lesson for _, lesson in selected}) != len(selected)
            or not prior <= {lesson for rank, lesson in selected if rank <= LIMITS[0]}):
        raise ValueError("Incorrect catalogue or handoff checkpoint")
    result = []
    lower = 0
    for limit, records in zip(LIMITS, reports, strict=True):
        expected = {lesson for rank, lesson in selected if lower < rank <= limit} - prior
        if (set(INDEX(records)) != {(label, lesson) for lesson in expected}
                or any(list(row) != list(baseline[0]) for row in records)):
            raise ValueError((lang, limit, "incorrect playback coverage or header"))
        result.extend(records)
        lower = limit
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("language", choices=LABELS)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    file = ROOT / "algo-library/src/main/resources/solutions.tsv"
    methods = [(int(rank), lesson) for rank, lesson, _ in
               (line.split("\t") for line in file.read_text("utf-8").splitlines())]
    baseline = load(REPORTS / "handoff/playback.tsv")
    rows = select(args.language, baseline, methods,
                  *(load(REPORTS / "windows" / str(limit) / f"{args.language}-playback.tsv") for limit in LIMITS))
    with args.output.open("x", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=baseline[0].keys(), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(args.language, len(rows), "complete records,", sum(int(row["gaps_gt50_ms"]) > 0 for row in rows), "to retry")


if __name__ == "__main__":
    main()
