# 实际运行截图

图片来自 JavaFX 场景快照和打包程序自检。使用独立测试资料，不读取个人进度。图片可单独打开查看原尺寸。下方列出可在应用中重现的演示顺序。视频时间点对应本地录制的演示，公开版本提供截图与逐事件索引。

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

- [按最优解分组](codetop-categories.png)　打开左侧下拉框，选“按最优解分类”。可看到深度优先搜索、链表等分组和每组题数。
- [同题解法对照](codetop-methods.png)　搜 `ct1`，演示“集合收缩窗口”，再点“思路”。即使当前演示另一种解法，最优解仍会排在第一位。
- [Morris 遍历](codetop-morris.png)　搜 `ct63`。第 8 步将前驱临时连回根，继续观察返回后何时拆掉它。
- [后缀自动机](codetop-automaton.png)　搜 `ct95`。查看数组中当前字符的去向、后缀链接和最长匹配。
- [完整题单](../../ALGORITHM_COVERAGE.md#codetop-100)　按排名核对频度、分类和三种语言的来源文件。数据为 2026-12-28 离线快照。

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

## Windows JavaFX 缩放

每个比例在独立进程中设置 Glass 缩放并读取 JavaFX 屏幕返回值。可用区域预留系统栏空间。检查日志见 [125%](../reports/scale-125.txt) 和 [150%](../reports/scale-150.txt)。

| 目标分辨率 | 125% | 150% |
|---|---|---|
| 1366×768 | [二分](scale-125-binary.png) · [跳跃 II](scale-125-jump2.png) | [二分](scale-150-binary.png) · [跳跃 II](scale-150-jump2.png) |
| 1366×768 | [实验室](scale-125-lab.png) · [对比](scale-125-compare.png) | [实验室](scale-150-lab.png) · [对比](scale-150-compare.png) |
| 1366×768 | [默写](scale-125-practice.png) · [计划](scale-125-plan.png) | [默写](scale-150-practice.png) · [计划](scale-150-plan.png) |
| 1920×1080 | [组合](scale-125-combine.png) | [组合](scale-150-combine.png) |
| 2560×1440 | [Dijkstra](scale-125-dijkstra.png) | [Dijkstra](scale-150-dijkstra.png) |

## 视频索引

| 时间 | 场景 | 观察点 |
|---|---|---|
| 00:00 | 黑色 · Java 二分查找 | 左闭右开区间、边界外的 right、重复元素 |
| 00:06.27 | 黑色 · 切换 C++ | 第 7 步保留。高亮从 Java 第 8 行对齐到 C++ 第 9 行 |
| 00:14.23 | 米色 · 单链表 | 在 10 与 20 之间插入 42。先保留后继，再修改前驱的 next |
| 00:25.10 | 米色 · 组合 | 路径、递归树、当前调用的参数和返回 |
| 00:34.83 | 白色 · 打家劫舍 | 依赖箭头、取舍比较、回溯选中的房屋 |
| 00:51.47 | 黑色 · 三路快排 | 交换、区间边界与下一次比较 |

[逐事件索引](../reports/video-steps.tsv) 以 30 帧每秒记录视频位置。视频帧从 0 开始，教学步号与源码行号从 1 开始。片段切换时省去了等待窗口布局和切换课程的时间。
