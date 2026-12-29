# Windows x64 分批验收

[开发版测试记录](../../../TEST_REPORT.md) · [分批课程](../../EXPANSION.md) · [Windows 工作流](../../../.github/workflows/windows.yml)

每个数字目录对应一次通过打包审查的源码版本，数字是该版本的最后一个名次。后续回放、语言切换和升级有各自的检查结果。开发构建只用于测试。

| 课程范围 | 源码 | 运行记录 | Windows 测试 | 全库画布 | 文件审查 |
|---|---|---|---:|---:|---|
| 1–520 | [6ce0de4](https://github.com/AsyncEchoX/AlgoStudio-Desktop/commit/6ce0de4e95837e634d171d93988f2d1da28f884c) | [52514009188](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52514009188) | [21,884 项](520/tests.tsv) | [1,766,964 帧](520/renderer-audit.txt) | [通过](520/package.tsv) |
| 1–650 | [eb10dae](https://github.com/AsyncEchoX/AlgoStudio-Desktop/commit/eb10daeb4bb87051ee5da02367d9e59fd39f7f95) | [52520507342](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52520507342) | [26,188 项](650/tests.tsv) | [2,135,412 帧](650/renderer-audit.txt) | [通过](650/package.tsv) |
| 1–780 | [d28215a](https://github.com/AsyncEchoX/AlgoStudio-Desktop/commit/d28215abeb41da335594e897c1c2d71cb438e3ea) | [52526544886](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52526544886) | [30,347 项](780/tests.tsv) | [2,403,453 帧](780/renderer-audit.txt) | [通过](780/package.tsv) |
| 1–1,120 | [0dfb1b8](https://github.com/AsyncEchoX/AlgoStudio-Desktop/commit/0dfb1b83cf05f7fa665c4e73ceb9c807963e9887) | [52549810499](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52549810499) | [41,162 项](1120/tests.tsv) | [2,786,253 帧](1120/renderer-audit.txt) | [通过](1120/package.tsv) |
| 1–1,160 | [b8ac4f6](https://github.com/AsyncEchoX/AlgoStudio-Desktop/commit/b8ac4f643e5aef063ba5f61cb7a3b7380ee8bfdc) | [52572310802](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52572310802) | [42,380 项](1160/tests.tsv) | [2,820,426 帧](1160/renderer-audit.txt) | [通过](1160/package.tsv) |

## 证据范围

- `tests.tsv` 逐套件汇总 Windows 上的 Gradle 测试。测试数、跳过数和失败数与各模块首页逐项核对。通过的构建没有失败或错误。Linux 无界面检查单独运行，未加进 Windows 的测试数。
- `renderer-audit.txt` 按窗口尺寸、画布和主题汇总。它统计逻辑帧和快照，不能用于推断显示器帧率或显卡驱动。
- `package.tsv` 记录 Windows 审查日志中的文件大小及 SHA-256，末行对应 GitHub 保存的整个产物。打包作业核对安装程序内嵌 ZIP、安装和卸载清单、便携版运行时、逐课讲义及练习包结构，并检查敏感文件。在独立作业中解压前重算同一产物内的三个 SHA-256。
- 650 题起各版的 `exercise-manifest.tsv` 登记逐文件核对结果。以 Windows 的清单对照同版本的 Linux 导出，检查每份讲义、三种语言的提交版、模板、独立程序和全部样例输入输出。清单按 LF 统一换行，内容摘要对应各文件的原始字节。
- `artifacts.tsv` 仅登记已取回且核实摘要的报告压缩包，便于按运行编号和提交复查。各目录不包含应用二进制、个人数据库、凭据和原始运行日志。

## 独立练习

[汇总](exercise-coverage.tsv)按课例 ID 合并 Windows 结果。每行的九个通过项分别对应三种语言的独立程序、解法与模板。以各版练习清单核对程序和样例文件，逐项比较先前记录。已经进入正式榜单的旧课例采用此次实测结果，合计只计一次。

- [520 题版本](520/exercises.tsv)有 1,187 课例、6,855 组样例。交接的 584 个课例、3,338 组样例逐课核对摘要后复用，其余重新执行。
- [521–650](650/exercises.tsv)逐项检查 262 课例、1,316 组样例。原有的 `climb-cost` 和 `next-greater` 共计 10 组重新实测，合并后为 1,447 课例、8,161 组样例。
- [651–780](780/exercises.tsv)核对 263 个课例、1,224 组样例。合并后为 1,710 个课例、9,385 组样例，每个课例的九份程序均有对应结果。
- [781–1120](1120/exercises.tsv)核对 684 个课例、3,185 组样例。原有的 `union-find` 迁入第 1100 名后用新接口复测了 4 组样例。按课例去重后累计 2,393 个课例、12,566 组样例。

## 真实调试与实验室

- [501–520 的 Windows 原生检查](520/native.tsv)覆盖 40 种解法的 255 个样例，含从独立入口转入的 `cookies`。每种语言各有 14,057 步、13,460 个连续行组。三份教学索引与交接和新增归档逐步一致，调试器每次重新进入同一行也要再次命中。[复核命令](../../../tools/native-audit/README.md#复核-windows-构建的记录)会校验原始报告摘要。
- [521–650 的 Windows 原生检查](650/native.tsv)覆盖 262 种解法的 1,316 个样例。每种语言核对 122,965 个教学步骤、118,400 个连续行组。
- [651–780 的 Windows 原生检查](780/native.tsv)覆盖 263 种解法的 1,224 个样例。每种语言核对 89,347 个教学步骤、80,497 个连续行组。
- [781–1,120 的 Windows 原生检查](1120/native.tsv)覆盖 684 种解法的 3,185 个样例。每种语言核对 127,696 个教学步骤、106,977 个连续行组。
- 520 题版本的 Python 实验室复用 6,381 组程序和输入摘要相同的记录，另在 Windows 上通过 474 组，其中 224 组对应 36 个已修改的课例，250 组来自新增课例。按课例与样例编号合并后共 6,855 组。
- [521–650 的 Python 实验室](650/laboratory.tsv)在 Windows 上实测 1,316 组。逐项核对源码和输入摘要，替换两个从独立入口迁入的课例的 10 组旧记录，合并后覆盖该版本全部 8,161 组。
- [651–780 的 Python 实验室](780/laboratory.tsv)实测 263 种解法的 1,224 组样例。实际断点 519,351 次，与独立 CPython 事件逐行一致。变量快照按上限截取了部分内容，完整的行事件仍逐次比较。实验室进程管理更新后，最终构建将另测全部课例。
- [781–1,120 的 Python 实验室](1120/laboratory.tsv)核对 684 种解法、3,185 组样例，1,138,390 个行事件和实际停靠逐一相符。变量快照中 763,170 次按显示上限截取，行事件数与次序均完整。

## 连续回放

[1,120 题版本的首次历史复测](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52549810499/job/162644270322)完成 19 条后中止。第 56 名的 Java 迭代解法 `build-tree-stack` 在 894×427、白色、8× 条件下第二次播放时，某一步需要额外两次布局脉冲才可见。此次输出按[原始摘要](1120/artifacts.tsv)保留来源，不计为通过。Linux 软件管线按原前后两课切换并反复播放未复现，另在 23 种宽度、16 种高度、4 档字号下核对 88,320 次定位。Windows 复测保持首次布局即可见的条件。

为定位原因，[分成八组重现](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52569680827)时先核对 1,120 题构建四个文件的字节数和摘要。然后按原顺序拆分 527 条，保留窗口、主题、语言与速度。[各组记录](1120/layout-diagnostic.tsv)列出了任务编号、报告摘要、完成条数及第一个失败步骤。四组完整结束，另外四组触发首次布局断言。合计完成 394 条，另有 294 次换行确认，均只用于诊断。

| 旧版失败课例 | 语言 | 教学步 | 源码行 | 失败时编辑器内可见范围 | 多等的布局脉冲 |
|---|---|---:|---:|---|---:|
| `build-tree-stack` | Java | 20 | 34 | 第 30 至 34 行。末行下沿为 171.1 像素，高于 147 像素的可用高度 | 2 |
| `three-sum` | C++ | 20 | 28 | 第 21 至 27 行 | 3 |
| `ct125-two-stack-queue` | C++ | 43 | 54 | 第 47 至 53 行 | 3 |
| `max-submatrix-kadane` | C++ | 87 | 40 | 第 33 至 38 行 | 3 |

在 Linux 软件管线复现了 `three-sum` 的跨页问题。编辑器高度为 209 像素，目标行的上下沿约为 202 和 228 像素。折行测量会改变虚拟列表的滚动位置。[修正后](https://github.com/AsyncEchoX/AlgoStudio-Desktop/commit/b8ac4f643e5aef063ba5f61cb7a3b7380ee8bfdc)，程序在主动跳步时按布局完成后的实际边界再次定位，手动滚动保持原行为。测试仍要求首次布局即可见。Linux 上两个故障样例分别连续复测 10 次，并补测[全部课例的编辑器位置](../portable/viewport-1160.tsv)和文件末尾多行折行的返回语句。

[520 题版本的独立入口](520/other-playback.tsv)有 39 课、117 次三语言回放。逐课比对了 5,457 个教学步骤的可见事件数、同一行次数、大跨度跳转及 1,053 次定位，所有目标行均在首次布局可见。之后转入榜单的课例要在榜单内另测，不能直接累加两份结果。

这些数据记录 JavaFX 回调间隔。Java 的 `array-editor`、`stack-editor`、`union-find`、`floyd` 共四次回放观察到超过 50 毫秒的间隔，最大值分别为 516.6、176.0、61.5、51.6 毫秒。保留原始行，另行检查波动。

[Java 新增回放](520/java-playback.tsv)有 835 条，与[交接的 313 条 Java 回放](../handoff/playback.tsv)合并后覆盖 1,148 种解法。共 74,818 个可见事件和 10,332 次定位。新记录中有 4 个课例的最大回调间隔超过 50 毫秒，保留首轮计时供单独复测。

[C++ 新增回放](520/cpp-playback.tsv)有 160 条，与[交接中的 988 条 C++ 回放](../handoff/playback.tsv)合并后无重复，覆盖 520 题的 1,148 种解法、74,818 个可见事件和 10,332 次定位。新增回放中 `serialization-collapse` 和 `measure-water-states` 的最大间隔分别为 139.0 和 320.0 毫秒。

[Python 首轮回放](520/python-playback.tsv)有 1,148 条，覆盖 74,818 个可见事件和 10,332 次定位。61 条记录有超过 50 毫秒的回调间隔，最长 684.2 毫秒。

第 521–650 名的 [Java](650/java-playback.tsv)、[C++](650/cpp-playback.tsv) 和 [Python](650/python-playback.tsv) 各有 262 次回放、21,765 个可见事件和 2,358 次定位。三种语言均以首次布局显示每个目标行。C++ 和 Python 各有 3 条记录包含超过 50 毫秒的回调间隔，Java 为 0 条。补测按语言和课例选取，保留首次结果。

重点复核了两个改动过的 C++ 返回语句。在[原始调试记录](../native-events.zip)中，第 192 名 `words-top-buckets` 的六组样例按路径结束于第 28 或 33 行，第 252 名 `remove-brackets-bfs` 的七组样例均结束于第 30 行。逐例比较输出事件、最后一次 GDB 停靠和当前 ACM 源码，13 组均指向实际的 `return` 语句。

第 651–780 名的 [Java](780/java-playback.tsv)、[C++](780/cpp-playback.tsv) 和 [Python](780/python-playback.tsv) 首轮各完成 263 次回放，三份报告各有 20,002 个可见事件与 2,367 次定位。原作业在首轮结束后的复测中断，均在比对换行次数时遇到差异。Java 停在 `ct765-chain`，C++ 停在 `ct653-exclude`，Python 停在 `ct676-rounds`。原先的部分复测不并入正式结果。超过 50 毫秒的记录分别为 4、2、2 条，纳入固定分隔比例后的历史复测。

合并交接记录和三个版本各自新增的首轮报告后，第 1–780 名的 1,673 种解法在每种语言各有一条记录。合计 5,019 条，349,755 个可见事件，45,171 次定位。超过 50 毫秒的 604 条包含交接时的 523 条和后续实测的 81 条。后者分别是 Java 8 条、C++ 7 条和 Python 66 条。榜外课例和额外复测单独计算。

第 781–1,120 名的 [Java](1120/java-playback.tsv)、[C++](1120/cpp-playback.tsv) 和 [Python](1120/python-playback.tsv) 各完成 684 次回放，分别核对 30,513 个可见步骤与 6,156 次定位。三种语言首轮分别有 3、2、6 个课例出现大于 50 毫秒的回调间隔。[同场复播](1120/repeated-playback.tsv)的最大间隔为 48.0 毫秒，11 条记录的可见事件、跳转、换行、首次布局和定位次数均与原记录相符。

四个版本的首轮记录与原交接数据合并后，共 2,357 种解法、7,071 条回放、441,294 个可见步骤和 63,639 次定位。每条记录按语言与课例编号唯一。这里的分段数据不计入编辑器修正后的整库结果。

## 侧栏和折叠

[全榜构建](1160/sidebar-groups.tsv)对 1,160 道题分别用 `ct` 加名次、“第几名”、徽标和完整标题查询，共 4,640 次。另查中文题名、题号、出现次数和回车打开时选中的首选解法。138 个不同次数中有 64 个存在并列，其中出现 1 次的有 314 题。按次数检索会保留并列项，按名次检索只命中一题。

黑、白、米色三种主题各测 165、235、340 三种侧栏宽度。逐个核对 [10,440 个榜单标识](../rank-ui.tsv)和 [297 个其他课例标识](../extra-rank-ui.tsv)，右侧最小余量分别为 54 和 46 像素。[折叠和展开](../sidebar-groups.tsv)共操作 16,632 次，覆盖 17 项算法分类以及带或不带筛选的 107 个首选解法分组。

[520 题的 Windows 记录](520/sidebar-groups.tsv)覆盖三种主题及三档宽度。四种名次写法共查询 2,080 次，另核对题名、题号和频度。135 个频度中有 61 个存在并列。逐项核对 4,680 个榜单标识和 351 个补充课例标识，最小余量分别为 54 和 46 像素。表中 27 组记录包含 11,448 次分类栏点击，连同折叠状态和数学分类的专项检查共 11,460 次，未因折叠或展开误切课例。

## 隔离升级

[520 题版本](520/profile-upgrade.txt)用 1.2.0 的便携程序和本次构建分别打开隔离档案，核对 368 个课例标识、笔记、熟练度、收藏、测验、复习、四个标签页、当前步骤和代码、语言、速度、主题、断点及三语言草稿。旧版 JSON 另行恢复至新测试库。此操作未触及用户的真实档案。

## 已排除的失败构建

[交接提交](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52505781249)与[501–510](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52510434345)的安装包审查均发现 `exams-aggregate` 不匹配。Windows 检出的 SQL 含 CRLF，应用和讲义在读取时会统一换行。[修复](https://github.com/AsyncEchoX/AlgoStudio-Desktop/commit/3d7846a)让审查使用相同的换行处理，仍逐字比较 SQL。已验证 LF、CRLF 两种资源，故意改变查询会被拒绝。新构建通过后才开始恢复长测。

[910 题构建](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52534928009)有 12 个 Windows 测试失败。第 846 名的大数样例在两种 C++ 解法中被 32 位 `long` 截断。第 886–888 名的十个样例因节点按对象散列顺序显示，导致独立运行的画布不同。第 846、858 名改用 `long long`，有同类风险的节点集合改为按插入顺序显示，包含第 875、1009 名。五个受影响区间已重新生成逐课调试记录。该构建未进入上表，下一次 Windows 区间审查从第 781 名开始。

780 题构建的历史脉冲复测在 `unique` 的换行次数比对处中断。此作业与通过的安装包审查和三语言原生检查独立。原报告保留。现在每个计时回放先恢复默认分隔条比例。跨机器换行次数变化时，在同一机器、相同窗口和相同主题下再播一次并保存结果。逻辑行、可见事件、跳转、首次布局和定位检查保持不变。

[1,040 题构建](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52543683179)在算法库的 36,265 项测试中有一项失败。第 958 名两种解法的 Python 讲义均沿用 Java 的返回值名称，已改成 Python 的 `None` 并保留输入约定。Linux 构建现在也会预先检查三种语言的讲义和树节点顺序。

[1,050 题构建](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52544844033)通过了上述检查。桌面模块的 2,300 项测试中有一项沿用了扩容前的搜索条数。“有序日志”还能命中第 842 名的备选解法，现逐一比对第 34、43、60、842 名，核对每题只显示一次，并用“有序日志里”验证唯一命中及打开课程的操作。这两次构建都未通过打包，后续验收从第 781 名恢复。

[1,120 题版本](1120/tests.tsv)已通过修正后的搜索断言和全部 52 个套件。对应的 [49,063 个练习文件](1120/exercise-manifest.tsv)逐个核对路径、长度和摘要，均与同一版本的导出一致。

[1,160 题的首次打包](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52565839541)在遍历数据库题时耗尽了 Windows UI 测试进程的 1 GiB Java 堆。隐藏测试窗口没有正常绘制，JavaFX 仍持有多次切题前的界面。复现时使用弱引用跟踪旧视图，随后在测试切题前和用例结束时让场景完成一次局部绘制。保留全部 21 题、42 种解法和三种语言的检查，不调整堆上限。
