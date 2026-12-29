# 测试数据版本

本目录保留了 1.2.0 的历史数据，方便比较。请按[当前测试记录](../../TEST_REPORT.md)判断本次 1.3.0 的有效范围。

- [Windows 分批审查](windows/README.md)保留已核对的构建、升级和回放证据。[旧课例复测](upgrade/README.md)列出与 1.2.0 比较发生变化的独立源码。
- 扩容后的 Linux 实测保存在 [expansion](expansion)，按批次存放索引、源文件摘要、三语言实际停靠点和逐例结果。验证时同时检查目录中的样例是否完整，并拒绝重复样例及缺失的停靠点。交接时的原生证据为 `native-events.zip`、`java-lines.tsv`、`native-lines.tsv`、`python-lines.tsv`。只读检查使用 `python -X utf8 -B tools/check-reports.py --native-only`。
- 这次更新了 `tests.tsv`、`oracles.tsv`、两份 `*-parity.tsv`、`renderer-audit.txt`、`sidebar-groups.tsv` 和演示对应表。覆盖范围和增量复测见上方测试记录。
- [handoff](handoff) 保存部分回放、待跑解法、独立练习检查点和 Python 调试基线，供继续验证。不得据此宣称已完成安装验收。
- 其他旧回放、切换、视口、安装、独立练习等文件尚未完成整套替换，包括根目录的 `codetop-playback.tsv`、`exercises.tsv`、`python-lab.tsv`、`installed-image-check.txt`。它们不能证明 1.3.0 通过。
