# AlgoStudio 1.0.1 测试报告

本次验证于 2026-12-27 在 Windows 11 x64 上进行。完整构建通过 **2,852 项 JUnit 测试**。两种语言各用 844 个内置样例核对真实程序执行顺序，每种语言的 15,807 组连续高亮均按序命中。以下数字对应本次样例和指定工具链。自定义输入、其他编译器以及不同系统上的演示仍可能有差异。

## 高亮流转

[逐样例 Java 结果](docs/reports/java-lines.tsv) · [逐样例 C++ 结果](docs/reports/native-lines.tsv) · [复验方法](tools/native-audit/README.md) · [索引与调试器记录](docs/reports/native-events.zip)

| 检查项 | Java 21 | C++20 |
|---|---:|---:|
| 课程 / 样例 | 168 / 844 | 168 / 844 |
| 教学动作 | 18,318 | 18,318 |
| 连续相同行合并后的目标数 | 15,807 | 15,807 |
| 按实际执行顺序命中 | 15,807 | 15,807 |
| 未命中组数 | 0 | 0 |
| 在目标位置记录的断点、进入或返回事件 | 21,371 | 24,996 |

Java 由 JDI 记录，C++ 由 GDB 记录。逐个样例检查教学行组成的序列能否依序出现在真实执行记录中。允许在两个教学步骤之间执行更多语句。递归方法的进入通过真实调用事件和声明位置关联。所有样例输出正确。上述独立复查和 JUnit 分开统计。

### 本次修正

1.0.0 在零钱兑换、无重叠区间和红黑树的 7 组 Java 样例中有 13 个行组未命中。部分跳转条件直接进入下一轮循环，源码中的 `continue` 没有独立的可停靠位置。1.0.1 重写了这三课的分支，两种语言同步处理，按实际条件分别讲解跳过和继续计算的原因。先用三课 17 组样例、850 个动作做定向验证，再完成上面的全库复核。命中标准没有放宽。

新增界面回归覆盖快速连续切换 Java 与 C++、切换期间立即定位高亮行、维持播放速度与视口、保留图节点位置、目标语言断点、预测草稿与已答结果。反复切换已答题时不会重复计分。

在英文 Windows 环境复现了中文包名和类名在启动子 JVM 时丢失的问题。修正后增加了真实编译、调试和中文输出回归。JavaFX 像素测试固定使用软件渲染，消除不同图形管线的舍入差异，保留了原有的逐像素断言。桌面应用仍按系统能力选择渲染管线。[托管 Windows 构建记录](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52040073976) 包含该次修复后的整套测试和镜像自检。

### 切换语言时的首次布局

语言切换时先根据教学步骤确定目标语句，代码面板获得可用高度后立即对准该行。窄小窗口内长注释经常换行，若用周边段落的估算高度居中，可能只显示一小截。现在对于开启换行且高度较小的面板，优先把目标行放在可见区域顶部。平时播放仍在接近边缘时才小幅跟随。

[逐课双向切换记录](docs/reports/language-switches.tsv) 使用隔离的 JavaFX 场景，依次打开 168 门课。每课选择两个确定的教学步骤，分别切到 C++ 和切回 Java，轮换三种主题、四组逻辑尺寸和七档倍速。共操作菜单 432 次，其中 48 组在同一轮界面事件中连续切换三次。336 个最终停留位置中，311 个对应不同的源码行号。

- 每次操作都检查代码语言、画布对象和目标行。每组操作后立即执行 CSS 与布局，尚未交还 JavaFX 线程时检查目标行与行号栏。本轮 336 个目标在首次布局时均可见。
- 课程加载完成后，再核对步骤、速度、动作、讲解、时间轴、唯一活动行和画布。336 组均通过。可见性按活动行号栏与视口交集达到 8 个逻辑像素或半行高度中较小者计算。这项检查不测量显示器实际出帧延迟，也不代表所有自定义输入。
- 新增的单链表回归在 1076×529 逻辑尺寸下定位文件下方的语句，来回切换两种语言，要求初次布局时行号栏带有活动标记且至少能看到 8 个逻辑像素。

## 已完成的构建回归

主构建使用 JDK 21.0.13.0.2、Gradle 9.8.2、JavaFX 21.0.8。40 个 JUnit 测试套件共 **2,852 项通过，0 失败、0 错误、0 跳过**。[按测试类查看](docs/reports/tests.tsv)

| 模块 | 套件 | 项数 | 重点 |
|---|---:|---:|---|
| algo-library | 29 | 2,583 | 课件、输入约束、随机参考算法、Java/C++ 输出、栈和源码行 |
| algo-debugger | 7 | 55 | 真实子进程、编译错误、限时终止、断点、对象和历史 |
| algo-renderer | 1 | 19 | 过渡、图形布局、箭头、节点拖动、命中和中断 |
| algo-storage | 1 | 5 | 保存与重开、复习安排、备份恢复及非法恢复处理 |
| algo-tests | 2 | 190 | 172 项播放和轨迹检查、18 项桌面集成检查 |

- [课程覆盖](ALGORITHM_COVERAGE.md) 含 168 个独立课例、844 组输入，共 18,318 步及 3,822 次可触发的预测。Java 课件记录算法执行事件，C++ 课程运行独立原生程序核对输出，教学中间状态来自共同的事件模型。代码实验室可观察真实运行时的调试状态。
- [C++ 原生对照](docs/reports/cpp-parity.tsv) 共 21,216 次，包括 18,816 组固定种子随机输入、844 组课内样例、342 组额外边界、103 组 Unicode、169 组空值、98 组应拒绝输入和 844 组模板。它们属于上述测试的内部数据。部分算法另有独立参考实现。
- [独立练习包](docs/reports/exercises.tsv) 将 168 个 Java 主程序和 168 个 C++ 主程序从 ZIP 分别编译，两种语言各用 844 份标准输入和预期输出逐一核对。另有 672 份题解类和精简模板逐一独立编译通过，合计检查 1,008 个源文件。实际使用的练习包 SHA-256 为 `d2931a78b01fb5f2c1f50108c21bcc236b91c47b7f350a863d7f5cd8e520ac22`。

## 12 个标杆的默认输入

桌面集成检查逐步对两种语言的活动行、解释和事件位置进行核对。下表为每种语言第一组输入的步数，点击课名可打开真实界面截图。

| 课程 | 步数 | 默认输出 |
|---|---:|---|
| [二分查找](docs/screenshots/binary.png) | 16 | 1，重复值的第一个下标 |
| [快速排序](docs/screenshots/quick-desktop.png) | 95 | [1, 2, 3, 5, 5, 7, 8] |
| [反转链表](docs/screenshots/reverse-desktop.png) | 29 | [5, 4, 3, 2, 1] |
| [最长无重复子串](docs/screenshots/unique-desktop.png) | 43 | 3 |
| [跳跃游戏](docs/screenshots/jump-desktop.png) | 7 | true |
| [跳跃游戏 II](docs/screenshots/jump2-desktop.png) | 22 | 2 |
| [划分字母区间](docs/screenshots/partition-desktop.png) | 82 | [9, 7, 8] |
| [二叉树前序](docs/screenshots/preorder-desktop.png) | 47 | [1, 2, 4, 5, 3, 6] |
| [组合](docs/screenshots/combine-desktop.png) | 97 | 从 [1, 2] 到 [3, 4] 共 6 组 |
| [打家劫舍](docs/screenshots/rob-desktop.png) | 29 | 12 |
| [每日温度](docs/screenshots/daily-desktop.png) | 45 | [1, 1, 4, 2, 1, 1, 0, 0] |
| [Dijkstra](docs/screenshots/dijkstra-desktop.png) | 63 | [0, 3, 1, 4, 6] |

## 画面、高亮与缩放

- [回放统计](docs/reports/renderer-audit.txt) 在三种主题、不同视图和画布尺寸下各走完 18,318 步。共 54,954 个事件帧、115,992 次布局、220,836 次绘制、98,655 次焦点命中及 4,257 次抽样快照。包括回退、前进和打断过渡。
- [连续播放采样](docs/reports/continuity.tsv) 采自 1.0.1 应用运行时的 JavaFX 实时时钟和独立场景，覆盖两种语言各七档速度。合计 6,293 个 JavaFX 脉冲，核对 172 个可见位置、126 次主动跳转。包含 35 处换行、44 次跨度超过三行的移动、6 次连续同一行。检查唯一活动样式、行号栏、光标、操作名、讲解、时间轴和计数器。显式应用 CSS 和布局后未观察到需要再等一个脉冲的事件。没有将这项结果等同于显示器刷新率。
- [高速快排采样](docs/reports/pulses.txt) 在本次构建记录 229 个脉冲间隔，中位 16.02 ms、P95 为 16.59 ms、最长 32.21 ms。不同机器、负载和输入会影响结果。
- [125%](docs/reports/scale-125.txt) 与 [150%](docs/reports/scale-150.txt) 分别在隔离的 Windows JavaFX Glass 进程下运行，每组 8 个场景。Screen 返回 1.25 和 1.50。对应 1366×768、1920×1080、2560×1440，预留窗口装饰和任务栏占用。未修改系统 DPI，未覆盖所有多屏和显卡组合。
- [实机截图](docs/screenshots/README.md) 及 [演示视频的事件索引](docs/reports/video-steps.tsv) 包括在二分查找同一教学步骤，从 Java 第 8 行切换到 C++ 第 9 行。

## 安装与离线边界

- 安装器校验完整 ZIP、逐文件摘要和卸载组件。将 ZIP 解压至带中文和空格的路径后，独立启动并通过下述离线自检。确定公开仓库名后更新了使用指南链接，重新生成并核对文件清单。本机验证的便携目录含 26,156 个文件。GitHub 托管环境使用另一发行版的 JDK 21，文件数量、大小和摘要可能不同。以对应发布页的附件和校验清单为准。
- [安装程序测试](tools/installer/test.ps1) 将目录、快捷方式和注册表隔离，使用轻量模拟包复测首次安装、陌生目录保护、替换后失败回退、旧版留存、正常卸载，以及对新增和改动文件的保留。
- 另用本机构建的完整 EXE 在当前用户下从 1.0.0 更新至 1.0.1。核对旧版程序目录、桌面与开始菜单的快捷方式、卸载注册和独立学习数据目录。由更新后的桌面快捷方式启动，窗口响应正常。未对真实学习资料执行卸载或恢复。

[安装镜像自检](docs/reports/installed-image-check.txt) 由实际打包的 exe 启动。移除外部 Java、GCC 路径后，用随包工具编译和调试，验证 844 组输入、12 个标杆场景、168 个关联地址、子 JVM、JDI、GDB/MI、SQLite 和 JSON。Java 代理选择器阻止外部请求，记录到 0 次外部代理请求。本机保留回环通信，未关闭物理网卡。链接检查确认应用内存在可用的地址，外站访问仍取决于网络及网站状态。

另一次 [本地依赖构建](docs/reports/offline-build-check.txt) 使用带空格及中文的独立路径、103 项校验通过的本地依赖、独立 Gradle 缓存、JDK 21.0.13.0.2 和离线参数。该轮使用从 GitHub 下载的 [09da564 源码归档](https://github.com/AsyncEchoX/AlgoStudio-Desktop/archive/09da564750542f9b897ef4a796e9e9929dff96b8.zip)，通过 2,851 项测试和启动器自检。该次验证早于最后加入的代码面板首次布局测试。

## 复查入口

见 [构建说明](README.md)、[高亮顺序复验](tools/native-audit/README.md)、[调试器说明](algo-debugger/DEBUGGER.md) 和 [已知限制](KNOWN_ISSUES.md)。在已构建的源码目录下，可用以下命令分别执行复查。练习检查需要 JDK 21，原生行检查需要 Python，均只应运行可信程序。

~~~powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\tools\verify.ps1
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\tools\continuity.ps1
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\tools\continuity.ps1 -LanguageSwitches
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\tools\installer\test.ps1
python tools/check-exercises.py --all-files --jobs 3
python tools/native-audit/native-lines.py --language cpp
python tools/native-audit/native-lines.py --language java --batch 42
~~~
