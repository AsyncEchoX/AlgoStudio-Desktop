# Python 实验室回归测试

这组测试从应用内置题库读取标准输入与期望输出。每个样例都用三个新的 CPython 进程，分别检查脚本自身、默写评测和调试器。针对转盘锁与皇后搜索等长样例，独立参考跟踪每例最多收集 150 万次行事件，超限时该例会报错。此限制仅适用于测试工具。它不会启动 AlgoStudio 窗口，也不打开用户的学习数据库、草稿或运行历史。

## 直接检查便携版或已安装版本

在源码工程根目录打开 PowerShell。默认读取 `dist\AlgoStudio`，也可用 `-AppDir` 指定包含 `runtime`、`cpp` 和 `app` 的完整应用目录。编译测试工具和执行脚本都使用指定版本自带的环境。

```powershell
# 每份 Python 解法的第一个样例
.\tools\python-audit\run.ps1

# 全部样例，包含第一个
.\tools\python-audit\run.ps1 -Mode All

# 只跑第二个及以后的样例
.\tools\python-audit\run.ps1 -Mode Remaining

# 仅检查当前用户安装版的两份解法
.\tools\python-audit\run.ps1 -AppDir "$env:LOCALAPPDATA\Programs\AlgoStudio" -Mode All -Lesson 'binary,reverse'

# 复测指定解法的某个样例，序号从 1 开始
.\tools\python-audit\run.ps1 -Lesson combine -Example 2
```

`-Lesson` 使用课例 ID，可从 `algo-library/src/main/resources/python` 下对应的文件名去掉 `.py` 得到。`io.py` 是共享输入输出代码。不同解法使用不同 ID。`-Example` 只接受一个课例，并优先于 `-Mode`。

## 检查源码构建结果

已有 JDK 21、离线依赖和完整工具链时，可先用 Gradle 更新编译结果，再加 `-FromBuild` 测试。脚本从 `JAVA_HOME` 或 `JAVA_HOME_21_X64` 定位 JDK，从 `ALGOSTUDIO_CPP_HOME` 或默认的 `build\toolchain\cpp` 定位随包 Python。

```powershell
.\gradlew.bat --offline :algo-library:classes :algo-debugger:classes :algo-renderer:classes :algo-engine:classes
.\tools\python-audit\run.ps1 -FromBuild -Mode All
```

## 结果与复测

每次运行均在 `build\python-audit-<唯一编号>\python-lab.tsv` 生成独立报告。命令行会打印路径。报告按样例逐行写入。如果测试中断、失败或课例代码有改动，可把先前报告的实际路径传给 `-ChangedSince`。

```powershell
.\tools\python-audit\run.ps1 -Mode All -ChangedSince '.\build\python-audit-<唯一编号>\python-lab.tsv'
```

只有先前通过且课例 ID、序号、完整脚本摘要、输入和期望输出摘要全部相符的样例才会跳过。新报告只列本轮实际执行的样例。更换调试器、解释器或测试工具后，应去掉 `-ChangedSince` 做完整回归。

## 检查内容

- `line-events.py` 独立记录 CPython 在题解源码范围内发出的每一个 `line` 事件，同时验证完整脚本的输出。输入适配与输出代码也会实际执行。
- `Judge(Language.PYTHON)` 使用实验室的受限子进程重新运行完整脚本，检查标准输出。
- `PythonSession` 在题解的所有行设置断点，每次暂停后记录实际行号、调用栈和变量，用 `SnapshotBoard` 构造画布数据，再继续到下一次暂停。断点行号、次数、重复访问顺序和最终输出须与独立记录一致。类定义和函数定义可能在创建时触发行事件，设置断点观察参数时可选择函数体的第一行。
- `lines` 是该样例实际到达的不同源码行数。`events` 是独立运行的行事件数，`stops` 是实验室真实断点数。`boards` 计有内容的画布数据，`grids`、`graphs`、`deques` 计其中的矩阵、引用图与双端队列。`truncated` 记录因快照上限截取部分数据的次数。`max_depth` 记录最大用户代码栈深，两个 `_ms` 字段均含子进程启动时间。
- 实验室断点按真实行事件计数。教学动画还会标明函数调用、返回及同一行的多个操作，递归返回调用处时，解释器不一定再产生一次行事件。教学步骤对应关系另见 [源码行审计](../native-audit/README.md)。此工具验证调试事件和画布模型，屏幕动画与可见高亮由 [JavaFX 连续播放检查](../continuity.ps1) 覆盖。
