"""Offline cross-check of the published Nowcoder workbook, live index and source tallies."""
from collections import Counter, defaultdict
import csv
from datetime import date
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from nowcoder_check import DATA, DESKTOP, DOCS, ROOT, require

NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
REL = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
TABS = ["统计概览", "现场手写", "新增讲解", "全部题频", "逐题依据", "面经清单", "公司题单"]
MODES = ("现场编程", "口述解题", "读代码", "智力推理", "设计与实操", "AI 辅助", "备选编程",
         "Java 语法", "并发问答", "SQL 问答", "语言与基础")
KIND = dict(ALGO="原有算法", NEW="新增讲解", INTERVIEW="原有面试", SEEN="未满三篇")


def records(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def serial(day):
    return (date.fromisoformat(day) - date(1899, 12, 30)).days


def compare_sheet(book, shared, index, expected, links):
    """Check saved cells and each jump destination, independent of Excel recalculation."""
    part = f"xl/worksheets/sheet{index}.xml"
    rels = {rel.get("Id"): rel.get("Target") for rel in ET.fromstring(
        book.read(f"xl/worksheets/_rels/sheet{index}.xml.rels"))}
    actual, n = {}, 0
    with book.open(part) as stream:
        for _, node in ET.iterparse(stream):
            if node.tag == NS + "hyperlink":
                actual[node.get("ref")] = node.get("location") or rels[node.get(REL)]
            elif node.tag == NS + "row" and int(node.get("r")) >= 6:
                require(n < len(expected) and int(node.get("r")) == n + 6, (part, n))
                fields = {}
                for cell in node.findall(NS + "c"):
                    ref = cell.get("r")
                    val = cell.findtext(NS + "v", "")
                    require(cell.get("t") != "e" and cell.find(NS + "f") is None, (part, ref))
                    if cell.get("t") == "s":
                        val = shared[int(val)]
                    if cell.get("t") == "inlineStr":
                        val = "".join(cell.find(NS + "is").itertext())
                    fields[ref[0]] = val
                for i, value in enumerate(expected[n]):
                    column = chr(66 + i)
                    require(fields.get(column, "") == str(value), (part, column + str(n + 6)))
                n += 1
                node.clear()
    require(n == len(expected), (part, "row count"))
    require(actual == links, (part, "link destinations"))
    print(f"{TABS[index-1]}: {n} rows, {len(actual)} links")
    return len(actual)


def verify():
    papers = {x["report"]: x for x in records(DATA / "reports.tsv")}
    queries = {x["report"]: x for x in records(DOCS / "search.tsv")}
    tasks = {x["task"]: x for x in records(DATA / "tasks.tsv")}
    hits = records(DATA / "hits.tsv")
    full = records(DOCS / "frequency.tsv")
    live = records(DOCS / "live.tsv")
    companies = records(DESKTOP / "codetop-companies.tsv")
    source = records(DOCS / "queries.tsv")
    origin = Counter(r["query_or_public_parent"] for r in queries.values() if r["discovery"] == "站点搜索")
    amounts = {q["检索词或批次名"]: int(q["以此检索词首次发现并入样的篇数"]) for q in source}
    require(len(amounts) == len(source) and Counter(amounts) == origin, "search origins")
    screened = {r["初筛结果"]: int(r["篇数"]) for r in records(DOCS / "screening.tsv")}
    require(sum(screened.values()) == 4709 and screened["纳入样本"] == len(papers), "screening totals")
    require(queries.keys() == papers.keys(), "search register")
    per_paper = Counter(x["report"] for x in hits)
    require(len({(x["report"], x["task"]) for x in hits}) == len(hits), "duplicate evidence")
    by_task = defaultdict(list)
    for x in hits:
        by_task[x["task"]].append(x)

    details, detail_links, report_rows, report_links = [], {}, [], {}
    first, report_pos = {}, {}
    for n, (code, p) in enumerate(papers.items(), 6):
        report_pos[code] = n
        s = queries[code]
        report_rows.append([code, serial(p["published"]), p["company"], p["position"], p["stage"],
                            per_paper[code], p["note"], p["body_sha256"], serial(s["accessed"]),
                            s["discovery"], s["query_or_public_parent"], s["lines"]])
        report_links[f"B{n}"] = "https://www.nowcoder.com" + p["path"]

    all_rows, added, live_rows = [], [], []
    def evidence_order(h):
        return -serial(papers[h["report"]]["published"]), h["report"]

    for record in full:
        key = record["题目标识"]
        task = tasks[key]
        title = task["name"]
        first[key] = f"'逐题依据'!B{len(details) + 6}"
        rows = sorted(by_task[key], key=evidence_order)
        modes = Counter(row["mode"] for row in rows)
        years = Counter(papers[row["report"]]["published"][:4] for row in rows)
        counts = [modes[m] for m in MODES]
        total, practical = len(rows), sum(counts[:7])
        require(sum(counts) == total == int(record["总篇数"]), key)
        all_rows.append([title, total, KIND[task["kind"]], task["family"], practical, *counts,
                         years["2024"], years["2025"], years["2026"], "查看依据", key, task["reference"]])
        if task["kind"] == "NEW":
            added.append([title, total, counts[0], practical, task["family"], task["category"],
                          "查看依据", key, task["lesson_title"] or title])
        for h in rows:
            code = h["report"]
            p = papers[code]
            detail_links[f"E{len(details)+6}"] = f"'面经清单'!B{report_pos[code]}"
            details.append([title, total, h["mode"], code, serial(p["published"]),
                            p["company"], p["position"], h["lines"], key])

    live_index = (DOCS / "handwritten.md").read_text(encoding="utf-8").splitlines()
    entries = [s for s in live_index if s.startswith("| [")]
    count = 0
    for r in live:
        key = r["题目标识"]
        task = tasks[key]
        live_rows.append([task["name"], r["现场编程"], r["总篇数"], task["family"],
                          KIND[task["kind"]], task["reference"], "查看依据", key])
        if task["kind"] == "NEW" and int(r["现场编程"]) >= 3:
            line = entries[count]
            count += 1
            proof = [x for x in by_task[key] if x["mode"] == MODES[0]]
            require(key + ".json)" in line and len(proof) == line.count("https://www.nowcoder.com"), key)
            for h in proof:
                code = h["report"]
                link = report_links[f"B{report_pos[code]}"]
                require(f"[{code}（{h['lines']}）]({link})" in line, (key, code))
    require(len(entries) == count, "handwritten index")

    pages = {(x["company_id"], int(x["page"])): x["url"] for x in records(DOCS / "company-pages.tsv")}
    original = {q["key"]: q for q in records(ROOT / "docs/codetop-20261229.tsv")}
    rankings, ranklinks = [], {}
    for i, r in enumerate(companies, 6):
        q = original[r["key"]]
        level = ["", "简单", "中等", "困难"][int(q["difficulty"])]
        rankings.append([r["company"], q["title"], r["frequency"], r["rank"], q["key"], level,
                         "力扣原题" if q["slug"] else "", "公司数据"])
        ranklinks[f"I{i}"] = pages[r["company_id"], (int(r["rank"]) - 1) // 20 + 1]
        if q["slug"]:
            ranklinks[f"H{i}"] = "https://leetcode.cn/problems/" + q["slug"] + "/"

    qualified = sum(len(x) >= 3 for x in by_task.values())
    summary = [len(papers), len(per_paper), len(tasks), qualified, sum(int(r[1]) >= 3 for r in live_rows),
               len(added), count, qualified - len(added), len(hits), len(companies)]
    with ZipFile(DOCS / "nowcoder-3000.xlsx") as book:
        sheets = ET.fromstring(book.read("xl/workbook.xml")).find(NS + "sheets")
        require([s.get("name") for s in sheets] == TABS, "worksheet order")
        overview = ET.fromstring(book.read("xl/worksheets/sheet1.xml"))
        cells = {cell.get("r"): cell.findtext(NS + "v") for cell in overview.iter(NS + "c")}
        require([int(cells[f"C{n}"]) for n in range(6, 16)] == summary, "overview")
        shared = ["".join(s.itertext()) for s in ET.fromstring(book.read("xl/sharedStrings.xml"))]
        nlinks = 0
        for index, data, target, column in [(2, live_rows, "H", 7), (3, added, "H", 7), (4, all_rows, "U", 20)]:
            links = {target + str(n): first[row[column]] for n, row in enumerate(data, 6)}
            nlinks += compare_sheet(book, shared, index, data, links)
        nlinks += compare_sheet(book, shared, 5, details, detail_links)
        nlinks += compare_sheet(book, shared, 6, report_rows, report_links)
        nlinks += compare_sheet(book, shared, 7, rankings, ranklinks)
    print(f"PASS: 7 sheets, {nlinks} links and {count} new live coding topics match the public metadata.")


if __name__ == "__main__":
    verify()
