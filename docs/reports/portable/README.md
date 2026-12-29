# 无界面回归

[开发版测试记录](../../../TEST_REPORT.md) · [逐批课件](../../EXPANSION.md) · [Windows 回放和构建](../windows/README.md)

## GitHub Actions

[运行编号、提交、逐套件计数和报告摘要](github.tsv)来自每次运行的 `headless-reports`。已校验压缩包的长度和 SHA-256，再按模块首页核对各套件总数、失败数与跳过数。测试覆盖题单与频度、教学帧、题面、多解法一致性、教程映射。Windows 构建与实际回放单独记录。

| 榜单上限 | 运行 | 测试数 | 失败 | 跳过 |
|---|---|---:|---:|---:|
| 520 | [6ce0de4](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52514009188) | 674 | 0 | 0 |
| 650 | [eb10dae](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52520507342) | 806 | 0 | 0 |
| 780 | [d28215a](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52526544886) | 939 | 0 | 0 |

## 隔离的 Linux 回归

[780 题版本](linux-780.tsv)在 JDK 21 上执行了 12 套测试，18,943 项通过，1 项跳过。跳过项由 `algostudio.cpp.runner` 的系统属性控制。另在同一源码上直接调用该测试方法，使用工作区的 CPython 3.14.10 通过基准输出、补充平面字符、错误输入、程序异常和标准输入测试。Windows 随包运行时仍须在相应构建中验证。

可在独立源码目录运行以下检查。项目没有配置随包工具链时，JUnit 会按条件跳过相应测试。不要把不同构建和重复执行的计数相加。

~~~bash
./gradlew --no-daemon --no-parallel --max-workers=2 :algo-library:test \
  --tests '*CodeTopTest' --tests '*DenseTraceTest' --tests '*QuestionTest' \
  --tests '*TutorialTest' --tests '*SolutionComparisonTest' --tests '*AllLessonsTest' \
  --tests '*RandomInputsTest' --tests '*CppCourseTest' --tests '*PythonCourseTest' \
  --tests '*CppTeachingAuditTest' --tests '*GuardFlowTest' --tests '*RecTraceContractTest'
~~~
