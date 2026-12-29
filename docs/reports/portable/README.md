# 无界面回归

[开发版测试记录](../../../TEST_REPORT.md) · [逐批课件](../../EXPANSION.md) · [Windows 回放和构建](../windows/README.md)

## GitHub Actions

[运行编号、提交、逐套件计数和报告摘要](github.tsv)来自每次运行的 `headless-reports`。已校验压缩包的长度和 SHA-256，再按模块首页核对各套件总数、失败数与跳过数。测试覆盖题单与频度、教学帧、题面、多解法一致性、教程映射。Windows 构建与实际回放单独记录。

从 1,050 题版本开始，额外检查 Python 讲解中的语言用词、树节点集合的重播稳定性和默写判定。早期提交未运行的套件在表中留空。

| 榜单上限 | 运行 | 测试数 | 失败 | 跳过 |
|---|---|---:|---:|---:|
| 520 | [6ce0de4](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52514009188) | 674 | 0 | 0 |
| 650 | [eb10dae](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52520507342) | 806 | 0 | 0 |
| 780 | [d28215a](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52526544886) | 939 | 0 | 0 |
| 910 | [84a70df](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52534928009) | 1,070 | 0 | 0 |
| 1040 | [24c073b](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52543683179) | 1,202 | 0 | 0 |
| 1050 | [708942f](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52544844033) | 1,218 | 0 | 0 |
| 1120 | [0dfb1b8](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52549810499) | 1,293 | 0 | 0 |
| 1160 | [2d71742](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52565839541) | 1,337 | 0 | 0 |
| 1160 | [c0605e2](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52569680827) | 1,337 | 0 | 0 |
| 1160 | [b8ac4f6](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52572310802) | 1,337 | 0 | 0 |
| 1160 | [5799a18](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52588710266) | 1,337 | 0 | 0 |
| 1160 | [222fc98](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52599778139) | 1,337 | 0 | 0 |
| 1160 | [fd61716](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52600159604) | 1,337 | 0 | 0 |
| 1160 | [b6a62f1](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52600324792) | 1,337 | 0 | 0 |
| 1160 | [a876a53](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52600907201) | 1,337 | 0 | 0 |
| 1160 | [87b8e9d](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52609273699) | 1,337 | 0 | 0 |
| 1160 | [9192d64](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52630978287) | 1,337 | 0 | 0 |

从 [5799a18](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52588710266/job/162724264647) 开始，Linux 作业在 JUnit 之外还调用[默写判定核对程序](../../../tools/verify-practice.py)。首次在云端运行时，57 道题、2,518 组输入共检查 5,836 次有向比较，接受 1,222 份文字不同但符合题意的答案。

同一题量的多条记录对应不同提交，不相加。无界面测试不含 JavaFX 的首次布局和 Windows 安装，另见[构建中的问题与复测](../windows/README.md#已排除的失败构建)。

## 隔离的 Linux 回归

每次从对应源码快照运行 12 套 JDK 21 测试。Linux 下的 JUnit 任务没有设置随包工具的 `algostudio.cpp.runner` 属性，因而跳过一项。对每个版本另行调用该测试方法，使用工作区的 CPython 3.14.10 检查基准输出、补充平面字符、错误输入、程序异常和标准输入。原始跳过计数保留。[Windows 验收](../windows/README.md)使用随包工具链。

| 逐套件结果 | 通过 | 失败 | 跳过 | Python 单测另跑 |
|---|---:|---:|---:|---|
| [780 题](linux-780.tsv) | 18,943 | 0 | 1 | 通过 |
| [910 题](linux-910.tsv) | 21,617 | 0 | 1 | 通过 |
| [1,050 题](linux-1050.tsv) | 24,471 | 0 | 1 | 通过 |
| [1,120 题](linux-1120.tsv) | 25,883 | 0 | 1 | 通过 |
| [1,160 题](linux-1160.tsv) | 26,664 | 0 | 1 | 通过 |

可在独立源码目录运行以下检查。项目没有配置随包工具链时，JUnit 会按条件跳过相应测试。不要把不同构建和重复执行的计数相加。

~~~bash
./gradlew --no-daemon --no-parallel --max-workers=2 :algo-library:test \
  --tests '*CodeTopTest' --tests '*DenseTraceTest' --tests '*QuestionTest' \
  --tests '*TutorialTest' --tests '*SolutionComparisonTest' --tests '*AllLessonsTest' \
  --tests '*RandomInputsTest' --tests '*CppCourseTest' --tests '*PythonCourseTest' \
  --tests '*CppTeachingAuditTest' --tests '*GuardFlowTest' --tests '*RecTraceContractTest'
~~~

## 隔离的桌面与调试检查

以下记录属于 Linux x64 上的附加检查。使用 JDK 21、JavaFX 21、Monocle 和软件渲染，数据库和主目录均为本次新建的测试目录。Windows 上的实际安装包和系统图形证据另见[分项记录](../windows/README.md)。

- [从 1.2.0 恢复](upgrade-from-120.txt)使用 `v1.2.0` 标签的源码初始化临时学习档案，再用全榜版读取。验证 368 个课例、4 个标签、学习进度和实验室草稿。7 个迁入榜单的旧课例另检查独立输入和 21 份三语言默写草稿。用原版本生成的 JSON 在新数据库中重做检查。Windows 的[升级检查](../../../tools/ProfileRoundTrip.java)也包含这 7 个课例。
- [从交接版恢复](upgrade-from-500.txt)使用 `27ceac9` 的 1,148 个课例初始化临时档案。测试程序改用 7 个迁移课例作为打开的标签，重新编译新旧版本对应的 C++ 程序。逐项检查原课例 ID、笔记、熟练度、收藏、测验、复习日期、语言、速度、主题和断点，同时核对 7 个标签的输入、步骤、当前高亮和可见草稿。树状数组和线段树共用一个总榜名次，两者的原 ID 和草稿仍分别保留。
- [实验室抽查](lab-1160.tsv)覆盖最后 40 题、涉及线程的课例及部分回归样例，共 98 课例、455 组输入。各例独立执行 CPython 3.14.10、判题进程和实验室调试，48,968 个行事件与断点一一对应，47,000 次生成非空画布。3,086 次变量快照触及显示上限。进程限制只在临时副本中使用 Linux 的 512 MiB 地址空间限制，未修改 Windows 程序。该表不计入 Windows 全库实验室统计。
- [编辑器可见范围](viewport-1160.tsv)逐课测试首个样例的每一步，再跳到首、尾、中、首、尾五个位置。每种语言各有 164,633 次，另对六个课例做 9,258 次固定窗口和拖动宽高的测试。总计 503,157 次，408,875 次完整显示，94,282 次语句折行后高于面板并从行首显示。没有目标行缺失、偏出视口或可显示的行被裁切。[核对程序](../../../tools/viewport-audit/reports.py)按原生行号、实际位置和尺寸复算各项。修正停点搜索的栈动作和编辑器落点后，全量重测。相较上次，`ct614-stack` 每种语言各有一个位置从完整显示改为行首显示。Java、C++ 的第 234 步高 203 像素，面板高 182 像素。Python 的第 12 步高 137 像素，面板高 132 像素。表中 SHA-256 对应 [Linux 的逐项记录](viewport-1160.zip)。两端使用同一个核对程序，分别验证可见性，再按同一位置[与 Windows 对照](../windows/README.md#代码视口)。
- [全库可见步骤](sample-steps-1160.tsv)使用独立的应用快照，Java、C++ 和 Python 各复核 12,921 组样例的 940,142 个步骤。逐个对照高亮行和变量面板，三种语言各显示 5,088,172 行变量，标出 359,399 处变化，另有 4,348 个空面板。每个样例均在中间一步收起并重新展开变量面板，到达最终帧后回退至中间，再核对相同位置的变量。修正 5 个栈动作标签并更新跨页高亮定位后，从空白测试档案重跑三种语言。按语言比较全部样例的高亮行号、步数、变量统计和面板重新展开时的步号，三份 TSV 分别与修订前逐字节一致。每种语言的原始 TSV 保存在[隔离报告](sample-steps-1160.zip)中，摘要按原始字节计算。此项没有计时。

### 跨页时第一帧的高亮

在[原始回放](../handoff/playback.tsv)中找到 Windows 旧构建中高亮行延后可见的四项，包括 Java 的 `build-tree-stack` 和 C++ 的 `three-sum`、`ct125-two-stack-queue`、`max-submatrix-kadane`。将这四项与长间隔队列中各自的前一项、后一项一起保存在[输入表](layout/input.tsv)。在干净的 Linux 测试目录按原窗口、主题和 8 倍速执行 [ContinuityAudit](../../../tools/ContinuityAudit.java)，最大堆为 840 MiB。这些复测不计入 Windows 的回放总数。

- [12 项复播](layout/repeated-playback.tsv)覆盖 782 个可见事件和 108 次定位。没有高亮延迟到下一次布局的情况。不同系统上有 8 项的折行数与原始回放不同，[当场再播](layout/wrap-verification.tsv)时，8 项的折行数均与本轮一致。
- 3 项复播遇到超过 50 毫秒的回调间隔。在空闲环境用独立进程[再测这 3 项](layout/latency-recheck.tsv)，最大间隔分别为 `cover-enum` 的 63.9 毫秒、`build-tree` 的 32.1 毫秒和 `increasing-grid-path` 的 94.1 毫秒。三项的可见事件、定位和折行数均未改变。计时反映软件渲染环境中的 JavaFX 回调，无法据此判断显示器帧率。

在仓库根目录可以只读核对以上两轮记录。

~~~bash
python3 -B tools/verify-replays.py docs/reports/portable/layout/input.tsv docs/reports/portable/layout/repeated-playback.tsv --historical --confirm docs/reports/portable/layout/wrap-verification.tsv
python3 -B tools/verify-replays.py docs/reports/portable/layout/repeated-playback.tsv docs/reports/portable/layout/latency-recheck.tsv
~~~

## 默写判定

[逐题结果](practice.tsv)针对[57 道使用单独判定规则的题目](../../METHOD_PRACTICE.md#默写时如何判定答案)。每题汇合所有解法的内置输入，再按 `20261229 + 名次` 为种子生成 45 次输入，同题相同文本只运行一次。共 2,518 组输入。对每组输入，两种不同方法各自轮流作参考和提交，合计 5,836 次有向比较，其中 1,222 次输出文本不同但判定通过。表中 `ordered_pairs` 等于`输入数 × 方法数 × (方法数 − 1)`，`different_answers` 统计文本不同的有向比较次数。

[复核工具](../../../tools/PracticeAudit.java)还直接调用桌面版的判题函数，检查 12,921 组正确输出、38,763 组添加了无关文字的错误输出和 387,630 次解析尝试。最后一组用于确认空文本、短数组、错误的括号和特殊数值等输入不会中断判题。某些短数组或数字对特定题目恰好正确，这一组不计入拒绝数。

[17 道题的独立枚举](practice-candidates.tsv)覆盖 90 组首选解法的内置输入。测试先按题目约束从候选答案中求出合法集合，再把答案作为文本交给判题函数。共 208,497 个候选，其中 3,522 个合法，204,975 个不合法，全部与独立结果相符。比如 `ct485` 先从起点向右或向下枚举真实可达路径，另用格子坐标的笛卡尔积产生候选路径。这样可发现错误接受越墙、重复格子或移动方向不符的情况。[生成程序](../../../tools/verify-practice.py)只对已核实的小样例做枚举。调整样例后，应先评估枚举规模再更新样例摘要。

JDK 21 和 Python 3.11 以上环境下，在项目根目录按以下命令复查。只执行内置课程，候选答案均作为文本读取。默认检查两份结果表。更新课程后可在最后一条命令末尾加 `--write` 生成新表，再对照题意复核变化。Windows 下使用 `.\gradlew.bat` 和 `python`。

~~~bash
./gradlew :algo-library:classes
python3 -X utf8 -B tools/verify-practice.py
~~~

## 交付练习包的额外输入

从独立练习包直接取出 19 道题的 38 种解法，在含中文和空格的目录逐份编译或运行。用了 OpenJDK 21.0.13.1、GCC 14.2.0 的 C++20 模式和 CPython 3.14.10。每题另选两组输入，已逐一排除与内置样例相同的输入。共 228 次运行，三种语言的标准输出逐项相同。[逐课结果](custom-inputs.tsv)中的 `sample` 是额外输入的序号，不计入内置样例总数。

- 这些数据覆盖 7 个沿用旧课例 ID 的入口、第 501 和 502 名、旧构建出现过问题的类型以及最后几题。第 1126 名按字母上限、没有连续三个相同字母和达到最大长度验解，再比对同一解法三种语言的输出。
- 用[对照练习中的例子](../../METHOD_PRACTICE.md#自选输入再测一次)复查时，选择 `lesson` 对应目录。把 `input` 中的竖线替换为换行，按练习包 README.md 里的命令运行 `acm`。也可在 Windows 桌面版打开相应题目，用“输入数据”运行。
- 本次使用的 `AlgoStudio-Exercises.zip` 的 SHA-256 为 `e6647ad76316db8ff4fbc59d019793e082c92c232904a9d23faa8eb54c0ceeb1`。源文件与包内对应文件逐字节一致。

### 第 643 名的回调间隔

[Windows 首轮作业](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52572310802/job/162712749330)中，Java 的“根据身高重建队列 · 矮个先选空位”在 894×427、黑色、8× 时出现一次 7,327.3 毫秒的 JavaFX 回调间隔。整轮用时 21,728.0 毫秒。当场重播耗时 14,544.2 毫秒，最大间隔 40.4 毫秒。两次均完整检查 102 个步骤和 9 次定位。

[Linux 单独复现记录](queue-643.tsv)按相同顺序各运行第 642、643、644 名的两种 Java 解法。使用三个独立 JVM 串行测试，均为 JDK 21、JavaFX 21.0.8、Monocle、软件渲染，堆上限 840 MB。目标课例每轮完整回放分别用时 14,537.5、14,544.1、14,543.6 毫秒，最大回调间隔分别为 32.1、80.3、48.0 毫秒。第二轮触发当场重播后，该课例最大间隔为 32.0 毫秒。三轮共 18 次常规回放，核对 600 个可见步骤和 162 次定位，另有 2 次长间隔重播。不同系统的结果分开计算。记录能确认停顿发生过，无法据此判定原因。

在 Windows 上复查同一段，使用与首轮一致的程序，关闭其他重载任务，再依次从相同源码目录执行三次以下命令。每次都会创建新的进程和测试档案。

~~~powershell
.\tools\continuity.ps1 -CodeTop -AuditLanguage JAVA -Ranks 642-644 -RepeatGaps
~~~

## 独立复播后的五个课例

在 [Windows 独立复播](../windows/1160/isolated-playback.tsv)中仍有五个 Java 课例的回调间隔曾超过 50 毫秒。另在 Linux 启动三个独立的 JVM 依次播放这五项。每次用新档案，JDK 21、JavaFX 21.0.8、Monocle、软件管线，堆上限 840 MB。保留课例在全榜中的位置、窗口、主题和 8× 速度。下表是[原始数据](isolated-five.tsv)中每轮最大的间隔，单位为毫秒。

| 课例 | 第一轮 | 第二轮 | 第三轮 |
|---|---:|---:|---:|
| `unique` | 64.0 | 239.8 | 66.6 |
| `ct605-next` | 41.6 | 48.6 | 32.1 |
| `ct608-keep` | 32.0 | 32.4 | 48.0 |
| `ct618-delete` | 64.0 | 32.2 | 64.0 |
| `ct643-vacancy` | 48.0 | 37.8 | 47.9 |

15 次回放共核对 1,707 个可见步骤、135 次定位。另有五次当场重播，复核 257 个步骤、45 次定位。`unique` 在三次重播中分别为 32.0、32.0、32.1 毫秒。`ct618-delete` 两次重播的最大间隔为 64.0 和 52.5 毫秒。高亮行均在首次布局可见。两种系统均观察到偶发延迟，复查不能证明停顿已完全消失。
