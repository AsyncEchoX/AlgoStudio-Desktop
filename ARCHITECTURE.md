# AlgoStudio 架构与运行约束

桌面端用 Java 21、JavaFX 21、RichTextFX 和 SQLite。程序启动后直接进入本地工作区。内置课件、题单、字体、代码模板、编译器与调试组件均在本机。不需要浏览器或本地 Web 服务。

## 从输入到屏幕

~~~text
输入文本 ─→ 课程校验 ─→ 带事件采集的 Java 方法 ─→ TraceBuilder ─→ Trace
                  └→ C++20 程序或 Python 脚本 ─→ 核对结果与源码位置 ─┘
                                      ↓
                           Player 选择同一个 Frame
                         ┌───────────┼───────────┐
                 VisualBoard      WatchPane     StudyView
                 布局、插值、命中   源码、变量、栈   操作、解释、预测、时间轴

自由代码 ─→ 独立子进程 ─→ JDI、GDB/MI 或 sys.settrace 暂停 ─→ DebugSnapshot
                                      ↓
                       实验室编辑器、对象检查器、快照画布、历史
~~~

内置课程的时间单位是教学事件。自由代码的时间单位是真实调试器暂停。两者可以使用同样的画布元素，前进、后退和断点的含义各自明确。

## 八个模块

| 模块 | 主要职责和入口 |
|---|---|
| [algo-core](algo-core/src/main/java/cn/algostudio/core) | 纯 Java 数据契约。`Lesson`、`Trace`、`Frame`、`Board`、`Blocks`、`Stats`、`Quiz`、`Call` 和 25 种 `Op` |
| [algo-engine](algo-engine/src/main/java/cn/algostudio/engine) | `TraceBuilder` 冻结结构和变量、记录事件及预算。`Player` 管理步号、速度、预测与断点 |
| [algo-library](algo-library/src/main/java/cn/algostudio/library) | `Catalog` 载入课件，`RandomInputs` 生成有效输入，`Problem` 管理题目链接。`CppCatalog`、`CppBuild` 和 `NativeCourse` 负责 C++ 内容、编译和运行。`PythonCatalog`、`PythonCourse` 负责 Python 代码、行号映射与执行 |
| [algo-renderer](algo-renderer/src/main/java/cn/algostudio/renderer) | `VisualBoard` 管理画布相机和运动。行、网格、网络、森林、邻接表示和边路由分别布局 |
| [algo-debugger](algo-debugger/src/main/java/cn/algostudio/debugger) | `JavaEditor` 处理三种语言的编辑、词法着色、选区与执行行定位。`LabPane` 组织编译、执行、暂停、历史和对象图。`Judge` 准备默写答案并执行样例 |
| [algo-storage](algo-storage/src/main/java/cn/algostudio/storage) | `Store` 维护内存镜像、SQLite 顺序写入和迁移。`Plan` 生成可编辑学习安排 |
| [algo-desktop](algo-desktop/src/main/java/cn/algostudio/desktop) | `Launcher` 和 `AlgoStudio` 负责窗口和工作区。课程导航、学习页、操作输入、阅读、调试数据、对比和复习计划各有视图。`PackageCheck` 从真正的应用启动器自检 |
| [algo-tests](algo-tests/src/test/java/cn/algostudio) | 跨模块测试、JavaFX 场景、缩放和绘制审计。算法、调试、存储、画布的专项测试也随所在模块维护 |

构建依赖方向由 [根构建脚本](build.gradle.kts) 管理。核心模型不引用 JavaFX。课程库依赖引擎，调试器复用渲染器。桌面端组合模块，测试工程引用桌面端。用户程序的字节码不会加入主应用类路径。

## 课程和源码行

1. [weaveLessons](algo-library/build.gradle.kts) 识别资源目录下的 `.algo`，生成索引和带采集语句的 Java 方法。编译在构建期完成。应用运行时只解析元数据和展示代码。
2. `//>`、`//<` 和具名语句锚点决定事件对应的可见源码行。行尾中文注释分离为逐行说明。追加 ACM 输入口不会移动前面的算法行。两个代码视图共享断点位置。
3. C++ 和 Python 先按输入生成语义轨迹，再执行对应的原生程序 `algostudio-lessons.exe` 或 Python ACM 脚本。Python 通过管道读取 UTF-8 源码长度、脚本和输入，使用 `-I -B -S -X utf8` 启动随包解释器。只允许已知的内置课件走这条路径。结果不同或映射缺失时停止显示新轨迹。映射覆盖正文、活动栈、已返回的调用和预测讲解。实际的对象、容器和调用由代码实验室单独读取。
4. `StudyView.runInput` 先暂停并取消旧任务。虚拟线程重新执行课程、检查事件所需的视图。只在标签仍有效、请求编号仍匹配时交给 JavaFX 线程。失败显示可修改的输入和原因，保留上次可用演示。追加结构操作会重算脚本，从最近一次 COMMAND 开始回放。
5. 在代码栏切换语言时，以教学步骤作为共同位置。每步保留原始语义行号，切换时按原始位置映射到目标语言。多个 Java 行可以合并在同一条 Python 表达式中，切回时依然可以分辨各个步骤。先预览目标代码行，再用完成校验的轨迹恢复播放。交接时保留画布平移、缩放、图节点坐标和预测答题状态。遇到目标语言的断点会停下。不同语言的行号、断点和草稿分别保存。新增课程步骤详见 [课程格式](LESSON_FORMAT.md)。

## 题目和解法

[CodeTop](algo-library/src/main/java/cn/algostudio/library/CodeTop.java) 用一道题对应多条课例的方式建立索引。[目录清单](tools/installer/catalog.properties)按顺序列出前 500 名的 3 份表和后续 66 份分段表。每行包含排名、题号、难度、频度、原有课例 ID、首选课例 ID、课例题名、分类、新增标志、选择理由和 CodeTop 原题名。`solutions.tsv` 以排名关联每种方法的 ID 和名称。加载时校验排名连续、频度非增、题号唯一、首选顺序、同题链接一致、一个实现只属于一道题等约束。

- `forLesson` 只返回一道题的首选课例，用来构建排名、统计和分类。`forProblem` 对同一道题的所有解法都能找到相同的排名和出现次数。仅关联练习的课例不会获得原题的排名。`all` 读取整个榜单，`top100`、`top300`、`top500` 取同一总榜的不同前缀，`atRank` 按 1 起算。
- [CodeTopFrequency](algo-library/src/main/java/cn/algostudio/library/CodeTopFrequency.java) 为所有实现提供出现次数。先继承全榜索引，再加载扩展表。直接匹配、关联项、未收录项分开检索。用可选整数表示缺失，校验题号、同排名同频度、总榜顺序及全集覆盖。
- [Question](algo-library/src/main/java/cn/algostudio/library/Question.java) 按实现 ID 读取题意、演示约束及首例解释，拼接当前语言的输入输出格式和实际样例。题目页与默写页共用 [QuestionPane](algo-desktop/src/main/java/cn/algostudio/desktop/QuestionPane.java)，练习包与本地索引复用同一手册。“复制题目”只取题面字段，无须读取用户草稿。数据库课例在阅读页提供独立 SQL 附录，不拼入题干和默写页。
- [PracticeAnswers](algo-library/src/main/java/cn/algostudio/library/PracticeAnswers.java) 先比对标准输出，再按题目的约定验证合法的其他答案。例如拓扑排序逐条检查先后依赖，最大整除子集核对输入成员、相互整除和最优长度。数字比较根据题意使用精确数值或指定误差。其余题保留原有输出要求。
- [Tutorial](algo-library/src/main/java/cn/algostudio/library/Tutorial.java) 在本地索引中按课例 ID 查找代码随想录文章。优先匹配当前方法，缺省时只允许来自同一道 CodeTop 题的首选课例。目标域名和协议固定，文章路径与页内标题经校验和编码后才交给浏览器。界面不预载网页。
- [CourseTabs](algo-desktop/src/main/java/cn/algostudio/desktop/CourseTabs.java) 将标签栏与“全部关闭”按钮分开布局，保留 JavaFX 的原生滚动与溢出菜单。清空时保存所有课程，记录标签顺序、当前课例和空白页状态。恢复时重建各课例并选中原课程，避免让关闭的视图继续播放。
- 侧栏把标签筛选与榜单名次分开。长分类滚出标题时，依据 JavaFX 列表固定行高和滚动位置定位当前分组，复用原有开合动作，收起后保持课例、输入和播放步号。
- [WatchPane](algo-desktop/src/main/java/cn/algostudio/desktop/WatchPane.java) 的纵向面板按用户的拖动保存高度比例。收起时移除下方控件并跳过列表重绘，保留当前帧和前一帧。恢复后按原选项卡刷新，防止快进后仍显示旧变量。
- 每种解法都有独立的 `Lesson`、可编辑输入、Java、C++ 与 Python 源码、行号映射和学习记录。既有 ID 继续使用，即使推荐的实现已经改变，也能认出旧进度。题目级别的标签标明推荐方法，当前方法单独显示。
- 从解法菜单或思路页切换时暂停当前演示，向目标课例提交上次已运行的输入并从第 1 步开始。切换语言使用同一解法、同一语义步骤。前者会产生新算法轨迹，后者保持播放位置。
- 树形布局按原树计算，Morris 遍历的临时回边另行绘制。它们不参与子树递归布局，可从历史帧重放借用、返回和拆线。

## 保持动画和高亮同步

`Trace.at(i)` 从 0 开始，界面步骤号与源码行号从 1 开始。每个 `Frame` 同时保存步号、源码行、操作、说明、结构、变量、栈、最近返回、预测题和累计计数。需要前后值时读取相邻两帧。`Blocks` 将大行分成每块 16 项的不可变分段，对照上一版复用相同分段。每步可以按索引直接恢复。重新生成轨迹仍需逐步执行算法。

- **播放**　工作区共用一个主脉冲源。`Player` 自身不创建计时器。1 倍速的事件间隔为 1.05 秒。到期的脉冲最多推进一个事件，慢机可能延长间隔，不跳过中间断点。暂停、拖动、前进和回退统一改变当前位置。
- **预测和断点**　预测在目标帧显示前暂停，确认答案后允许进入这一步。正常播放在命中源码行时停在该帧。跳到关键操作可定位交换、DP、剪枝、返回、改边、回溯、命令或预测题。对比页左右各有独立的源码位置和计数。
- **画布**　结构布局提供几何位置、身份与命中区。`VisualBoard` 的短时脉冲仅处理位置、箭头、透明度、交换轨迹和相机运动。它没有改变算法步号的权限。单步默认 260 毫秒，连续回放按倍率缩短。定位、重置、减少动态效果可以直接显示目标。拖动节点改变布局坐标，算法中的连接和数值不变。
- **代码**　行号、变量、步号和 RichTextFX 的段落样式一起切换到目标事件。独立的 `ExecutionSlide` 在文字下方绘制唯一的执行框，不接收鼠标事件。它逐帧测量实际段落，按平滑插值移动并伸缩，结束后交给段落背景。1 倍速通常用 180 至 248 毫秒，任何倍率最多占用步间隔的 65%。同一行无需重播。快速转向从当前可见位置出发，换语言只传递坐标。自动滚动时保留视口中的起点，只重新测量目标，避免滚动把高亮框先推向反方向。可见区域边缘预留至多约三行，在约 86 毫秒内调整滚动。跨页跳转先定位，虚拟单元重新布局后校正。编辑区和变量区取同一个目标事件。
- **统计**　比较、交换、数组访问、调用、深度、状态计算和事件总数均源自埋点。一次交换可代表多次数组访问。倍速、绘制时间和编译耗时均不计入教学操作数。

单条轨迹限制为 24,000 步、128 层、每结构 8,192 单元，累计保留变化预算 1,500,000 项。递归树较大时优先保留活动和近期调用。课程还各自限制输入。录制事件时检查取消标志，避免超量追踪。限制细节见 [已知边界](KNOWN_ISSUES.md)。

`algo-library` 的 `StudyView` 为三语教学动作收集局部变量、指针、棋盘与图。大规模搜索的重复动作可折叠，已显示的调用需配对返回，计算本身持续到最后。桌面模块的同名类负责课例及播放状态。`TeachingSource` 允许同一实现复用语言注解，题名、排名、学习档案和原题链接仍由各自 ID 决定。

## 自由代码的执行边界

[调试器说明](algo-debugger/DEBUGGER.md) 记录了协议、采集类型和超时。Java 通过编译工作进程调用 JavaCompiler，随后启动新 JVM。JDI 只绑定本机 IPv4 回环地址。C++ 经 GCC 编译，GDB/MI 使用本地管道和 DWARF 符号，随包的 Python 辅助读取容器。Python 实验室独立启动 CPython，通过 `sys.settrace` 观察主脚本的调用、行号、异常和返回。`SnapshotPacket` 解析 GDB 与 Python 的有界快照，检查每段长度和类型。`SnapshotBoard` 将暂停数据转换成结构图，未知对象保留可读字段。

历史仅回看已保存快照。继续和单步命令作用于真实暂停位置。自动单步等到快照可用才安排下一次，离开页面或最小化时停止自动推进。读写、计时、内存和进程树退出由实验室分别控制。**只允许自己信任的本地代码。** 子进程拥有本机用户权限，没有恶意代码隔离能力。

## 学习数据

默认路径 `%LOCALAPPDATA%\AlgoStudio\learning.db`，可以用 JVM 属性 `algostudio.home` 指定独立数据目录。测试使用独立位置。SQLite 表 `records(domain,id,body)` 以 `(domain,id)` 为联合主键，使用 WAL 和 `synchronous=FULL`。读取和编辑先进入同步保护的内存镜像，写入排到同一个后台线程。`flush` 等待已有写入并报告失败。

主题、布局、课程输入、步号、掌握程度、学习时长、错题、复习时间、计划和代码草稿按各自域保存。课程笔记与默写有短延迟保存，实验室编辑约 500 毫秒，窗口另以 3 秒间隔保存，失焦和关闭会补存。突然断电仍可能丢失尚未提交的编辑。

JSON 备份有格式版本。恢复前检查版本、大小、数据分组与关键值，生成 `restore-safety-*.json`，再串行执行事务。导出保护正在使用的数据库和 WAL 文件。备份与笔记可能包含私人源码，迁移时请自行保管。

## 发布与回归

完整构建强制重跑测试，随后生成覆盖清单、练习包、缩放和绘制审计。`jlink` 保留 JavaFX、编译器、调试器和子 JVM。`jpackage` 生成 Windows app-image。脚本将 GCC、GDB、CPython、标准库、运行库、头文件、许可和帮助放到应用目录。`tools/verify.ps1` 清除本次启动的外部 JDK、工具链路径，启动 `AlgoStudio.exe --self-test`，要求进程和通过标记同时成功。自检仅向新目录输出。验证方法、测量范围和复跑命令见 [测试报告](TEST_REPORT.md)。

[安装程序构建脚本](tools/installer/build.ps1) 读取便携版 ZIP，逐项生成 SHA-256 清单，编译卸载程序，再将原始 ZIP、文件清单和卸载程序一起嵌入安装程序。构建末尾执行 `--verify`，不写程序目录。正常安装先校验资源，将文件写到同一磁盘的新目录并核对内容，识别原安装和进程后替换目录。用户数据由应用管理，安装程序不读取学习数据库。卸载按清单逐文件判断，保留内容已经变化或清单以外的文件。测试使用独立的目录与临时注册表项，见 [安装测试](tools/installer/test.ps1)。
