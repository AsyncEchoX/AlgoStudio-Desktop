"""Create the public reading list from the same verified handouts as the desktop build."""
from collections import Counter
from pathlib import Path
from zipfile import ZipFile
import argparse
import re

ROOT = Path(__file__).resolve().parents[1]
COUNTS = dict(line.split("=", 1) for line in
              (ROOT / "tools/installer/catalog.properties").read_text("ascii").splitlines())
RES = ROOT / "algo-library/src/main/resources"
ARCHIVE = ROOT / "algo-library/build/release/AlgoStudio-Exercises.zip"
DOC = ROOT / "docs/QUESTIONS.md"


def rows(file):
    return [line.split("\t") for line in (RES / file).read_text("utf-8").splitlines() if line]


def guide(archive):
    questions = {i: (body, limits, explanation) for i, body, limits, explanation in rows("questions.tsv")}
    counts = {i: (kind, key, rank, count, title)
              for i, kind, key, rank, count, title in rows("codetop-extra.tsv")}
    preferred = []
    ordered = [row for file in COUNTS["parts"].split(",") for row in rows(file)]
    for rank, key, _, freq, _, lesson, title, *tail in ordered:
        counts[lesson] = ("TOP", key, rank, freq, tail[-1])
        preferred.append(lesson)
    totals = Counter(row[0] for row in counts.values())
    if totals != Counter(TOP=len(ordered), DIRECT=int(COUNTS["direct"]), RELATED=int(COUNTS["related"]),
                         UNLISTED=int(COUNTS["unlisted"])):
        raise ValueError(f"Unexpected lesson counts {totals}")
    if set(questions) != set(counts) | {lesson for _, lesson, _ in rows("solutions.tsv")}:
        raise ValueError("Missing prompts")
    catalog = (RES.parent / "java/cn/algostudio/library/CodeTop.java").read_text("utf-8")
    stamp = re.search(r'public static final String DATE\s*=\s*"([0-9-]+)"', catalog)[1]
    out = [
        "# AlgoStudio 离线题库",
        "",
        f"[返回首页](../README.md)　·　[按最优解分类看 {len(ordered)} 题](CODETOP.md)　·　[练习包使用说明](../USER_GUIDE.md)",
        "",
        f"这里按题合并 CodeTop 前 {len(ordered)} 的多种解法，一共 {len(counts)} 个入口。每项提供独立编写的中文题意、桌面端输入输出、演示范围和第一组样例。点击题名跳到正文，点力扣链接可对照在线要求。",
        "",
        f"排名和次数来自 [CodeTop](https://codetop.cc/) 默认总榜的 {stamp} 快照。榜单有 1,160 条记录，本页仅列课程涉及的题。"
        f"直接匹配的 {totals['TOP']+totals['DIRECT']} 个入口对应 {COUNTS['directKeys']} 个榜单题号。"
        f"另有 {totals['RELATED']} 项标注关联题的次数，{totals['UNLISTED']} 项未查到记录，频度未知。",
        "",
        "每道题在桌面端都可复制完整题面、查看其他样例和演示步骤。课例的长度上限、输入编码、答案顺序可能与在线判题或其他解法有差异。",
        "",
        "代码随想录一栏可直接打开文章。“题解”讲同一道题，“专题”讲解相关知识点，“关联题”有不同的题目条件。未核实对应讲解时留空。",
        "",
        "## 题目索引",
        "",
        "| 题目 | CodeTop | 力扣 | 代码随想录 |",
        "|---|---|---|---|",
    ]
    cards = []
    last_kind = None
    with ZipFile(archive) as z:
        def page(i):
            return z.read(f"AlgoStudio-Exercises/{i}/README.md").decode("utf-8")

        names = {i: page(i).split("## 题目 · ", 1)[1].splitlines()[0] for i in counts}
        order = {"TOP": 0, "DIRECT": 1, "RELATED": 2, "UNLISTED": 3}
        for n, i in enumerate(sorted(counts, key=lambda s: (order[counts[s][0]],
                                    int(counts[s][2]) if counts[s][2] != "-" else 0, names[s])), 1):
            kind, key, rank, freq, source = counts[i]
            note = page(i)
            title = names[i]
            if n <= len(preferred) and i != preferred[n-1]:
                raise ValueError(f"Invalid recommended solution for {i}")
            if kind == "RELATED":
                badge = f"关联「{source}」 · {freq} 次"
            elif kind == "UNLISTED":
                badge = "未收录"
            else:
                badge = f"第 {rank} 名 · {freq} 次"
                if key.startswith("补充题"):
                    badge += f" · {key}"
            if stamp not in note or (freq != "-" and freq + " 次" not in note):
                raise ValueError("Rebuild courseRelease before generating this list")
            if not all(s in note for s in questions[i]):
                raise ValueError(f"Stale handout for {i}")
            link = re.search(r"\[力扣[^\]]*\]\(https://leetcode[.]cn/problems/[A-Za-z0-9-]+/\)", note)[0]
            section = note.split("## 题目 · ", 1)[1].split("\n\n", 1)[1].split("\n\n[全部样例]", 1)[0]
            if len(section) > 6000 or section.count("~~~text") != 2:
                raise ValueError(f"Unexpected sample format for {i}")
            section = section.replace("### ", "#### ")
            heading = f"{n:03d} {title}"
            anchor = re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")
            article = re.search(r"\[代码随想录 · ([^·]+) · [^\]]+\]\((https://programmercarl\.com/[^)]+)\)", note)
            short = f"[{article[1]}]({article[2]})" if article else "—"
            out.append(f"| [{heading}](#{anchor}) | {badge} | {link} | {short} |")
            if kind == "TOP" and n in (1, 101, 301, 501):
                sub = {1: "CodeTop 前 100", 101: "CodeTop 第 101 至 300 名", 301: "CodeTop 第 301 至 500 名",
                       501: "CodeTop 第 501 名起"}[n]
                cards.extend(["", "## " + sub])
            elif kind != last_kind:
                sub = {"DIRECT": "更多上榜题", "RELATED": "关联练习", "UNLISTED": "未收录的课程"}[kind]
                cards.extend(["", "## " + sub])
            last_kind = kind
            cards.extend(["", "### " + heading, "", f"**{badge}**　·　{link}　·　[返回索引](#题目索引)", ""])
            if article:
                cards.extend([article[0], ""])
            if key.startswith("补充题"):
                cards.extend([f"{key}。力扣链接用于相关练习，输入和任务可能与本题不同。", ""])
            if kind in ("DIRECT", "TOP") and source.replace(" ", "") != title.replace(" ", ""):
                cards.extend([f"榜单题名为「{source}」（{key}）。", ""])
            cards.append(section)
    return "\n".join(out + cards) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--archive", type=Path, default=ARCHIVE)
    args = parser.parse_args()
    expected = guide(args.archive)
    if args.check:
        if DOC.read_text("utf-8") != expected:
            raise SystemExit("Regenerate docs/QUESTIONS.md with tools/question-guide.py")
    else:
        DOC.write_text(expected, encoding="utf-8", newline="\n")
    print("Question index and verified handouts agree.")
