"""Check an unmodified handoff-native artifact against the committed teaching indexes."""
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


def read_artifact(artifact, receipt):
    with receipt.open(encoding="utf8", newline="") as f:
        entries = [row for row in csv.DictReader(f, delimiter="\t") if row["artifact"] == "handoff-native"]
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


def compare_index(traces, first, last):
    ids = set()
    ranks = set()
    for line in (RES / "solutions.tsv").read_text("utf8").splitlines():
        rank, lesson, _ = line.split("\t")
        if first <= int(rank) <= last:
            ids.add(lesson)
            ranks.add(int(rank))
    require(ranks == set(range(first, last + 1)), (first, last, "missing ranks"))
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
    parser.add_argument("first", type=int)
    parser.add_argument("last", type=int)
    args = parser.parse_args()
    require(1 <= args.first <= args.last <= 1160, "invalid rank interval")
    receipt = read_artifact(args.artifact, args.receipt)
    with ZipFile(args.artifact) as f:
        traces = Traces(f)
    methods = compare_index(traces, args.first, args.last)
    samples = verify["load_steps"](traces)
    totals = [verify["execution"](traces, samples, i, supplemental=True) for i in range(3)]
    print("run\tfirst\tlast\tmethods\tsamples\tlanguage\tsteps\tordered_groups\tstops")
    for language, counts in zip(verify["LANGUAGES"], totals, strict=True):
        print(receipt["run"], args.first, args.last, methods, len(samples), language, *counts, sep="\t")


if __name__ == "__main__":
    main()
