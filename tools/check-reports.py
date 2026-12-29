"""Cross-check the offline highlighter evidence using Python 3.11+ and no dependencies.

This replays *records* only. It does not execute the app, lesson sources or the
debuggers. Use tools/continuity.ps1 and tools/native-audit to make fresh records.
"""
import argparse
import hashlib
import csv
import io
import itertools
import re
import runpy
import zipfile
from collections import Counter
from pathlib import Path
from urllib.parse import quote

PROJECT = Path(__file__).resolve().parents[1]
REPORTS = PROJECT / "docs/reports"
RESOURCES = PROJECT / "algo-library/src/main/resources"
LANGUAGES = ("Java", "C++", "Python")
TRACES = ("java", "cpp", "python")
LINES = ("java-lines", "native-lines", "python-lines")
HITS = ("jdi_hits", "gdb_hits", "cpython_hits")


def require(condition, context):
    if not condition:
        raise ValueError(f"Inconsistent records: {context}")


def key(row):
    return row["lesson"], int(row["sample"])


def report(name):
    with (REPORTS / f"{name}.tsv").open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            require(row.get("status", "PASS") == "PASS", (name, row.get("lesson")))
            yield row


def raw(z, name):
    with z.open(name + ".tsv") as data, io.TextIOWrapper(data, encoding="utf-8", newline="") as f:
        yield from csv.DictReader(f, delimiter="\t")


def load_steps(z):
    samples = {}
    for item, records in itertools.groupby(raw(z, "expected"), key):
        require(item not in samples, item)
        rows = list(records)
        require(rows[0]["op"] == "START" and rows[-1]["op"] == "OUTPUT", item)
        require(all(i == int(row["step"]) for i, row in enumerate(rows, 1)), item)
        lines = tuple([int(row[f"{lang}_line"]) for row in rows] for lang in TRACES)
        require(all(min(stream) > 0 for stream in lines), item)
        samples[item] = lines
    require(samples, "empty trace")
    return samples


def execution(z, samples, language, supplemental=False, replaced=()):
    # Several consecutive explanatory events can describe the same source line.
    # Each new run must match a later real stop, even when revisiting a line.
    total = [0, 0, 0]
    observed = set()
    rows = raw(z, TRACES[language] + "-summary") if supplemental else report(LINES[language])
    summary = {}
    for r in rows:
        require(key(r) not in summary, ("duplicate line summary", key(r)))
        summary[key(r)] = r
    require(summary.keys() == samples.keys(), LINES[language])
    for item, records in itertools.groupby(raw(z, TRACES[language]), key):
        require(item in samples and item not in observed, item)
        observed.add(item)
        lines = samples[item][language]
        groups = [n for n, _ in itertools.groupby(lines)]
        target = hits = 0
        for record in records:
            hits += 1
            if target < len(groups) and groups[target] == int(record["source_line"]):
                target += 1
        require(target == len(groups), (LANGUAGES[language], item, target))
        row = summary[item]
        require(not row["exceptions"], item)
        for name, result in (("events", len(lines)), ("highlighted_lines", len(set(lines))),
                             ("observed_lines", len(set(lines))), ("line_groups", len(groups)),
                             ("ordered_matches", target), (HITS[language], hits)):
            require(int(row[name]) == result, (item, name))
        if item[0] in replaced:
            continue  # Validate the original records but count only the replacement.
        total[0] += len(lines)
        total[1] += target
        total[2] += hits
    require(observed == samples.keys(), TRACES[language])
    return total


def changed_sources(records, expected):
    seen, changed = set(), set()
    for row in records:
        lesson = row["lesson"]
        require(lesson not in seen and lesson.isascii() and lesson.replace("-", "").isalnum(),
                ("source id", lesson))
        seen.add(lesson)
        for lang, folder, ext in zip(TRACES, ("lessons", "cpp", "python"), ("algo", "cpp", "py")):
            source = (RESOURCES / folder / f"{lesson}.{ext}").read_text("utf8")
            if hashlib.sha256(source.encode()).hexdigest() != row[lang]:
                changed.add(lesson)
    require(seen == expected, ("source set", sorted(seen ^ expected)[:5]))
    return changed


def retests():
    return sorted((REPORTS / "upgrade/native").glob("*.zip"))


def check_native():
    samples = {}
    totals = [[0] * 3 for _ in LANGUAGES]
    refresh = retests()
    replaced = set()
    pending = set()
    paths = [REPORTS / "native-events.zip", *sorted((REPORTS / "expansion").glob("*.zip")), *refresh]
    for i, path in enumerate(paths):
        with zipfile.ZipFile(path) as z:
            current = load_steps(z)
            ids = {lesson for lesson, _ in current}
            if i == 0:
                replaced = changed_sources(report("handoff/native-sources"), ids)
                pending = replaced.copy()
            else:
                changed = changed_sources(raw(z, "sources"), ids)
                require(not changed, (path, "source changed", sorted(changed)[:5]))
            if path in refresh:
                require(ids and ids <= pending, (path, "unexpected or duplicate retest", sorted(ids - pending)))
                original = {key: lines for key, lines in samples.items() if key[0] in ids}
                require(current == original, (path, "teaching sequence changed"))
                pending.difference_update(ids)
            else:
                require(samples.keys().isdisjoint(current), (path, "duplicate native sample"))
            for language in range(len(LANGUAGES)):
                added = execution(z, current, language, supplemental=bool(i), replaced=() if i else replaced)
                totals[language] = [a + b for a, b in zip(totals[language], added)]
            samples.update(current)
    require(not pending, ("changed handoff source needs a fresh debugger run", sorted(pending)[:5]))
    required = set()
    for file in (RESOURCES / "lessons").glob("*.algo"):
        count = sum(line.startswith("case=") for line in file.read_text("utf8").splitlines())
        required.update((file.stem, k) for k in range(1, count + 1))
    require(required == samples.keys(), ("native sample coverage", sorted(required ^ samples.keys())[:10]))
    for name, (steps, groups, hits) in zip(LANGUAGES, totals):
        print(name, len(samples), "cases,", steps, "steps,", groups, "ordered groups,", hits, "hits")
    return samples


def step_view(samples):
    """Check the actual highlighted lines and the shared variable panel for every language."""
    checked = set()
    panels = {}
    for row in report("sample-steps"):
        item = key(row)
        name = row["language"]
        lines = samples[item][LANGUAGES.index(name)]
        require((item, name) not in checked, (item, name))
        require(lines == list(map(int, row["lines"].split(","))), (item, name, "highlight"))
        require(int(row["steps"]) == len(lines) and int(row["reopened_step"]) == len(lines)//2+1, item)
        # Each nonempty frame has at least one row. Badges occur only when a visible
        # variable differs from its value in the preceding frame. Python's None label
        # changes the text of a void return, but not the layout or the number of rows.
        counts = tuple(int(row[k]) for k in ("variables", "changes", "empty_frames"))
        cells, changed, empty = counts
        require(0 <= empty <= len(lines) and cells >= len(lines) - empty
                and 0 <= changed <= cells and (empty < len(lines) or cells == 0),
                (item, name, "variable panel totals"))
        require(panels.setdefault(item, counts) == counts, (item, name, "variable panel mismatch"))
        checked.add((item, name))
    require(len(checked) == len(samples)*3, "sample-steps coverage")
    print(len(checked), "complete UI samples,", sum(t[0] for t in panels.values()), "variable rows per language")


def compare_desktop_steps(limit):
    """Match logical UI observations across hosts, regardless of execution order or line endings."""
    target = f"portable/sample-steps-{limit}"
    totals = list(report(target))
    require([row["language"] for row in totals] == list(LANGUAGES), "Linux sample summaries")
    observed = {}
    for row in report("sample-steps"):
        identity = row["language"], key(row)
        require(identity not in observed, ("duplicate Windows sample", identity))
        observed[identity] = row
    with zipfile.ZipFile(REPORTS / (target + ".zip")) as z:
        require(sorted(z.namelist()) == sorted(name + ".tsv" for name in TRACES), target)
        for name, summary in zip(TRACES, totals, strict=True):
            language = summary["language"]
            data = z.read(name + ".tsv")
            require(hashlib.sha256(data).hexdigest() == summary["sha256"], (target, language))
            counts, lessons = Counter(), set()
            for row in csv.DictReader(io.StringIO(data.decode("utf-8-sig")), delimiter="\t"):
                identity = language, key(row)
                require(row["language"] == language and row["status"] == "PASS" and
                        observed.pop(identity, None) == row, ("Windows/Linux sample", identity))
                require(int(row["reopened_step"]) == int(row["steps"])//2 + 1, (identity, "reopen"))
                lessons.add(row["lesson"])
                counts["samples"] += 1
                for field in ("steps", "variables", "changes", "empty_frames"):
                    counts[field] += int(row[field])
            counts["lessons"] = len(lessons)
            counts["reopened"] = counts["samples"]
            require(counts["samples"] and all(int(summary[k]) == v for k, v in counts.items()),
                    (target, language, "totals"))
    require(not observed, ("missing Linux samples", len(observed)))
    print(sum(int(r["samples"]) for r in totals), "Windows/Linux UI records match")


def replay(samples, ranked, all_ids):
    for name, ids in (("codetop-playback", ranked), ("other-playback", all_ids - ranked)):
        checked = set()
        events = 0
        for row in report(name):
            course, lang = row["lesson"], row["language"]
            require(course in ids and (course, lang) not in checked, (course, lang))
            lines = samples[course, 1][LANGUAGES.index(lang)]
            changes = [abs(x - y) for x, y in itertools.pairwise(lines)]
            require(int(row["visible_events"]) == len(lines), (course, lang, "steps"))
            require(int(row["same_line"]) == changes.count(0), (course, lang, "repeated line"))
            require(int(row["line_jumps_gt3"]) == sum(d > 3 for d in changes), (course, lang, "jumps"))
            require(int(row["extra_layout_pulses"]) == 0 and int(row["seeks"]) == 9, (course, lang))
            checked.add((course, lang))
            events += len(lines)
        require(len(checked) == len(ids)*3, name)
        print(name, len(checked), "playbacks,", events, "steps")


def rank_ui():
    parts = dict(row.split("=", 1) for row in
                 (PROJECT / "tools/installer/catalog.properties").read_text("ascii").splitlines())["parts"]
    entries = {}
    for part in parts.split(","):
        for line in (RESOURCES / part).read_text("utf-8").splitlines():
            fields = line.split("\t")
            require(fields[0] not in entries, ("duplicate rank", fields[0]))
            entries[fields[0]] = fields
    extras = {row.split("\t", 1)[0]: row.split("\t") for row in
              (RESOURCES / "codetop-extra.tsv").read_text("utf-8").splitlines()}
    counts = Counter(fields[3] for fields in entries.values())
    sizes = {"165", "235", "340"}
    themes = {"白色", "黑色", "米色"}
    for name, column, values in (("rank-ui", "rank", entries), ("extra-rank-ui", "lesson", extras)):
        remaining = set(itertools.product(values, themes, sizes))
        for row in report(name):
            badge = row[column], row["theme"], row["width"]
            require(badge in remaining, (name, "duplicate or unexpected", badge))
            remaining.remove(badge)
            fields = values[badge[0]]
            require(0 < float(row["badge_width"]) < int(row["width"])
                    and 0 < float(row["right_margin"]) < int(row["width"]), (name, badge))
            if column == "rank":
                require(row["frequency"] == fields[3] and row["preferred_id"] == fields[5]
                        and int(row["matching_rows"]) == counts[fields[3]]
                        and int(row["title_matches"]) >= 1, (name, badge))
            else:
                require([row[c] for c in ("kind", "key", "rank", "frequency")] == fields[1:5], (name, badge))
        require(not remaining, (name, "missing badges", len(remaining)))
    categories = len({fields[7] for fields in entries.values()})
    combinations = {(a, b, mode, text) for a, b in itertools.product(themes, sizes)
                    for mode, text in (("算法分类", ""), ("按最优解分类", ""), ("按最优解分类", "ct"))}
    events = 0
    for row in report("sidebar-groups"):
        item = row["theme"], row["width"], row["mode"], row["query"]
        require(item in combinations, ("sidebar-groups", item))
        combinations.remove(item)
        groups = int(row["groups"])
        require(groups == (17 if row["mode"] == "算法分类" else categories)
                and int(row["events"]) == 8 * groups, ("sidebar-groups", item))
        events += int(row["events"])
    require(not combinations, ("missing sidebar state", combinations))
    print(9 * (len(entries) + len(extras)), "rendered badges,", events, "sidebar actions")


def graphics():
    """Verify the actual initialized Prism pipeline for each desktop recording."""
    combined = ("continuity", "speed-changes", "execution-slides", "rapid-steps", "language-switches")
    expected = set(itertools.product(combined, ("software", "system")))
    expected.update((name, "system") for name in ("live-switches", "listings", "study-speed"))
    observed = {}
    for row in report("graphics"):
        pair = row["report"], row["setting"]
        require(pair in expected and pair not in observed, ("unexpected or duplicate renderer", pair))
        pipeline = row["pipeline"]
        allowed = {"com.sun.prism.sw.SWPipeline"}
        if pair[1] == "system":
            allowed.add("com.sun.prism.d3d.D3DPipeline")
        require(pipeline in allowed, ("renderer", pair, pipeline))
        observed[pair] = pipeline
    require(observed.keys() == expected, ("missing renderer", expected - observed.keys()))
    print("Recorded Prism pipelines", Counter(observed.values()))


def switches(samples, all_ids):
    # The course weaver sorts file names including ".algo", not bare IDs.
    ids = sorted(all_ids, key=lambda lesson: lesson + ".algo")
    order = ("Java", "C++", "Python", "Java", "Python", "C++", "Java")
    rates = (.25, .5, .75, 1., 1.5, 2., 4., 8.)
    for name in ("language-switches", "language-switches-system"):
        actions = 0
        planned = itertools.product(ids, itertools.pairwise(order))
        for slot, (expected, row) in enumerate(zip(planned, report(name), strict=True)):
            course = row["lesson"]
            a, b = row["from"], row["to"]
            position = int(row["step"]) - 1
            require(expected == (course, (a, b)), (name, slot, course, a, b))
            count = len(samples[course, 1][0])
            # Match the actual first, last and interior steps in ContinuityAudit.changeLanguage.
            target = 0 if slot % 13 == 0 else count - 1 if slot % 11 == 0 else (29 * slot + 11) % count
            changes = 3 if slot % 7 == 0 else 1
            require(position == target and int(row["switches"]) == changes and
                    float(row["speed"]) == rates[slot % len(rates)], (name, slot, "switch schedule"))
            for lang, field in ((a, "from_line"), (b, "to_line")):
                lines = samples[course, 1][LANGUAGES.index(lang)]
                require(len(lines) == int(row["total"]) and 0 <= position < len(lines), (name, course, position))
                require(lines[position] == int(row[field]), (name, course, position, field))
            require(row["visible_first_layout"] == "true", (course, a, b))
            actions += changes
        print(name, len(ids)*6, "language transitions,", actions, "menu actions")


def live_and_listings(samples):
    featured = {"binary", "quick", "reverse", "unique", "jump", "jump2",
                "partition", "preorder", "combine", "rob", "daily", "dijkstra"}
    expected = {(id_, a, b) for id_ in featured for a, b in itertools.permutations(LANGUAGES, 2)}
    speeds = Counter()
    for r in report("live-switches"):
        pair = r["lesson"], r["from"], r["to"]
        require(pair in expected, ("duplicate or unexpected live switch", pair))
        expected.remove(pair)
        traces = samples[pair[0], 1]
        step = int(r["step"]) - 1
        before, after = (traces[LANGUAGES.index(lang)] for lang in pair[1:])
        require(0 < step < len(before) - 1 and int(r["next_step"]) == step + 2, (pair, step))
        require(int(r["from_line"]) == before[step] and int(r["to_line"]) == after[step]
                and int(r["next_line"]) == after[step + 1], ("live mapping", pair, step))
        speeds[float(r["speed"])] += 1
    require(not expected and speeds == {s: 9 for s in (.25, .5, .75, 1., 1.5, 2., 4., 8.)},
            ("live coverage", expected, speeds))

    # The listing audit switches layouts before interpolation finishes, then walks
    # both comparison editors forward and back over the same 25 positions.
    planned = [(lang, view, step, view != "seek") for lang in LANGUAGES
               for step in (5, 7, 9, 15, 3, 5) for view in ("seek", "ACM", "Solution")]
    walk = (1, *range(1, 26), *range(25, 0, -1))
    planned.extend((lang, view, step, i == 0) for lang in LANGUAGES
                   for i, step in enumerate(walk) for view in ("bubble", "quick"))
    seen, prior = {}, {}
    for r, event in zip(report("listings"), planned, strict=True):
        lang, view, step, transfer = event
        require((r["language"], r["view"], int(r["step"]), r["transfer"]) ==
                (lang, view, step, str(transfer).lower()), ("listing", event))
        src, dest = int(r["from_line"]), int(r["to_line"])
        require(min(src, dest) > 0, ("no line", event))
        if view in ("seek", "ACM", "Solution"):
            require(dest == samples["binary", 1][LANGUAGES.index(lang)][step - 1], ("binary", event))
            if transfer:
                require(src == dest, ("source layout", event))
        else:
            require(seen.setdefault((lang, view, step), dest) == dest, ("reverse", event))
            require(prior.get(view, src) == src, ("comparison", event))
            prior[view] = dest
    print(speeds.total(), "live switches,", len(planned), "listing changes")


def motion(samples):
    playback_controls(samples)
    study_speed(samples)


def playback_controls(samples):
    # Studio timings are JavaFX callback intervals, not monitor or video frame rates.
    langs = set(LANGUAGES)
    speeds = (.25, .5, .75, 1., 1.5, 2., 4., 8.)
    themes = ("黑色", "白色", "米色")
    sizes = ("1366x768", "1076x529", "1440x900", "894x427")
    # ContinuityAudit plays just the first transitions at each speed.
    topics = ("binary", "jump2", "reverse", "rob", "daily", "quick", "combine", "list-editor")
    transitions = (4, 5, 7, 6, 8, 12, 18, 26)
    rates = (.5, .5, .75, .75, 1., .75, .5, .75, 1.5, .75, .5, .75)
    for suffix in ("", "-system"):
        replayed = set()
        for r in report("continuity" + suffix):
            point = r["language"], float(r["speed"])
            require(point not in replayed, ("duplicate speed", suffix, point))
            replayed.add(point)
            lang, slot = LANGUAGES.index(point[0]), speeds.index(point[1])
            require(r["lesson"] == topics[slot] and r["theme"] == themes[(slot + lang) % len(themes)] and
                    r["logical_size"] == sizes[(slot + lang) % len(sizes)], (suffix, point, "layout"))
            lines = samples[topics[slot], 1][lang][:transitions[slot]+1]
            jumps = [abs(x-y) for x, y in itertools.pairwise(lines)]
            require(int(r["visible_events"]) == len(lines) <= int(r["pulses"]) and
                    int(r["same_line"]) == jumps.count(0) and int(r["line_jumps_gt3"]) == sum(d > 3 for d in jumps)
                    and 0 <= int(r["wrapped"]) <= len(lines), (point, "continuity steps"))
            require(int(r["extra_layout_pulses"]) == 0 and int(r["seeks"]) == 9, r)
        require(replayed == set(itertools.product(langs, speeds)), ("speeds", suffix))
        retargets = set()
        for r in report("rapid-steps" + suffix):
            point = r["language"], r["theme"]
            require(point not in retargets, point)
            retargets.add(point)
            require(float(r["scale"]) == (1.25 if suffix else 1.5) and
                    int(r["font_px"]) == (13, 17, 21)[themes.index(point[1])], (point, "editor scale"))
            require([int(r[k]) for k in ("moves", "copies", "landings")] == [72, 18, 4] and
                    50 <= int(r["retargeted"]) <= 72, (point, "rapid actions"))
            require(0 <= float(r["max_start_offset"]) <= .51, point)
        require(retargets == set(itertools.product(langs, themes)), ("retarget", suffix))
        slides = set()
        for r in report("execution-slides" + suffix):
            speed = float(r["speed"])
            key = r["language"], r["theme"], r["kind"], speed
            require(key not in slides and int(r["intermediate_positions"]) >= 2, key)
            if speed == .75:
                require(r["pixel_check"] == "true", key)
            slides.add(key)
        actions = set(itertools.product(("adjacent", "reverse"), speeds))
        actions.update((k, .75) for k in ("wrap", "unwrap", "forward-page", "back-page", "edge-bottom", "edge-top"))
        require(slides == {(l, t, k, s) for l in langs for t in themes for k, s in actions}, ("slides", suffix))
        changes = Counter()
        for r in report("speed-changes" + suffix):
            lang, i = r["language"], int(r["step"]) - 1
            changes[lang] += 1
            require(i == changes[lang] and i <= len(rates) and float(r["speed"]) == rates[i-1] and
                    r["lesson"] == "path-sum-list", ("rate", lang, i))
            target = 1050 / rates[i-1]
            require(float(r["target_ms"]) == target and target-80 <= float(r["elapsed_ms"]) <= target+450,
                    ("change timing", lang, i))
            require(samples[r["lesson"], 1][LANGUAGES.index(lang)][i] == int(r["line"]), ("rate", lang, i))
        require(changes == {language: len(rates) for language in langs}, changes)


def study_speed(samples):
    study = Counter()
    for r in report("study-speed"):
        k, lang, i = r["lesson"], r["language"], int(r["step"]) - 1
        lines = samples[k, 1][LANGUAGES.index(lang)]
        study[k, lang] += 1
        require(i == study[k, lang] and float(r["speed"]) == .75, (k, lang, i))
        require([int(r["from_line"]), int(r["line"])] == lines[i-1:i+1], (k, lang, i))
        if lines[i] != lines[i-1]:
            require(int(r["intermediate_positions"]) >= 2, (k, lang, i, "slide"))
    require(len(study) == 36 and len({k for k, _ in study}) == 12, "study coverage")
    for (k, lang), count in study.items():
        require(count + 1 == len(samples[k, 1][LANGUAGES.index(lang)]), (k, lang))
    print("Both graphics modes, all speeds, slides, rapid input and", study.total(), "study transitions")


def trace_totals():
    """Keep handoff results separate and accumulate each verified expansion batch once."""
    totals = {}
    refresh = retests()
    replaced = set()
    for path in refresh:
        with zipfile.ZipFile(path) as z:
            replaced.update(row["lesson"] for row in raw(z, "sources"))
    for language, report_name, column in zip(TRACES, LINES, HITS, strict=True):
        hits = Counter()
        seen = set()

        def add(records):
            for r in records:
                item = key(r)
                require(item not in seen and int(r[column]) > 0, (language, item))
                seen.add(item)
                hits[item[0]] += int(r[column])

        add(row for row in report(report_name) if row["lesson"] not in replaced)
        for path in [*sorted((REPORTS / "expansion").glob("*.zip")), *refresh]:
            with zipfile.ZipFile(path) as z:
                add(raw(z, language + "-summary"))
        totals[language] = hits
    return totals


def python_lab(lessons, archive=None):
    """Reject stale and duplicate debug runs even when totals still match."""
    expected = {(lesson, i) for lesson, n in lessons.items() for i in range(1, n + 1)}
    sources = {}
    for r in report("python-lab"):
        lesson, i = r["lesson"], int(r["example"])
        item = lesson, i
        require(item in expected, ("Python lab", item))
        expected.remove(item)
        require(int(r["stops"]) == int(r["events"]) > 0 and int(r["lines"]) > 0
                and int(r["boards"]) > 0, ("Python lab events", item))
        if archive is not None:
            prefix = f"AlgoStudio-Exercises/{lesson}/"
            if lesson not in sources:
                sources[lesson] = hashlib.sha256(archive.read(prefix + "python/acm/main.py")).hexdigest()
            require(sources[lesson] == r["source_sha256"], ("Python lab source", item))
            fields = [archive.read(f"{prefix}cases/{i:02d}.{ext}").replace(b"\r\n", b"\n").removesuffix(b"\n")
                      for ext in ("in", "out")]
            digest = hashlib.sha256(b"\0".join(fields)).hexdigest()
            require(digest == r["example_sha256"], ("Python lab input/output", item))
    require(not expected, ("missing Python lab records", sorted(expected)[:5]))
    print(sum(lessons.values()), "Python lab samples")


def comparison_records(lessons):
    """Derive the expected per-language archive rows from fixtures and both parity runs."""
    fixtures = {}
    source = RESOURCES.parents[1] / "test/resources/cn/algostudio/library/cpp-parity.tsv"
    for line in source.read_text("utf8").splitlines():
        if line and not line.startswith("#"):
            lesson, kind, _ = line.split("\t")
            fixtures.setdefault(lesson, Counter())[kind.lower()] += 1
    require(fixtures.keys() == lessons.keys(), "boundary inputs")
    compared = {}
    for language in ("cpp", "python"):
        rows = list(report(language + "-parity"))
        total = rows.pop()
        require(total["lesson"] == "TOTAL" and total["status"] == "PASS", language)
        by_id = {r["lesson"]: r for r in rows}
        require(len(rows) == len(by_id) and by_id.keys() == lessons.keys(), (language, "coverage"))
        for group in ("boundary", "unicode", "empty", "reject", "sample", "template", "random"):
            require(sum(int(r[group]) for r in rows) == int(total[group]), (language, group))
        for lesson, r in by_id.items():
            require(r["status"] == "PASS", (language, lesson))
            require(int(r["sample"]) == int(r["template"]) == lessons[lesson], (language, lesson))
            require(int(r["random"]) == 112, (language, lesson, "random"))
            for group in ("boundary", "unicode", "empty", "reject"):
                require(int(r[group]) == fixtures[lesson][group], (language, lesson, group))
        compared[language] = by_id
    require(compared["cpp"] == compared["python"], "parity input sets")
    # Both real compiler suites first execute Java, including the rejecting fixtures.
    reports = {}
    for language in TRACES:
        selected = compared["python" if language == "python" else "cpp"]
        reports[language + "-boundaries"] = list(
            {name: selected[lesson][name] for name in ("lesson", "boundary", "unicode", "empty", "reject", "status")}
            for lesson in sorted(lessons))
    added = set()
    ranked = set()
    methods = Counter()
    for row in (RESOURCES / "solutions.tsv").read_text("utf8").splitlines():
        rank, lesson, _ = row.split("\t")
        ranked.add(lesson)
        methods[int(rank)] += 1
        if int(rank) > 500:
            added.add(lesson)
    # A missing, duplicated or mislabelled rank can otherwise hide in the totals.
    references = list(report("oracles"))
    require([int(row["rank"]) for row in references] == sorted(methods), "oracle ranks")
    for row in references:
        rank = int(row["rank"])
        require(row["status"] == "PASS" and int(row["solutions"]) == methods[rank]
                and int(row["inputs"]) > 0 and int(row["inputs"]) * methods[rank] == int(row["executions"]),
                ("independent comparisons", rank))
    for language, inputs in compared.items():
        reports[language + "-parity-delta"] = [inputs[k] for k in sorted(added)]
    reports["python-unranked"] = [compared["python"][k] for k in sorted(lessons.keys() - ranked)]
    return reports


def windows_manifest(archive):
    """Include the top-level README, file sizes and paths in the Windows comparison."""
    audit = runpy.run_path(str(PROJECT / "tools/installer/audit-release.py"))
    manifest = audit["exercise_manifest"](archive).encode("utf-8")
    limit = audit["COUNTS"]["ranks"]
    row, = report(f"windows/{limit}/exercise-manifest")
    require(row["status"] == "PASS" and int(row["files"]) == len(archive.namelist())
            and hashlib.sha256(manifest).hexdigest() == row["manifest_sha256_lf"], "Windows exercise manifest")


def handout_links(archive, lessons):
    """Check offline exercise navigation, including inherited tutorial URLs."""
    groups, peers = {}, {}
    for line in (RESOURCES / "solutions.tsv").read_text("utf-8").splitlines():
        rank, lesson, _ = line.split("\t")
        group = groups.setdefault(rank, [])
        group.append(lesson)
        peers[lesson] = group
    tutorials = {}
    for line in (RESOURCES / "tutorials.tsv").read_text("utf-8").splitlines():
        lesson, _, _, path = line.split("\t")
        tutorials[lesson] = "https://programmercarl.com" + quote(path, safe="/#")
    links = articles = 0
    for lesson, cases in lessons.items():
        page = archive.read(f"AlgoStudio-Exercises/{lesson}/README.md").decode("utf-8")
        actual = re.findall(r"\[[^\]\n]*\]\(([^)\n]+)\)", page)
        require(actual and re.fullmatch(r"https://leetcode\.cn/problems/[0-9a-zA-Z-]+/", actual[0]),
                (lesson, "exercise problem URL"))
        source = (RESOURCES / "lessons" / (lesson + ".algo")).read_text("utf-8")
        slug = re.search(r"^slug=(.+)$", source, re.M)
        if slug:
            require(actual[0] == f"https://leetcode.cn/problems/{slug[1]}/", (lesson, "problem slug"))
        others = peers.get(lesson, [])
        article = tutorials.get(lesson) or (tutorials.get(others[0]) if others else None)
        if article:
            articles += 1
            require(actual[1:2] == [article], (lesson, "tutorial"))
        expected = ["#手算样例"] + [f"../{peer}/README.md" for peer in others]
        expected += ["java/acm/Main.java", "cpp/acm/main.cpp", "python/acm/main.py"]
        expected += [f"cases/{i:02d}.{ext}" for i in range(1, cases + 1) for ext in ("in", "out")]
        require("## 手算样例" in page.splitlines() and actual[2 if article else 1:] == expected,
                (lesson, "exercise handout links"))
        links += len(expected)
    print(links, "offline exercise links,", len(lessons), "problem URLs,", articles, "tutorial references")


def verify_reuse(archive, lessons, changes):
    """Recompute each reused nine-program checkpoint, with its complete input/output set."""
    prefix = "AlgoStudio-Exercises/"
    original = list(report("handoff/exercise-checkpoint"))
    reused = {r["lesson"]: r for r in original}
    require(len(original) == len(reused) == 584 and sum(lessons[k] for k in reused) == 3338,
            "handoff exercise coverage")
    groups = {lesson: [] for lesson in reused}
    for path in archive.namelist():
        if path.startswith(prefix):
            lesson, _, rest = path[len(prefix):].partition("/")
            if lesson in groups and rest and rest != "README.md":
                groups[lesson].append(rest)
    for lesson, paths in groups.items():
        fingerprint = hashlib.sha256()
        for rel in sorted(paths):
            data = archive.read(prefix + lesson + "/" + rel)
            fingerprint.update(rel.encode() + b"\0" + hashlib.sha256(data).digest())
        require(len(paths) == 9 + 2 * lessons[lesson] and int(reused[lesson]["cases"]) == lessons[lesson]
                and reused[lesson]["files_sha256"] == fingerprint.hexdigest(), ("reused exercise", lesson))

    # Reconcile the focused exercise retests with the complete nine-file results.
    results = {r["lesson"]: r for r in report("exercises")}
    modified = {row["file"].split("/")[1] for row in changes}
    rechecked = list(report("upgrade/v120-changed-exercises"))
    require(len(rechecked) == len(modified) and
            {r["lesson"]: r for r in rechecked} == {k: results[k] for k in modified},
            "independent 1.2.0 source retests")

    # Each earlier build must account for every changed source, even when the same
    # course appeared in several exports before it moved into the ranked catalogue.
    stages = {r["last"]: r for r in report("windows/exercise-coverage")}
    newest = max(stages, key=int)
    snapshots = list(report("upgrade/file-compatibility"))
    require(len(snapshots) == len(stages) and {r["source_ranks"] for r in snapshots} == stages.keys(),
            "compatibility snapshots")
    edits = list(report("upgrade/changed-since-handoff"))
    require(len(edits) == len({(r["source_ranks"], r["path"]) for r in edits})
            and all(r["source_ranks"] in stages and r["compared_to"] == newest and r["result"] == "PASS"
                    for r in edits), "migration file list")
    migrations = {"union-find": "1091-1100", "segment-tree": "1151-1160"}
    migrated_at = {k: int(v.split("-")[1]) for k, v in migrations.items()}
    for lesson, batch in migrations.items():
        item, = [r for r in report(f"expansion/{batch}-exercises") if r["lesson"] == lesson]
        require(item == results[lesson], ("post-migration recheck", lesson))
    for summary in snapshots:
        limit = summary["source_ranks"]
        count, samples = (int(stages[limit][k]) for k in ("total_lessons", "total_cases"))
        expected = {r["file"]: r for r in changes
                    if int(limit) < migrated_at.get(r["file"].split("/")[1], 0)}
        current = [r for r in edits if r["source_ranks"] == limit]
        require(expected.keys() == {r["path"] for r in current}, ("migration paths", limit))
        for row in current:
            path, lesson = row["path"], row["lesson"]
            require(lesson == path.split("/")[1] and migrations[lesson] == row["batch"]
                    and int(row["examples"]) == lessons[lesson]
                    and all(row[k] == expected[path][k] for k in ("before_sha256", "after_sha256"))
                    and row["after_sha256"] == hashlib.sha256(archive.read(path)).hexdigest(), (limit, path))
        fields = ("files", "lessons", "sources", "inputs_and_outputs",
                  "checked_lessons", "checked_samples", "changed_programs_or_samples")
        require(summary["compared_to"] == newest and [int(summary[k]) for k in fields]
                == [1 + 10*count + 2*samples, count, 9*count, 2*samples, len(reused), 3338, len(current)],
                ("migration totals", limit))
        # The first build pre-dates the separately archived Windows manifest.
        if int(limit) > min(map(int, stages)):
            manifest, = report(f"windows/{limit}/exercise-manifest")
            require(summary["source_manifest_sha256"] == manifest["manifest_sha256_lf"],
                    ("source manifest", limit))
    print(len(reused), "reused exercises verified,", len(modified), "changed lessons since 1.2.0,",
          len(edits), "migration records across", len(stages), "exports")


def exercise_files(filename, lessons):
    """Match the exported teaching files against the exact bytes covered by the local regression."""
    def sha(data):
        return hashlib.sha256(data).hexdigest()

    with zipfile.ZipFile(REPORTS / "incremental-audit.zip") as history:
        sources = list(raw(history, "sources"))
        records = list(raw(history, "standalone-delta"))
        delta = {r["file"]: r for r in records}
        changes = list(report("upgrade/v120-source-changes"))
        require(len(records) == len(changes) == len(delta)
                and sorted((r["file"], r["before_sha256"], r["after_sha256"]) for r in records)
                == sorted((r["file"], r["before_sha256"], r["after_sha256"]) for r in changes),
                "source changes since 1.2.0")
        expected = comparison_records(lessons)
        names = [name + ".tsv" for name in [*expected, "sources", "standalone-delta"]]
        require(sorted(history.namelist()) == sorted(names), "incremental archive entries")
        for name, rows in expected.items():
            require(list(raw(history, name)) == rows, (name, "stale or incomplete comparison"))
    totals = trace_totals()
    seen, checked_delta = set(), set()
    with zipfile.ZipFile(filename) as z:
        windows_manifest(z)
        handout_links(z, lessons)
        verify_reuse(z, lessons, changes)
        expected = {"AlgoStudio-Exercises/README.md"}
        for r in sources:
            course, lang = r["lesson"], r["language"]
            key = course, lang
            require(key not in seen and r["status"] == "PASS", key)
            seen.add(key)
            require(lessons[course] == int(r["samples"]), key)
            require(totals[lang][course] == int(r["trace_hits"]), key)
            parent = "AlgoStudio-Exercises/" + course + "/"
            expected.add(parent + "README.md")
            require(sha(z.read(parent + "README.md")) == r["handout_sha256"], key)
            ext, entry = {"java": ("java", "Main"), "cpp": ("cpp", "main"), "python": ("py", "main")}[lang]
            parts = ("solution", "acm", "template")
            changed_parts = r["standalone_delta"].split(",") if r["standalone_delta"] else []
            require(changed_parts == [p for p in parts if p in changed_parts], (key, "changed file list"))
            for part in parts:
                base = entry if part == "acm" else "Solution"
                path = f"{parent}{lang}/{part}/{base}.{ext}"
                expected.add(path)
                digest = sha(z.read(path))
                require(digest == r[part + "_sha256"], path)
                if part in changed_parts:
                    changed = delta[path]
                    require(changed["after_sha256"] == digest and changed["before_sha256"] != digest, path)
                    require(int(changed["samples"]) == (lessons[course] if part == "acm" else 0), path)
                    require(changed["status"] == "PASS", path)
                    checked_delta.add(path)
            cases = hashlib.sha256()
            for i in range(1, lessons[course] + 1):
                for ext in ("in", "out"):
                    path = f"cases/{i:02d}.{ext}"
                    expected.add(parent + path)
                    cases.update(path.encode("ascii") + b"\0" + hashlib.sha256(z.read(parent + path)).digest())
            require(cases.hexdigest() == r["cases_sha256"], key)
        require(expected == set(z.namelist()), "exercise file list")
        python_lab(lessons, z)
    require(seen == set(itertools.product(lessons, TRACES)) and checked_delta == delta.keys(), "exercise coverage")
    print(len(seen)*3, "source files,", len(lessons), "handouts, all inputs and outputs,", len(delta), "revised files")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    scope = parser.add_mutually_exclusive_group()
    scope.add_argument("--native-only", action="store_true",
                       help="Only verify archived JDI, GDB and CPython events against teaching steps.")
    scope.add_argument("--exercises", type=Path, help="Also match a specific AlgoStudio-Exercises.zip.")
    args = parser.parse_args()
    samples = check_native()
    if args.native_only:
        print("PASS: archived debugger stops agree with teaching steps in all three languages.")
        return
    lesson_counts = Counter(k for k, _ in samples)
    standalone = list(report("exercises"))
    exercises = {r["lesson"]: int(r["cases"]) for r in standalone}
    require(len(standalone) == len(exercises), "duplicate exercise")
    for row in standalone:
        results = [v for k, v in row.items() if k not in ("lesson", "cases")]
        require(results == ["PASS"]*9, row["lesson"])
    if args.exercises:
        exercise_files(args.exercises, exercises)
    else:
        comparison_records(exercises)
        python_lab(exercises)
    require(lesson_counts == exercises, "exercise cases")
    require(all((k, i) in samples for k, n in exercises.items() for i in range(1, n+1)), "example order")
    table = (RESOURCES / "solutions.tsv").read_text(encoding="utf-8").splitlines()
    ranked = {line.split("\t")[1] for line in table}
    require(len(table) == len(ranked) and ranked <= exercises.keys(), "method list")
    step_view(samples)
    compare_desktop_steps(max(int(line.split("\t", 1)[0]) for line in table))
    replay(samples, ranked, set(exercises))
    runpy.run_path(str(PROJECT / "tools/verify-replays.py"))["verify_archive"](REPORTS, RESOURCES)
    runpy.run_path(str(PROJECT / "tools/windows-reports.py"))["verify"](REPORTS, RESOURCES, samples, exercises)
    rank_ui()
    graphics()
    switches(samples, set(exercises))
    live_and_listings(samples)
    motion(samples)
    viewport = runpy.run_path(str(PROJECT / "tools/viewport-audit/reports.py"))
    viewport["check"](samples)
    viewport["compare_platforms"](samples)
    print("PASS: debugger stops, teaching steps, visible lines, replay and language-switch reports agree.")


if __name__ == "__main__":
    main()

