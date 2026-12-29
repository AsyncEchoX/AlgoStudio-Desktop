"""Compare original, repeated and wrap-confirmation JavaFX reports without starting the app."""
import argparse
import csv
import math
from pathlib import Path


HEADER = ("language lesson theme logical_size speed pulses visible_events wrapped line_jumps_gt3 "
          "same_line extra_layout_pulses duration_ms median_pulse_gap_ms p95_pulse_gap_ms "
          "max_pulse_gap_ms gaps_gt50_ms seeks status").split()
IDENTICAL = "theme logical_size speed visible_events line_jumps_gt3 same_line extra_layout_pulses seeks status".split()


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
        require(key not in result and key[1] and key[0] in ("Java", "C++", "Python"), key)
        require(row["status"] == "PASS" and float(row["speed"]) == 8 and int(row["seeks"]) == 9
                and int(row["extra_layout_pulses"]) == 0, (key, "incomplete playback"))
        require(row["theme"] in ("黑色", "白色", "米色") and
                row["logical_size"] in ("1366x768", "1076x529", "1440x900", "894x427"), (key, "layout"))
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
