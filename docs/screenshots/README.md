# 实际运行截图

图片来自 JavaFX 场景快照和打包程序自检。使用独立测试资料，不读取个人进度。图片可单独打开查看原尺寸。下方列出可在应用中重现的演示顺序。视频时间点对应本地录制的演示，公开版本提供截图与逐事件索引。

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

[Java 的 JDI 断点](debugger.png) 停在计算中点之前。[C++ 的 GDB 单步](cpp-debugger.png) 已经读出 `mid = 3`。两张图分别来自便携版中实际启动的调试会话。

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
