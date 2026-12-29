# 1.2.0 独立练习兼容性

[下载旧练习包](https://github.com/AsyncEchoX/AlgoStudio-Desktop/releases/download/v1.2.0/AlgoStudio-Exercises.zip) · [原始摘要](https://github.com/AsyncEchoX/AlgoStudio-Desktop/releases/download/v1.2.0/SHA256SUMS.txt) · [Windows 隔离档案测试](../windows/README.md#隔离升级)

已核对 1.2.0 练习包的 SHA-256 为 `4564895ecb817d069e2037e868d31f952275cffee8a1b3494b5d4f09e1c3e371`。逐一比较解压后的相对路径与文件内容，避免压缩时间和算法影响判断。

[720 题开发版](https://github.com/AsyncEchoX/AlgoStudio-Desktop/commit/47f891f)保留了 368 个旧课例和练习包内原有的 7,499 个文件路径。原有的样例输入、预期输出均未改变。发生变化的文件有 369 份说明文档和 [16 份程序或模板](v120-source-changes.tsv)。

- `matrix-rows` 的三种语言各变更了 ACM 入口、提交版和模板。
- `array-editor`、`deque-editor`、`inorder`、`postorder`、`preorder`、`queue-editor`、`stack-editor` 变更了 C++ 的 ACM 入口。

对这些课例关闭检查点复用，在 Linux x64 上从练习包独立编译三种语言的全部 72 份文件。每种语言的 8 个 ACM 程序各自读取对应输入，共核对 39 份输出。另独立检查 48 份提交版和模板，不注入 ACM 适配代码。[逐课结果](v120-changed-exercises.tsv)使用与 Windows 同一组结果列。测试工具按 Linux 环境调整编译器和进程调用路径。

## 开发版之间的复用

[逐版核对清单](file-compatibility.tsv)按源文件和每组样例的相对路径与 SHA-256 比较各次 Linux 导出结果。它另对照[独立练习检查点](../handoff/exercise-checkpoint.tsv)，在每份导出中逐课重新计算九份代码与输入输出的组合摘要。可复用的结果只覆盖代码和样例。讲义可因排名、关联题和目录变化而更新，需要另外核对。

1,050 题源码重新导出后，已验证的前 520、650、780 题版本中的每份程序与样例仍完全一致。和 1.2.0 的差异仍为上列八个课例的 16 份源码，新增的题名、关联和频度信息单独反映在讲义中。
