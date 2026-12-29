# 1.2.0 独立练习兼容性

[下载旧练习包](https://github.com/AsyncEchoX/AlgoStudio-Desktop/releases/download/v1.2.0/AlgoStudio-Exercises.zip) · [原始摘要](https://github.com/AsyncEchoX/AlgoStudio-Desktop/releases/download/v1.2.0/SHA256SUMS.txt) · [Windows 隔离档案测试](../windows/README.md#隔离升级)

已核对 1.2.0 练习包的 SHA-256 为 `4564895ecb817d069e2037e868d31f952275cffee8a1b3494b5d4f09e1c3e371`。逐一比较解压后的相对路径与文件内容，避免压缩时间和算法影响判断。

[全榜开发版](https://github.com/AsyncEchoX/AlgoStudio-Desktop/commit/79e21eb)保留 368 个旧课例和全部 7,499 个文件路径。7,102 个文件的内容完全相同，包括原有的全部输入和预期输出。发生变化的文件有 369 份说明文档和 [28 份程序或模板](v120-source-changes.tsv)。

| 课例 ID | 与 1.2.0 对比 | 文件数 |
|---|---|---:|
| `matrix-rows` | 三种语言的 ACM 入口、提交版和模板 | 9 |
| `array-editor`、`deque-editor`、`inorder`、`postorder`、`preorder`、`queue-editor`、`stack-editor` | C++ 的 ACM 入口 | 7 |
| `union-find` | 三种语言的 ACM 入口、提交版和模板，对应第 1100 名边列表连通分量问题 | 9 |
| `segment-tree` | 三种语言的 ACM 入口，与树状数组共用至多 32 个整数的输入约定 | 3 |

对这 10 个课例关闭检查点复用，在 Linux x64 上从练习包独立检查三种语言的全部 90 份文件。每种语言的 10 个 ACM 程序各自读取对应输入，共核对 48 份输出。另独立检查合计 60 份提交版和模板，不注入 ACM 适配代码。[逐课结果](v120-changed-exercises.tsv)使用与 Windows 同一组结果列。Windows 实测范围单列在[分批报告](../windows/README.md)。

## 开发版之间的复用

[逐版核对清单](file-compatibility.tsv)比较不同版本的 Linux 导出与全榜版本。每行列出该版文件总数、课例数、源文件及输入输出数量、可复用的检查点、发生变化的文件数量和清单摘要。逐课重新计算九份代码与样例的相对路径和内容摘要，确认[交接检查点](../handoff/exercise-checkpoint.tsv)内全部 584 课例、3,338 组样例仍相符。讲义可因排名、关联题和目录变化而更新，单独统计。

从 520、650 或 780 题版本升级到全榜版时，有两课共 12 份源文件变化。从 1,120 题版本升级时仅涉及其中的线段树课例。所有既有输入输出未变。[逐文件变更与复测](changed-since-handoff.tsv)按源版本列出摘要、复测区间和样例数，同一份文件可能出现在多个源版本的对照中。新结果分别见[并查集](../expansion/1091-1100-exercises.tsv)和[线段树](../expansion/1151-1160-exercises.tsv)。[原生调试记录](native)另存，检查时先验证交接记录，再用新记录替换对应课例。

完整归档的 [`--exercises` 复核](../README.md#核验完整练习包)重新读取当前练习包，按相对路径排序并计算上面 584 课各自的检查点摘要。它还会对照五次导出的数量，核对各版的 39 条迁移记录和 10 个稳定版变更课例的复测结果。更早版本的原始练习包不随源码分发，只有生成归档或重新比较历史版本时需要下载。
