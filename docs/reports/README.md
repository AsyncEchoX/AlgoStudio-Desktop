# 测试数据版本

本目录保留了 1.2.0 的历史数据，方便比较。请按[当前测试记录](../../TEST_REPORT.md)判断本次 1.3.0 的有效范围。

- [Windows 分批审查](windows/README.md)保留已核对的构建、升级和回放证据。[旧课例复测](upgrade/README.md)列出与 1.2.0 比较发生变化的独立源码。
- 扩容后的 Linux 实测保存在 [expansion](expansion)，按批次存放索引、源文件摘要、三语言实际停靠点和逐例结果。验证时同时检查目录中的样例是否完整，并拒绝重复样例及缺失的停靠点。交接时的原生证据为 `native-events.zip`、`java-lines.tsv`、`native-lines.tsv`、`python-lines.tsv`。只读检查使用 `python -X utf8 -B tools/check-reports.py --native-only`。
- [独立练习](exercises.tsv)记录全部 2,470 个课例在三种语言中的独立程序、解题代码及模板结果。[Windows 桌面样例](sample-steps.tsv)按语言、课例和样例序号与 [Linux 独立记录](portable/sample-steps-1160.zip)匹配。两端的 38,763 项记录逐行核对了代码行号、步数、变量数量与变化、空帧和重新展开变量面板时的步号。`reopened_step` 是[面板重新展开](../../tools/ContinuityAudit.java)的位置。关闭应用再恢复学习记录的检查见下项。
- [学习档案升级](profile-upgrade.txt)使用隔离档案，覆盖从 1.2.0 继续打开和恢复旧版 JSON。[handoff](handoff)保留原交接的回放、独立练习检查点、待跑解法与调试基线，用于复算增量数据。
- 回放、语言切换、视口、安装与 Python 实验室还有旧版记录，等待本次 Windows 全量验收替换。最终状态见[测试记录](../../TEST_REPORT.md)。

## 图形与切换记录

最后一轮桌面核验时，把五种双模式报告的系统图形版统一保存为 `*-system.tsv`。把十份双模式记录及实时切换、代码列表、学习速度三份记录各自对应的 `graphics.tsv` 按 `report` 与 `setting` 合并。完整检查要求 13 个唯一组合，逐项记录 Prism 成功初始化的管线。系统图形可能回退到软件渲染。先前的 `*-d3d.tsv` 和旧版离线构建自检保存在[1.2.0 历史验收](history/1.2.0/README.md)。

`live-switches.tsv` 的 72 次播放中切换要核对切换前、切换后和下一步的真实行号。`listings.tsv` 按实际操作顺序核对 360 次定位和视图切换，包括反向定位、独立程序与解题类切换、双栏对比。回放报告使用 JavaFX 回调时间，不推算显示器帧率。

## 核验完整练习包

先确认独立练习、三语言边界、完整回放、切换和 Python 实验室的数据已合并到本目录。核对对应 Windows 构建中 `package-evidence` 的 SHA-256，再解出 `exercise-files.tsv`。在仓库根目录运行以下命令，分别指定未改动的 1.2.0 练习包、与 Windows 文件清单完全相符的当前练习包、清单和一个尚不存在的输出文件。

~~~bash
python -B tools/archive-incremental.py previous/AlgoStudio-Exercises.zip dist/AlgoStudio-Exercises.zip dist/exercise-files.tsv docs/reports/incremental-audit.zip
python -B tools/check-reports.py --exercises dist/AlgoStudio-Exercises.zip
~~~

生成工具读取逐课测试结果，按真实停靠位置统计命中次数，汇总旧程序变动、边界测试和新增解法。两套语言对照均先执行 Java 再核对另一种语言的输出，三份边界表使用同一批已验证的输入。Python 实验室按源码和输入输出的摘要复核。只有记录齐全时才创建新文件，已有归档需单独保留。复核本身不会运行或修改应用。

指定 `--exercises` 时还核对离线导览。2,470 份课例说明中有 40,973 个本地链接，包括手算样例、同题方法、独立程序和输入输出文件。方法链接按首选解法和备选解法的登记次序检查。另对照 2,470 个力扣入口和 698 个代码随想录入口。保留链接的大小写，例如第 703 名的 `2vYnGI` 和第 1124 名的 `nGK0Fy`。此命令离线执行，不检查网站当前能否打开。
