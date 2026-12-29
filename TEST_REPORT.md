# AlgoStudio 1.3.0 全榜开发版测试记录

[使用说明](USER_GUIDE.md) · [分批课程](docs/EXPANSION.md) · [Windows x64 分项记录](docs/reports/windows/README.md) · [复核入口](docs/CLOUD_HANDOFF.md) · [原始交接报告](https://github.com/AsyncEchoX/AlgoStudio-Desktop/blob/27ceac9cf1f5f159ced03326bbdfbbb0b5b06d70/TEST_REPORT.md)

**题库已完整接入，Windows 交互和升级验收仍在进行。** [总榜快照](docs/codetop-20261229.tsv)的 1,160 道题各有至少两种方法，共 2,437 种解法和 12,740 组样例。另有 33 个独立课例、181 组样例。合计 2,470 个课例、12,921 组样例。未在用户电脑安装，未发布 1.3.0 正式版。

## 题库与课件

| 检查 | 全榜版本的结果 | 复核依据 |
|---|---|---|
| 目录与题意 | 1,193 个入口，保留前 100、300、500 名。全榜按首选解法分为 107 组。698 个课例可打开已核对的讲解 | [题目](docs/QUESTIONS.md) · [解法](docs/CODETOP.md) · [覆盖](ALGORITHM_COVERAGE.md) |
| 独立参考算法 | 对 1,845,555 组输入执行 3,843,762 次 Python 输出比较，覆盖 1,160 道题的 2,437 种解法 | [逐题计数](docs/reports/oracles.tsv) · [程序](tools/check-oracles.py) |
| 三语言对照 | C++ 和 Python 分别与 Java 核对 276,640 组固定种子随机输入、12,921 组样例、12,921 组模板，以及 4,759 组边界、303 组 Unicode、544 组空值和 4,674 组应拒绝的输入 | [C++](docs/reports/cpp-parity.tsv) · [Python](docs/reports/python-parity.tsv) |
| 真实停靠顺序 | 每种语言均有 940,142 个教学步骤、871,594 个连续行组。JDI、GDB、CPython 分别记录 3,895,968、4,591,418、4,955,192 次命中 | [交接记录](docs/reports/native-events.zip) · [新增](docs/reports/expansion) · [替换](docs/reports/upgrade/native) |
| 数据库题 | 21 题 42 种 SQL，在 SQLite 中通过 210 组样例和 6,784 次独立结果比较。题面复制与默写隐藏答案 | [查询索引](docs/CODETOP.md#数据库题参考语句) · [复核工具](tools/verify-exam-queries.py) |
| 升级兼容性 | 1.2.0 的 368 个课例及 7,499 个原有文件路径全部保留。10 个旧课例涉及程序或模板变化，90 份代码单独复测。全部原有样例输入与输出一致 | [文件差异和复测](docs/reports/upgrade/README.md) |
| Linux 无界面回归 | JDK 21 运行 12 套测试，26,664 项通过，1 项按环境条件跳过。独立使用 CPython 3.14.10 执行该项通过 | [逐套件结果](docs/reports/portable/linux-1160.tsv) · [命令与区别](docs/reports/portable/README.md) |

第 501 至 1160 名分为 66 批。新增 1,322 个课例，另有 7 个沿用原 ID，见[旧入口去向](docs/CLOUD_HANDOFF.md#保留学习记录的课例迁移)。每次从旧记录复用停靠点前核对源码摘要。合并时只折叠连续停留在同一行的事件，离开后再回到该行须再次命中。并查集和线段树已复测，纳入计数各一次。调试顺序和桌面可见事件分别验证。

第 614、709、730、735、925 名的 5 种后进先出解法已改用入栈、出栈标记，并用同一迷宫比较广搜和深搜取点的先后。针对 5 批 101 个课例的 459 个样例重新运行三种调试器。每种语言 22,368 步中有 76 个入栈动作和 58 个出栈动作修正，步骤位置、三语言高亮行序、实际停靠点和练习包文件均未变化。Windows 会对[这 5 个课例](tools/native-audit/teaching.txt)的 25 组样例另作复核。

## 桌面测试的范围

- [Windows 分批验收](docs/reports/windows/README.md)记录每次构建的提交、测试、渲染、打包与升级检查。各作业单独计算。失败的构建、曾有异常的回放和复测记录保留在对应章节。
- Linux JavaFX 21 使用 Monocle 和软件管线复核三种主题、三档侧栏宽度的 10,737 个标记和 16,632 次分组操作，测试 14 个关键名次的语言切换，以及两种区间和解法共享 32 个整数时的结果。第 1160 名两种方法修复了变量中显示内部类名的问题，重播时保留节点编号和数值。[代码视口](docs/reports/portable/viewport-1160.tsv)复核 503,157 个位置，其中 94,279 条语句折行后高于面板，均从行首显示。
- 全榜版的 Windows 桌面检查需核对 38,763 个可见样例，7,311 个榜单及 99 个其他课例的首例连续回放，两套设置各 14,820 次有向语言切换，另查速度变化、实时切换、定位、列表、视口、Python 实验室和隔离升级。以实际初始化的 Prism 管线为准。JavaFX 脉冲间隔无法直接换算为显示器帧率。

## 本地复核

在仓库根目录使用 Python 3.11 或更高版本执行，均为只读操作。

~~~bash
python3 -X utf8 -B tools/cloud-check.py --next 10
python3 -X utf8 -B tools/verify-exam-queries.py
python3 -X utf8 -B tools/check-reports.py --native-only
~~~

[测试数据说明](docs/reports/README.md)给出按包复核与归档的命令。汇合之前，根目录的旧安装、切换、调试实验室与回放文件不得计入本版。实际发行前还须按版本核对安装程序、便携包、练习包及摘要清单，保存并关闭已有工作区。原有稳定版和用户档案保持不变。
