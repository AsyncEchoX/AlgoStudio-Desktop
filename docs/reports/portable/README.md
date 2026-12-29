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

## 隔离的 Linux 回归

每次从对应源码快照运行 12 套 JDK 21 测试。Linux 下的 JUnit 任务没有设置随包工具的 `algostudio.cpp.runner` 属性，因而跳过一项。对每个版本另行调用该测试方法，使用工作区的 CPython 3.14.10 检查基准输出、补充平面字符、错误输入、程序异常和标准输入。原始跳过计数保留。[Windows 验收](../windows/README.md)使用随包工具链。

| 逐套件结果 | 通过 | 失败 | 跳过 | Python 单测另跑 |
|---|---:|---:|---:|---|
| [780 题](linux-780.tsv) | 18,943 | 0 | 1 | 通过 |
| [910 题](linux-910.tsv) | 21,617 | 0 | 1 | 通过 |
| [1,050 题](linux-1050.tsv) | 24,471 | 0 | 1 | 通过 |
| [1,120 题](linux-1120.tsv) | 25,883 | 0 | 1 | 通过 |
| [1,160 题](linux-1160.tsv) | 26,663 | 0 | 1 | 通过 |

可在独立源码目录运行以下检查。项目没有配置随包工具链时，JUnit 会按条件跳过相应测试。不要把不同构建和重复执行的计数相加。

~~~bash
./gradlew --no-daemon --no-parallel --max-workers=2 :algo-library:test \
  --tests '*CodeTopTest' --tests '*DenseTraceTest' --tests '*QuestionTest' \
  --tests '*TutorialTest' --tests '*SolutionComparisonTest' --tests '*AllLessonsTest' \
  --tests '*RandomInputsTest' --tests '*CppCourseTest' --tests '*PythonCourseTest' \
  --tests '*CppTeachingAuditTest' --tests '*GuardFlowTest' --tests '*RecTraceContractTest'
~~~
