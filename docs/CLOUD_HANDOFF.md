# AlgoStudio 云端交接

**2026-12-29 · 1.3.0 开发版 · AsyncEchoX/AlgoStudio-Desktop**

接手时先运行下面三条命令。它们只读取仓库内文件，使用 Python 3.11 以上版本的标准库，无需 GUI、个人令牌或用户数据库。

~~~bash
python3 -X utf8 -B tools/cloud-check.py --next 10
python3 -X utf8 -B tools/verify-exam-queries.py
python3 -X utf8 -B tools/check-reports.py --native-only
~~~

当前开发进度见[分批记录](EXPANSION.md)。原始交接提交 `27ceac9` 的结果为 `500/1160 ranked`、`1108 methods`、`1148 lessons`、`6605 cases`、`660 pending`。原有的 10 项 SQL 继续校验，新增数据库题的每种解法也按课件全部样例执行 SQL。第三条命令从存档重建高亮与真实停靠点的顺序，不会启动调试器。将第一条命令的 `10` 改为 `660` 并把标准输出重定向到工作区外的 TSV 文件，就能得到完整待办清单，摘要写入标准错误。

[仓库](https://github.com/AsyncEchoX/AlgoStudio-Desktop) · [云端构建](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/workflows/windows.yml) · [测试进度](../TEST_REPORT.md) · [课件规范](../LESSON_FORMAT.md) · [架构](../ARCHITECTURE.md) · [使用说明](../USER_GUIDE.md)

带 `[handoff]` 标记的仓库所有者推送会在打包及摘要检查通过后，使用同一次运行的 Windows 构建产物恢复各项检查。各作业使用隔离的工作区，分别上传报告。日常开发提交不含这个标记。请勿用旧的待办文件重复提交已核实的耗时回放。

后续按需在推送的最后一条提交标题中选取范围。范围检查和完整桌面检查可以合并在同一条标题里。只允许仓库所有者的推送启动这些作业，所有模式均不发布附件。

- `[audit:521-600]` 对应首尾均包含的名次，举例范围需已全部接入。它在同一 Windows 构建产物上运行这些题目的独立练习、Python 实验室、三语言连续回放与原生调试。一次只选一个连续区间。排名或课例 ID 无效会中止。
- `[prior-gaps]` 在独立的 Windows 环境中读取交接时的 1,301 次榜单回放和 520 题版本的 117 次补充课例回放。复测其中出现过大于 50 毫秒回调间隔的条目。按记录保留原主题、窗口尺寸、语言和速度，核对可见事件、换行、跳转、重复行、布局和定位次数。新批次用 `-RepeatGaps` 在原测试完成后单独保存复测数据。单独复核历史记录使用 `.\tools\continuity.ps1 -RepeatFrom '<回放报告.tsv>'`。复测数据与原记录分开归档，不作新的回放计数。每轮全程回放调整窗口后，先恢复默认分隔比例，避免上一课保留的像素宽度影响本课。历史报告可能来自字体和可用宽度不同的机器。若换行事件数与历史值不同，立即按同一设置再播一次，当前两次必须一致，第二次保存在 `wrap-verification.tsv`。同一轮的即时复测仍要求与首次回放换行数完全一致。两种复测均逐步检查可见性、实际高亮和完整顺序。
- `[recheck-gaps]` 适用于固定分隔比例前的 520、650、780 题版本新增的榜单回放。先将三个版本各自的三语言首轮报告归入 `docs/reports/windows` 下对应的数字目录，文件名为 `java-playback.tsv`、`cpp-playback.tsv`、`python-playback.tsv`。选择程序会按版本核对首轮课例和语言，检查计时及可见事件，排除交接时已有的记录，再按语言复测回调间隔超过 50 毫秒的课例。
- `[lab-all]` 在进程运行组件更新后重测全库 Python 实验室。按当前题面索引行号轮流分给六个独立的 Windows 作业，包含所有榜外课例。与 `[audit:…]` 合用时替代该区间单独的 Python 实验室作业，其他检查仍遵循名次区间。六份报告都要与本次导出源码和样例摘要匹配，按课例与样例序号去重后核对完整性。
- `[desktop]` 适用于最终候选构建。它核对全部样例的可见步骤、两套图形设置下的切换和变速、实时切换、代码列表、学习速度、视口、名次、分组、其他课程和隔离升级。实际渲染管线以系统图形作业的 Prism 日志为准。
- `package-evidence` 仅在四个文件全部通过审查后生成。内含安装程序、便携版、练习包的 `SHA256SUMS.txt` 和练习包逐文件清单 `exercise-files.tsv`，可逐项比较源文件、讲义、输入、预期输出的路径、字节数和 SHA-256。清单本身不代表课程已运行。
- 同一运行中的每个作业独立保存报告。按语言、课例和样例键核对结果。新增范围的回放需要和上一次通过的范围合并，不能直接覆盖全部报告。

## 原始交接的界线

- 本次提交源码和进度。已安装的稳定版继续保留，未将中间安装包作为正式版发布。待三语言和最终安装验收全部通过，再更新本机至 1.3.0。保留旧数据、草稿、笔记和之前发布的版本。
- 题库已有三档入口和算法分类。前 100 题有 279 种解法，前 300 题有 697 种，前 500 题有 1,108 种。每种解法提供 Java、C++、Python。前 500 共 126 道简单、295 道中等、79 道困难，按首选解法分为 70 组。
- [2026-12-29 总榜快照](codetop-20261229.tsv)来自 [CodeTop 默认总榜](https://codetop.cc/)，共有 1,160 个不同题目标识。只收录题号、排名、题名、难度、出现次数和可用的力扣路径。补充题及缺失路径以 `-` 表示。排名与次数有时效性。本次后续范围为 **501–1,160，共 660 题**，其中简单 178、中等 349、困难 133。仅写进快照的题目不计为可运行课程。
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

## 恢复 Windows 验收

使用独立、路径较短的干净目录，根目录为仓库顶层。不要从上版成品、临时 `stage` 或另一个提交拼装应用。先检查已有的 x64 JDK 21、PowerShell、可用的 Python 3.11+ 和磁盘。新工具需另行确认。可直接使用本次 GitHub 构建中通过审查的程序和练习包，也可以在 Windows 下执行 `.\build.cmd`。以下路径假设便携版已解压到 `dist\AlgoStudio`，练习包在 `dist\AlgoStudio-Exercises.zip`，安装程序、便携 ZIP 和校验清单放在同一 `dist` 目录。验证时使用可信代码与临时测试档案。

### 先复用已核实的工作

[检查点](reports/handoff)对应这次交接的源程序。课件或相关模块发生变化后，先补测受影响范围。每个长任务单独运行，保存每次输出的报告路径。计时期间关闭其他编译、录屏与并行 UI 测试。

~~~powershell
# 实验室会按程序和输入摘要跳过旧版中相同且成功的项
.\tools\python-audit\run.ps1 -Mode All -ChangedSince .\docs\reports\handoff\python-lab.tsv

# 复用经核实的独立课例。程序、模板或任一输入输出变化都会触发复测
python -X utf8 -B tools/check-exercises.py --all-files --jobs 1 --reuse docs/reports/handoff/exercise-checkpoint.tsv

# 分别运行。在每条命令完成后核对报告，再开始下一条
.\tools\continuity.ps1 -CodeTop -AuditLanguage JAVA -LessonIds .\docs\reports\handoff\java-pending.txt
.\tools\continuity.ps1 -CodeTop -AuditLanguage CPP -LessonIds .\docs\reports\handoff\cpp-pending.txt
.\tools\continuity.ps1 -CodeTop -AuditLanguage PYTHON
.\tools\continuity.ps1 -OtherCourses
~~~

1. 独立练习只对可信检查点启用 `--reuse`。逐课检查 9 份源文件和样例的相对路径与 SHA-256。已确认的前 584 课例共 3,338 组样例，其余 564 课例待跑。工具链变化或独立审计时移除 `--reuse`。输出为 `build/reports/exercise-check.tsv`。
2. 高亮回放把 [1,301 条现有行](reports/handoff/playback.tsv)和新增结果按 `language + lesson` 唯一键合并。Java 还差 795 条，C++ 120 条，Python 1,108 条。限定解法时也会先挂载该题的首选解法再切换。要求共 3,324 条、三语言各 1,108 条，另有 120 条非榜单回放。解法、首个输入、视图或动画逻辑变化的条目追加复测，保留原始记录。按题重测示例为 `.\tools\continuity.ps1 -CodeTop -Ranks "192,252" -AuditLanguage CPP`。
3. Python 调试基线中有 36 课例的 224 个输入对应修改前的程序，应触发复跑。保留 [hashmap-chain 首次失败记录](reports/handoff/python-retry.tsv)供排查。已单课复验 5 项通过。
4. 真实调试行序的生成方式见[原生检查](../tools/native-audit/README.md)。当前快照每种语言各覆盖 574,970 步。C++ 的第 192 名分桶法和第 252 名 BFS 修改过返回语句，核对时重点留意最后一行。不要为了通过测试放宽行号顺序。

### 补齐发布前检查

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
- 首次验收的目标为 19,815 个三语言样例和 6,888 个有向切换。本次数量有调整时根据课程清单重新计算，核对丢失项和重复项。按[报告说明](reports/README.md)逐项替换旧资料，只有汇合完成后才运行 `python -X utf8 -B tools/check-reports.py`。若使用 `--exercises`，还需要生成完整的 `incremental-audit.zip`。交接提交未生成该最终归档。
- 用 `.\tools\verify-upgrade.ps1 -PreviousDir '上一版已解压的应用目录'` 测试隔离档案的升级，检查标签、笔记、输入、草稿和设置。完成后执行 `python -X utf8 -B tools/installer/audit-release.py dist --version 1.3.0`，核对文件、摘要与敏感数据。只有这些检查都通过后，才在用户电脑正常保存、关闭旧窗口并升级，随后核对版本、快捷方式和学习记录。云端任务无权直接更新用户电脑。

## 扩充至 CodeTop 全量

优先使用上述快照的题目标识匹配，保留既有 lesson ID，以免已有学习记录失去关联。第 501 名是力扣 449「序列化和反序列化二叉搜索树」，第 502 名是力扣 1353「最多可以参加的会议数目」。建议先做 501–510，检验从导入到回放和导出的全流程，再按连续区间扩展。每批独立提交，便于恢复或定位回归。

| 可复用名次 | 现有课例 | 接入时核对 |
|---|---|---|
| 519、530、593 | `cookies`、`climb-cost`、`next-greater` | 补齐其他方法和共同输入 |
| 1100、1136 | `union-find`、`fixed-window` | 确认接口、边界与题意一致 |
| 1151 | `fenwick`、`segment-tree` | 同一题的两种候选解，合并题目时保留两份课例 |

以上 7 个课例对应 6 个名次。只在完全核实后迁入正式题单，同时移除重复的 DIRECT 入口。RELATED 只是相关教学内容。题号相似、同标题、同 slug、同算法均不能作为自动去重依据。

### 每批的修改顺序

1. 从 `tools/cloud-check.py --next N` 获取下一批，检查题号、次数、题名、题型和可用链接。更新快照时保留旧文件及日期，按题目标识做差异表。不要用当前名次替换已有课例 ID，也不要把缺失的次数当作 0。
2. 在 [resources](../algo-library/src/main/resources) 下新增连续段，例如 `codetop501-510.tsv`。沿用现有 11 列顺序，依次为排名、题目标识、难度、次数、原课例、首选课例、显示题名、首选分类、历史补充标志、选择理由、原榜题名。原课例与首选课例可以不同。同步更新 `solutions.tsv`，首选解法排在该题第一位，每题至少两种有实质差异的方法。写明适用前提、时间和空间权衡，原有其他方法保留。
3. 每种方法按[课件规范](../LESSON_FORMAT.md)补齐 `lessons/<id>.algo`、`cpp/<id>.cpp`、`python/<id>.py`。Java 由课件编织生成，C++ 与 Python 行标记必须对应同一教学事件。提供可复制的独立中文题意、输入输出、至少三组样例及边界、反例、证明、复杂度、力扣直达链接。核实有代码随想录讲解再填 `tutorials.tsv`，区分原题、相关题与专题。更新 `questions.tsv`，避免复制他人完整题解。
4. 补齐表格后先运行 `python3 -B tools/cloud-check.py --write-index`，审核并提交 [catalog.properties](../tools/installer/catalog.properties)。该清单列出各连续段和预期数量，供应用、索引、安装包审查共用。日常检查不带写入选项。维护 [CodeTop.java](../algo-library/src/main/java/cn/algostudio/library/CodeTop.java) 的加载逻辑与 `top500()` 语义。扩容后 `top500()` 已固定为前 500 条，`all()` 返回当前已完成的题目。同步维护 `CodeTopFrequency`、`Catalog` 和 [Sidebar.java](../algo-desktop/src/main/java/cn/algostudio/desktop/Sidebar.java)。保留 100、300、500 快捷入口，在算法分类和全量榜单中展示已完成题目，搜索支持四位名次。未完成题目不显示为可播放。
5. 搜索 `500`、`1108`、`1148`、`6605` 等旧断言，按用途区分固定榜单大小和动态总数。尤其检查 `CodeTopTest`、`CourseRelease`、`RankUiAudit`、`ContinuityAudit`、`tools/continuity.ps1` 的三位排名表达式和计数，以及 `tools/check-oracles.py` 的参考范围。为新增题配置 [独立参考实现](../tools/references)，对合法多答案、原地修改、溢出、随机数和状态对象分别制定判定条件。
6. 运行目录检查、算法测试和独立判定。以可信练习包执行 `python -X utf8 -B tools/check-oracles.py --zip dist/AlgoStudio-Exercises.zip --only 499 500` 可检查当前样例流程，接入新参考后改为本批名次。执行 `tools/codetop-guide.py`、`tools/question-guide.py` 更新索引，用 `--check` 校验。通过构建刷新覆盖表。最后做 Java、C++、Python 的逐步调试与真实回放，再更新文档和报告。
7. 若分工并行，按课例范围或语言文件划分写入权限，公共 TSV、编织器、UI、构建脚本和合并报告只由一人修改。实机帧率测试与其他重载任务串行。提交前排除个人学习库、备份、令牌、构建缓存、运行日志和未核验的安装程序。

## 给下一个云端会话的任务

> 从本仓库的 docs/CLOUD_HANDOFF.md 接续。先核对开发版与检查点，运行无界面检查，在 Windows 环境恢复未完成的 1.3.0 验收。将 2026-12-29 快照内的第 501–1,160 题逐批接入，保留前 100、300、500 及按最优解分类入口。每题多解法、三语言、次数、题面、链接、动画与连续高亮的要求不变。复用有效记录，不重复跑未改动的长测。未完成项目写明缺口，全部验收通过前不安装、不发布。

