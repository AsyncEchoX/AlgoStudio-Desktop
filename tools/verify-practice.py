"""Enumerate small valid and invalid answers independently of the Java practice judge.

Use the first-solution examples of the 2026-12-29 snapshot. Only inert data goes
to the judge, exactly as it would receive the standard output of a submission.
"""
import argparse
import hashlib
import json
from itertools import combinations, pairwise, permutations, product
import os
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
RESOURCES = ROOT / "algo-library/src/main/resources"
REPORT = ROOT / "docs/reports/portable/practice-candidates.tsv"
RANKS = (86, 161, 359, 445, 461, 485, 540, 562, 693, 783, 849, 937, 1082, 1090, 1101, 1125, 1126)


def subsets(values):
    for k in range(len(values) + 1):
        yield from combinations(values, k)


def render(value):
    if isinstance(value, (list, tuple)):
        return "[" + ", ".join(map(render, value)) + "]"
    return str(value)


def paths(grid):
    def visit(row, col, route):
        if row >= len(grid) or col >= len(grid[row]) or grid[row][col]:
            return
        route += ((row, col),)
        if (row, col) == (len(grid)-1, len(grid[0])-1):
            yield route
        else:
            yield from visit(row, col+1, route)
            yield from visit(row+1, col, route)
    return set(visit(0, 0, ()))


def shortest_deletions(text):
    # Generate the entire subsequence set. Only parentheses may be deleted.
    options, legal = set(), set()
    for chosen in subsets(range(len(text))):
        choice = "".join(text[i] for i in chosen)
        options.add(choice)
        if any(text[i] not in "()" for i in range(len(text)) if i not in chosen):
            continue
        pairs = "".join(c for c in choice if c in "()")
        while "()" in pairs:
            pairs = pairs.replace("()", "")
        if not pairs:
            legal.add(choice)
    size = max(map(len, legal))
    for word in options:
        yield word, word in legal and len(word) == size


def extrema(commands):
    keys = {cmd[1:] for cmd in commands if cmd[:1] in ("+", "-")} | {"-", "?"}
    counts = dict.fromkeys(keys, 0)
    acceptable = []
    for cmd in commands:
        if cmd.startswith(("+", "-")):
            counts[cmd[1:]] += 1 if cmd[0] == "+" else -1
        elif cmd in ("min", "max"):
            positive = [v for v in counts.values() if v > 0]
            if positive:
                best = (min if cmd == "min" else max)(positive)
                acceptable.append({key for key in keys if counts[key] == best})
            else:
                acceptable.append({"-"})
    valid = set(product(*acceptable))
    for answer in product(keys, repeat=len(acceptable)):
        yield answer, answer in valid
    yield ["?"] * (len(acceptable) + 1), False


def happy_strings(limits):
    legal = set()
    for size in range(sum(limits) + 1):
        for chars in product("abc", repeat=size):
            word = "".join(chars)
            if all(word.count(c) <= bound and c*3 not in word for c, bound in zip("abc", limits, strict=True)):
                legal.add(word)
    longest = max(map(len, legal))
    for size in range(longest + 2):
        for chars in product("abc", repeat=size):
            word = "".join(chars)
            yield word, len(word) == longest and word in legal


def answers(rank, raw):
    lines = raw.split("|")
    if rank == 86:
        a = [-float("inf"), *map(int, raw.split()), -float("inf")]
        for i in range(-1, len(a)):
            yield i, 0 <= i < len(a)-2 and max(a[i], a[i+2]) < a[i+1]
    elif rank == 161:
        items = range(int(lines[0]))
        edges = [] if lines[1] == "[]" else [tuple(map(int, e.split())) for e in lines[1].split(";")]
        valid = {p for p in permutations(items) if all(p.index(x) > p.index(y) for x, y in edges)}
        for order in product(items, repeat=len(items)):
            yield order, order in valid
        yield [], not valid
    elif rank == 359:
        possible = False
        for p in set(permutations(raw)):
            text = "".join(p)
            ok = all(c*2 not in text for c in raw)
            possible |= ok
            yield text, ok
        yield "", not possible
        yield "0" + raw, False
    elif rank == 445:
        a, b = [list(map(int, line.split())) for line in lines]
        scores = {x: sum(l > r for l, r in zip(x, b, strict=True)) for x in set(permutations(a))}
        best = max(scores.values())
        for p in product(sorted(set(a)), repeat=len(a)):
            yield p, scores.get(p) == best
    elif rank == 461:
        yield from shortest_deletions("" if raw == '""' else raw)
    elif rank == 485:
        grid = [list(map(int, row.split())) for row in raw.split(";")]
        valid = paths(grid)
        cells = list(product(range(len(grid)), range(len(grid[0]))))
        for path in product(cells, repeat=len(grid)+len(grid[0])-1):
            yield path, path in valid
        yield [], not valid
    elif rank == 540:
        words = raw.split()
        possible = False
        for p in permutations(sorted(set("".join(words)))):
            ordered = words == sorted(words, key=lambda word: tuple(p.index(c) for c in word))
            possible |= ordered
            yield "".join(p), ordered
        yield "", not possible
    elif rank == 562:
        a = list(map(int, raw.split()))
        for p in set(permutations(a)):
            yield p, all((y-x)*(-1)**i >= 0 for i, (x, y) in enumerate(pairwise(p)))
        yield a + [0], False
    elif rank == 693:
        n, k = map(int, lines)
        for p in product(range(1, n+1), repeat=n):
            yield p, len(set(p)) == n and len({abs(x-y) for x, y in pairwise(p)}) == k
    elif rank == 783:
        yield from extrema(raw.split())
    elif rank == 849:
        skills = set(lines[0].split())
        staff = [set(line.split()) for line in lines[2:]]
        valid = {p for p in subsets(range(len(staff))) if skills <= set().union(*(staff[i] for i in p))}
        size = min(map(len, valid))
        for length in range(len(staff)+1):
            for p in product(range(len(staff)), repeat=length):
                yield p, len(p) == size and tuple(sorted(p)) in valid
    elif rank == 937:
        a = list(map(int, raw.split()))
        valid = {p for p in subsets(sorted(a)) if all(y % x == 0 for x, y in combinations(p, 2))}
        size = max(map(len, valid))
        for length in range(len(a)+1):
            for p in product(a, repeat=length):
                yield p, len(p) == size and p in valid
    elif rank == 1082:
        sizes = list(map(int, raw.split()))
        for p in permutations(range(len(sizes))):
            groups, i = [], 0
            while i < len(p):
                size = sizes[p[i]]
                if size < 1:
                    raise ValueError("expected a positive group size")
                groups.append(p[i:i+size])
                i += size
            yield groups, all(sizes[j] == len(g) for g in groups for j in g)
        yield (), False
        yield [[0, 0, 0]], False
    elif rank == 1090:
        allowed = set(range(int(lines[0]))) - set(map(int, lines[1].replace("[]", "").split()))
        req = tuple(map(int, lines[2].split()))
        valid = {tuple(p[k] for k in req) for p in permutations(sorted(allowed))}
        for p in product(range(int(lines[0])+1), repeat=len(req)):
            yield p, p in valid
    elif rank == 1101:
        n = int(raw)
        for p in product(range(1, n+1), repeat=n):
            yield p, len(set(p)) == n and all(x+z != 2*y for x, y, z in combinations(p, 3))
    elif rank == 1125:
        bits = raw.replace(" ", "")
        pairs = list(product(range(-1, len(bits)+1), repeat=2))
        valid = {(l, r) for l, r in pairs if 0 <= l < r-1 and r < len(bits) and
                 int(bits[:l+1], 2) == int(bits[l+1:r], 2) == int(bits[r:], 2)}
        for p in pairs:
            yield p, p in (valid or {(-1, -1)})
    elif rank == 1126:
        yield from happy_strings(list(map(int, lines)))
    else:
        raise ValueError(rank)


def fixtures():
    methods = {}
    for line in (RESOURCES / "solutions.tsv").read_text("utf-8").splitlines():
        rank, lesson, _ = line.split("\t")
        methods.setdefault(int(rank), lesson)
    for rank in RANKS:
        lesson = methods[rank]
        content = (RESOURCES / "lessons" / (lesson + ".algo")).read_text("utf-8")
        cases = [line[5:].split(" => ") for line in content.splitlines() if line.startswith("case=")]
        for number, (raw, expected) in enumerate(cases, 1):
            yield rank, lesson, number, raw, "" if expected == '""' else expected


def generate(stream):
    examples = list(fixtures())
    # Exhaustive enumeration is practical only for the reviewed short examples.
    fingerprint = hashlib.sha256(json.dumps(examples, separators=(",", ":")).encode()).hexdigest()
    if fingerprint != "f951ca86c3a10d8775e64270ceda6b424227e4422633b661b5c9cc0dddad60dc":
        raise ValueError(f"Review the size and meaning of the changed fixtures before enumeration ({fingerprint})")
    totals = {n: [0, 0, 0] for n in RANKS}
    for rank, lesson, number, raw, expected in examples:
        stream.write(f"@{lesson}\t{number}\t{raw}\t{expected}\n")
        seen = {}
        for value, valid in answers(rank, raw):
            text = render(value)
            if seen.setdefault(text, valid) != valid:
                raise ValueError((rank, number, text, "contradictory reference"))
        if not seen.get(expected, False):
            raise ValueError((rank, number, "missing or rejected reference answer"))
        for text, valid in sorted(seen.items()):
            stream.write(f"{int(valid)}\t{text}\n")
        totals[rank][0] += 1
        totals[rank][1] += sum(seen.values())
        totals[rank][2] += len(seen) - sum(seen.values())
    rows = ["rank\texamples\tvalid\tinvalid\tstatus"]
    for rank, (n, yes, no) in totals.items():
        rows.append(f"{rank}\t{n}\t{yes}\t{no}\tPASS")
    return "\n".join(rows) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="refresh the comparison counts after verification")
    args = parser.parse_args()
    java = "java.exe" if os.name == "nt" else "java"
    if os.environ.get("JAVA_HOME"):
        java = str(Path(os.environ["JAVA_HOME"]) / "bin" / java)
    paths = [f"algo-{name}/build/classes/java/main" for name in ("core", "engine", "library")]
    paths.append("algo-library/build/resources/main")
    command = [java, "-Xmx512m", "-Dfile.encoding=UTF-8", "-cp", os.pathsep.join(paths), "tools/PracticeAudit.java"]
    subprocess.run(command + (["--write"] if args.write else []), cwd=ROOT, check=True)
    with tempfile.TemporaryFile(mode="w+", encoding="utf-8", newline="\n") as stream:
        result = generate(stream)
        stream.seek(0)
        subprocess.run(command + ["--candidates"], cwd=ROOT, stdin=stream, check=True)
    if args.write:
        REPORT.write_text(result, encoding="utf-8", newline="\n")
    if REPORT.read_text("utf-8") != result:
        raise ValueError("Stale practice-candidates.tsv")


if __name__ == "__main__":
    main()
