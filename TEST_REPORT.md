# AlgoStudio 1.3.0 开发版测试记录

**2026-12-29 交接，发布验收尚未完成。** 此次提交保留源码、测试工具和已核实的结果。请从[云端交接](docs/CLOUD_HANDOFF.md)继续，暂缓升级用户电脑、打标签和发布安装包。正式版 1.2.0 的报告可以在[基线提交](https://github.com/AsyncEchoX/AlgoStudio-Desktop/blob/b4c146a13c4b740d3f59aae455aba932cd6f7a6a/TEST_REPORT.md)查看。

## 云端增量验证

[分批记录](docs/EXPANSION.md)列出后续题目在 Linux 的独立编译、判定、教学回放和真实停靠顺序。下表保留交接时的口径。[Windows x64 分批验收](docs/reports/windows/README.md)按提交列出 Windows 单元测试、画布、安装包及隔离升级证据。

[无界面回归](docs/reports/portable/README.md)单列 GitHub 与隔离 Linux 的结果。交接的 584 课例、3,338 组样例已在 520 题版本中逐课复核文件摘要。从 520 扩充至 780 时，原有程序、模板和输入输出内容保持一致。

## 前 500 名交接基线

| 项目 | 结果 | 检查依据 |
|---|---|---|
| 课程目录 | CodeTop 前 500 题有 1,108 种解法，另有 40 个课例。三语言共用 6,605 组输入 | [总榜数据](docs/codetop-20261229.tsv) · [题库检查](tools/cloud-check.py) |
| JUnit | 一次完整构建运行 50 个套件、21,128 项测试，跳过、失败和错误均为 0。后续单独检查了新增的解法讲义差异断言以及受影响的讲义测试 | [构建汇总](docs/reports/tests.tsv) · [CodeTopTest](algo-library/src/test/java/cn/algostudio/library/CodeTopTest.java) |
| 算法参考值 | Python 独立参考程序对 974,679 组输入执行 2,092,427 次比较，覆盖 500 个名次的 1,108 种解法 | [逐题汇总](docs/reports/oracles.tsv) · [检查入口](tools/check-oracles.py) |
| 跨语言一致性 | C++、Python 各核对 128,576 组固定种子随机输入、6,605 组样例、6,605 组模板和 3,970 组补充输入。末轮修改后单独复测 C++ 43 个、Python 36 个课例的相关范围 | [C++](docs/reports/cpp-parity.tsv) · [Python](docs/reports/python-parity.tsv) |
| 原生执行顺序 | 三种语言各 6,605 个样例。每种语言 574,970 步，连续同一行合并为 542,676 组，均能在真实执行记录中按顺序找到 | [原始事件](docs/reports/native-events.zip) · [JDI](docs/reports/java-lines.tsv) · [GDB](docs/reports/native-lines.tsv) · [CPython](docs/reports/python-lines.tsv) |
| 绘制 | 三种画布尺寸和主题合计 1,724,910 帧、7,092,381 次绘制、75,222 次快照 | [渲染报告](docs/reports/renderer-audit.txt) |
| 侧栏与演示 | 27 组折叠及展开检查。第 500 题保留 0.75× 三语言切换演示和行号 | [分组](docs/reports/sidebar-groups.tsv) · [示例](docs/screenshots/codetop-500-playback.png) · [行号](docs/reports/codetop-500-playback.tsv) |
| 讲义与 SQL | 已核对 1,148 份讲义、2,566 个解法跳转和 588 个代码随想录跳转。第 421 名的两份查询在 SQLite 中通过 10 个例子 | [题目说明](docs/QUESTIONS.md) · [查询检查](tools/verify-exam-queries.py) |

本表合并基线和按修改范围复测的结果。末轮有讲义与程序变化，尚未对最终打包版本完成整轮回归。按顺序命中源码行只能证明教学事件与执行对应。连续播放、滚屏、折行和停稳耗时还要在真实图形会话下检验。JavaFX 脉冲间隔不能直接当作显示器帧率。

## 中断点和剩余工作

| 范围 | 已留存 | 后续 |
|---|---|---|
| CodeTop 8× 真机回放 | Java 313 条，C++ 988 条，合计 1,301 条、73,000 个可见事件。第 192、252 名改动的 C++ 解法已重放 | Java 795 条，C++ 120 条，Python 1,108 条。另有 40 个非榜单课例需三语言回放 |
| 独立练习 | 单工作进程按目录顺序运行。只采用最后一个显示零错误的完整检查点，584 个课例、3,338 组输入。后续有变化的 83 份文件单独检查通过，其中 37 份落在该前缀内 | 新包逐课核对源文件和样例的摘要。若均吻合，继续其余 564 个课例；不吻合的课例自动重测 |
| Python 调试实验室 | 6,605 条旧输入记录。hashmap-chain 第 2 例首次判题未完成，单课 5 例重试通过，保留两次记录 | 36 个课例修改了源程序，至少 224 条样例须在最终构建复查 |
| 最终验收 | 当前课件和工具已交接 | 补齐逐样例界面、切语言、速度、拖选、搜索、视口和升级测试。校验最终安装包后再允许本机升级 |

- [回放数据](docs/reports/handoff/playback.tsv)按每种语言和课例去重。Java 只复用与最终播放逻辑、代码和默认样例相符的记录。[Java 剩余](docs/reports/handoff/java-pending.txt)与[C++ 剩余](docs/reports/handoff/cpp-pending.txt)可以直接传给续跑脚本。
- [练习检查点](docs/reports/handoff/exercise-checkpoint.tsv)逐课保存相对路径及文件内容的组合 SHA-256。[变动文件](docs/reports/handoff/changed-exercises.tsv)记录修改前后摘要。检查点由单线程日志、已编译文件与增量复测结果重建，原程序在结束前不会写出全量报告。正式发版需要用新构建核实。
- [Python 增量基线](docs/reports/handoff/python-lab.tsv)保留源码和输入摘要，[重试记录](docs/reports/handoff/python-retry.tsv)保留原失败事件。只复用程序、输入、解释器与调试器行为一致的结果。
- [复核步骤](docs/CLOUD_HANDOFF.md#恢复-windows-验收)列出了各条指令。完整结果汇合前只使用 `tools/check-reports.py --native-only`，不要将上版记录拼成新版本的全量结果。
