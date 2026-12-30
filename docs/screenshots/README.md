# 实际运行截图

图片来自 JavaFX 场景快照和打包程序自检。测试使用独立档案。下方列出可以在应用内重现的查看顺序。

## 面试讲解

打开顶部「面试讲解」，按下表选择栏目、题号和步骤即可复现。图中仅含样例数据。

| 入口 | 位置 | 观察内容 |
|---|---|---|
| [后端手写](interview-backend.png) | 01 题，第 8 步 | 访问将键 1 移到前面，代码停在第 52 行 |
| [SQL 查询](interview-sql.png) | 01 题，样例 A，第 3 步 | 排除未出分记录，20 行变为 19 行 |
| [SQL 结果差异](sql-diff.png) | 14 题，手写 SQL，样例 A | 把计数误写成 `COUNT(*)` 后，空部门人数从 0 变成 1 |
| [只有 A 组通过](sql-partial.png) | 01 题，手写 SQL，样例 B | 在过滤条件中排除学号 8，观察 B 组漏掉的记录 |
| [两组通过](sql-pass.png) | 01 题，手写 SQL，样例 A | 恢复正确过滤条件，两组均符合预期 |
| [事务与更新](interview-transaction.png) | 01 题，第 4 步 | 先检查余额并扣款，再决定下一步 |

## 在全榜中按步练习

在左侧选择“CodeTop 全榜”，搜 `ct` 加名次，例如 `ct1160`。用首选解法的第一个样例，右侧保留 Solution 视图。选择下表的语言，拖动底部进度条，再用单步按钮停到指定位置。图中的步号和代码行均从 1 开始。

| 名次与截图 | 语言 | 步号 / 总步数 | 高亮行 | 暂停时看什么 |
|---|---|---:|---:|---|
| [501 · 二叉搜索树的编解码](codetop-501.png) | Java | 58 / 115 | 51 | 键 6 不在开区间 `(-1, 1)` 内。本层返回空节点，位置仍是 3。画布保留刚才的判断，右下角变量已回到上界为 3 的外层调用。 |
| [703 · 早餐组合](codetop-703.png) | C++ | 11 / 20 | 14 | 主食 10 元，预算 15 元。刚排除 6 元的饮料，剩下两杯 5 元的饮料都能搭配。 |
| [772 · 灯泡开关 III](codetop-772.png) | C++ | 13 / 24 | 11 | 已经点亮 3 盏，最右编号也是 3。下一步检查前缀是否全亮。 |
| [1000 · 数组的相对排序](codetop-1000.png) | C++ | 22 / 45 | 16 | 前三个位置已填入 2，当前把 1 写入下标 3。观察下一步才递增的写指针。 |
| [1100 · 无向图的连通分量](codetop-1100.png) | Python | 25 / 48 | 24 | 图中节点 3 指向节点 2。`parent[2]` 仍是 2，因此返回 2 作为代表。 |
| [1136 · 子数组最大平均数 I](codetop-1136.png) | Python | 8 / 14 | 7 | 移出 1 后，当前窗口和是 51。此时还没有用它更新之前的最大和 2。 |
| [1149 · 直方图的水量](codetop-1149.png) | Java | 14 / 27 | 12 | 左、右屏障均为 2。下标 5 的柱高为 0，先预测本格能积多少水，再单步验证。 |
| [1151 · 区域和检索](codetop-1151.png) | Python | 28 / 54 | 32 | 看下标 1 到 4 的四个数。两个前缀和相减得到 `25 − 1 = 24`，再切换到线段树复算。 |
| [1160 · 将 N 叉树编码为二叉树](codetop-1160.png) | Python | 44 / 87 | 33 | 从节点 1 的左孩子 3 开始，沿右指针找回 2 和 4。上图的三个孩子对应下图的兄弟链。 |

[本次 Windows 构建](https://github.com/AsyncEchoX/AlgoStudio-Desktop/actions/runs/52572310802/job/162667326862)提供了 [101 张截图的尺寸与摘要](../reports/windows/1160/screens.tsv)，其中包括 62 个桌面场景、两档缩放各 18 个场景和 3 个便携版调试断点。上述 9 张图的步号与源码行已同[独立样例记录](../reports/portable/sample-steps-1160.zip)逐个比对。讲解按钮截图及三张动图沿用原交接文件。

[重建安装包时的同组截图](../reports/windows/1160/installer/screens.tsv)与本页的 101 个场景逐一对应。尺寸全部相同，93 张逐字节相同，包括全部以 `codetop-` 命名的静态图和三张调试器截图。其余八张保留各自的摘要。两种缩放各有三张图存在局部像素差异，`cpp-combine.png` 底部消息不同，`python-binary.png` 中间分隔条位置相差 8 像素。两次二分查找截图均显示第 3 步、第 5 行、`left=0`、`right=7`、`mid=3`。

## 使用 CodeTop 300 与 500

- [前 300 的最后一题](codetop-300.png) 通过二分查找定位目标元素第一次出现的位置。
- [第 301 名](codetop-301.png) 展示山脉数组峰顶两侧的搜索。
- [第 339 名](codetop-339.png) 用棋盘和递归树展示回溯。
- [第 494 名](codetop-494.png) 演示图的分组与广度优先遍历。
- [第 500 名](codetop-500.png) 把 Python 的叶节点判断与树上高亮相对应。

[第 500 名的三语言动图](codetop-500-playback.png) 从第 12 步开始，按 0.75× 遍历右子树。看高亮框从判断叶子的语句向上滑到递归入口，再向下滑回。第 15 步在同一个节点切换两次语言，随后继续用 Python 播放。录制用时约 15.4 秒，[每次切换的时间、语言、步号和行号](../reports/codetop-500-playback.tsv)可与画面核对。

## 读题与练习

[每日温度的题目页](python-question.png) 展示了总榜第 101 名、65 次的标记。题意、输入、样例和解释可以一起复制。数据范围下的“代码随想录 · 题解”可打开单调栈讲解。代码下方可拖动分隔条调整变量面板。

[路径总和 II 的讲解按钮](article-link.png) 位于画布上方的力扣题号旁。搜 `ct87`，选 Java，将右下角的倍速调到 `0.75×`，再拖动时间轴到第 29 步。路径 `5 → 4 → 11 → 2` 的和为 22，代码第 19 行正在复制这条路径。点击“代码随想录”可打开[路径总和 II 对应章节](https://programmercarl.com/algo/binary-tree/0112-path-sum.html#_113-%E8%B7%AF%E5%BE%84%E6%80%BB%E5%92%8Cii)。

[全部关闭后的课程页](tabs-cleared.png) 可以撤销清空，恢复刚才的标签和进度。点击标题旁的 × 也可以只关一项。

## 执行框上下滑动

![在 C++ 链表头插法里高亮从第 5 行滑至第 6、7 行，回到第 4 行](execution-slide.png)

这段约 5.7 秒的动图用程序中的编辑器显示一段独立的头插法示例。新节点先连上旧表头，再更新头指针。循环回到读数条件时，高亮框会向上滑。录制使用 0.75× 的步间隔。可对照[逐次检查](../reports/execution-slides.tsv)，也可打开二分查找，使用键盘左右方向键反复往返。

## 三种语言与鼠标复制

[二分查找的三语言动图](three-languages.png) 用 0.75× 播放。Java 第 8 行、C++ 第 9 行、Python 第 5 行都在计算第 7 步的中点，切换时保留区间和步号。继续播放到第 9 步，再看右边界。文件按实际时间间隔保存，约 12 秒后循环，另附[语言、步号与行号对照](../reports/three-languages.tsv)。

![米色主题中，左键选中读数说明。右侧 Python 第 5 行仍停在计算中点的位置](python-copy.png)

- [Python 二分查找](python-binary.png)　停在第 3 步，左键拖选下方讲解，在选区上右键选择“复制选中文字”。代码正文同样支持跨行拖选和右键复制。
- [Python 组合](python-combine.png) · [链表操作](python-list-editor.png) · [同屏比较两种算法](python-compare.png)
- [从 Python 课件进入调试](python-lesson-debug.png)　实际运行在第 6 行暂停，右侧显示 `nums` 和 `mid`。点击调用栈可查看上层参数。

## CodeTop 100

![反转链表 II 的 C++ 演示，左侧可见名次、出现次数和分类](codetop-new.png)

- [按最优解分组](codetop-categories.png)　打开左侧下拉框，选“按最优解分类”，再点 100、300、500 或全榜切换范围。可看到深度优先搜索、链表等分组和每组题数。
- [同题解法对照](codetop-methods.png)　搜 `ct1`，演示“集合收缩窗口”，再点“思路”。即使当前演示另一种解法，最优解仍会排在第一位。
- [Morris 遍历](codetop-morris.png)　搜 `ct63`。第 8 步将前驱临时连回根，继续观察返回后何时拆掉它。
- [后缀自动机](codetop-automaton.png)　搜 `ct95`。查看数组中当前字符的去向、后缀链接和最长匹配。
- [完整题单](../../ALGORITHM_COVERAGE.md#codetop)　按排名核对频度、分类和三种语言的来源文件。数据为 2026-12-29 离线快照。

## 同一工作区

![Java 二分查找。right 在合法末尾边界，源码停在中点计算](binary.png)

![米色主题下的 C++ 组合。语言入口紧靠 Solution 左侧](cpp-combine.png)

- [C++ 二分查找](cpp-binary.png) · [米色](beige.png) · [白色 1920×1080](light-1080.png) · [白色 2560×1440](light-1440.png)
- [演示布局](presentation.png) · [隐藏代码](presentation-canvas.png) · [左右对比与断点](compare-code.png)
- [思路](guide.png) · [预测](prediction.png) · [默写](writing.png) · [笔记与复习](notes.png) · [学习计划](planner.png)
- [单链表](list-editor.png) · [哈希冲突链](cpp-hash-editor.png) · [堆与数组](heap-editor.png) · [C++ 图算法](cpp-graphs.png)

## 12 个标杆案例

| 入门与结构 | 贪心与递归 | 状态与遍历 |
|---|---|---|
| [二分查找](binary.png) | [跳跃游戏](jump-desktop.png) | [组合](combine-desktop.png) |
| [快速排序](quick-desktop.png) | [跳跃游戏 II](jump2-desktop.png) | [打家劫舍](rob-desktop.png) |
| [反转链表](reverse-desktop.png) | [划分字母区间](partition-desktop.png) | [每日温度](daily-desktop.png) |
| [无重复字符的最长子串](unique-desktop.png) | [二叉树 DFS](preorder-desktop.png) | [Dijkstra](dijkstra-desktop.png) |

## 代码实验室

[Java 的 JDI 断点](debugger.png) 停在计算中点之前。[C++ 的 GDB 单步](cpp-debugger.png) 已经读出 `mid = 3`。[Python 的脚本跟踪](python-debugger.png) 使用随包的 CPython。三张图都来自便携版启动的实际调试会话。

## 窗口适配

在 1366×768 下对照 [初始页面](start.png)、[算法对比](compare.png)、[代码实验室](lab.png)，再看 [1440×900 的二分查找](binary-desktop.png)。使用相同物理尺寸的画面检查 [125%](small-125.png) 和 [150%](small-150.png) 下哪些区域仍可见。

## Windows JavaFX 缩放

每个比例在独立进程中设置 Glass 缩放并读取 JavaFX 屏幕返回值。可用区域预留系统栏空间。检查日志见 [125%](../reports/scale-125.txt) 和 [150%](../reports/scale-150.txt)。

| 目标分辨率 | 125% | 150% |
|---|---|---|
| 1366×768 | [二分](scale-125-binary.png) · [跳跃 II](scale-125-jump2.png) | [二分](scale-150-binary.png) · [跳跃 II](scale-150-jump2.png) |
| 1366×768 | [实验室](scale-125-lab.png) · [对比](scale-125-compare.png) | [实验室](scale-150-lab.png) · [对比](scale-150-compare.png) |
| 1366×768 | [默写](scale-125-practice.png) · [计划](scale-125-plan.png) | [默写](scale-150-practice.png) · [计划](scale-150-plan.png) |
| 1920×1080 | [组合](scale-125-combine.png) | [组合](scale-150-combine.png) |
| 2560×1440 | [Dijkstra](scale-125-dijkstra.png) | [Dijkstra](scale-150-dijkstra.png) |

| 1366×768 | 125% | 150% |
|---|---|---|
| C++ | [二分](scale-125-cpp-binary.png) · [链表](scale-125-cpp-list-editor.png) · [实验室](scale-125-cpp-lab.png) · [默写](scale-125-cpp-practice.png) · [对比](scale-125-cpp-compare.png) | [二分](scale-150-cpp-binary.png) · [链表](scale-150-cpp-list-editor.png) · [实验室](scale-150-cpp-lab.png) · [默写](scale-150-cpp-practice.png) · [对比](scale-150-cpp-compare.png) |
| Python | [二分](scale-125-python-binary.png) · [链表](scale-125-python-list-editor.png) · [实验室](scale-125-python-lab.png) · [默写](scale-125-python-practice.png) · [对比](scale-125-python-compare.png) | [二分](scale-150-python-binary.png) · [链表](scale-150-python-list-editor.png) · [实验室](scale-150-python-lab.png) · [默写](scale-150-python-practice.png) · [对比](scale-150-python-compare.png) |

## 动图与时间索引

[三个动画 PNG 的复核记录](../reports/portable/demos.tsv)保留原始文件的 SHA-256。已按 PNG 数据块核对校验码和帧序号，并逐帧解压验证尺寸及持续时间。页面里的动图沿用交接版，界面细节以新截图为准。

- [二分查找](three-languages.png)共 73 帧、12,139 毫秒。[7 个时间点](../reports/three-languages.tsv)均对应帧起点，逐步核对了 `binary` 的首例和当前语言源码行。
- [第 500 名](codetop-500-playback.png)共 66 帧、15,424 毫秒。[9 个时间点](../reports/codetop-500-playback.tsv)均对应帧起点，行号与 `left-leaves-flag` 的首例一致。
- [头插法高亮](execution-slide.png)有 53 帧，时长 5,737 毫秒。此片段没有课例步号表，仅核对图像与时间结构。

## 早期演示视频索引

| 时间 | 场景 | 观察点 |
|---|---|---|
| 00:00 | 黑色 · Java 二分查找 | 左闭右开区间、边界外的 right、重复元素 |
| 00:06.27 | 黑色 · 切换 C++ | 第 7 步保留。高亮从 Java 第 8 行对齐到 C++ 第 9 行 |
| 00:14.23 | 米色 · 单链表 | 在 10 与 20 之间插入 42。先保留后继，再修改前驱的 next |
| 00:25.10 | 米色 · 组合 | 路径、递归树、当前调用的参数和返回 |
| 00:34.83 | 白色 · 打家劫舍 | 依赖箭头、取舍比较、回溯选中的房屋 |
| 00:51.47 | 黑色 · 三路快排 | 交换、区间边界与下一次比较 |

此处保留 1.2.0 视频的[逐事件索引](../reports/video-steps.tsv)，以 30 帧每秒记录视频位置。视频帧从 0 开始，教学步号与源码行号从 1 开始。片段切换时省去了等待窗口布局和切换课程的时间。索引记录拍摄时的输入与代码。原视频中单链表和三路快排的末两步与当前默认样例的源码位置不同，不能用旧索引替代当前的回放测试。
