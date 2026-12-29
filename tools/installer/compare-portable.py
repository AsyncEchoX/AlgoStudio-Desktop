"""Compare two already audited Windows packages, without modifying or launching either."""
import argparse
from collections import Counter
import csv
import hashlib
import io
from pathlib import Path
import struct
from zipfile import ZipFile

REFERENCE = Path(__file__).resolve().parents[2] / "docs/reports/windows/1160/package.tsv"
PORTABLE = "AlgoStudio-Windows-x64.zip"
EXERCISES = "AlgoStudio-Exercises.zip"
SETUP = "AlgoStudio-Setup-1.3.0-x64.exe"
SUMS = "SHA256SUMS.txt"
GUIDE = {"KNOWN_ISSUES.md", "docs/screenshots/codetop-339.png", "docs/screenshots/codetop-500.png",
         "docs/screenshots/python-question.png"}


def require(value, detail):
    if not value:
        raise ValueError(detail)


def inventory(folder):
    rows = {}
    for name in (PORTABLE, EXERCISES, SETUP, SUMS):
        path = folder / name
        with path.open("rb") as f:
            rows[name] = path.stat().st_size, hashlib.file_digest(f, "sha256").hexdigest()
    expected = [rows[n][1] + "  " + n for n in (PORTABLE, EXERCISES, SETUP)]
    require(sorted((folder / SUMS).read_text("utf-8").splitlines()) == sorted(expected), "package digests")
    return rows


def files(z):
    names = [n for n in z.namelist() if not n.endswith("/")]
    require(len(names) == len(set(names)) and all(not set(n) & set("\t\r\n") for n in names), "archive paths")
    return set(names)


def same_jar(a, b):
    with ZipFile(io.BytesIO(a)) as old, ZipFile(io.BytesIO(b)) as new:
        keys = files(old)
        return keys == files(new) and all(old.read(k) == new.read(k) for k in keys)


def pe_content(data):
    """Exclude only COFF TimeDateStamp and OptionalHeader.CheckSum from this comparison."""
    require(data[:2] == b"MZ", "expected a Windows executable")
    pe, = struct.unpack_from("<I", data, 60)
    require(data[pe:pe + 4] == b"PE\0\0" and data[pe + 24:pe + 26] == b"\x0b\x02"
            and len(data) >= pe + 92, "expected PE32+")
    return data[:pe + 8] + data[pe + 12:pe + 88] + data[pe + 92:]


def classify(name, a, b):
    if a == b:
        return "identical"
    if name in GUIDE:
        return "guide"
    if name.startswith("app/") and name.endswith(".jar") and same_jar(a, b):
        return "jar-entries-identical"
    if name in {"AlgoStudio.exe", "cpp/algostudio-lessons.exe"} and pe_content(a) == pe_content(b):
        return "pe-build-metadata"
    return "different"


def record(writer, name, a, b, result):
    writer.writerow((name, *a, *b, result))


def fingerprint(data):
    return len(data), hashlib.sha256(data).hexdigest()


def compare(previous, rebuilt, evidence):
    old = inventory(previous)
    new = inventory(rebuilt)
    with REFERENCE.open(encoding="utf-8", newline="") as f:
        reference = list(csv.DictReader(f, delimiter="\t"))
    require(len(reference) == 5 and all(row["run"] == "52572310802" and
            row["commit"] == "b8ac4f643e5aef063ba5f61cb7a3b7380ee8bfdc" for row in reference), "original build")
    require({r["file"]: (int(r["bytes"]), r["sha256"]) for r in reference[:-1]} == old, "reference downloads")
    evidence.mkdir()
    header = ("file", "original_bytes", "original_sha256", "rebuilt_bytes", "rebuilt_sha256", "comparison")
    with (evidence / "downloads.tsv").open("x", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, delimiter="\t", lineterminator="\n")
        writer.writerow(header)
        for name in old:
            record(writer, name, old[name], new[name], "identical" if old[name] == new[name] else "rebuilt")
    require(old[EXERCISES] == new[EXERCISES], "exercise bytes changed")
    counts = Counter()
    with ZipFile(previous / PORTABLE) as first, ZipFile(rebuilt / PORTABLE) as second, \
            (evidence / "portable-files.tsv").open("x", encoding="utf-8", newline="") as f:
        names = files(first)
        require(names == files(second) and all(name.startswith("AlgoStudio/") for name in names),
                "portable file set changed")
        writer = csv.writer(f, delimiter="\t", lineterminator="\n")
        writer.writerow(header)
        for key in sorted(names):
            a, b = first.read(key), second.read(key)
            name = key.removeprefix("AlgoStudio/")
            result = classify(name, a, b)
            record(writer, name, fingerprint(a), fingerprint(b), result)
            counts[result] += 1
            if result != "identical":
                print(name, result)
    print(sum(counts.values()), "files", dict(counts))
    require(not counts["different"], "unexplained program differences require review")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("previous", "rebuilt", "evidence"):
        parser.add_argument(key, type=Path)
    compare(**vars(parser.parse_args()))
