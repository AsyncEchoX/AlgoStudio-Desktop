# 用调试器复核高亮顺序

这是开发者复验工具。日常学习无需另装 Python，也不会在后台运行批量调试。只用自己确认可信的课件和程序。以下命令会实际执行 Java、C++ 和 Python 程序。

## 复现

准备 Windows x64 成品、对应版本的练习包和 Python 3.11 或更新版本。默认从源码根目录中的 `dist` 读取程序与练习文件。应用自带的编译器和调试器足够。只需运行要复核的语言。

~~~powershell
python tools/native-audit/native-lines.py --language cpp
python tools/native-audit/native-lines.py --language python --batch 42
python tools/native-audit/native-lines.py --language java --batch 42
python tools/native-audit/native-lines.py --language java --only coin-change,non-overlap,red-black
~~~

也可以传入 `--app` 指向包含 `AlgoStudio.exe` 的目录，`--zip` 指向练习 ZIP，`--work` 选择报告和临时目录。程序打印新建的 `native-lines-…` 路径。若重用 `--index`，必须自行确认索引和程序来自相同源代码版本。退出码 2 表示至少有一课的高亮顺序未完全匹配。

全量调试会运行很长时间。尤其是开锁和 N 皇后，即使教学画布只展示部分重复分支，调试器仍会走完全部搜索过程。每批 JDI 或 GDB 默认最多 10,800 秒，可以通过 `--debug-timeout 14400` 延长。GDB 运行时可查看对应 `batch-*/progress.tsv` 的命中数量、课件、样例、行号和类型。排查单题时用 `--only` 指定 ID。

## 从哪里取样

- `FrameIndex.java` 依次向三种语言的课程传入相同输入，检查预期结果、事件数量和操作类型。索引每行记录课程 ID、样例号、步号、操作、Java、C++ 和 Python 行号，数字从 1 开始。
- Java 通过在首行加入包名隔离不同课程的同名类，行号不变。`JavaLines.java` 在独立 JVM 中用每份导出的 `Main.main` 读输入，核对标准输出。JDI 捕获断点、方法返回及返回时调用者的位置。增强 for 循环的迭代器创建与后续循环检查可能共用同一个行号，因此也在字节码中实际向后跳转的目标指令设置断点，使用虚拟机给出的源码行号。方法进入事件通过 javac 语法树定位到对应声明的左花括号。方法进入与普通断点在记录中有不同的标记。
- C++ 将每份文件包含到独立命名空间，从导出程序的输入、求解和输出函数执行同样的样例。GCC 使用 `-O0 -g -gdwarf-4 -gstatement-frontiers`。GDB 按调试行表部署断点，并通过真实的函数返回断点记录调用处与恢复处。各组的输出必须与样例文本相符。
- Python 用随包 CPython 执行练习包中的 ACM 源文件。独立脚本 `python-lines.py` 只看实际执行位置和输出，不读取课件映射。它收集调用、行、字节码和返回事件。返回后继续求值的表达式可能不会再次产生行事件，因此也读取返回时调用方的实际行号。只保留题解范围内的位置，合并相邻重复行。要逐一核对用户可见的 Python 调试暂停，另见[实验室检查](../python-audit/README.md)。
- `batch-*/native.tsv` 只保留用于检查的程序位置及命中类型。`results.tsv` 每个样例一行。列 `events` 是教学事件数，`highlighted_lines` 和 `observed_lines` 是样例内去重后的目标行数和命中行数。`line_groups` 只合并连续相同的教学行，`ordered_matches` 为顺序匹配数。`exceptions` 中的 `L15@7` 表示第 7 步开始的一组事件指向第 15 行，但无法在执行序列中按顺序定位。

## 如何判断

允许真实程序经过未单列为教学事件的其他语句。依次寻找目标行组，全部找到才通过。若失败，用最长公共子序列定位需要检查的步骤。离开某行又回到该行，需要再次命中。一次命中可以支持同一语句的多个连续教学动作。

有时编译器将一个 `continue` 直接实现为条件跳转，并不给每条路径保留单独的停止行。这种差异如实保留在报告。要判断原因，应结合源代码、输入和行表复查。这项检查不验证每个中间值，也不保证自定义输入或其他编译器产生相同的调试位置。

## 分批归档

在同一提交、同一练习包内用三个调试器检查同一批新增课例。三份报告的 `expected.tsv` 须一致。只为此前没有记录的课例新增归档。已有课例的重测报告单独保存，不能重复计数。示例命令中的三个目录分别换成实际报告路径。

~~~bash
python -B tools/native-audit/archive.py docs/reports/expansion/501-510.zip --java build/java-run --cpp build/cpp-run --python build/python-run
python -B tools/check-reports.py --native-only
~~~

如果本批同时复测了从独立入口迁入的旧课例，先确认旧课件和语言实现没有改动，再给归档命令加上 `--baseline docs/reports/native-events.zip`。程序会核对重复课例的每个教学事件、样例和三语言行号，完全相同才在增量归档中去重。发生变化时必须单独审查并更新原记录。

归档含三种课件的 SHA-256、逐例结果、教学事件与原始停靠点，文本统一为 LF。修改课件后需用对应提交重建该批次的记录。图形回放与实验室调试另行验收。

### 旧课例修改后的复测

交接版本 `27ceac9` 的 [1,148 个课例指纹](../../docs/reports/handoff/native-sources.tsv)记录 Java 课件、C++ 和 Python 源码按 LF 统一换行后的 SHA-256。任何一份发生变化都需要复测。对只改接口、输入校验等未改变教学事件的课例，保留原始归档，在同一批的三份新报告中另存复测部分。例如把 `union-find` 的三语言记录单独保存。

~~~bash
python -B tools/native-audit/archive.py docs/reports/upgrade/native/union-find.zip --java build/java-run --cpp build/cpp-run --python build/python-run --only union-find
python -B tools/check-reports.py --native-only
~~~

如同批有新增解法，新增部分照常通过 `--baseline` 归档。核验程序先检查原始记录，再核对复测解法的指纹、样例、行序与真实停靠点。汇总中同一课例只计入新结果一次。若教学顺序本身改变，须更新完整教学索引和受影响的回放记录，不能使用这个增量流程。

## 复核 Windows 构建的记录

下载对应运行的原始 `handoff-native` 报告，保留外层 ZIP。指定[同次运行的摘要表](../../docs/reports/windows/520/artifacts.tsv)和实际测过的名次范围。

~~~bash
python -B tools/native-audit/verify-windows.py handoff-native.zip docs/reports/windows/520/artifacts.tsv 501 520
~~~

工具先核对下载文件的长度和 SHA-256，再从题单还原需要覆盖的全部解法。三种语言的教学索引必须完全相同，并与仓库中每个样例的事件类型、次序和高亮行逐项一致。最后从各批次调试器输出重建命中序列，重新核算逐例摘要。输出中的停靠总数可能随编译器和平台变化，不能以总数相近代替顺序检查。

### 指定课例的动作复测

第 614、709、730、735、925 名各有一种方法用双端队列实现后进先出。此前部分入栈步骤标成了入队，部分出栈步骤仅标为变量更新。[复测清单](teaching.txt)固定这五个课例的 ID。Windows 的 `[desktop]` 作业用同一份安装产物，先三语言逐课回放，再对全部内置样例分别跑 JDI、GDB 和 CPython。

~~~bash
python -B tools/native-audit/verify-windows.py handoff-teaching.zip docs/reports/windows/1160/artifacts.tsv --teaching
~~~

此模式拒绝附加名次范围。报告只列出清单中的 ID，不把中间未复测的课例算入。版本 650、780、1120 的原生报告包含修改前的动作。核验这些旧包时使用各自的构建提交，或者在[修正前的完整索引](https://github.com/AsyncEchoX/AlgoStudio-Desktop/tree/5992fbb7a33e9a41ed0ee28c0fecab26f54dc134)下运行对应工具，将下载的 ZIP 和本次归档的摘要表以绝对路径传入。新旧索引都要求每个动作和高亮位置完全匹配，禁止混用。
