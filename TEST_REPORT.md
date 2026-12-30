# AlgoStudio 1.3.0 测试记录

[使用说明](USER_GUIDE.md) · [分批课程](docs/EXPANSION.md) · [Windows x64 分项记录](docs/reports/windows/README.md) · [复核入口](docs/CLOUD_HANDOFF.md) · [原始交接报告](https://github.com/AsyncEchoX/AlgoStudio-Desktop/blob/27ceac9cf1f5f159ced03326bbdfbbb0b5b06d70/TEST_REPORT.md)

**全榜课件、三语言首例回放、历史复测、升级和安装均已核对。** [总榜快照](docs/codetop-20261229.tsv)的 1,160 道题各有至少两种方法，共 2,437 种解法和 12,740 组样例。另有 33 个独立课例、181 组样例。合计 2,470 个课例、12,921 组样例。

## 分类、面试讲解与 SQL 双样例

| 检查 | 结果 | 复核依据 |
|---|---|---|
| 最优解分类 | 前 100、300、500 与全榜各检查全部、简单、中等、困难四种范围，16 组通过 | [分类与难度](docs/reports/rank-scopes.tsv) |
| 面试讲解 | 69 讲、407 步、237 个自测问题，另检查 12 组高亮移动轨迹 | [逐讲](docs/reports/interview.tsv) · [高亮](docs/reports/interview-motion.tsv) |
| 参考程序 | 21 道后端手写题检查编译和输出，26 道 SQL 查询检查讲解中的样表和结果 | [Java](docs/reports/interview-java.tsv) · [SQL](docs/reports/interview-sql.tsv) |
| SQL 判题 | 26 题的 A、B 两组数据共 52 组通过。另验证部分通过、等价查询、空结果、结果超限、中止和重试 | [逐组结果](docs/reports/sql-judge.tsv) · [检查程序](tools/SqlJudgeAudit.java) |
| SQL 界面 | 逐题用按钮或 Ctrl+Enter 提交，核对两组结果。包含不同窗口大小 | [逐题记录](docs/reports/sql-practice.tsv) · [差异示例](docs/screenshots/sql-diff.png) · [部分通过](docs/screenshots/sql-partial.png) |

以上为本地专项验证。「面试讲解」的 26 道查询题与下方 CodeTop 的 21 道数据库题分别统计。两组样例通过仅说明查询在给定数据上符合要求。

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

第 614、709、730、735、925 名的 5 种后进先出解法已改用入栈、出栈标记，并用同一迷宫比较广搜和深搜取点的先后。针对 5 批 101 个课例的 459 个样例重新运行三种调试器。每种语言 22,368 步中有 76 个入栈动作和 58 个出栈动作修正，步骤位置、三语言高亮行序、实际停靠点和练习包文件均未变化。Windows [复核了这 5 个课例的 25 组样例](docs/reports/windows/1160/teaching-native.tsv)，三种语言各 1,778 步。[15 次专项回放](docs/reports/windows/1160/teaching-playback.tsv)逐步核对了 1,860 个可见事件。

## Windows 构建与下载

[1.3.0 发行页](https://github.com/AsyncEchoX/AlgoStudio-Desktop/releases/tag/v1.3.0)提供对应版本的文件和 `SHA256SUMS.txt`。可在 [Windows 构建记录](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/workflows/windows.yml) 按提交查找测试结果。

### 早期全榜构建的验证记录

本节保留此前全榜版本的测试范围和构建来源，不包含本轮新增的面试讲解和手写 SQL。

[Windows x64 开发构建](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52600907201/artifacts/18184548488)来自 [a876a53](https://github.com/AsyncEchoX/AlgoStudio-Desktop/commit/a876a536a5e2cd6eaa668d1a927e199503d6260c)。[打包作业](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52600907201/job/162766252264)完成 52 套 Windows 测试的全部 [42,380 项](docs/reports/windows/1160/installer/tests.tsv)。[安装作业](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52600907201/job/162818006495)在一次性环境通过了[全部 12 项检查](docs/reports/installer-check.tsv)，包括安装目录内的[三语言运行和调试](docs/reports/installed-image-check.txt)。卸载前后核对学习数据库和 JSON 备份的内容摘要。安装程序未签名。请按[校验说明](README.md#核对文件)核对[该开发构建的 SHA-256](docs/reports/windows/1160/installer/package.tsv)。

桌面回放来自 [b8ac4f6](https://github.com/AsyncEchoX/AlgoStudio-Desktop/commit/b8ac4f643e5aef063ba5f61cb7a3b7380ee8bfdc)。该轮小型安装测试未通过，随后修复 Windows 快捷方式并从干净源码重新构建。参考[原始失败、修复和两次打包的逐文件对照](docs/reports/windows/README.md#安装检查)。两次 Windows 测试项和结果相同，未相加。

- [三种画布配置](docs/reports/windows/1160/renderer-audit.txt)各测试 12,921 个样例，共 2,820,426 个逻辑帧、129,228 次抽样快照。另对照 [101 张实机截图](docs/reports/windows/1160/screens.tsv)，含 125% 和 150% 缩放各 18 个场景。
- [练习文件](docs/reports/windows/1160/installer/exercise-manifest.tsv)共 50,543 个。总说明 1 份、课例说明 2,470 份、三种语言的程序 22,230 份、样例输入输出 25,842 份。已将完整 Windows 文件清单与 Linux 独立导出逐个比对，两端的练习 ZIP 摘要一致。

## 桌面测试的范围

- [Windows 分批验收](docs/reports/windows/README.md)记录每次构建的提交、测试、渲染、打包与升级检查。各作业单独计算。失败的构建、曾有异常的回放和复测记录保留在对应章节。
- Linux JavaFX 21 使用 Monocle 和软件管线复核三种主题、三档侧栏宽度的 10,737 个标记和 16,632 次分组操作，测试 14 个关键名次的语言切换，以及两种区间和解法共享 32 个整数时的结果。第 1160 名两种方法修复了变量中显示内部类名的问题，重播时保留节点编号和数值。[代码视口](docs/reports/portable/viewport-1160.tsv)复核 503,157 个位置，其中 94,282 条语句折行后高于面板，均从行首显示。
- [Windows 桌面样例](docs/reports/sample-steps.tsv)与 [Linux 独立结果](docs/reports/portable/sample-steps-1160.tsv)共 38,763 项逐条一致。每种语言逐一打开 12,921 组样例，观察 940,142 步，显示 5,088,172 行变量、359,399 次变量变化和 4,348 个空面板。每个样例走到中间一步时，先收起再展开变量面板。到达输出帧后倒回同一步，再核对高亮和变量。
- [Windows 学习档案升级](docs/reports/profile-upgrade.txt)从原数据库和旧版 JSON 分别验证，覆盖 368 个原课例、四个标签和 7 个迁移课例的输入、21 份默写草稿及三语言实验室草稿。
- 软件渲染和 Direct3D 各完成 14,820 次有向语言切换，目标行首次布局时均可见。另核对 72 次实时切换及 360 次源码视图操作。变速、快速反向、复制和执行框定位的范围见[播放控件](docs/reports/windows/README.md#播放控件)。
- [Python 实验室](docs/reports/windows/README.md#python-全库复测)完整运行了 12,921 组样例，与独立 CPython 对照 4,910,114 个行事件。80 个课例的 248 组样例触及显示上限，部分变量被截取，行号和次序仍完整。
- [Windows 代码视口](docs/reports/windows/README.md#代码视口)共核对 503,157 个位置，其中 403,397 次完整显示，99,760 次折行后高于面板并从行首显示。与 Linux 记录的课例、步骤和源码行逐项相同。两端均未发现目标缺失、偏出屏幕或本来可以显示的目标行被裁切。
- [全榜首例连续回放](docs/reports/windows/README.md#全榜重新播放)在 Windows 软件管线上完成 7,410 轮，共 456,849 个可见步骤和 66,690 次定位。首轮有 105 轮出现超过 50 毫秒的回调间隔。对这 105 轮当场重播时有 4 轮超过阈值，在[独立 Windows 环境](docs/reports/windows/1160/isolated-playback.tsv)有另外 5 轮，最大值 527.5 毫秒。第 643 名 Java 的一次 7,327.3 毫秒停顿在两次复播中均未重现，分别测得 40.4、65.8 毫秒。所有高亮行在首次布局时可见。JavaFX 脉冲间隔无法直接换算为显示器帧率。
- [历史复播](docs/reports/windows/README.md#历史长间隔的最终复核)完成全部 527 条早期长间隔记录、378 次追加换行检查。四个曾延迟显示目标行的课例在复播、换行确认和整库回放中都通过了首次布局检查。各版本的复测数据分开留存。

## 离线互动课件

[课件导出工具](tools/offline-reader/README.md)按真实 Java 教学轨迹生成 1,193 个入口、2,470 套图解、12,921 组样例和 322,610 个可提问步骤。对照三种语言的源码和高亮行，核对全部 940,142 步的图形状态。第 501–1160 名的 [678 组解法对照](docs/reports/portable/method-pairs.tsv)共用 3,245 组样例，每组方法单独计数。

离线 Chromium 测试将同一 HTML 读入空白页面，覆盖 14 种布局，核对 22,230 个源码定位与 7,410 个图解位置。浏览器测试使用内存模拟剪贴板。课件适合看内置样例，运行自选输入与保留学习进度需使用桌面应用。

## 本地复核

在仓库根目录使用 Python 3.11 或更高版本执行，均为只读操作。

~~~bash
python3 -X utf8 -B tools/cloud-check.py --next 10
python3 -X utf8 -B tools/verify-exam-queries.py
python3 -X utf8 -B tools/check-reports.py
~~~

[测试数据说明](docs/reports/README.md)给出按包复核与归档的命令。本次开发包使用[单独归档的安装检查](docs/reports/installer-evidence.tsv)。发行版如重新打包，应另行核对安装程序、便携包、练习包及摘要清单，并重测安装。原有稳定版和用户档案保持不变。
