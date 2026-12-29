"""Check an unmodified Windows debugger artifact against the committed teaching indexes."""
import argparse
import csv
import hashlib
import io
import itertools
from pathlib import Path
import re
import runpy
from zipfile import ZipFile

verify = runpy.run_path(str(Path(__file__).resolve().parents[1] / "check-reports.py"))
RES = verify["RESOURCES"]
REPORTS = verify["REPORTS"]
require = verify["require"]


def read_artifact(artifact, receipt, name="handoff-native"):
    with receipt.open(encoding="utf8", newline="") as f:
        entries = [row for row in csv.DictReader(f, delimiter="\t") if row["artifact"] == name]
    require(len(entries) == 1, "expected one native artifact in receipt")
    info = entries[0]
    require(artifact.stat().st_size == int(info["bytes"]), "artifact length")
    with artifact.open("rb") as f:
        require(hashlib.file_digest(f, "sha256").hexdigest() == info["sha256"], "artifact SHA-256")
    return info


class Traces:
    """Expose the Windows TSV streams in the same layout used by check-reports."""

    def __init__(self, source):
        self.files = {}
        names = source.namelist()
        require(len(names) == len(set(names)), "duplicate archive member")

        def read(name):
            return source.read(name).decode("utf-8-sig").replace("\r\n", "\n").encode("utf8")

        for lang in verify["TRACES"]:
            roots = [n.rsplit("/", 1)[0] for n in names
                     if re.fullmatch(rf"trace-{lang}/native-lines-[^/]+/expected.tsv", n)]
            require(len(roots) == 1, (lang, "teaching index"))
            root = roots[0]
            expected = b"lesson\tsample\tstep\top\tjava_line\tcpp_line\tpython_line\n" + read(root + "/expected.tsv")
            require(self.files.setdefault("expected.tsv", expected) == expected, (lang, "different indexes"))
            self.files[lang + "-summary.tsv"] = read(root + "/results.tsv")
            batches = sorted(n for n in names if re.fullmatch(re.escape(root) + r"/batch-\d+/native.tsv", n))
            require(batches, (lang, "no debugger stops"))
            self.files[lang + ".tsv"] = b"lesson\tsample\tsource_line\tkind\n" + b"".join(map(read, batches))

    def open(self, name):
        return io.BytesIO(self.files[name])


def compare_index(traces, first, last, selected=None):
    ids = set()
    ranks = set()
    for line in (RES / "solutions.tsv").read_text("utf8").splitlines():
        rank, lesson, _ = line.split("\t")
        matches = first <= int(rank) <= last if selected is None else lesson in selected
        if matches:
            require(lesson not in ids, (lesson, "duplicate solution"))
            ids.add(lesson)
            ranks.add(int(rank))
    if selected is None:
        require(ranks == set(range(first, last + 1)), (first, last, "missing ranks"))
    else:
        require(ids == selected, "unranked teaching lesson")
    groups = {}
    for lesson, index in itertools.groupby(traces.files["expected.tsv"].splitlines()[1:], lambda r: r.split(b"\t", 1)[0]):
        require(lesson not in groups, lesson)
        groups[lesson] = list(index)
    require(set(groups) == {i.encode() for i in ids}, "lesson coverage")
    remaining = set(groups)
    for path in [REPORTS / "native-events.zip", *sorted((REPORTS / "expansion").glob("*.zip"))]:
        with ZipFile(path) as z, z.open("expected.tsv") as f:
            for lesson, items in itertools.groupby(f, lambda r: r.split(b"\t", 1)[0]):
                if lesson in groups:
                    require(lesson in remaining, (lesson, "duplicate reference"))
                    require(groups[lesson] == [item.rstrip(b"\r\n") for item in items], (lesson, "teaching index"))
                    remaining.remove(lesson)
    require(not remaining, ("missing reference", sorted(remaining)[:5]))
    return len(ids)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("artifact", type=Path)
    parser.add_argument("receipt", type=Path, help="artifacts.tsv with the GitHub artifact SHA-256")
    parser.add_argument("first", type=int, nargs="?")
    parser.add_argument("last", type=int, nargs="?")
    parser.add_argument("--teaching", action="store_true", help="check the separate teaching.txt reruns")
    args = parser.parse_args()
    selected = None
    if args.teaching:
        require(args.first is None and args.last is None, "do not combine teaching IDs and ranks")
        lessons = Path(__file__).with_name("teaching.txt").read_text("ascii").splitlines()
        selected = set(lessons)
        require(lessons and len(lessons) == len(selected) and all(re.fullmatch("[a-z0-9-]+", s) for s in lessons),
                "invalid teaching lesson list")
        receipt = read_artifact(args.artifact, args.receipt, "handoff-teaching")
    else:
        require(args.first is not None and args.last is not None and 1 <= args.first <= args.last <= 1160,
                "invalid rank interval")
        receipt = read_artifact(args.artifact, args.receipt)
    with ZipFile(args.artifact) as f:
        traces = Traces(f)
    methods = compare_index(traces, args.first, args.last, selected)
    samples = verify["load_steps"](traces)
    totals = [verify["execution"](traces, samples, i, supplemental=True) for i in range(3)]
    scope = [",".join(sorted(selected))] if selected else [args.first, args.last]
    columns = ["lessons"] if selected else ["first", "last"]
    print("run", *columns, "methods", "samples", "language", "steps", "ordered_groups", "stops", sep="\t")
    for language, counts in zip(verify["LANGUAGES"], totals, strict=True):
        print(receipt["run"], *scope, methods, len(samples), language, *counts, sep="\t")


if __name__ == "__main__":
    main()
