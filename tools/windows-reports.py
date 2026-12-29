"""Cross-check archived Windows build and test records, without running the binaries.

Used by check-reports.py. The receipts tie reports to specific workflow artifacts.
For a fresh debugger audit against the original ZIP see native-audit/verify-windows.py.
"""
import csv
import hashlib
import itertools
import re
import struct
from zipfile import ZipFile


def require(condition, detail):
    if not condition:
        raise ValueError(f"Windows report mismatch: {detail}")


def table(path, *unique):
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        rows = list(reader)
        require(rows and len(set(reader.fieldnames)) == len(reader.fieldnames), path)
        for row in rows:
            require(None not in row and None not in row.values() and row.get("status", "PASS") == "PASS", path)
        if unique:
            require(len(rows) == len({tuple(r[k] for k in unique) for r in rows}), (path, unique))
        return rows


def digest(value):
    return re.fullmatch("[a-f0-9]{64}", value)


def native(folder, run, methods, samples, interval=None):
    rows = table(folder / ("native.tsv" if interval else "teaching-native.tsv"), "language")
    traces = [trace for (lesson, _), trace in samples.items() if lesson in methods]
    require([r["language"] for r in rows] == ["Java", "C++", "Python"], folder)
    for language, row in enumerate(rows):
        if interval:
            require((int(row["first"]), int(row["last"])) == interval, folder)
        else:
            require(row["lessons"] == ",".join(sorted(methods)), folder)
        counts = [len(methods), len(traces), sum(len(t[language]) for t in traces),
                  sum(1 for t in traces for _ in itertools.groupby(t[language]))]
        require(row["run"] == run and counts == [int(row[k]) for k in
                ("methods", "samples", "steps", "ordered_groups")] and int(row["stops"]) >= counts[3],
                (folder, "native", row["language"]))


def build(folder, headless):
    package = table(folder / "package.tsv", "file")
    run, commit, job = (package[0][k] for k in ("run", "commit", "job"))
    require(run.isdecimal() and job.isdecimal() and re.fullmatch("[a-f0-9]{40}", commit), folder)
    expected = {"AlgoStudio-Windows-x64.zip", "AlgoStudio-Setup-1.3.0-x64.exe",
                "AlgoStudio-Exercises.zip", "SHA256SUMS.txt"}
    require(len(package) == 5 and {r["file"] for r in package[:-1]} == expected and
            re.fullmatch(r"artifact-[0-9]+\.zip", package[-1]["file"]), (folder, "package"))
    for r in package:
        require((r["run"], r["commit"], r["job"]) == (run, commit, job) and
                digest(r["sha256"]) and int(r["bytes"]) > 0, (folder, r["file"]))
    artifacts = table(folder / "artifacts.tsv", "artifact")
    require(len({r["id"] for r in artifacts}) == len(artifacts), folder)
    for r in artifacts:
        require((r["run"], r["commit"]) == (run, commit) and r["id"].isdecimal() and
                digest(r["sha256"]) and int(r["bytes"]) > 0, (folder, r["artifact"]))
    receipts = {r["artifact"]: r["sha256"] for r in artifacts}
    rebuilt = folder.name == "installer"
    limit = folder.parent.name if rebuilt else folder.name
    required = {"test-results", "headless-reports"}
    if rebuilt:
        required.add("portable-comparison")
    else:
        required.update(("handoff-exercises", "handoff-native"))
    if int(limit) > 520:
        required.add("package-evidence")
    require(required <= receipts.keys(), (folder, required - receipts.keys()))
    portable = headless[run]
    require(portable["commit"] == commit and portable["ranks"] == limit and
            portable["sha256"] == receipts["headless-reports"], (folder, "headless"))
    tests = table(folder / "tests.tsv", "module", "suite")
    require(all(int(r["tests"]) > 0 and r["errors"] == r["failures"] == r["skipped"] == "0"
                for r in tests), (folder, "tests"))
    return run, commit, {r["file"]: r["sha256"] for r in package}, receipts


def expansion(reports, ranks, samples, lessons):
    windows = reports / "windows"
    headless = {}
    for r in table(reports / "portable/github.tsv", "run"):
        require(r["failures"] == r["skipped"] == "0" and
                int(r["total"]) == sum(int(v or "0") for k, v in r.items() if k.endswith("Test")),
                ("portable", r["run"]))
        headless[r["run"]] = r
    merged = {}
    previous = 0
    builds = {}
    for stage in table(windows / "exercise-coverage.tsv", "run"):
        limit = int(stage["last"])
        folder = windows / str(limit)
        run, commit, package, receipts = build(folder, headless)
        require(run == stage["run"] and int(stage["first"]) == previous + 1 and previous < limit, run)
        methods = {m for m, n in ranks.items() if max(500, previous) < n <= limit}
        native(folder, run, methods, samples, (max(500, previous) + 1, limit))
        # The first restored build also tested all the then-standalone courses.
        rows = table(folder / "exercises.tsv", "lesson")
        ids = {r["lesson"] for r in rows}
        if not previous:
            expected = lessons.keys() - ranks.keys() | {k for k, n in ranks.items() if n <= limit}
            expected.update(("climb-cost", "next-greater", "union-find", "fixed-window", "fenwick", "segment-tree"))
        else:
            expected = methods
        require(ids == expected, (folder, "exercise coverage", sorted(ids ^ expected)[:4]))
        repeats = len(ids & merged.keys())
        for r in rows:
            require(len(r) == 11 and int(r["cases"]) == lessons[r["lesson"]] and
                    all(v == "PASS" for k, v in r.items() if k not in ("lesson", "cases")), (folder, r["lesson"]))
            merged[r["lesson"]] = r
        n = len(merged)
        cases = sum(lessons[k] for k in merged)
        counts = [len(rows), sum(lessons[k] for k in ids), repeats, n, cases]
        require(counts == [int(stage[k]) for k in ("lessons", "cases", "prior_entries_rechecked",
                "total_lessons", "total_cases")], (folder, "exercise totals"))
        if previous:
            manifest, = table(folder / "exercise-manifest.tsv")
            require(manifest["run"] == run and digest(manifest["manifest_sha256_lf"]) and
                    [n, 9*n, 2*cases, 1+10*n+2*cases] == [int(manifest[k]) for k in
                    ("handouts", "sources", "fixtures", "files")], (folder, "exercise manifest"))
        rendered = (folder / "renderer-audit.txt").read_text("utf-8-sig")
        total = re.search(r"合计 +(\d+) 个样例，(\d+) 帧", rendered)
        frames = sum(len(trace[0]) for (lesson, _), trace in samples.items() if lesson in merged)
        require(f"{n} 课，{cases} 个样例，{frames} 个原始步骤" in rendered and
                total and [int(x) for x in total.groups()] == [3*cases, 3*frames], (folder, "render counts"))
        previous = limit
        builds[limit] = run, commit, package, receipts
    return merged, builds


def laboratory(folder, reports, resources, run, commit, receipts):
    rows = table(folder / "laboratory.tsv", "scope")
    ids = [line.split("\t")[0] for line in (resources / "questions.tsv").read_text("utf-8").splitlines()]
    require(len(ids) == len(set(ids)) and len(rows) == 6, "laboratory groups")
    partition = {lesson: index % 6 for index, lesson in enumerate(ids)}
    examples = [[] for _ in rows]
    for item in table(reports / "python-lab.tsv", "lesson", "example"):
        examples[partition[item["lesson"]]].append(item)
    for i, (row, entries) in enumerate(zip(rows, examples, strict=True)):
        mode = f"lab-{i + 1}"
        require(row["scope"] == mode and ("handoff-" + mode) in receipts and
                (row["run"], row["commit"]) == (run, commit), mode)
        require(int(row["examples"]) == len(entries) and
                int(row["lessons"]) == len({r["lesson"] for r in entries}) == len(ids[i::6]), mode)
        for key in ("lines", "events", "stops", "boards", "truncated"):
            require(sum(int(e[key]) for e in entries) == int(row[key]), (mode, key))


def application_log(path, ranks, lessons):
    """Replay PackageCheck's runtime, module, example and debugger checkpoints."""
    # Gradle generates Index in filename order (including the .algo suffix).
    # For example, a-b.algo precedes a.algo regardless of TSV ordering.
    counts = [lessons[k] for k in sorted(lessons, key=lambda k: k + ".algo")]
    totals = list(itertools.accumulate(counts))
    n, cases = len(counts), totals[-1]
    lines = (path.read_text("utf-8-sig")).splitlines()
    require(lines and re.fullmatch(r"Runtime 21[.\d]+ / amd64", lines[0]), path)
    expected = [lines[0]]
    expected.extend("Module " + m for m in ("jdk.jdi", "jdk.jdwp.agent", "jdk.compiler", "javafx.controls", "java.sql"))
    results = {
        "Java 21": (f"Lessons {n}, examples {cases}, 12 benchmark scenes OK",
                    "JavaCompiler + child JVM OK", "Java Unicode package, class and output OK",
                    "JDI loopback, break, step and resume OK"),
        "C++20": (f"C++20 native runner {cases} examples, 12 benchmark scenes and {n} problem links OK",
                  "GCC + child C++20 program OK", "GDB/MI break, step, history and resume OK"),
        "Python 3.14": (f"Python 3.14 interpreter {cases} examples, 12 benchmark scenes and {n} problem links OK",
                        "Python 3.14 child process and Unicode output OK",
                        "Python sys.settrace break, step, history and resume OK"),
    }
    for label, messages in results.items():
        expected.append(f"Question cards / {label}: {n} statements, examples and frequency labels OK")
        expected.append(f"CodeTop 2026-12-29 / {label}: {max(ranks.values())} questions, 26 original additions, "
                        f"{len(ranks)} solutions with examples and templates OK")
        previous = 0
        for i in [*range(100, n, 100), n]:
            prefix = f"Progress {label} {i}/{n} lessons, {totals[i-1]} examples, "
            line = lines[len(expected)] if len(expected) < len(lines) else ""
            match = re.fullmatch(re.escape(prefix) + r"([0-9]+) ms", line)
            require(match and int(match[1]) >= previous, (path, label, i, totals[i-1]))
            previous = int(match[1])
            expected.append(line)
        expected.extend(messages)
    expected.extend(("SQLite and JSON OK", "External Java proxy requests: 0 (loopback debugging allowed)"))
    require(lines == expected, (path, "self-test checkpoints"))


def installer_evidence(reports, run, package):
    """Tie the isolated Windows job, even a retest, to the exact reviewed EXE."""
    row, = table(reports / "installer-evidence.tsv")
    require(row["package_run"] == run and row["setup_sha256"] == package["AlgoStudio-Setup-1.3.0-x64.exe"]
            and row["artifact"] == "handoff-installer" and digest(row["sha256"]) and int(row["bytes"]) > 0
            and all(row[k].isdecimal() for k in ("id", "run", "job")), "installer artifact")
    source, = [r for r in table(reports / "portable/github.tsv", "run") if r["run"] == row["run"]]
    require(row["commit"] == source["commit"] and re.fullmatch("[a-f0-9]{40}", row["commit"]),
            "installer source")


def installed(reports, package, ranks, lessons):
    setup = package["AlgoStudio-Setup-1.3.0-x64.exe"]
    checks = table(reports / "installer-check.tsv", "check")
    names = ("fixture-install-collision-rollback-upgrade-uninstall fresh-install executable-version "
             "registration desktop-and-start-menu installed-self-test no-external-java-proxy-requests "
             "uninstall registration-removed shortcuts-removed preserved-learning.db preserved-backup.json").split()
    require([r["check"] for r in checks] == names and
            all(r["setup_sha256"] == setup and r["status"] == "PASS" for r in checks), "installer")
    application_log(reports / "installed-image-check.txt", ranks, lessons)
    upgrade = (reports / "profile-upgrade.txt").read_text("utf-8-sig").splitlines()
    require(len(upgrade) == 2 and all(
            line.startswith(f"PASS {v} restored 368 lesson IDs, notes, mastery, favorites, quiz, review, four tabs")
            and "step, active code, language, speed, theme, breakpoints and drafts for three languages" in line
            and "seven migrated inputs and 21 practice drafts" in line
            for v, line in zip(("1.2.0", "1.3.0"), upgrade, strict=True)) and
            upgrade[-1].endswith("Restored legacy JSON to a new test database"), "profile upgrade")


def screenshots(folder, reports):
    """Keep Windows snapshots distinct from the earlier tutorial and animations."""
    screens = reports.parent / "screenshots"
    rows = table(folder / "screens.tsv", "file")
    earlier = {"article-link.png", "codetop-500-playback.png", "execution-slide.png", "three-languages.png"}
    names = {r["file"] for r in rows}
    require(names.isdisjoint(earlier) and names | earlier == {p.name for p in screens.glob("*.png")},
            "screenshot coverage")
    for row in rows:
        name = row["file"]
        data = (screens / name).read_bytes()
        require(data.startswith(b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR") and
                hashlib.sha256(data).hexdigest() == row["sha256"], (name, "PNG digest"))
        size = struct.unpack(">II", data[16:24])
        require(size == (int(row["width"]), int(row["height"])) and min(size) > 0, (name, size))
        expected = re.match(r"scale-(125|150)-", name)
        source = expected[0][:-1] if expected else (
            "portable" if name in {"debugger.png", "cpp-debugger.png", "python-debugger.png"} else "studio")
        require(row["source"] == source, (name, "capture mode"))
    for scale in (125, 150):
        items = (reports / f"scale-{scale}.txt").read_text("utf-8-sig").splitlines()
        sizes = {r["file"]: (int(r["width"]), int(r["height"])) for r in rows
                 if r["source"] == f"scale-{scale}"}
        ratio = scale / 100
        require(items[0] == f"Requested Windows Glass scale = {ratio}   JavaFX Screen output scale = {ratio}"
                and items[-1].startswith(f"PASS   {len(sizes)} scenes") and len(sizes) == 18, scale)
        for line in items[1:-1]:
            scene = re.match(r"([\w-]+)   target (\d+)x(\d+)   logical (\d+)x(\d+)", line)
            require(scene, (scale, line))
            width, height = sizes.pop(f"scale-{scale}-{scene[1]}.png")
            tx, ty, x, y = map(int, scene.groups()[1:])
            require(abs(tx / ratio - x - 16) < 1 and abs(ty / ratio - y - 85) < 1 and
                    abs(x * ratio - width) <= 1 and abs(y * ratio - height) <= 1, (scale, line))
        require(not sizes, (scale, "missing scene"))
    print(len(rows), "Windows screenshots including both scale settings")


def compare_packages(original, repaired, receipts):
    """Check both release manifests and each archived image record, including build differences."""
    archive = repaired / "portable-comparison.zip"
    require(hashlib.sha256(archive.read_bytes()).hexdigest() == receipts["portable-comparison"], archive)
    with ZipFile(archive) as z:
        require(sorted(z.namelist()) == ["downloads.tsv", "portable-files.tsv"], archive)
        downloads = list(csv.DictReader(z.read("downloads.tsv").decode("utf-8").splitlines(), delimiter="\t"))
        files = list(csv.DictReader(z.read("portable-files.tsv").decode("utf-8").splitlines(), delimiter="\t"))
    for group, folder in (("original", original), ("rebuilt", repaired)):
        package = table(folder / "package.tsv", "file")
        expected = {r["file"]: (r["bytes"], r["sha256"]) for r in package[:-1]}
        actual = {r["file"]: (r[group + "_bytes"], r[group + "_sha256"]) for r in downloads}
        require(len(downloads) == len(actual) == 4 and actual == expected, (group, "download comparison"))
    exercises = "AlgoStudio-Exercises.zip"
    for row in downloads:
        same = row["original_sha256"] == row["rebuilt_sha256"]
        require(row["comparison"] == ("identical" if same else "rebuilt"), row["file"])
        require(same == (row["file"] == exercises), ("unexpected download delta", row["file"]))
    names = {r["file"] for r in files}
    require(len(names) == len(files) and len(names) == len({p.casefold() for p in names}), "duplicate image file")
    require({"AlgoStudio.exe", "app/AlgoStudio.cfg", "app/algo-desktop-1.3.0.jar", "app/algo-library-1.3.0.jar",
             "cpp/algostudio-lessons.exe", "cpp/bin/gdb.exe", "cpp/bin/python.exe", "cpp/bin/g++.exe",
             "runtime/bin/java.exe", "runtime/lib/modules", "KNOWN_ISSUES.md"} <= names, "runtime inventory")
    guide = {"KNOWN_ISSUES.md", "docs/screenshots/codetop-339.png", "docs/screenshots/codetop-500.png",
             "docs/screenshots/python-question.png"}
    for r in files:
        name, result = r["file"], r["comparison"]
        a, b = r["original_sha256"], r["rebuilt_sha256"]
        require(digest(a) and digest(b) and int(r["original_bytes"]) >= 0 and int(r["rebuilt_bytes"]) >= 0, name)
        if a == b:
            require(result == "identical" and r["original_bytes"] == r["rebuilt_bytes"], name)
        else:
            require((name in guide and result == "guide") or
                    (name in {"cpp/algostudio-lessons.exe", "AlgoStudio.exe"} and result == "pe-build-metadata"
                     and r["original_bytes"] == r["rebuilt_bytes"]) or
                    (name.startswith("app/") and name.endswith(".jar") and result == "jar-entries-identical"), name)
    print(len(files), "portable files cross-checked with the rebuilt installer")


def rebuilt_package(reports, folder, ranks, lessons):
    """Use the installer from a separate rebuild after verifying the two images."""
    candidate = folder / "installer"
    headless = {r["run"]: r for r in table(reports / "portable/github.tsv", "run")}
    run, commit, package, receipts = build(candidate, headless)
    old, = table(folder / "exercise-manifest.tsv")
    new, = table(candidate / "exercise-manifest.tsv")
    require(old["run"] != run and new["run"] == run and {**old, "run": run} == new,
            "exercise export after rebuilding")
    require(table(candidate / "tests.tsv", "module", "suite") == table(folder / "tests.tsv", "module", "suite"),
            "application test totals after rebuilding")
    require((candidate / "renderer-audit.txt").read_text("utf-8-sig") ==
            (folder / "renderer-audit.txt").read_text("utf-8-sig"), "renderer after rebuilding")
    original = {r["file"]: r for r in table(folder / "screens.tsv", "file")}
    rebuilt = {r["file"]: r for r in table(candidate / "screens.tsv", "file")}
    require(original.keys() == rebuilt.keys(), "rebuilt screenshot coverage")
    for name, old_screen in original.items():
        fresh = rebuilt[name]
        require(digest(fresh["sha256"]) and {**old_screen, "sha256": fresh["sha256"]} == fresh,
                (name, "rebuilt screenshot size or source"))
        if name.startswith("codetop-") or fresh["source"] == "portable":
            require(fresh == old_screen, (name, "ranked or debugger snapshot changed"))
    compare_packages(folder, candidate, receipts)
    application_log(candidate / "portable-image-check.txt", ranks, lessons)
    installer_evidence(reports, run, package)
    proof, = table(reports / "installer-evidence.tsv")
    if proof["run"] == run:
        require(proof["commit"] == commit and proof["sha256"] == receipts["handoff-installer"],
                "installer test artifact")
        receipt, = [r for r in table(candidate / "artifacts.tsv", "artifact") if r["artifact"] == proof["artifact"]]
        require(all(receipt[k] == proof[k] for k in receipt), "installer receipt")
    installed(reports, package, ranks, lessons)
    versions = {p.read_text("utf-8-sig").splitlines()[0] for p in
                (folder / "portable-image-check.txt", candidate / "portable-image-check.txt",
                 reports / "installed-image-check.txt")}
    require(len(versions) == 1, "Java runtime version")


def verify(reports, resources, samples, lessons):
    ranks = {r[1]: int(r[0]) for r in
             (line.split("\t") for line in (resources / "solutions.tsv").read_text("utf-8").splitlines())}
    merged, builds = expansion(reports, ranks, samples, lessons)
    limit = max(ranks.values())
    require(max(builds) == limit and merged.keys() == lessons.keys() and
            merged == {r["lesson"]: r for r in table(reports / "exercises.tsv", "lesson")}, "exercise merge")
    folder = reports / "windows" / str(limit)
    run, commit, package, receipts = builds[limit]
    for name in ("tests.tsv", "renderer-audit.txt", "profile-upgrade.txt", "sidebar-groups.tsv"):
        a = (folder / name).read_text("utf-8-sig").splitlines()
        b = (reports / name).read_text("utf-8-sig").splitlines()
        require(a == b, (name, "out of date"))
    desktop = table(reports / "desktop-evidence.tsv", "job")
    expected = {"controls", "system-controls", "switches", "system-switches", "live", "listings",
                "study", "rank", "samples-java", "samples-cpp", "samples-python", "viewport", "upgrade"}
    require({r["job"] for r in desktop} == expected, "desktop audit coverage")
    for row in desktop:
        require((row["run"], row["commit"]) == (run, commit) and
                row["artifact_sha256"] == receipts["handoff-" + row["job"]], row["job"])
    require("handoff-teaching" in receipts, "teaching audit")
    selected = (resources.parents[3] / "tools/native-audit/teaching.txt").read_text("ascii").splitlines()
    require(len(selected) == len(set(selected)) and set(selected) <= ranks.keys(), "teaching IDs")
    native(folder, run, set(selected), samples)
    screenshots(folder, reports)
    laboratory(folder, reports, resources, run, commit, receipts)
    application_log(folder / "portable-image-check.txt", ranks, lessons)
    rebuilt_package(reports, folder, ranks, lessons)
    print(len(builds), "Windows expansion builds and one installer rebuild,", len(merged), "exercises, final package, laboratory and upgrade records")
