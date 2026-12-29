"""Compare original, repeated and wrap-confirmation JavaFX reports without starting the app."""
import argparse
import csv
import math
from pathlib import Path


HEADER = ("language lesson theme logical_size speed pulses visible_events wrapped line_jumps_gt3 "
          "same_line extra_layout_pulses duration_ms median_pulse_gap_ms p95_pulse_gap_ms "
          "max_pulse_gap_ms gaps_gt50_ms seeks status").split()
IDENTICAL = "theme logical_size speed visible_events line_jumps_gt3 same_line extra_layout_pulses seeks status".split()
LANGUAGE_NAMES = {"java": "Java", "cpp": "C++", "python": "Python"}
SCREENS = ("1366x768", "1076x529", "1440x900", "894x427")
THEMES = ("黑色", "白色", "米色")


def require(valid, detail):
    if not valid:
        raise ValueError(detail)


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as data:
        reader = csv.DictReader(data, delimiter="\t")
        require(reader.fieldnames == HEADER, f"{path} header")
        return index(reader)


def index(rows):
    result = {}
    for row in rows:
        key = row["language"], row["lesson"]
        require(None not in row and None not in row.values(), (key, "incomplete row"))
        require(key not in result and key[1] and key[0] in LANGUAGE_NAMES.values(), key)
        require(row["status"] == "PASS" and float(row["speed"]) == 8 and int(row["seeks"]) == 9
                and int(row["extra_layout_pulses"]) == 0, (key, "incomplete playback"))
        require(row["theme"] in THEMES and row["logical_size"] in SCREENS, (key, "layout"))
        n, pulses = int(row["visible_events"]), int(row["pulses"])
        require(0 < n <= pulses and 0 <= int(row["wrapped"]) <= n, (key, "visibility"))
        same, jumps = int(row["same_line"]), int(row["line_jumps_gt3"])
        require(min(same, jumps) >= 0 and same + jumps < n, (key, "line transitions"))
        slow = int(row["gaps_gt50_ms"])
        median, p95, peak = (float(row[f"{k}_pulse_gap_ms"]) for k in ("median", "p95", "max"))
        duration = float(row["duration_ms"])
        require(math.isfinite(duration) and 0 <= median <= p95 <= peak <= duration and duration > 0
                and 0 <= slow < pulses, (key, "pulse timing"))
        # Durations are printed to tenths of a millisecond. Exactly 50.0 may round either way.
        require(peak >= 50 if slow else peak <= 50, (key, "gap count"))
        result[key] = row
    return result


def verify(primary, repeated, confirmed, historical):
    require(primary, "empty primary playback")
    pending = {key for key, row in primary.items() if int(row["gaps_gt50_ms"]) > 0}
    require(pending == repeated.keys(), ("incorrect repeat coverage", sorted(pending ^ repeated.keys())[:4]))
    drift = {key for key in pending if primary[key]["wrapped"] != repeated[key]["wrapped"]}
    require(historical or not drift, ("same-session wrap difference", sorted(drift)[:4]))
    require(drift == confirmed.keys(), ("wrap confirmations", sorted(drift ^ confirmed.keys())[:4]))
    for key in pending:
        for label, rows in (("repeat", repeated), ("wrap verification", confirmed)):
            if key not in rows:
                continue
            for column in IDENTICAL:
                require(primary[key][column] == rows[key][column], (key, label, column))
            require(rows[key]["wrapped"] == repeated[key]["wrapped"], (key, "unstable wrapping"))
    return len(pending), len(drift)


def table(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        rows = list(reader)
    require(rows and len(set(reader.fieldnames)) == len(reader.fieldnames) and
            all(None not in r and None not in r.values() for r in rows), ("incomplete table", path))
    return rows


def layout(lessons, records):
    require(list(records) == [(lang, lesson) for lang in LANGUAGE_NAMES.values() for lesson in lessons], "playback order")
    for i, lang in enumerate(LANGUAGE_NAMES.values()):
        for slot, lesson in enumerate(lessons):
            row = records[lang, lesson]
            require(row["logical_size"] == SCREENS[(slot + i) % len(SCREENS)] and
                    row["theme"] == THEMES[(slot + i) % len(THEMES)], ("playback layout", lang, lesson))


def full_sessions(reports, final, ranks, current, others, repeat):
    """Check each of the eight ranked groups per language and the separate standalone run."""
    maximum = max(ranks.values())
    groups = {"extra": ((0, 0), others)}
    for code, label in LANGUAGE_NAMES.items():
        for k in range(1, 9):
            first, last = 1 + (k - 1) * maximum // 8, k * maximum // 8
            rows = {(label, m): current[label, m] for m, rank in ranks.items() if first <= rank <= last}
            groups[f"play-{code}-{k}"] = ((first, last), rows)
    receipts = table(final / "artifacts.tsv")
    identity = {(r["run"], r["commit"], r["artifact"], r["sha256"]) for r in receipts}
    require(len(identity) == len(receipts), "duplicate artifact receipt")
    sessions = table(reports / "playback-sessions.tsv")
    for item in sessions:
        mode = item["job"]
        require(mode in groups and item["status"] == "PASS", ("unexpected playback session", mode))
        (first, last), rows = groups.pop(mode)
        retried = [repeat[key] for key in rows if key in repeat]
        metrics = [first, last, len(rows), sum(int(r["visible_events"]) for r in rows.values()),
                   9 * len(rows), len(retried), sum(int(r["gaps_gt50_ms"]) > 0 for r in retried)]
        names = ("first", "last", "originals", "events", "seeks", "repeated", "remaining")
        require(metrics == [int(item[key]) for key in names], ("playback totals", mode))
        require(item["pipeline"] == "com.sun.prism.sw.SWPipeline", ("unexpected playback renderer", mode))
        require((item["run"], item["commit"], "handoff-" + mode, item["artifact_sha256"]) in identity,
                ("playback provenance", mode))
    require(not groups, ("missing playback groups", sorted(groups)))

    return {r["run"] for r in sessions}


def isolated_replay(reports, final, primary, repeat, package_runs):
    # Keep the measurements from the third, isolated session distinct from the
    # initial observation and the immediate retry. Both repeats use the same first-pass rows.
    isolated = read(final / "isolated-playback.tsv")
    checks = read(final / "isolated-wrap.tsv")
    n, changed = verify(primary, isolated, checks, True)
    require(list(isolated) == list(repeat), "isolated repeat order")
    receipt, = table(final / "isolated-run.tsv")
    source, = [r for r in table(reports / "portable/github.tsv") if r["run"] == receipt["run"]]
    require(receipt["commit"] == source["commit"] and
            receipt["artifact"] == "handoff-history-final" and receipt["pipeline"] == "com.sun.prism.sw.SWPipeline"
            and receipt["id"].isdecimal() and receipt["job"].isdecimal() and int(receipt["bytes"]) > 0
            and len(receipt["sha256"]) == 64 and all(c in "0123456789abcdef" for c in receipt["sha256"]),
            "isolated playback receipt")
    require({receipt["package_run"]} == package_runs, "isolated playback package")
    remaining = sum(int(r["gaps_gt50_ms"]) > 0 for r in isolated.values())
    require([n, changed, remaining] == [int(receipt[k]) for k in ("repeated", "wrap_checks", "remaining")],
            "isolated playback counts")
    print(n, "isolated repeats,", remaining, "with a callback gap above 50 ms")

    return isolated


def additional_trials(reports, filename, selected):
    """Compare three Linux processes with the selected Windows measurements."""
    observed = {(str(i), phase): [] for i in range(1, 4) for phase in ("initial", "immediate")}
    for row in table(reports / "portable" / filename):
        group = row.pop("session"), row.pop("phase")
        require(group in observed and list(row) == HEADER, (filename, "fields", group))
        observed[group].append(row)
    for i in ("1", "2", "3"):
        trials = index(observed[i, "initial"])
        verify(trials, index(observed[i, "immediate"]), {}, False)
        require(list(trials) == list(selected), (filename, "playback order", i))
        for key, row in trials.items():
            require(all(row[k] == selected[key][k] for k in IDENTICAL), (filename, i, key))


def earlier_standalone(windows, ranks, primary):
    # Some standalone lessons later became ranked methods. Preserve the former settings
    # independently, including any extra controls from the original 520-rank build.
    old = windows / "520"
    old_primary = read(old / "other-playback.tsv")
    original_extras = {r["lesson"] for r in table(old / "exercises.tsv")} - {k for k, n in ranks.items() if n <= 520}
    layout(sorted(original_extras, key=lambda lesson: lesson + ".algo"), old_primary)
    for key, row in old_primary.items():
        # Reclassification may change theme and screen size, but leaves the first example intact.
        for field in ("visible_events", "line_jumps_gt3", "same_line", "seeks"):
            require(row[field] == primary[key][field], ("former standalone lesson", key, field))
    old_retries = read(old / "repeated-other.tsv")
    old_confirm = read(old / "confirmed-other.tsv")
    verify(old_primary, old_retries, old_confirm, True)
    return old_primary, old_retries, old_confirm


def incremental_sessions(windows, batches, retries, drift, standalone):
    # Use the run as part of the job key. Several stages use the same job names.
    old_primary, old_retries, old_confirm = standalone
    sessions = table(windows / "incremental/playback-sessions.tsv")
    expected_sessions = {}
    for (limit, mode), keys in batches.items():
        entries = table(windows / str(limit) / "artifacts.tsv")
        receipt, = (r for r in entries if r["artifact"] == "handoff-" + mode)
        retried = [retries[k] for k in keys if k in retries]
        historical = mode == "prior-gaps" or mode.startswith("recheck-")
        before, confirmed = len(keys), len(keys & drift.keys())
        if mode == "prior-gaps":
            before += len(old_primary)
            confirmed += len(old_confirm)
            retried.extend(old_retries.values())
        count = sum(int(r["gaps_gt50_ms"]) > 0 for r in retried)
        key = receipt["run"], mode
        require(key not in expected_sessions, ("duplicate incremental session", key))
        expected_sessions[key] = (receipt["commit"], receipt["sha256"],
                                  "historical" if historical else "immediate", before, len(retried), confirmed, count)
    for row in sessions:
        key = row["run"], row["job"]
        totals = tuple(int(row[k]) for k in ("originals", "repeated", "confirmed", "remaining"))
        require(key in expected_sessions and row["status"] == "PASS" and
                (row["commit"], row["artifact_sha256"], row["type"], *totals) == expected_sessions.pop(key),
                ("incremental session", key))
    require(not expected_sessions, ("missing incremental sessions", sorted(expected_sessions)))
    for limit in {limit for limit, mode in batches if mode in LANGUAGE_NAMES}:
        keys = set().union(*(batches[limit, code] for code in LANGUAGE_NAMES))
        subset = {k: retries[k] for k in keys if k in retries}
        path = windows / str(limit) / "repeated-playback.tsv"
        require(subset == (read(path) if path.exists() else {}), (limit, "incremental repeat rows"))


def incremental_replays(reports, ranks, current, others, repeat):
    windows = reports / "windows"
    maximum = max(ranks.values())
    primary = current | others
    # Reconstruct the earlier catalogue from the frozen handoff plus disjoint increments.
    original = read(reports / "handoff/playback.tsv")
    legacy = dict(original)
    early = set(legacy)
    batches = {(maximum, "recheck-" + code): set() for code in LANGUAGE_NAMES}
    previous = 0
    for limit in sorted(int(p.name) for p in windows.iterdir()
                        if p.name.isdecimal() and (p / "java-playback.tsv").is_file()):
        for code, lang in LANGUAGE_NAMES.items():
            rows = read(windows / str(limit) / (code + "-playback.tsv"))
            expected = {(lang, m) for m, n in ranks.items() if previous < n <= limit} - original.keys()
            require(expected == rows.keys() and rows.keys().isdisjoint(legacy), (limit, code, "coverage"))
            legacy.update(rows)
            # Early runs predate the fixed split ratio, so changed wrapping needs a second pass.
            if limit <= 780:
                early.update(rows)
                batches[maximum, "recheck-" + code].update(rows)
            else:
                batches[limit, code] = set(rows)
        previous = limit
    require(legacy.keys() == current.keys(), "incremental playback coverage")
    for key, old in legacy.items():
        for field in IDENTICAL:
            require(old[field] == current[key][field], ("incremental replay mismatch", key, field))
        if key not in early:
            require(old["wrapped"] == current[key]["wrapped"], ("incremental wrap count", key))
    history = windows / "incremental"
    drift = read(history / "wrap-verification.tsv")
    retries = read(history / "repeated-playback.tsv")
    n, changes = verify(legacy | others, retries, drift, True)
    require(drift.keys() <= early, "changed wrap count within an immediate repeat")
    for key, row in retries.items():
        require(row["wrapped"] == primary[key]["wrapped"], ("wrap count after restoring the split", key))
    require({k: r for k, r in retries.items() if k in others} ==
            {k: r for k, r in repeat.items() if k in others}, "standalone immediate repeats")

    batches[maximum, "extra"] = set(others)
    batches[maximum, "prior-gaps"] = set(original)
    standalone = earlier_standalone(windows, ranks, primary)
    incremental_sessions(windows, batches, retries, drift, standalone)
    print(n, "incremental repeats,", changes, "wrap confirmations,", len(standalone[1]), "former standalone repeats")


def teaching_replays(resources, final, current):
    teaching = read(final / "teaching-playback.tsv")
    ids = (resources.parents[3] / "tools/native-audit/teaching.txt").read_text("ascii").splitlines()
    require(teaching.keys() == {(lang, lesson) for lesson in ids for lang in LANGUAGE_NAMES.values()}, "teaching coverage")
    verify(teaching, read(final / "teaching-repeat.tsv"), {}, False)
    for key, row in teaching.items():
        for field in (*IDENTICAL, "wrapped"):
            require(current[key][field] == row[field], ("teaching recheck", key, field))
    return len(teaching)


def verify_archive(reports, resources):
    """Verify replays from the final application separately from earlier incremental runs."""
    solutions = (resources / "solutions.tsv").read_text("utf-8").splitlines()
    ranks = {lesson: int(rank) for rank, lesson, _ in (line.split("\t") for line in solutions)}
    require(len(ranks) == len(solutions), "duplicate ranked lesson")
    final = reports / "windows" / str(max(ranks.values()))
    current = read(reports / "codetop-playback.tsv")
    others = read(reports / "other-playback.tsv")
    require(current.keys().isdisjoint(others), "standalone and ranked replays overlap")
    primary = current | others
    repeat = read(reports / "repeated-playback.tsv")
    repeated, _ = verify(primary, repeat, {}, False)

    # The final application must cover the entire catalogue with stable window settings.
    # Running the same lesson in an incremental job never counts toward this total.
    # Standalone lessons follow the generated Java catalog (sorted by the full .algo
    # filename), so prefix-grid.algo comes before prefix.algo.
    extra = [line.split("\t", 1)[0] for line in (resources / "codetop-extra.tsv").read_text("utf-8").splitlines()]
    extra.sort(key=lambda lesson: lesson + ".algo")

    layout(ranks, current)
    layout(extra, others)
    require(list(repeat) == [k for k in primary if k in repeat], "immediate repeat order")
    package_runs = full_sessions(reports, final, ranks, current, others, repeat)
    isolated = isolated_replay(reports, final, primary, repeat, package_runs)
    neighboring = {k: r for k, r in current.items() if k[0] == "Java" and 642 <= ranks[k[1]] <= 644}
    additional_trials(reports, "queue-643.tsv", neighboring)
    extra_gaps = {k: r for k, r in isolated.items() if int(r["gaps_gt50_ms"])}
    additional_trials(reports, "isolated-five.tsv", extra_gaps)

    incremental_replays(reports, ranks, current, others, repeat)
    teaching = teaching_replays(resources, final, current)
    print(len(primary), "final playbacks,", repeated, "immediate repeats,", teaching, "teaching checks")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original", type=Path)
    parser.add_argument("repeat", type=Path)
    parser.add_argument("--historical", action="store_true")
    parser.add_argument("--confirm", type=Path, help="wrap-verification.tsv from this repeat session")
    args = parser.parse_args()
    count, differences = verify(read(args.original), read(args.repeat),
                                read(args.confirm) if args.confirm else {}, args.historical)
    print(f"PASS: {count} records with gaps above 50 ms repeated, {differences} wrap differences confirmed")


if __name__ == "__main__":
    main()
