"""Compare the four visible-editor TSV files with the actual first-example line maps."""
import argparse
from collections import Counter
import csv
import hashlib
import io
import itertools
import math
from pathlib import Path
import runpy
import tempfile
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

TOOLS = Path(__file__).resolve().parents[1]
REPORTS = TOOLS.parent / "docs/reports"
VERSION = "1.3.0"
SWEEPS = ("java", "cpp", "python")
FILES = ("focused.tsv", *(lang + ".tsv" for lang in SWEEPS))
# The seeded 1.1.0 and 1.2.0 reproductions share this sequence of fixture metadata
# and target lines. Pixel positions, sizes and outcomes are measured independently.
FOCUS_ORDER = "1747fb284bc1ea1846b277f33811be2ae1e0ade9d9a425e6fa3215020cbcdb65"
FOCUS = {"reverse-k", "inorder-stack", "permutation-sort", "combine", "kth-largest-bfprt", "sum-root-numbers"}


def require(ok, where):
    if not ok:
        raise ValueError(f"Inconsistent viewport evidence: {where}")


def verify_row(row, samples, language):
    key = (row["lesson"], int(row["sample_step"]))
    if language == "focused":
        require(row["suite"] in {"fixed", "height", "both"} and key[0] in FOCUS, key)
        require(row["language"] in {"CPP", "JAVA"} and row["wrap"] == "true", key)
    else:
        require(row["suite"] == "catalog" and row["language"] == language.upper(), key)
    lines = samples[key[0], 1][SWEEPS.index(row["language"].lower())]
    require(1 <= key[1] <= len(lines) and lines[key[1]-1] == int(row["line"]), key)
    width, height, top, bottom = (float(row[k]) for k in ("width", "height", "top", "bottom"))
    require(all(map(math.isfinite, (width, height, top, bottom))) and min(width, height) > 0, key)
    span = bottom - top
    require(span > 0 and min(height, bottom) - max(0, top) >= min(8, span / 2), key)
    require(top >= -.5 and bottom <= max(height, span) + .5, ("cropped", key))
    # The renderer compares the original bounds height; subtraction can round at a pixel boundary.
    require(row["status"] in {"PASS", "TALL_TOP"}, key)
    if row["status"] == "TALL_TOP":
        require(span >= height - 1e-6 and abs(top) <= .5, key)
    else:
        require(span <= height + 1e-6, key)


def summarize(name, data, samples):
    language = name.removesuffix(".tsv")
    records = csv.DictReader(io.StringIO(data.decode("utf-8-sig")), delimiter="\t")
    ids, status, focused = set(), Counter(), Counter()
    for slot, (lesson, group) in enumerate(itertools.groupby(records, lambda r: r["lesson"])):
        ids.add(lesson)
        positions = []
        for row in group:
            verify_row(row, samples, language)
            status[row["status"]] += 1
            if language == "focused":
                focused[row["suite"], lesson, row["language"]] += 1
                continue
            positions.append(int(row["sample_step"]))
            mode = ("ACM" if slot % 3 == 1 else "Solution") + ("+notes" if slot % 4 == 1 or slot % 5 == 0 else "")
            require(row["listing"] == mode and row["wrap"] == str(slot % 11 != 2).lower(), lesson)
            require(row["theme"] == ("dark", "light", "beige")[slot % 3] and
                    int(row["font"]) == (12, 14, 16, 18, 20, 24, 10, 30)[slot % 8], lesson)
        if language != "focused":
            size = len(samples[lesson, 1][0])
            require(positions == [*range(1, size + 1), 1, size, size // 2 + 1, 1, size], lesson)
            require(len(ids) == slot + 1, ("repeated lesson", lesson))
    if language == "focused":
        sequence = b"\n".join(b"\t".join(line.split(b"\t")[:9]) for line in data.splitlines())
        require(hashlib.sha256(sequence).hexdigest() == FOCUS_ORDER, ("focused order", name))
        expected = set(itertools.product(("fixed", "height", "both"), FOCUS, ("JAVA", "CPP")))
        require(status.total() == 9258 and focused.keys() == expected, name)
    else:
        require(ids == {lesson for lesson, sample in samples if sample == 1}, (name, "coverage"))
    return {"version": VERSION, "file": name, "checks": str(status.total()), "lessons": str(len(ids)),
            "pass": str(status["PASS"]), "tall_top": str(status["TALL_TOP"]), "missing": "0",
            "offscreen": "0", "cropped": "0", "sha256": hashlib.sha256(data).hexdigest()}


def read_index(folder):
    with (folder / "viewport.tsv").open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source, delimiter="\t"))


def check(samples, folder=REPORTS):
    entries = read_index(folder)
    keys = {f"{r['version']}/{r['file']}" for r in entries}
    require(len(keys) == len(entries), "duplicate viewport summary")
    require({r["file"] for r in entries if r["version"] == VERSION} == set(FILES), "current version")
    total = 0
    with ZipFile(folder / "viewport-events.zip") as archive:
        require(len(archive.namelist()) == len(keys) and keys == set(archive.namelist()), "ZIP members")
        for row in entries:
            key = f"{row['version']}/{row['file']}"
            data = archive.read(key)
            require(hashlib.sha256(data).hexdigest() == row["sha256"], key)
            if row["version"] == VERSION:
                require(summarize(row["file"], data, samples) == row, key)
                total += int(row["checks"])
    print(total, "viewport checks including narrow and wrapped listings")


def compare_platforms(samples, folder=REPORTS):
    """Independent native line and visibility checks, then compare the scripted positions."""
    scope = max(int(row.split("\t")[0]) for row in
                (TOOLS.parent / "algo-library/src/main/resources/solutions.tsv").read_text("utf-8").splitlines())
    base = folder / "portable" / f"viewport-{scope}"
    with base.with_suffix(".tsv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    require(len(rows) == len(FILES) and {r["file"] for r in rows} == set(FILES), "portable viewport set")
    transitions = Counter()
    with ZipFile(base.with_suffix(".zip")) as linux, ZipFile(folder / "viewport-events.zip") as windows:
        keys = [VERSION + "/" + name for name in FILES]
        require(sorted(linux.namelist()) == sorted(keys), "portable viewport archive")
        for row in rows:
            name = row["file"]
            item = VERSION + "/" + name
            data = linux.read(item)
            require(summarize(name, data, samples) == row, (name, "portable viewport summary"))
            # Compare the first nine fields up through the highlighted source line.
            # Actual viewport dimensions and glyph bounds vary with the OS.
            left, right = data.splitlines(), windows.read(item).splitlines()
            require(left[0] == right[0], (name, "viewport columns"))
            for i, (a, b) in enumerate(zip(left[1:], right[1:], strict=True), 1):
                x, y = a.split(b"\t"), b.split(b"\t")
                require(len(x) == len(y) == 14 and x[:9] == y[:9], (name, "viewport position", i))
                transitions[x[-1], y[-1]] += 1
    print(transitions.total(), "matching viewport positions, tall on Linux only",
          transitions[b"TALL_TOP", b"PASS"], "tall on Windows only", transitions[b"PASS", b"TALL_TOP"])


def archive(source, samples, folder=REPORTS):
    """Replace only current-version records. Validate all four reports before updating either file."""
    old = [r for r in read_index(folder) if r["version"] != VERSION]
    rows = list(old)
    with tempfile.TemporaryDirectory(dir=folder) as work:
        pending = Path(work)
        with ZipFile(folder / "viewport-events.zip") as original, \
                ZipFile(pending / "viewport-events.zip", "w", ZIP_DEFLATED, compresslevel=9) as out:
            for row in old:
                key = f"{row['version']}/{row['file']}"
                data = original.read(key)
                require(hashlib.sha256(data).hexdigest() == row["sha256"], key)
                out.writestr(original.getinfo(key), data)
            for name in FILES:
                data = (source / name).read_bytes()
                rows.append(summarize(name, data, samples))
                info = ZipInfo(f"{VERSION}/{name}", (2026, 12, 29, 0, 0, 0))
                out.writestr(info, data, compress_type=ZIP_DEFLATED, compresslevel=9)
        with (pending / "viewport.tsv").open("w", encoding="utf-8", newline="") as target:
            writer = csv.DictWriter(target, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
        check(samples, pending)
        for name in ("viewport-events.zip", "viewport.tsv"):
            (pending / name).replace(folder / name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Output directory from audit.ps1 -Mode All")
    args = parser.parse_args()
    archive(args.folder, runpy.run_path(str(TOOLS / "check-reports.py"))["check_native"]())
