"""Combine the two early Windows runs that predate automatic pulse-gap retries.

Use a separate output for each language. The JavaFX audit preserves the original
theme, size and speed and only replays records containing a gap above 50 ms.
"""
import argparse
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "docs/reports"
LABELS = {"java": "Java", "cpp": "C++", "python": "Python"}


def load(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def select(lang, baseline, methods, first, second):
    label = LABELS[lang]
    prior = {r["lesson"] for r in baseline if r["language"] == label}
    early = [lesson for rank, lesson in methods if rank <= 520]
    later = [lesson for rank, lesson in methods if 520 < rank <= 650]
    expected = set(early) - prior
    actual = {rank for rank, _ in methods if rank <= 650}
    if (actual != set(range(1, 651)) or not prior <= set(early)
            or len(set(early + later)) != len(early) + len(later)):
        raise ValueError("Incorrect catalogue or checkpoint for the two original Windows runs")
    result = []
    for records, required in ((first, expected), (second, set(later))):
        if len(records) != len(required) or {r["lesson"] for r in records} != required:
            raise ValueError("Duplicate, missing or unexpected playback")
        for row in records:
            if (row.keys() != baseline[0].keys() or row["language"] != label or row["status"] != "PASS"
                    or int(row["extra_layout_pulses"]) != 0 or int(row["seeks"]) != 9 or float(row["speed"]) != 8
                    or int(row["gaps_gt50_ms"]) < 0):
                raise ValueError((lang, row["lesson"]))
            result.append(row)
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
                  *(load(REPORTS / "windows" / limit / f"{args.language}-playback.tsv") for limit in ("520", "650")))
    with args.output.open("x", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=baseline[0].keys(), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(args.language, len(rows), "complete records,", sum(int(row["gaps_gt50_ms"]) > 0 for row in rows), "to retry")


if __name__ == "__main__":
    main()
