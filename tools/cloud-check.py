"""Offline catalogue checks and next-batch selection. Python 3.11+, standard library."""
import argparse
from collections import Counter, defaultdict
from pathlib import Path
import re
import sys
from nowcoder_check import check_interviews

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "algo-library/src/main/resources"
SNAPSHOT = ROOT / "docs/codetop-20261229.tsv"
HEADER = "rank\tkey\tdifficulty\tfrequency\ttitle\tslug"
ID = re.compile("[a-z0-9-]+")


def require(ok, where):
    if not ok:
        raise ValueError(f"Invalid catalogue at {where}")


def table(path, width, header=None):
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    if header is not None:
        require(lines and lines[0] == header, path)
        lines = lines[1:]
    require(lines, path)
    for i, line in enumerate(lines, 1 + int(header is not None)):
        fields = line.split("\t")
        require(len(fields) == width and all(s.strip() for s in fields), f"{path.name}:{i}")
        yield fields


def snapshot():
    source = {}
    keys = set()
    for rank, key, level, freq, title, slug in table(SNAPSHOT, 6, HEADER):
        require(rank == str(len(source) + 1) and key not in keys, rank)
        require(level in {"1", "2", "3"} and int(freq) > 0, rank)
        require(slug == "-" or re.fullmatch("[a-zA-Z0-9-]+", slug), rank)
        source[rank] = key, level, freq, title, slug
        keys.add(key)
    require(len(source) == 1160, "2026-12-29 snapshot length")
    return source


def check_links(source, groups):
    aliases = {}
    for rank, key, old, code, slug in table(ROOT / "docs/codetop-link-aliases.tsv", 5,
                                            "rank\tkey\tsnapshot_slug\tleetcode_code\tleetcode_slug"):
        require(rank not in aliases and rank in source and (key, old) == (source[rank][0], source[rank][4]), rank)
        require((key, old) != (code, slug) and code.isdecimal() and re.fullmatch("[a-z0-9-]+", slug), rank)
        aliases[rank] = (code, slug)
    for rank, methods in groups.items():
        code, slug = aliases.get(rank, (source[rank][0], source[rank][4]))
        for lesson, _ in methods:
            content = (RES / f"lessons/{lesson}.algo").read_text(encoding="utf-8-sig")
            if slug != "-":
                require(f"slug={slug}" in content.splitlines(), f"LeetCode path {lesson}")
            if code.isdecimal():
                require(f"lc={code}" in content.splitlines(), f"LeetCode number {lesson}")


def index(source):
    # New ranges use codetop501-550.tsv etc. Only contiguous published ranks count.
    published = {}
    parts = [(1, 100, RES / "codetop100.tsv")]
    for path in RES.glob("codetop*-*.tsv"):
        if path.name == "codetop-extra.tsv":
            continue
        match = re.fullmatch(r"codetop([1-9][0-9]*)-([1-9][0-9]*)\.tsv", path.name)
        require(match, path.name)
        parts.append((int(match[1]), int(match[2]), path))
    for start, end, path in sorted(parts):
        require(start == len(published) + 1 and start <= end, path.name)
        for row in table(path, 11):
            rank, key, level, freq, original, preferred, _, _, added, _, title = row
            require(rank == str(len(published) + 1) and rank in source, path.name)
            require((key, level, freq, title) == source[rank][:4], f"snapshot rank {rank}")
            require(added in ("0", "1"), f"added {rank}")
            published[rank] = original, preferred
        require(len(published) == end, path.name)
    require(len(published) >= 500, "baseline ranks")
    return published, [p.name for _, _, p in sorted(parts)]


def inventory(source, published):
    by_rank = defaultdict(list)
    seen = set()
    for rank, lesson, name in table(RES / "solutions.tsv", 3):
        require(rank in published and ID.fullmatch(lesson) and lesson not in seen, lesson)
        require(name not in {s for _, s in by_rank[rank]}, f"duplicate method {rank}")
        by_rank[rank].append((lesson, name))
        seen.add(lesson)
    for rank, (original, best) in published.items():
        ids = [k for k, _ in by_rank[rank]]
        require(len(ids) >= 2 and original in ids and best == ids[0], f"methods {rank}")
    direct = defaultdict(list)
    related = defaultdict(list)
    for lesson, match, key, rank, freq, title in table(RES / "codetop-extra.tsv", 6):
        require(lesson not in seen and ID.fullmatch(lesson), lesson)
        seen.add(lesson)
        if match == "UNLISTED":
            require((rank, freq, title) == ("-", "-", "-"), lesson)
            continue
        require(match in ("DIRECT", "RELATED") and rank in source, lesson)
        record = source[rank]
        require((key, freq, title) == (record[0], record[2], record[3]), lesson)
        if match == "DIRECT":
            require(rank not in published, f"merge the standalone lesson {lesson}")
            direct[rank].append(lesson)
        else:
            related[rank].append(lesson)
    return seen, direct, related, by_rank


def courses(seen):
    questions = [row[0] for row in table(RES / "questions.tsv", 4)]
    require(len(questions) == len(seen) and set(questions) == seen, "question coverage")
    for folder, ext in [("lessons", "algo"), ("cpp", "cpp"), ("python", "py")]:
        actual = {f.stem for f in (RES / folder).glob("*." + ext)}
        if folder == "python":
            require("io" in actual, "Python input adapter")
            actual.remove("io")
        require(actual == seen, f"{folder} {sorted(actual ^ seen)[:5]}")
    samples = 0
    for lesson in sorted(seen):
        data = (RES / f"lessons/{lesson}.algo").read_text(encoding="utf-8-sig")
        require(data.count("\n%%\n") == 1, lesson)
        meta, java = data.split("\n%%\n")
        counts = Counter(s.partition("=")[0] for s in meta.splitlines())
        require(java.strip() and counts["case"] >= 3 and counts["run"] == 1, lesson)
        samples += counts["case"]
        cpp = (RES / f"cpp/{lesson}.cpp").read_text(encoding="utf-8-sig")
        require(cpp.count("\n%%\n") == 1 and "// @" in cpp, lesson + " C++")
        # Windows x64 uses LLP64. C++ long can silently narrow Java long calculations.
        # Strip comments and literals before checking the solution and the exercise adapter.
        code = re.sub(r'/\*.*?\*/|//[^\n]*|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'', ' ', cpp, flags=re.S)
        code = re.sub(r"\blong\s+(?:long|double)\b", " ", code)
        require(not re.search(r"\blong\b", code), lesson + " C++: use long long or an explicit-width type")
        py = (RES / f"python/{lesson}.py").read_text(encoding="utf-8-sig")
        require(py.count("\n# %%\n") == 1 and "# @" in py, lesson + " Python")
        compile(py, lesson + ".py", "exec", dont_inherit=True)
    return samples


def sql_lessons(groups):
    """Each method for an integrated database problem must have a verified SQL companion."""
    source = table(ROOT / "docs/codetop-database.tsv", 3, "rank\tleetcode_code\tleetcode_slug")
    expected = set()
    ranks = set()
    for rank, code, slug in source:
        require(rank not in ranks and 1 <= int(rank) <= 1160 and code.isdecimal(), rank)
        ranks.add(rank)
        for lesson, _ in groups.get(rank, []):
            meta = (RES / f"lessons/{lesson}.algo").read_text(encoding="utf-8-sig").splitlines()
            require(f"lc={code}" in meta and f"slug={slug}" in meta, f"database lesson {lesson}")
            expected.add(lesson)
    require(len(ranks) == 21, "database problems in 2026-12-29 snapshot")
    actual = {path.stem for path in (RES / "sql").glob("*.sql")}
    require(actual == expected, f"SQL companions {sorted(actual ^ expected)}")
    return ",".join(sorted(expected))


def catalog_index(parts, published, groups, seen, direct, related, samples):
    """Build the receipt shared by the desktop, release checks and offline guides."""
    meta = {row[0]: row for row in table(RES / "tutorials.tsv", 4)}
    require(meta.keys() <= seen, "tutorial references")
    preferred = {lesson: published[rank][1] for rank, methods in groups.items() for lesson, _ in methods}
    extras = seen - preferred.keys()
    titles = extras | {row[1] for row in published.values()}
    links = {k: meta.get(k, meta.get(preferred.get(k))) for k in seen}
    kinds = Counter(links[k][1] for k in titles if links[k])
    direct_count = sum(map(len, direct.values()))
    related_count = sum(map(len, related.values()))
    stats = dict(parts=",".join(parts), ranks=len(published), methods=len(preferred),
                 lessons=len(seen), samples=samples, entries=len(titles),
                 direct=direct_count, related=related_count, unlisted=len(extras)-direct_count-related_count,
                 directKeys=len(published)+len(direct), tutorials=sum(bool(v) for v in links.values()),
                 rankedTutorials=sum(bool(links[k]) for _, k in published.values()),
                 problemLinks=kinds["PROBLEM"], topicLinks=kinds["TOPIC"], relatedLinks=kinds["RELATED"],
                 articles=len({v[3].split("#")[0] for v in meta.values()}), sql=sql_lessons(groups))
    return "".join(f"{k}={v}\n" for k, v in stats.items())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--next", type=int, metavar="N", help="Print N pending ranks in TSV format.")
    parser.add_argument("--write-index", action="store_true",
                        help="Refresh the tracked catalog.properties after validating a complete batch.")
    args = parser.parse_args()
    if args.next is not None and args.next < 1:
        parser.error("N must be positive")
    source = snapshot()
    published, parts = index(source)
    seen, direct, related, groups = inventory(source, published)
    samples = courses(seen)
    check_links(source, groups)
    print(check_interviews(), file=sys.stderr if args.next else sys.stdout)
    receipt = catalog_index(parts, published, groups, seen, direct, related, samples)
    path = ROOT / "tools/installer/catalog.properties"
    if args.write_index:
        path.write_text(receipt, encoding="ascii", newline="\n")
    require(path.read_text("ascii") == receipt, "catalog.properties (update with --write-index)")
    pending = [r for r in source if r not in published]
    print(f"PASS: {len(published)}/{len(source)} ranked, {sum(map(len, groups.values()))} methods, "
          f"{len(seen)} lessons, {samples} cases, {len(pending)} pending. "
          f"{len(direct)} pending ranks have {sum(map(len, direct.values()))} direct candidates.",
          file=sys.stderr if args.next else sys.stdout)
    if args.next:
        print(HEADER + "\tdirect_candidates\trelated_only")
        for rank in pending[:args.next]:
            print(rank, *source[rank], ",".join(direct[rank]) or "-",
                  ",".join(related[rank]) or "-", sep="\t")


if __name__ == "__main__":
    main()

