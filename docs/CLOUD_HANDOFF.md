# AlgoStudio 云端交接

**2027-01-01 · 1.3.1 · AsyncEchoX/AlgoStudio-Desktop**

### 1.3.1 的公司榜与牛客题库

[最新发布](https://github.com/AsyncEchoX/AlgoStudio-Desktop/releases/latest)提供安装程序、免安装版、三语言练习包和校验清单。下载后按 [README](../README.md#核对文件) 核对。安装程序与便携包内含 972 讲、公司榜、离线工作簿和图文说明。使用方法见[公司题单](nowcoder/README.md)。

在仓库根目录运行 `python3 -X utf8 -B tools/nowcoder_check.py` 和 `python3 -X utf8 -B tools/check-interview-evidence.py` 复核题库与来源。审核代码后，可在 JDK 21 下加 `--java all` 运行前一脚本的 Java 示例。核对发行文件时参照[发布文件的复核](../README.md#发布文件的复核)。原有 1.3.0 的报告与历史安装包保持原版本号。

核对原算法题库时运行下面三条命令。它们只读取仓库内文件，使用 Python 3.11 以上版本的标准库，无需 GUI、个人令牌或用户数据库。

~~~bash
python3 -X utf8 -B tools/cloud-check.py --next 10
python3 -X utf8 -B tools/verify-exam-queries.py
python3 -X utf8 -B tools/check-reports.py --native-only
~~~

[2026-12-29 总榜](codetop-20261229.tsv)已全部接入。首条命令应报告 `1160/1160 ranked`、`2437 methods`、`2470 lessons`、`12921 cases` 和 `0 pending`，标准输出只有 TSV 表头。第二条在内存数据库中核对 21 题的 42 份 SQL，第三条按三种语言分别重建 940,142 步的高亮与调试停靠顺序。它们不需要启动桌面应用或调试器。

[原始交接](https://github.com/AsyncEchoX/AlgoStudio-Desktop/blob/27ceac9cf1f5f159ced03326bbdfbbb0b5b06d70/docs/CLOUD_HANDOFF.md)记录前 500 题的开发基线与当时待办。[分批记录](EXPANSION.md)列出新增 66 批的算法检查与逐课结果。[Windows 验收](reports/windows/README.md)列出已经核实的构建和独立实测。当前整体验收以[测试报告](../TEST_REPORT.md)为准。请勿照原始清单重新接入相同题目，也不要用旧版的待办列表启动全量回放。

[仓库](https://github.com/AsyncEchoX/AlgoStudio-Desktop) · [云端构建](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/workflows/windows.yml) · [测试进度](../TEST_REPORT.md) · [课件规范](../LESSON_FORMAT.md) · [架构](../ARCHITECTURE.md) · [使用说明](../USER_GUIDE.md)

### 1.3.0 的分类、面试与 SQL

原版 Windows 下载与校验文件见[1.3.0 发行页](https://github.com/AsyncEchoX/AlgoStudio-Desktop/releases/tag/v1.3.0)。该版本按最优解与 CodeTop 范围交叉筛选，面试模块有 69 讲。26 道手写查询题使用 `algo-desktop/src/main/resources/sql-samples.json` 和同目录的 `sql-worker.py`。修改题库时请同时核对 [SQL 判题](../tools/SqlJudgeAudit.java)与[桌面交互](../tools/SqlPracticeAudit.java)。上面的 `verify-exam-queries.py` 针对 CodeTop 数据库题，面试题的验证结果另见[专项报告](../TEST_REPORT.md#分类面试讲解与-sql-双样例)。

### 早期全榜 Windows 构建

[已验证的 Windows x64 开发包](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52600907201/artifacts/18184548488)对应提交 [a876a53](https://github.com/AsyncEchoX/AlgoStudio-Desktop/commit/a876a536a5e2cd6eaa668d1a927e199503d6260c)。核对[构建清单](reports/windows/1160/installer/package.tsv)和[安装实测](reports/windows/README.md#安装检查)。该版本保留开发版身份，未修改用户档案或发布正式版。不要使用 52572310802 的旧安装程序。历史回放诊断仅复用经过核对的便携版。

整套测试报告已汇合，包含[7,410 轮首例回放](reports/windows/README.md#全榜重新播放)、[历史复测](reports/windows/README.md#历史长间隔的最终复核)和[练习包增量归档](reports/incremental-audit.zip)。首轮的三条命令可以快速核对题库、SQL 与停靠顺序。完整复核再运行 `python3 -X utf8 -B tools/check-reports.py`。已有相应练习包时，使用[带练习文件的检查](reports/README.md#核验完整练习包)。

## Windows 云端作业

带 `[handoff]` 标记的推送用于最初从 500 题恢复验收，仅作历史记录。后续按需在推送的最后一条提交标题中选取范围。范围检查和完整桌面检查可以合并在同一条标题里。只有仓库所有者的推送会启动这些作业。所有检查均使用同一次构建中通过审查的安装程序和压缩包，作业各自隔离并上传报告，不执行发布。

- `[audit:521-600]` 对应首尾均包含的名次，举例范围需已全部接入。它在同一 Windows 构建产物上运行这些题目的独立练习、Python 实验室、三语言连续回放与原生调试。一次只选一个连续区间。排名或课例 ID 无效会中止。
- `[play-all]` 用于编辑器、动画或课程布局变化后，检查新构建的每一课。Java、C++、Python 每种语言按全榜名次连续分成八组，使用同一构建、全榜原始位置和默认分隔比例。每组从首个样例第一步连续播放到最后一步，再测九次定位，并当场复播回调间隔超过 50 毫秒的条目。另含榜外课例，和 `[desktop]` 合用时只执行一次。可与 `[audit:…]` 合用，后者仍独立保存增量检查。验收时三语言均须覆盖每种解法，复播和增量不重复计入总数。
- `[prior-gaps]` 在独立的 Windows 环境中读取交接时的 1,301 次榜单回放和 520 题版本的 117 次补充课例回放。复测其中出现过大于 50 毫秒回调间隔的条目。按记录保留原主题、窗口尺寸、语言和速度，核对可见事件、换行、跳转、重复行、布局和定位次数。新批次用 `-RepeatGaps` 在原测试完成后单独保存复测数据。单独复核历史记录使用 `.\tools\continuity.ps1 -RepeatFrom '<回放报告.tsv>'`。复测数据与原记录分开归档，不作新的回放计数。每轮全程回放调整窗口后，先恢复默认分隔比例，避免上一课保留的像素宽度影响本课。历史报告可能来自字体和可用宽度不同的机器。若换行事件数与历史值不同，立即按同一设置再播一次，当前两次必须一致，第二次保存在 `wrap-verification.tsv`。同一轮的即时复测仍要求与首次回放换行数完全一致。两种复测均逐步检查可见性、实际高亮和完整顺序。
- `[replay-history]` 后接空格并置于提交标题最前面，仅供仓库所有者在 `codex/codetop-expansion` 分支复现历史故障。此项独立运行 Linux 逻辑检查和八组 Windows 回放，不再打包。使用运行 52549810499 通过文件审查的 1,120 题程序，[先核对四份文件](../tools/playback-history.py)的长度与摘要，再从上述 1,418 条旧记录按原顺序取出 527 条长间隔样本。只使用本批独立报告。原构建产物过期后，改用新构建的 `[prior-gaps]` 复测，不要更改摘要以接受其他版本。
- `[replay-gaps]` 的分支与标题格式同上。使用[全榜回放的原始构建](reports/windows/1160/package.tsv)和一台新 Windows 虚拟机，复测全榜首例回放中出现过超过 50 毫秒回调间隔的全部条目，包括当场重播时未再次出现长间隔的条目。先核对 7,311 条榜单和 99 条榜外记录与当场重播的对应关系。另存结果，保留前两次测量。
- `[recheck-gaps]` 适用于固定分隔比例前的 520、650、780 题版本新增的榜单回放。先将三个版本各自的三语言首轮报告归入 `docs/reports/windows` 下对应的数字目录，文件名为 `java-playback.tsv`、`cpp-playback.tsv`、`python-playback.tsv`。选择程序会按版本核对首轮课例和语言，检查计时及可见事件，排除交接时已有的记录，再按语言复测回调间隔超过 50 毫秒的课例。
- `[lab-all]` 在进程运行组件更新后重测全库 Python 实验室。按当前题面索引行号轮流分给六个独立的 Windows 作业，包含所有榜外课例。与 `[audit:…]` 合用时替代该区间单独的 Python 实验室作业，其他检查仍遵循名次区间。六份报告都要与本次导出源码和样例摘要匹配，按课例与样例序号去重后核对完整性。
- `[desktop]` 适用于最终候选构建。它核对全部样例的可见步骤、两套图形设置下的切换和变速、实时切换、代码列表、学习速度、视口、名次、分组、其他课程和隔离升级。独立的安装检查仅允许在一次性的 GitHub 托管 Windows 机器运行，检测到已有程序、注册项、快捷方式或档案时拒绝安装。它先用小型测试包验证目录冲突和故障回滚，再用本次安装包检查版本、快捷方式、内置环境及卸载后测试档案的完整性。实际渲染管线以系统图形作业的 Prism 日志为准。
- `[desktop]` 还会复测[修正栈动作的 5 个课例](../tools/native-audit/teaching.txt)。对应的 `handoff-teaching` 包内有三语言回放、长间隔复播和真实调试记录。按[指定课例复核](../tools/native-audit/README.md#指定课例的动作复测)检查，与增量名次区间分开统计。
- `[reader]` 在正常完成 Windows 构建后附加[离线互动课件](../tools/offline-reader/README.md)。它使用本次编译的课件及本次练习包，按样例比对三语言行号、源文件与输入输出，在 Node.js 中复核图解，再独立上传 `AlgoStudio-Reader`。它与安装包、便携版及正式发布入口分开。浏览器测试从源码手动运行。
- `[installer-fixture]` 放在标题最前并紧跟空格，仅在所有者推送到 `codex/codetop-expansion` 时单独用测试档案验证安装器源码。测试包使用随机目录和模拟注册项，不能作为正式安装证据。
- `[installer]` 让新构建单独运行隔离安装作业。只修改安装程序时可另加 `[compare-images]`，在上述开发分支独立[比对便携版](../tools/installer/compare-portable.py)。先验证旧包的四个文件及新包的摘要，再核对练习包和两版应用每一个文件。每项差异均保留原始摘要，区分指南、JAR 条目一致、可执行文件编译时间及校验字段差异。无法解释的差异需查明，并按实际变化复测。旧文件不会用于生成新包。
- `[installer-check]` 放在提交标题最前并紧跟空格，限仓库所有者推送到 `codex/codetop-expansion`。用于重新验证[运行 52600907201](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52600907201)的安装检查。使用该次运行的原始产物和[对应的文件清单](reports/windows/1160/installer/package.tsv)，在一次性的 GitHub 托管 Windows 环境中核对四个文件，再运行同一套隔离测试。此入口不生成新的安装程序，不能用来验证后来修改的安装程序。原产物到期后应从相应源码干净构建并检查新文件。
- `[reports]` 在已有整套验收记录时使用。在干净的 Windows 构建上用新导出的练习包运行 `tools/check-reports.py --exercises`，再用 `tools/verify-download.ps1` 核对练习包的字节数和 SHA-256。它读取已归档的界面、调试、升级和安装结果，不会重新启动这些长任务。课件、程序或工具链发生变化时应先更新相关验收记录，再作归档核对。
- `package-evidence` 仅在四个文件全部通过审查后生成。内含安装程序、便携版、练习包的 `SHA256SUMS.txt` 和练习包逐文件清单 `exercise-files.tsv`，可逐项比较源文件、讲义、输入、预期输出的路径、字节数和 SHA-256。清单本身不代表课程已运行。
- 同一运行中的每个作业独立保存报告。按语言、课例和样例键核对结果。新增范围的回放需要和上一次通过的范围合并，不能直接覆盖全部报告。

## 题库与升级边界

- 前 100、300、500 名各有 279、697、1,108 种解法。全榜共 304 道简单、644 道中等、212 道困难，首选解法共 107 组。其他 33 个课例包括 28 个关联练习和 5 个未收录课例。算法分类入口同时保留榜外课程。
- [总榜快照](codetop-20261229.tsv)来自 [CodeTop 默认总榜](https://codetop.cc/)。接续完成第 501 至 1160 名的 660 道题，其中简单 178、中等 349、困难 133。保留题号、排名、题名、难度、出现次数和可用的力扣路径。补充题及缺失路径以 `-` 表示，排名与次数有时效性。
- [现行力扣路径对照](codetop-link-aliases.tsv)按[力扣公开目录](https://leetcode.cn/api/problems/all/)核对。第 317、772、861、972 名的链接已更名。第 908 名的原始标识是 1485，快照题名及路径均指向现行力扣 1484「按日期分组销售产品」。保留原标识和频次，带 # 的题号查询使用力扣现行编号。补充题仍只提供标明关联关系的练习。
- 桌面程序使用 JavaFX，图形界面需要 Windows x64 桌面会话。Linux 可以维护课件、运行算法测试、复核调试记录。GitHub Actions 生成测试报告和可下载的 Windows 构建产物，不会提供常驻网页界面。没有发布新 Release 的操作。

## 云端工作方式

在仓库根目录使用 JDK 21 与随仓库提供的 Gradle Wrapper。首次编译需能够访问 Gradle 和 Maven 依赖。已有依赖缓存时可以加 `--offline`。已有 Python 和 JDK 时无需系统级 Gradle。Windows 请使用 `python`、`.\gradlew.bat`。先用下列任务执行题单、教学帧、题面、解法一致性和教程的 Java 逻辑检查。

~~~bash
./gradlew --no-daemon --no-parallel --max-workers=2 :algo-library:test \
  --tests '*CodeTopTest' --tests '*DenseTraceTest' --tests '*QuestionTest' \
  --tests '*TutorialTest' --tests '*SolutionComparisonTest' \
  --tests '*PythonCourseTest.descriptionsMatchPythonSemanticsAndKeepLiteralInputTokens' \
  --tests '*TreeLessonsTest.repeatedTreeTracesKeepTheirNodeOrder' --tests '*PracticeAnswersTest'
~~~

[工作流](../.github/workflows/windows.yml)的 Linux 作业执行以上检查，Windows 作业运行完整构建脚本和安装包审查。手动执行普通构建时保留 `release_artifact` 空白。查看与当前提交 SHA 相同的运行，核对每项作业状态。操作系统、依赖、原生可执行文件或调试器变化时，重做对应运行测试。下载构建产物后先用同一产物内的 `SHA256SUMS.txt` 核对，再做 Windows 交互验收。发布附件的手动入口仅供后续明确批准的正式发版使用。

## 重做 Windows 验收

使用独立、路径较短的干净目录，根目录为仓库顶层。不要从上版成品、临时 `stage` 或另一个提交拼装应用。先检查已有的 x64 JDK 21、PowerShell、可用的 Python 3.11+ 和磁盘。可直接使用本次 GitHub 构建中通过审查的程序和练习包，也可以在 Windows 下执行 `.\build.cmd`。以下路径假设便携版已解压到 `dist\AlgoStudio`，练习包在 `dist\AlgoStudio-Exercises.zip`，安装程序、便携 ZIP 和校验清单放在同一 `dist` 目录。验证时使用可信代码与临时测试档案。

### 按变更范围复测

[交接检查点](reports/handoff)保留历史调试与回放记录。当前批次通过条件如下。

1. 独立练习只对可信检查点启用 `--reuse`。按课核对九份代码、样例的路径和摘要，工具链或运行行为变化时重新执行。对 1.2.0 和交接版本的对照见[升级复测](reports/upgrade/README.md)。
2. 回放按语言与课例唯一计数。全榜每种语言各 2,437 条，另有榜外 33 条，三种语言合计 7,410 条。按题重测示例为 `.\tools\continuity.ps1 -CodeTop -Ranks "192,252,1151,1160" -AuditLanguage CPP -RepeatGaps`。解法、首个输入、视图或动画逻辑变化时补测相应条目。历史大间隔与换行确认另行存档。
3. Python 实验室核对源码和输入输出摘要，保留[首次失败与重试记录](reports/handoff/python-retry.tsv)。本次涉及运行进程的变化，整库按六个独立作业复测。
4. 调试行序按[原生检查](../tools/native-audit/README.md)生成。交接记录覆盖 1,148 课例，新增归档覆盖 1,322 课例。`union-find` 与 `segment-tree` 在[独立复测目录](reports/upgrade/native)有新记录。原记录也要通过，汇总时每个样例只算一次。不能为了通过测试放宽行号顺序。

### 发布前复查

~~~powershell
.\tools\continuity.ps1 -SampleSteps
.\tools\continuity.ps1 -RankSearch
.\tools\continuity.ps1 -LanguageSwitches
.\tools\continuity.ps1 -LanguageSwitches -SystemGraphics
.\tools\continuity.ps1 -LiveSwitches -SystemGraphics
.\tools\continuity.ps1 -Listings -SystemGraphics
.\tools\continuity.ps1 -StudySpeed -SystemGraphics
.\tools\viewport-audit\audit.ps1 -Mode All
~~~

- 在软件渲染和系统图形下分别运行 `.\tools\continuity.ps1`，再逐项加上 `-SpeedChanges`、`-Slides`、`-RapidSteps`。系统图形选项为 `-SystemGraphics`，从日志确认实际渲染管线。关注跨页、换行、快速反向、复制、切换语言、0.5× 与 0.75×。在空闲条件复测脉冲间隔异常的课例。不要把软件渲染结果标成 Direct3D。
- 核对 38,763 个三语言样例的可见步骤，以及每种图形设置 14,820 个有向语言切换。检查缺失项和重复项，按[报告说明](reports/README.md)逐项核对证据。完整汇合后使用 `python -X utf8 -B tools/check-reports.py`，另带 `--exercises` 核对包内文件与 `incremental-audit.zip`。
- 用 `.\tools\verify-upgrade.ps1 -PreviousDir '上一版已解压的应用目录'` 测试隔离档案的升级，检查标签、笔记、输入、草稿和设置。完成后执行 `python -X utf8 -B tools/installer/audit-release.py dist --version 1.3.0`，核对文件、摘要与敏感数据。只有这些检查都通过后，才在用户电脑正常保存、关闭旧窗口并升级，随后核对版本、快捷方式和学习记录。云端任务无权直接更新用户电脑。

## 保留学习记录的课例迁移

按题目标识核实后，7 个旧课例从独立入口迁入 6 道总榜题。原 ID 不变。同题各方法仍分开保存代码和学习记录。

| 名次 | 保留的课例 ID | 约定 |
|---|---|---|
| 519、530、593 | `cookies`、`climb-cost`、`next-greater` | 各增一种方法，共用题目输入 |
| 1100 | `union-find` | 使用力扣 323 边列表接口，与邻接矩阵题 547 分开 |
| 1136 | `fixed-window` | 同一输入可比较滑动窗口和前缀和 |
| 1151 | `fenwick`、`segment-tree` | 统一为至多 32 个整数，区间和用宽整数 |

### 今后更新题单时

1. 从 `tools/cloud-check.py --next N` 获取下一批，检查题号、次数、题名、题型和可用链接。更新快照时保留旧文件及日期，按题目标识做差异表。不要用当前名次替换已有课例 ID，也不要把缺失的次数当作 0。
2. 在 [resources](../algo-library/src/main/resources) 下新增连续段，例如 `codetop501-510.tsv`。沿用现有 11 列顺序，依次为排名、题目标识、难度、次数、原课例、首选课例、显示题名、首选分类、历史补充标志、选择理由、原榜题名。原课例与首选课例可以不同。同步更新 `solutions.tsv`，首选解法排在该题第一位，每题至少两种有实质差异的方法。写明适用前提、时间和空间权衡，原有其他方法保留。
3. 每种方法按[课件规范](../LESSON_FORMAT.md)补齐 `lessons/<id>.algo`、`cpp/<id>.cpp`、`python/<id>.py`。Java 由课件编织生成，C++ 与 Python 行标记必须对应同一教学事件。提供可复制的独立中文题意、输入输出、至少三组样例及边界、反例、证明、复杂度、力扣直达链接。核实有代码随想录讲解再填 `tutorials.tsv`，区分原题、相关题与专题。更新 `questions.tsv`，避免复制他人完整题解。
4. 补齐表格后先运行 `python3 -B tools/cloud-check.py --write-index`，审核并提交 [catalog.properties](../tools/installer/catalog.properties)。该清单列出各连续段和预期数量，供应用、索引、安装包审查共用。日常检查不带写入选项。维护 [CodeTop.java](../algo-library/src/main/java/cn/algostudio/library/CodeTop.java) 的加载逻辑与 `top500()` 语义。扩容后 `top500()` 已固定为前 500 条，`all()` 返回当前已完成的题目。同步维护 `CodeTopFrequency`、`Catalog` 和 [Sidebar.java](../algo-desktop/src/main/java/cn/algostudio/desktop/Sidebar.java)。保留 100、300、500 快捷入口，在算法分类和全量榜单中展示已完成题目，搜索支持四位名次。未完成题目不显示为可播放。
5. 搜索 `500`、`1108`、`1148`、`6605` 等旧断言，按用途区分固定榜单大小和动态总数。尤其检查 `CodeTopTest`、`CourseRelease`、`RankUiAudit`、`ContinuityAudit`、`tools/continuity.ps1` 的三位排名表达式和计数，以及 `tools/check-oracles.py` 的参考范围。为新增题配置 [独立参考实现](../tools/references)，对合法多答案、原地修改、溢出、随机数和状态对象分别制定判定条件。
6. 运行目录检查、算法测试和独立判定。以可信练习包执行 `python -X utf8 -B tools/check-oracles.py --zip dist/AlgoStudio-Exercises.zip --only 499 500` 可检查当前样例流程，接入新参考后改为本批名次。执行 `tools/codetop-guide.py`、`tools/question-guide.py` 更新索引，用 `--check` 校验。通过构建刷新覆盖表。最后做 Java、C++、Python 的逐步调试与真实回放，再更新文档和报告。
7. 若分工并行，按课例范围或语言文件划分写入权限，公共 TSV、编织器、UI、构建脚本和合并报告只由一人修改。实机帧率测试与其他重载任务串行。提交前排除个人学习库、备份、令牌、构建缓存、运行日志和未核验的安装程序。
