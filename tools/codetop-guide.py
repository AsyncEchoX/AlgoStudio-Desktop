"""Generate the offline CodeTop method guide from the same records the desktop app uses."""
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import quote
import argparse
import re

ROOT = Path(__file__).resolve().parents[1]
COUNTS = dict(line.split("=", 1) for line in
              (ROOT / "tools/installer/catalog.properties").read_text("ascii").splitlines())
MAIN = ROOT / "algo-library/src/main"
RES = MAIN / "resources"
DOC = ROOT / "docs/CODETOP.md"
LINK = "../algo-library/src/main/resources"
SQL = set(COUNTS["sql"].split(","))


def table(name):
    for line in (RES / name).read_text("utf-8").splitlines():
        yield line.split("\t")


def anchor(name):
    return name.lower().replace(" ", "-")


def method_line(lesson, name):
    if not re.fullmatch(r"[a-z0-9-]+", lesson):
        raise ValueError("Invalid lesson ID")
    java = f"lessons/{lesson}.algo"
    cpp = f"cpp/{lesson}.cpp"
    python = f"python/{lesson}.py"
    if not all((RES / path).is_file() for path in (java, cpp, python)):
        raise ValueError(f"Missing source for {lesson}")
    text = f"{name}　[Java]({LINK}/{java}) · [C++]({LINK}/{cpp}) · [Python]({LINK}/{python})"
    if lesson in SQL:
        text += f" · [SQL]({LINK}/sql/{lesson}.sql)"
    return text


def guide():
    source = (MAIN / "java/cn/algostudio/library/CodeTop.java").read_text("utf-8")
    stamp = re.search(r'public static final String DATE\s*=\s*"([0-9-]+)"', source)[1]
    questions = [row for file in COUNTS["parts"].split(",") for row in table(file)]
    problems = (MAIN / "java/cn/algostudio/library/Problem.java").read_text("utf-8")
    codes = dict(re.findall(r'case "([A-Za-z0-9-]+)" -> "(LCR [0-9]+|LCP [0-9]+|面试题 [0-9.]+)";', problems))
    articles = {lesson: "https://programmercarl.com" + quote(path, safe="/#")
                for lesson, kind, title, path in table("tutorials.tsv") if kind == "PROBLEM"}
    methods = defaultdict(list)
    categories = defaultdict(list)
    levels = {1: "简单", 2: "中等", 3: "困难"}
    difficulty = Counter()
    for rank, identifier, name in table("solutions.tsv"):
        methods[rank].append((identifier, name))
    if [int(q[0]) for q in questions] != list(range(1, len(questions) + 1)) or set(methods) != {q[0] for q in questions}:
        raise ValueError("Expected a complete CodeTop snapshot")
    for row in questions:
        categories[row[7]].append(row)
        difficulty[int(row[2])] += 1
    order = sorted(categories, key=lambda name: -len(categories[name]))
    count = sum(map(len, methods.values()))
    out = [
        f"# CodeTop 前 {len(questions)} · 按最优解分类",
        "",
        "[按出现次数查看完整排名](../ALGORITHM_COVERAGE.md#codetop)　·　[图文指南](../USER_GUIDE.md)　·　[离线题库和样例](QUESTIONS.md)　·　[数据库题](#数据库题参考语句)",
        "",
        f"**{len(categories)} 个分类 · {count} 种解法**　" + "、".join(f"{levels[i]} {difficulty[i]} 题" for i in levels) + "。",
        "",
        f"题目来自 [CodeTop](https://codetop.cc/) {stamp} 默认总榜。CT 后为名次，“次”对应当天的频度。类别按题量排列，组内保留原排名。应用题名与榜单有措辞差异时列出原名。",
        "",
        "在桌面版左侧选择 **按最优解分类**，再点 **100、300、500、全榜** 切换题目范围。也可先选 CodeTop 题单，再按最优解分组。选择下拉框中的 CodeTop 题单可回到按名次排列的列表。",
        "",
        "每题按收录方法的时间和辅助空间选一个最优解，同阶时标记一个推荐方法。下方列出选择理由及其他思路。Java、C++ 和 Python 链接指向带教学标记的源文件。可独立运行的版本在练习包和应用的导出菜单中。",
        "",
        "在侧栏选择「CodeTop 全榜」查看已收录的全部名次，也可选择 100、300 或 500，再按 Ctrl+F 搜名次或次数。例如在 500 中输入 `ct421` 会定位到数据库题，输入 `68次` 会列出同频题目。选择“按最优解分类”可按以下分组学习。",
        "",
        "## 分类索引",
        "",
        "| 分类与题数 | 分类与题数 | 分类与题数 |",
        "|---|---|---|",
    ]
    for i in range(0, len(order), 3):
        cells = [f"[{name}](#{anchor(name)}) · {len(categories[name])}" for name in order[i:i + 3]]
        out.append("| " + " | ".join(cells + [""] * (3 - len(cells))) + " |")
    if {path.stem for path in (RES / "sql").glob("*.sql")} != SQL:
        raise ValueError("Review the SQL catalogue before generating the method guide")
    sql_rows = []
    linked = set()
    for rank, _, _, freq, _, best, title, *_ in questions:
        if best not in SQL:
            continue
        links = []
        for lesson, name in methods[rank]:
            if lesson not in SQL or lesson in linked:
                raise ValueError(f"Check SQL for {lesson}")
            linked.add(lesson)
            links.append(f"[{name}]({LINK}/sql/{lesson}.sql)")
        sql_rows.append(f"| CT {rank} | {title} | {freq} | " + " · ".join(links) + " |")
    if linked != SQL:
        raise ValueError("Incomplete SQL index")
    out.extend(["", "## 数据库题参考语句", "",
                f"共 {len(sql_rows)} 题、{len(linked)} 份 SQL。在程序里搜索对应的名次，例如 `ct421`。"
                "先看三种语言如何分组、排序或连接，再到“题目”里展开“SQL 参考解法”。选择其他解法可对照另一条语句。",
                "",
                "表名和列名使用力扣题目的定义。仓库在独立的 SQLite 内存库中核对每份语句，"
                "每个输入都重新建表。可查阅[建表与输入转换](../tools/references/database.py)。",
                ""])
    if "1050" in methods:
        out.extend(["**CT 1050 需要删除重复行。请仅在一次性练习表中执行，切勿连接个人学习库或业务数据库。**", ""])
    out.extend(["| 名次 | 中文题名 | 次数 | 可复制的 SQL |", "|---|---|---:|---|", *sql_rows])
    for group in order:
        out.extend(["", f"## {group}", "", "[返回分类索引](#分类索引)", ""])
        for rank, key, level, freq, _, best, title, _, _, reason, original in categories[group]:
            variants = methods[rank]
            if len(variants) < 2 or variants[0][0] != best:
                raise ValueError(f"Check the recommended solution at rank {rank}")
            lesson = (RES / f"lessons/{best}.algo").read_text("utf-8")
            slug = re.search(r"^slug=([A-Za-z0-9-]+)$", lesson, re.M)[1]
            url = f"https://leetcode.cn/problems/{slug}/"
            number = re.search(r"^lc=([0-9]+)$", lesson, re.M)[1]
            code = codes.get(slug, number)
            if key.startswith("补充题"):
                code = f"{key} · 关联练习 {code}"
            elif key.isdecimal() and key != code:
                code = f"榜单 {key} · 力扣 {code}"
            elif key != code:
                code = f"{key} · {code}"
            heading = f"{int(rank):03d} {title}"
            target = re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")
            links = f"[题目与示例](QUESTIONS.md#{target})"
            if best in articles:
                links += f"　·　[代码随想录]({articles[best]})"
            out.append(f"**CT {rank} · {freq} 次**　[{code} · {title}]({url})　·　{levels[int(level)]}　·　{links}")
            if title.replace(" ", "") != original.replace(" ", ""):
                out.extend(["", "榜单原名为“" + original + "”。"])
            out.extend(["", "- **最优解**　" + method_line(*variants[0]), "  - " + reason])
            for variant in variants[1:]:
                out.append("- " + method_line(*variant))
            out.append("")
        out.pop()
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check the existing guide without writing it")
    args = parser.parse_args()
    content = guide()
    if args.check:
        if DOC.read_text("utf-8") != content:
            raise SystemExit("Regenerate docs/CODETOP.md with tools/codetop-guide.py")
    else:
        DOC.write_text(content, encoding="utf-8", newline="\n")
    print("CodeTop guide matches the lesson catalog.")
