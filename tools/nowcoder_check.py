"""Recompute interview frequencies from public metadata. No network or private corpus required."""
import argparse
from collections import Counter, defaultdict
from contextlib import closing
from datetime import date
import json
from pathlib import Path
import re
import sqlite3
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
DESKTOP = ROOT / "algo-desktop/src/main/resources"
DATA = DESKTOP / "nowcoder"
DOCS = ROOT / "docs/nowcoder"
FORMS = ("现场编程", "备选编程", "口述解题", "智力推理", "读代码", "设计与实操", "AI 辅助",
         "Java 语法", "并发问答", "SQL 问答", "语言与基础")
PATH = re.compile(r"/(?:feed/main/detail/[a-f0-9]{32}|discuss/[0-9]{5,21})")


def require(condition, location):
    if not condition:
        raise ValueError(f"Interview data check failed at {location}")


def rows(path, columns):
    raw = path.read_text(encoding="utf-8-sig").splitlines()
    require(raw and raw[0].split("\t") == columns.split(), path)
    for i, line in enumerate(raw[1:], 2):
        fields = line.split("\t")
        require(len(fields) == len(columns.split()), (path.name, i))
        require(all(not s.startswith(("=", "@", "-", "+")) for s in fields), (path.name, i))
        yield fields


def load(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def key_count():
    keys = {r.split("\t")[1] for r in (ROOT / "docs/codetop-20261229.tsv").read_text(
        encoding="utf-8-sig").splitlines()[1:]}
    groups, names, page_counts = defaultdict(dict), {}, {}
    for cid, company, page, count, stamp, url in rows(
            DOCS / "company-pages.tsv", "company_id company page rows stamp url"):
        require(url == f"https://codetop.cc/api/questions/?company={cid}&page={page}&ordering=-frequency",
                (company, url))
        require(0 < int(count) <= 20 and (cid, int(page)) not in page_counts, (company, page))
        require(names.setdefault(cid, company) == company and stamp.startswith("2026-12-31T"), cid)
        page_counts[cid, int(page)] = int(count)
    counts = {}
    for cid, company, rank, key, freq in rows(
            DESKTOP / "codetop-companies.tsv", "company_id company rank key frequency"):
        one = groups[cid]
        require(names.setdefault(cid, company) == company and key in keys and key not in one, (company, key))
        require(int(rank) == len(one) + 1 and 0 < int(freq) <= counts.get(cid, int(freq)), (company, rank))
        require(page_counts.get((cid, len(one) // 20 + 1), 0) > len(one) % 20, (company, rank))
        counts[cid] = one[key] = int(freq)
    require(len(set(names.values())) == len(groups) == 22, "companies")
    require(set().union(*groups.values()) == keys and len(keys) == 1160, "company coverage")
    require(sum(map(len, groups.values())) == sum(page_counts.values()) == 5081, "company ranking size")


def check_sql(item):
    """Bind each dataset in a fresh, in-memory database and check content and order."""
    name = item["id"]
    require(len(item["expected"]) == 2 and item["expected"][0] != item["expected"][1], name)
    require(item["sources"] and item["prompt"].strip(), name)
    for i, expected in enumerate(item["expected"]):
        with closing(sqlite3.connect(":memory:")) as db:
            for src in item["sources"]:
                table, data = src["name"], src["input"]
                require(re.fullmatch(r"[a-z][a-z0-9_]*", table), name)
                require(data["ddl"].startswith(f"CREATE TABLE {table} (") and len(data["rows"]) == 2, name)
                db.execute(data["ddl"])
                columns = [col[1] for col in db.execute(f"PRAGMA table_info({table})")]
                require(columns == src["columns"], name)
                params = ",".join("?" for _ in columns)
                db.executemany(f"INSERT INTO {table} VALUES ({params})", data["rows"][i])
            db.execute("PRAGMA query_only=ON")
            cursor = db.execute(item["query"])
            require([d[0] for d in cursor.description] == expected["cols"], (name, i, "headers"))
            require([list(r) for r in cursor] == expected["rows"], (name, i, "rows"))


def java_example(task, ex):
    """Opt-in. Only run reviewed source files from a trusted working tree."""
    with tempfile.TemporaryDirectory(prefix="algostudio-example-") as tmp:
        (Path(tmp) / "Main.java").write_text(ex["code"], encoding="utf-8")
        subprocess.run(["javac", "-J-XX:ActiveProcessorCount=2", "-encoding", "UTF-8",
                        "--release", "21", "Main.java"], cwd=tmp, check=True, timeout=45)
        for ix, pair in enumerate(ex["checks"]):
            result = subprocess.run(["java", "-Xmx196m", "-XX:ActiveProcessorCount=2", "-Dfile.encoding=UTF-8",
                                     "-Dstdout.encoding=UTF-8", "-cp", ".", "Main"], input=pair["input"],
                                    text=True, encoding="utf-8", stdout=subprocess.PIPE, cwd=tmp,
                                    check=True, timeout=20)
            require(result.stdout.strip() == pair["output"].strip(), (task, ex["variant"], ix))


def check_ranking_tables(data, total, written, practical, save=False):
    """Render the two plain-text views from unique report-task pairs."""
    label = {"ALGO": "原有算法", "INTERVIEW": "原有面试", "NEW": "新增讲解", "SEEN": "仅题目记录"}
    for name, source in [("live.tsv", written), ("frequency.tsv", total)]:
        path = DOCS / name
        keys = sorted((k for k in data if source[k]),
                      key=lambda k: (-source[k], -total[k], data[k][0].encode("utf-16be"), k))
        columns = ["总篇数", "现场编程", "全部实作"]
        if name == "live.tsv":
            columns[:2] = reversed(columns[:2])
        header = ["题名", *columns, "题型", "课程", "题目标识", "原题编号"]
        table = [header]
        for key in keys:
            topic, kind, family, ref = data[key]
            counts = [total[key], written[key], practical[key]]
            if name == "live.tsv":
                counts[:2] = reversed(counts[:2])
            table.append([topic, *map(str, counts), family, label[kind], key, ref or "—"])
        content = "".join("\t".join(line) + "\n" for line in table)
        if save:
            path.write_text(content, encoding="utf-8", newline="\n")
        require(path.read_text(encoding="utf-8") == content, path.name + " is stale")


def guides(keys, run_java=None):
    practice = load(DATA / "sql-practice.json")
    ids = {v["id"] for v in practice}
    require(len(ids) == len(practice), "SQL exercise IDs")
    for form in practice:
        check_sql(form)
    files = {f.stem: f for f in (DATA / "lessons").glob("*.json")}
    require(keys == files.keys(), sorted(keys ^ files.keys()))
    seen = set()
    stats = Counter()
    for key, path in sorted(files.items()):
        guide = load(path)
        for field in ("prompt", "idea", "proof", "complexity", "boundary", "form"):
            require(guide[field].strip(), (key, field))
        require(guide["examples"], key)
        variants = set()
        for ex in guide["examples"]:
            require(ex["variant"] not in variants, key)
            variants.add(ex["variant"])
            lang = ex["language"]
            require(lang in ("JAVA", "SQL") and len(ex["steps"]) >= 3 and ex["checks"], key)
            stats[lang] += 1
            stats["steps"] += len(ex["steps"])
            stats["cases"] += len(ex["checks"])
            lines = ex["code"].splitlines()
            for step in ex["steps"]:
                n = step["line"]
                require(0 < n <= len(lines) and lines[n-1].strip() not in ("", "{", "}", "};"), (key, n))
                require(step["title"].strip() and step["text"].strip() and step["picture"]["caption"].strip(), key)
                cards = step["picture"]["cards"]
                require(1 <= len(cards) <= 5 and any(c["active"] for c in cards), (key, n))
            require(all(c["output"].strip() for c in ex["checks"]), key)
            if lang == "SQL":
                eid = ex["exercise"]
                require(eid.startswith(key + "-") and eid in ids and eid not in seen, eid)
                seen.add(eid)
                with closing(sqlite3.connect(":memory:")) as db:
                    db.execute("PRAGMA query_only=ON")
                    result = "\n".join(" ".join("NULL" if v is None else str(v) for v in r)
                                       for r in db.execute(ex["code"]))
                    require(result.strip() == ex["checks"][0]["output"].strip(), key)
            else:
                require(not ex.get("exercise"), key)
                if run_java in (key, "all"):
                    java_example(key, ex)
                    stats["tested"] += len(ex["checks"])
    require(ids == seen, sorted(ids ^ seen))
    if run_java:
        require(stats["tested"], f"No Java example found for {run_java}")
    return stats


def check_interviews(run_java=None, save_tables=False):
    key_count()
    reports, hashes, paths, years = {}, set(), set(), Counter()
    for code, day, company, role, stage, path, note, digest in rows(
            DATA / "reports.tsv", "report published company position stage path note body_sha256"):
        year = date.fromisoformat(day).year
        require(code == f"NC{len(reports)+1:04d}" and PATH.fullmatch(path) and path not in paths, code)
        require(2024 <= year <= 2026 and all((company, role, stage, note)), code)
        require(re.fullmatch("[a-f0-9]{64}", digest) and digest not in hashes, code)
        reports[code] = date.fromisoformat(day)
        years[year] += 1
        hashes.add(digest)
        paths.add(path)
    require(len(reports) == 3000, "number of reports")
    lengths = {}
    for code, day, route, source, length in rows(
            DOCS / "search.tsv", "report accessed discovery query_or_public_parent lines"):
        require(code in reports and code not in lengths and date.fromisoformat(day) >= reports[code], code)
        require(int(length) > 0 and source.strip(), code)
        if route == "站内相关推荐":
            require(source.startswith("https://www.nowcoder.com/")
                    and PATH.fullmatch(source.removeprefix("https://www.nowcoder.com")), code)
        else:
            require(route in ("站点搜索", "既有公开索引") and "@" not in source, code)
        lengths[code] = int(length)
    require(lengths.keys() == reports.keys(), "missing search records")
    seen, total, written, practical = set(), Counter(), Counter(), Counter()
    for code, key, lines, mode in rows(DATA / "hits.tsv", "report task lines mode"):
        require(code in reports and (code, key) not in seen and mode in FORMS, (code, key))
        require(re.fullmatch("[1-9][0-9]*(?:-[1-9][0-9]*)?", lines), (code, lines))
        require(int(lines.split("-")[0]) <= int(lines.split("-")[-1]) <= lengths[code], (code, lines))
        total[key] += 1
        written[key] += int(mode == "现场编程")
        practical[key] += int(mode in FORMS[:7])
        seen.add((code, key))
    original = {i["id"] for i in load(DESKTOP / "interview.json")}
    algorithms = {f.stem for f in (ROOT / "algo-library/src/main/resources/lessons").glob("*.algo")}
    tasks, names, new = {}, set(), set()
    previous = len(reports)
    for key, name, category, kind, target, ref, note, title, family in rows(
            DATA / "tasks.tsv", "task name category kind target reference note lesson_title family"):
        require(key not in tasks and 0 < total[key] <= previous, key)
        require(name and name not in names and category and family, (key, name))
        if kind == "NEW":
            require(key == target and total[key] >= 3 and note.strip(), (key, "new"))
            new.add(key)
        elif kind == "ALGO":
            require(target in algorithms, (key, target))
        elif kind == "INTERVIEW":
            require(target in original, (key, target))
        else:
            require(kind == "SEEN" and total[key] < 3 and not target, key)
        previous = total[key]
        tasks[key] = name, kind, family, ref
        names.add(name)
    require(tasks.keys() == total.keys(), "task references")
    stats = guides(new, run_java)
    check_ranking_tables(tasks, total, written, practical, save_tables)
    qualified = {k for k, n in total.items() if n >= 3}
    live = {k for k, n in written.items() if n >= 3}
    return (f"PASS interview bank: {len(reports)} reports {dict(sorted(years.items()))}, "
            f"{len(seen)} unique pairs, {len(tasks)} topics, {len(qualified)} with 3+ reports "
            f"({len(new)} added, {len(qualified-new)} linked), {len(live)} with 3+ live coding reports "
            f"({len(live & new)} added), {stats['JAVA']} Java / {stats['SQL']} SQL examples, "
            f"{stats['steps']} steps, {stats['cases']} cases, {2 * stats['SQL']} SQL submissions checked"
            + (f", {stats['tested']} Java cases executed" if run_java else ""))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--java", metavar="ID", help="Run Java 21 samples for one reviewed task ID or 'all'.")
    parser.add_argument("--write-tables", action="store_true", help="Refresh docs/nowcoder frequency and live TSVs.")
    args = parser.parse_args()
    print(check_interviews(args.java, args.write_tables))
