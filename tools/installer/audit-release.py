"""Validate the four Windows release files without running downloaded code.

Requires only Python 3.11+ and its standard library. A match reports the path
and category, never the suspected credential. The manual upload repeats this
check on an immutable build artifact before granting the upload step a token.
"""
import argparse
import gzip
import hashlib
import io
import mmap
import re
import sys
import zipfile
from pathlib import Path
from urllib.parse import quote

# Trust the receipt in the reviewed checkout, never an archive's own counts.
RECEIPT = Path(__file__).with_name("catalog.properties").read_text("ascii")
COUNTS = dict(line.split("=", 1) for line in RECEIPT.splitlines())
RANKED = COUNTS["parts"].split(",")
SQL = set(COUNTS["sql"].split(","))

BANNED = re.compile(
    r"(?i)(^|/)(\.env(\..*)?|\.git|\.ssh|\.aws|\.gradle|\.idea|__pycache__|"
    r"id_(rsa|ed25519|ecdsa|dsa)|credentials\.json|\.netrc|\.npmrc|learning\.db.*|"
    r".*\.(pfx|p12|ovpn|key|ppk|kdbx|jks|keystore|db|sqlite3?|log|hprof|dmp|pyc))(/|$)"
    r"|^AlgoStudio/cpp/lib/python[0-9.]+/test/"
)
RULES = (
    ("private key", re.compile(rb"-----BEGIN [A-Z0-9 ]*PRIVATE KEY(?: BLOCK)?-----\s*[A-Za-z0-9+/]{38,}"),
     (b"PRIVATE KEY",)),
    ("access token", re.compile(rb"(?:gh[porsu]_[A-Za-z0-9]{32,}|github_pat_[A-Za-z0-9_]{40,}|"
                                rb"(?:sk-(?:proj-|ant-)?|glpat-)[A-Za-z0-9_-]{24,}|"
                                rb"AIza[\w-]{35}|xox[baprs]-[\w-]{12,}|(?:AKIA|ASIA)[0-9A-Z]{16})"),
     (b"gh", b"github_pat_", b"sk-", b"glpat-", b"AIza", b"xox", b"AKIA", b"ASIA")),
    ("authorization header", re.compile(rb"(?i)authorization\s*:\s*(?:basic|bearer)\s+[\w+/=.-]{12,}"),
     (b"uthorization", b"AUTHORIZATION")),
    ("assigned credential", re.compile(rb"""(?i)\b(?:api[_-]?key|password|passwd|access[_-]?token|client[_-]?secret|private[_-]?key|auth[_-]?token)\s*["']?\s*[:=]\s*["']?[\w+./=@-]{16,}"""),
     (b"password", b"PASSWORD", b"passwd", b"token", b"TOKEN", b"key", b"KEY", b"secret", b"SECRET")),
    ("personal path", re.compile(rb"(?i)(?:(?<![a-z])[a-z]:[\\/]+users[\\/]+(?!default[\\/]|public[\\/])[\w.-]+[\\/]|[\\/]\.codex[\\/])"),
     (b"Users", b"users", b"USERS", b".codex")),
)


# These exact files from MSYS2 Python 3.14.11-1 contain credential variable
# references, an SPDX license identifier or upstream build/example paths.
# Require the same path AND full contents. A changed dependency needs review.
PYTHON = "AlgoStudio/cpp/lib/python3.14/"
PIP = "ensurepip/_bundled/pip-26.3-py3-none-any.whl!/pip/"
REVIEWED_UPSTREAM = {
    "_sysconfig_vars__win32_.json": "5234f788c29a632ae0594091913d9bab293eda83d6c50d80550fb00052ad7470",
    PIP + "_internal/network/auth.py": "4c1a707bbcdc68fb8174195d8c039985fdb496691a729220180f80a8b72bf1e5",
    PIP + "_vendor/distlib/t32.exe": "6b4195e640a85ac32eb6f9628822a622057df1e459df7c17a12f97aeabc9415b",
    PIP + "_vendor/distlib/t64-arm.exe": "ebc4c06b7d95e74e315419ee7e88e1d0f71e9e9477538c00a93a9ff8c66a6cfc",
    PIP + "_vendor/distlib/t64.exe": "81a618f21cb87db9076134e70388b6e9cb7c2106739011b6a51772d22cae06b7",
    PIP + "_vendor/distlib/w32.exe": "47872cc77f8e18cf642f868f23340a468e537e64521d9a3a416c8b84384d064b",
    PIP + "_vendor/distlib/w64-arm.exe": "c5dc9884a8f458371550e09bd396e5418bf375820a31b9899f6499bf391c7b2e",
    PIP + "_vendor/distlib/w64.exe": "7a319ffaba23a017d7b1e18ba726ba6c54c53d6446db55f92af53c279894f8ad",
    PIP + "_vendor/packaging/licenses/_spdx.py": "596ec35e2ca0ebcba9fd8343ff0a51625af548786257815f24b41f7e08613314",
    PIP + "_vendor/requests/adapters.py": "e6448a857949b91fde9eb3a3777921486a51063d56a82874f10b2cbb408467c3",
    PIP + "_vendor/requests/sessions.py": "96fbb30bbbf06a59a5268d13b57885149756aa3f31695b5c15e41dd7bb2f67a6",
    PIP + "_vendor/urllib3/contrib/pyopenssl.py": "475395fb9193ff1b0fe6dd302c866c44b7f63636e1ad7468145647bd212f2b60",
    PIP + "_vendor/urllib3/contrib/socks.py": "81141f708d6928e021e62238fd30c090a6803f737f1f620de49e660652990691",
    PIP + "_vendor/urllib3/util/url.py": "b117515dddf2799d7ebca975af25a72b5e4802741c211ee18c4196227598583c",
    "ftplib.py": "8cdd78b6090b1e6a98af349ff156e11837e2600fb54d3f415a854d0ac0915e9c",
    "getpass.py": "f1e8b3ea2cc5f2ca15e5568b3e53d355c313da3b2891447a36edad2537b6b077",
    "imaplib.py": "5c184c1a863f0d8a856f54b8628e66cf0c3945c6183a0f553d1a70dc2bdec58b",
    "smtplib.py": "fc846e9b3154d39593a25de7c5815de50c7ab22f5dd04a8ad65d5da99a7f25ef",
    "urllib/parse.py": "484b633b81d024da52649c7ff775c81b338de9f60585c94e5adfe335a27d9509",
    "urllib/request.py": "7efdd7027c071f5b1b58c550435a5c8d336216cb1c45bce2d768c9b629c590a3",
    "venv/scripts/common/Activate.ps1": "eb8ce20f580877d300c4fed60a7f36daa18715d35c50bb3596d6995d023b4ffe",
}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def file_sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def inspect(name, data, depth=0):
    check(depth <= 6, "Excessive nesting")
    check(not BANNED.search(name), "Unexpected file in package: " + name)
    check(not data.startswith(b"SQLite format 3"), "Database in package: " + name)
    if data.startswith(b"PK\x03\x04") and name.lower().endswith((".jar", ".zip", ".whl", ".war", ".xlsx")):
        with zipfile.ZipFile(io.BytesIO(data)) as nested:
            members(nested, name + "!/", depth + 1)
        return
    if data.startswith(b"\x1f\x8b\x08"):
        with gzip.GzipFile(fileobj=io.BytesIO(data)) as stream:
            raw = stream.read(128 * 1024**2 + 1)
        check(len(raw) <= 128 * 1024**2, "Oversized compressed file")
        inspect(name + "!/gzip", raw, depth + 1)
        return
    if b"\x00" in data:
        # Coalesce embedded ASCII strings stored as UTF-16LE in Windows binaries.
        if any(x in data for x in (b"h\x00p\x00_", b"g\x00i\x00t\x00", b"t\x00o\x00k\x00", b"p\x00a\x00s\x00",
                                  b"U\x00s\x00e\x00", b"u\x00s\x00e\x00", b"P\x00R\x00I\x00V", b"s\x00k\x00-")):
            scan_text(name, b"\n".join(s[::2] for s in re.findall(rb"(?:[ -~]\x00){6,}", data)))
    scan_text(name, data)


def scan_text(name, data):
    for kind, pattern, needles in RULES:
        if any(n in data for n in needles) and pattern.search(data):
            if name.startswith(PYTHON) and kind in {"assigned credential", "access token", "personal path"}:
                reviewed = REVIEWED_UPSTREAM.get(name[len(PYTHON):])
                if reviewed and hashlib.sha256(data).hexdigest() == reviewed:
                    continue
            raise ValueError("Review " + kind + " in " + name)


def members(z, parent="", depth=0, portable=False):
    check(not z.comment, "Unexpected archive comment")
    names, seen, lines = set(), set(), []
    total = 0
    for item in z.infolist():
        path = item.filename
        parts = path.rstrip("/").split("/")
        check(not (set(parts) & {".", "..", ""}) and not re.search(r"[:\\\x00-\x1f]", path),
              "Unsafe archive path")
        check((item.external_attr >> 16) & 0o170000 != 0o120000, "Archive contains a link")
        if portable:
            check(path.startswith("AlgoStudio/"), "Unexpected application root")
        if item.is_dir():
            continue
        key = path.casefold() if not parent else path
        check(key not in seen, "Duplicate archive entry")
        seen.add(key)
        total += item.file_size
        check(item.file_size <= 180 * 1024**2 and total <= 2 * 1024**3, "Archive too large for audit")
        data = z.read(item)
        inspect(parent + path, data, depth)
        names.add(path)
        if portable:
            lines.append(hashlib.sha256(data).hexdigest() + "\t" + path.removeprefix("AlgoStudio/") + "\r\n")
    return names, "".join(lines).encode("utf-8")


def exercise_catalog(names):
    """Verify each language and each pair of fixtures per lesson, not only global totals."""
    root = "AlgoStudio-Exercises/"
    expected = {root + "README.md"}
    ids = {m[1] for name in names if (m := re.fullmatch(root + r"([a-z0-9-]+)/README\.md", name))}
    check(len(ids) == int(COUNTS["lessons"]), "Unexpected lesson count")
    cases = {item: set() for item in ids}
    for name in names:
        m = re.fullmatch(root + r"([a-z0-9-]+)/cases/([0-9]{2})\.in", name)
        if m and m[1] in cases:
            cases[m[1]].add(int(m[2]))
    check(sum(map(len, cases.values())) == int(COUNTS["samples"]), "Unexpected sample count")
    for item in ids:
        prefix = root + item + "/"
        expected.add(prefix + "README.md")
        for lang, entry, suffix in (("java", "Main", ".java"), ("cpp", "main", ".cpp"), ("python", "main", ".py")):
            base = prefix + lang + "/"
            expected.add(base + "acm/" + entry + suffix)
            for kind in ("solution", "template"):
                expected.add(base + kind + "/Solution" + suffix)
        numbers = cases[item]
        check(len(numbers) >= 3 and numbers == set(range(1, len(numbers) + 1)), "Missing input for " + item)
        for number in numbers:
            for suffix in (".in", ".out"):
                expected.add(prefix + f"cases/{number:02d}" + suffix)
    check(names == expected, "Unexpected exercise files or missing source, template or expected output")
    return ids


def verify_handouts(library, exercises, ids):
    """Compare prompts, frequencies and the first runnable sample across the two packages."""
    def resource(name):
        # Match Catalog.read() when the Windows checkout stores CRLF resources.
        return library.read(name).decode("utf-8").replace("\r\n", "\n")

    def rows(name, width):
        fields = [s.split("\t") for s in resource(name).splitlines() if s]
        check(all(len(row) == width and all(item.strip() for item in row) for row in fields), "Malformed " + name)
        return fields

    sql_files = [name for name in library.namelist() if name.startswith("sql/") and name.endswith(".sql")]
    check(SQL <= ids and sorted(sql_files) == sorted(f"sql/{lesson}.sql" for lesson in SQL),
          "Missing, duplicate or unexpected SQL companions")
    ranking = [r for part in RANKED
               for r in rows(part, 11)]
    check([int(r[0]) for r in ranking] == list(range(1, int(COUNTS["ranks"]) + 1)), "Missing CodeTop rank")
    top = {row[0]: row[3] for row in ranking}
    check(len(top) == int(COUNTS["ranks"]), "Missing ranked problems")
    labels = {lesson: f"CodeTop 第 {rank} 名 · {top[rank]} 次"
              for rank, lesson, _ in rows("solutions.tsv", 3)}
    check(len(labels) == int(COUNTS["methods"]), "Missing solutions")
    for lesson, kind, _, rank, freq, _ in rows("codetop-extra.tsv", 6):
        check(lesson not in labels and kind in {"DIRECT", "RELATED", "UNLISTED"}, "Duplicate or invalid frequency")
        if kind == "DIRECT":
            labels[lesson] = f"CodeTop 第 {rank} 名 · {freq} 次"
        elif kind == "RELATED":
            labels[lesson] = f"关联题 CodeTop · {freq} 次"
        else:
            check(rank == freq == "-", "Missing frequency must be explicit")
            labels[lesson] = "CodeTop 未收录"
    prompts = rows("questions.tsv", 4)
    check(set(labels) == {r[0] for r in prompts} == ids and len(prompts) == len(ids), "Question coverage incomplete")
    preferred = {r[0]: r[5] for r in ranking}
    primary = {lesson: preferred[rank] for rank, lesson, _ in rows("solutions.tsv", 3)}
    captions = {"PROBLEM": "题解", "TOPIC": "专题", "RELATED": "关联题"}
    articles = {}
    for lesson, kind, title, path in rows("tutorials.tsv", 4):
        check(lesson in ids and lesson not in articles and kind in captions, "Invalid tutorial index")
        check(".." not in path and re.fullmatch(
            r"/(?:algo/[a-z-]+|hot100)/[a-z0-9][a-z0-9.-]*\.html(?:#[\w-]+)?", path), "Invalid article path")
        url = "https://programmercarl.com" + quote(path, safe="/#")
        articles[lesson] = f"[代码随想录 · {captions[kind]} · {title}]({url})"
    linked = 0
    for lesson, body, limits, note in prompts:
        prefix = "AlgoStudio-Exercises/" + lesson + "/"
        handout = exercises.read(prefix + "README.md").decode("utf-8")
        check(all(s in handout for s in (labels[lesson], body, limits, note)), "Handout mismatch in " + lesson)
        lesson_text = resource(f"lessons/{lesson}.algo")
        metadata = lesson_text.split("\n%%\n", 1)[0].splitlines()
        for field, title in (("scene", "练习目标"), ("pre", "先备知识"), ("idea", "解题思路"),
                             ("vars", "变量与不变量"), ("time", "复杂度"), ("boundary", "边界与误区"),
                             ("pitch", "面试表达")):
            values = [s.split("=", 1)[1].strip().replace("\\n", "\n")
                      for s in metadata if s.startswith(field + "=")]
            check(len(values) == 1 and values[0] and "## " + title + "\n\n" + values[0] + "\n" in handout,
                  "Handout " + field + " mismatch in " + lesson)
        article = articles.get(lesson, articles.get(primary.get(lesson)))
        check(handout.count("programmercarl.com") == int(bool(article)) and (not article or article in handout),
              "Tutorial mismatch in " + lesson)
        check(handout.count("~~~sql\n") == int(lesson in SQL), "SQL block count in " + lesson)
        if lesson in SQL:
            sql = resource(f"sql/{lesson}.sql").strip()
            check("~~~sql\n" + sql + "\n~~~" in handout, "SQL mismatch in " + lesson)
        linked += int(bool(article))
        for suffix in ("in", "out"):
            sample = exercises.read(prefix + "cases/01." + suffix).decode("utf-8").removesuffix("\n") or '""'
            check("~~~text\n" + sample + "\n~~~" in handout, "Sample mismatch in " + lesson)
    check(linked == int(COUNTS["tutorials"]), "Tutorial coverage incomplete")
    print("Matched prompts, frequency labels and first examples", len(prompts), "tutorials", linked, flush=True)


def exercise_manifest(exercises):
    """Digest every verified file so a local export can be compared without running the image."""
    paths = exercises.namelist()
    check(len(paths) == len(set(paths)), "Repeated exercise path")
    exercise_catalog(set(paths))
    records = ["path\tbytes\tsha256"]
    for name in sorted(paths):
        data = exercises.read(name)
        records.append(f"{name}\t{len(data)}\t{hashlib.sha256(data).hexdigest()}")
    return "\n".join(records) + "\n"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    parser.add_argument("--version", required=True)
    parser.add_argument("--exercise-manifest", type=Path,
                        help="After passing all package checks, write per-file digests to a fresh TSV outside dist.")
    args = parser.parse_args()
    folder, version = args.folder.resolve(strict=True), args.version
    check(re.fullmatch(r"\d+\.\d+\.\d+", version), "Invalid version")
    app = "AlgoStudio-Windows-x64.zip"
    setup = f"AlgoStudio-Setup-{version}-x64.exe"
    lessons = "AlgoStudio-Exercises.zip"
    hashes = {}
    for row in (folder / "SHA256SUMS.txt").read_text("utf-8-sig").splitlines():
        match = re.fullmatch(r"([a-f0-9]{64})  ([a-zA-Z0-9._-]+)", row)
        check(match and match[2] not in hashes, "Malformed checksums")
        hashes[match[2]] = match[1]
    check(set(hashes) == {setup, app, lessons}, "Unexpected files in checksum list")
    for name in [setup, app, lessons, "SHA256SUMS.txt"]:
        path = folder / name
        check(path.is_file() and not path.is_symlink() and path.resolve().parent == folder, "Unsafe release file")
        digest = file_sha(path)
        if name in hashes:
            check(hashes[name] == digest, "Digest mismatch for " + name)
        print(name, path.stat().st_size, digest, flush=True)
    with zipfile.ZipFile(folder / lessons) as z:
        sources, _ = members(z)
        ids = exercise_catalog(sources)
        print("Exercise archive verified", len(sources), flush=True)
    with zipfile.ZipFile(folder / app) as z:
        names, manifest = members(z, portable=True)
        for name in ("AlgoStudio.exe", f"app/algo-desktop-{version}.jar", "runtime/bin/java.exe",
                     "cpp/bin/g++.exe", "cpp/bin/gdb.exe", "cpp/bin/python.exe",
                     "cpp/lib/python3.14/encodings/utf_8.py", "cpp/share/licenses/python3.14/LICENSE",
                     f"app/algo-library-{version}.jar", "cpp/algostudio-lessons.exe", "USER_GUIDE.md",
                     "docs/screenshots/python-question.png", "docs/screenshots/codetop-339.png",
                     "docs/screenshots/codetop-500.png"):
            check("AlgoStudio/" + name in names, "Incomplete application image")
        if version == "1.3.1":
            notes = "AlgoStudio/docs/nowcoder/"
            expected_docs = {"README.md", "handwritten.md", "nowcoder-3000.xlsx", "new38.png", "ttl.png",
                             "company.png", "sql-err.png", "live.tsv", "frequency.tsv", "company-pages.tsv",
                             "search.tsv", "screening.tsv", "queries.tsv"}
            check({p.removeprefix(notes) for p in names if p.startswith(notes)} == expected_docs,
                  "Unexpected or missing offline interview files")
            check("AlgoStudio/docs/codetop-20261229.tsv" in names and
                  f"/releases/download/v{version}/{setup}" in z.read("AlgoStudio/USER_GUIDE.md").decode("utf-8"),
                  "Missing CodeTop ranking or outdated installer link")
            with zipfile.ZipFile(io.BytesIO(z.read(notes + "nowcoder-3000.xlsx"))) as book:
                check({f"xl/worksheets/sheet{i}.xml" for i in range(1, 8)} <= set(book.namelist()),
                      "Incomplete interview workbook")
            with zipfile.ZipFile(io.BytesIO(z.read(f"AlgoStudio/app/algo-desktop-{version}.jar"))) as desktop:
                resources = set(desktop.namelist())
                check({"codetop-companies.tsv", "nowcoder/hits.tsv", "nowcoder/reports.tsv",
                       "nowcoder/tasks.tsv", "nowcoder/sql-practice.json"} <= resources and
                      sum(bool(re.fullmatch(r"nowcoder/lessons/nc-[0-9a-f]{12}\.json", p)) for p in resources) == 972,
                      "Missing company rankings or interview lessons")
            print("Verified 972 interview lessons, company rankings and offline workbook", flush=True)
        with zipfile.ZipFile(io.BytesIO(z.read(f"AlgoStudio/app/algo-library-{version}.jar"))) as library:
            files = set(library.namelist())
            check(library.read("catalog.properties").decode("ascii").splitlines() == RECEIPT.splitlines(),
                  "Unexpected catalog receipt")
            check({*RANKED, "codetop-extra.tsv",
                   "questions.tsv", "solutions.tsv", "tutorials.tsv",
                   "cpp/io.hpp", "python/io.py", "python/guide.tsv"} <= files,
                  "Missing teaching resources")
            with zipfile.ZipFile(folder / lessons) as exercises:
                verify_handouts(library, exercises, ids)
            for folder_name, suffix in (("lessons", ".algo"), ("cpp", ".cpp"), ("python", ".py")):
                listed = {n for n in files if n.startswith(folder_name + "/") and n.endswith(suffix)}
                listed.discard("python/io.py")
                check(listed == {f"{folder_name}/{item}{suffix}" for item in ids},
                      "Course app and exercise archive disagree for " + folder_name)
        print("Matching exercise and application lessons", len(ids), flush=True)
        runtime = z.read("AlgoStudio/runtime/release").decode("utf-8")
        version_info = next((s for s in runtime.splitlines() if s.startswith("JAVA_VERSION=")), "")
        check(version_info.startswith('JAVA_VERSION="21.'), "Expected a Java 21 runtime")
        print(version_info)
        print("Portable application verified", len(names), flush=True)
    with (folder / app).open("rb") as file:
        prefix = file.read(8192)
    with (folder / setup).open("rb") as file, mmap.mmap(file.fileno(), 0, access=mmap.ACCESS_READ) as binary:
        start = binary.find(prefix)
        end = start + (folder / app).stat().st_size
        check(binary[:2] == b"MZ" and start > 0 and end <= len(binary), "Missing embedded archive")
        with memoryview(binary)[start:end] as payload:
            check(hashlib.sha256(payload).hexdigest() == hashes[app], "Embedded ZIP mismatch")
        stub = binary[:start] + binary[end:]
    check(stub.count(manifest) == 2, "Install or uninstall manifest mismatch")
    inspect("installer bootstrap", stub)
    if args.exercise_manifest:
        path = args.exercise_manifest.resolve()
        check(folder not in path.parents and path.suffix == ".tsv", "Choose a new TSV outside the release folder")
        with zipfile.ZipFile(folder / lessons) as exercises:
            text = exercise_manifest(exercises)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("x", encoding="utf-8", newline="\n") as output:
            output.write(text)
    print("PASS: four release files, archive contents, installer payload and both manifests")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, zipfile.BadZipFile) as exc:
        sys.exit("Release audit failed: " + str(exc))
