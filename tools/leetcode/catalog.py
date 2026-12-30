"""Import a dated, public LeetCode China inventory or audit the checked-in copy offline.

Only the exercise identifiers, titles, difficulty, access flags, category and tags are retained.
No accounts, submissions, editorial content, results or cookies are needed.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from collections import Counter
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[2]
RES = ROOT / "algo-library/src/main/resources"
INDEX = RES / "leetcode/catalog-20261230.tsv"
HEADER = "qid\tcode\tslug\tcategory\tdifficulty\tpaid\ttitle\tname\ttopics"
KINDS = {"Algorithms": 4018, "Database": 323, "LCCI": 109, "JavaScript": 67,
         "pandas": 15, "Concurrency": 9, "Shell": 4}
LEVELS = ("Easy", "Medium", "Hard")
QUERY = ("query catalog { allQuestions {questionId questionFrontendId titleSlug "
         "translatedTitle difficulty isPaidOnly categoryTitle topicTags {slug translatedName name}} }")
CODE = re.compile(r"[1-9][0-9]*|LC[PRS] [0-9]{2,3}|面试题 [0-9]{2}\.[0-9]{2}")
SLUG = re.compile("[a-zA-Z0-9]+(-[a-zA-Z0-9]+)*")


def check(ok, detail):
    if not ok:
        raise ValueError(f"Invalid LeetCode inventory: {detail}")


def sort_key(code):
    if code.isdecimal():
        return 0, int(code)
    return 1, (code.split()[0], *map(int, code.split()[1].split(".")))


def fetch(folder):
    """A fresh snapshot is prepared outside the source tree, never silently substituted."""
    folder.mkdir(parents=True, exist_ok=True)
    for category in ("all", "algorithms", "database", "tags"):
        graphql = category == "tags"
        route = "graphql/" if graphql else f"api/problems/{category}/"
        req = Request("https://leetcode.cn/" + route,
                      data=json.dumps({"query": QUERY}).encode() if graphql else None,
                      headers={"Origin": "https://leetcode.cn", "Referer": "https://leetcode.cn/problemset/",
                               "Content-Type": "application/json"})
        with urlopen(req, timeout=120) as response:
            payload = response.read(20_000_001)
            check(len(payload) <= 20_000_000 and "errors" not in json.loads(payload), route)
        name = "tags" if graphql else "cn-" + category
        with (folder / (name + ".json")).open("xb") as out:
            out.write(payload)


def build(folder):
    def read(name):
        return json.loads((folder / (name + ".json")).read_text("utf-8"))

    def pairs(category):
        page = read("cn-" + category)
        check(page["category_slug"] == category or category == "all" and not page["category_slug"], category)
        rows = page["stat_status_pairs"]
        index = {item["stat"]["question__title_slug"]: item for item in rows}
        check(len(index) == len(rows) == page["num_total"], category)
        return index

    facts = pairs("all")
    topics = read("tags")["data"]["allQuestions"]
    check(len(facts) == len(topics) and set(facts) == {t["titleSlug"] for t in topics}, "unmatched slug")
    for category in ("Algorithms", "Database"):
        check(pairs(category.lower()).keys() == {t["titleSlug"] for t in topics if t["categoryTitle"] == category},
              f"category {category}")
    lines = [HEADER]
    for t in sorted(topics, key=lambda item: sort_key(item["questionFrontendId"])):
        slug, code = t["titleSlug"], t["questionFrontendId"]
        fact = facts[slug]
        stat = fact["stat"]
        level = LEVELS.index(t["difficulty"]) + 1
        check(str(stat["frontend_question_id"]) == code and str(stat["question_id"]) == t["questionId"]
              and not stat["question__hide"] and fact["difficulty"]["level"] == level
              and fact["paid_only"] == t["isPaidOnly"], code)
        labels = [(v["translatedName"] or v["name"]).strip() for v in t["topicTags"]]
        english = stat["question__title"].strip()
        title = (t["translatedTitle"] or english).strip()
        row = [t["questionId"], code, slug, t["categoryTitle"], str(level), str(int(t["isPaidOnly"])),
               title, english, "|".join(labels) or "-"]
        check(not any(re.search("[\t\n\r]", field) for field in row), code)
        lines.append("\t".join(row))
    return "\n".join(lines) + "\n"


def inventory(file=INDEX):
    rows = file.read_text(encoding="utf-8").splitlines()
    check(rows and rows[0] == HEADER, "header")
    result = {}
    seen_ids, seen_slugs = set(), set()
    for line in rows[1:]:
        fields = line.split("\t")
        check(len(fields) == 9 and all(s and s == s.strip() for s in fields), line)
        key, code, slug, kind, level, paid, title, name, topics = fields
        check(key.isdecimal() and int(key) and CODE.fullmatch(code) and SLUG.fullmatch(slug), line)
        check(kind in KINDS and level in ("1", "2", "3") and paid in ("0", "1"), code)
        check(key not in seen_ids and code not in result and slug not in seen_slugs, code)
        labels = topics.split("|")
        check(len(labels) == len(set(labels)) and all(labels), code)
        seen_ids.add(key)
        seen_slugs.add(slug)
        result[code] = dict(zip(HEADER.split("\t"), fields, strict=True))
    check(list(result) == sorted(result, key=sort_key), "problem number order")
    if file.resolve() == INDEX.resolve():
        check(Counter(r["category"] for r in result.values()) == KINDS, "2026-12-30 totals")
        check([int(k) for k in result if k.isdecimal()] == list(range(1, 4158)), "numeric question gap")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, help="Prepare or compare the public snapshot from saved JSON")
    parser.add_argument("--fetch", action="store_true", help="Read four public metadata endpoints into --source")
    parser.add_argument("--new", type=Path, help="Create a separate UTF-8 snapshot, refusing to overwrite")
    args = parser.parse_args()
    if (args.new or args.fetch) and not args.source:
        parser.error("--source is required for --new or --fetch")
    if args.fetch:
        fetch(args.source)
    output = args.new or INDEX
    if args.source:
        content = build(args.source)
        if args.new:
            with output.open("x", encoding="utf-8", newline="\n") as target:
                target.write(content)
        else:
            check(INDEX.read_text("utf-8") == content, "snapshot differs, compare a new file with --new")
    rows = inventory(output)
    print("PASS", len(rows), sorted(Counter(row["category"] for row in rows.values()).items()))
    print("UTF-8 LF SHA-256", hashlib.sha256(output.read_text("utf-8").encode()).hexdigest())


if __name__ == "__main__":
    main()
