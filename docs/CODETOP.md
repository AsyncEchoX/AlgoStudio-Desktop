# CodeTop 前 1160 · 按最优解分类

[按出现次数查看完整排名](../ALGORITHM_COVERAGE.md#codetop)　·　[图文指南](../USER_GUIDE.md)　·　[离线题库和样例](QUESTIONS.md)　·　[数据库题](#数据库题参考语句)

**107 个分类 · 2437 种解法**　简单 304 题、中等 644 题、困难 212 题。

题目来自 [CodeTop](https://codetop.cc/) 2026-12-29 默认总榜。CT 后为名次，“次”对应当天的频度。类别按题量排列，组内保留原排名。“原新增”沿用前 100 的历史分组，共 26 题。应用题名与榜单有措辞差异时列出原名。

每题按收录方法的时间和辅助空间选一个最优解，同阶时标记一个推荐方法。下方列出选择理由及其他思路。Java、C++ 和 Python 链接指向带教学标记的源文件。可独立运行的版本在练习包和应用的导出菜单中。

在侧栏选择「CodeTop 全榜」查看已收录的全部名次，也可选择 100、300 或 500，再按 Ctrl+F 搜名次或次数。例如在 500 中输入 `ct421` 会定位到数据库题，输入 `68次` 会列出同频题目。选择“按最优解分类”可按以下分组学习。

## 分类索引

| 分类与题数 | 分类与题数 | 分类与题数 |
|---|---|---|
| [动态规划](#动态规划) · 111 | [贪心](#贪心) · 76 | [数学](#数学) · 69 |
| [广度优先搜索](#广度优先搜索) · 62 | [双指针](#双指针) · 59 | [哈希表](#哈希表) · 53 |
| [深度优先搜索](#深度优先搜索) · 47 | [字符串](#字符串) · 44 | [二分查找](#二分查找) · 44 |
| [栈与队列](#栈与队列) · 39 | [位运算](#位运算) · 37 | [链表](#链表) · 33 |
| [滑动窗口](#滑动窗口) · 32 | [数组](#数组) · 22 | [回溯](#回溯) · 21 |
| [单调栈](#单调栈) · 20 | [二叉搜索树](#二叉搜索树) · 20 | [前缀和](#前缀和) · 18 |
| [排序](#排序) · 17 | [堆](#堆) · 15 | [矩阵模拟](#矩阵模拟) · 14 |
| [计数](#计数) · 14 | [模拟](#模拟) · 13 | [并查集](#并查集) · 11 |
| [二分答案](#二分答案) · 10 | [树形动态规划](#树形动态规划) · 10 | [分组统计](#分组统计) · 10 |
| [快慢指针](#快慢指针) · 9 | [计算几何](#计算几何) · 9 | [分治](#分治) · 8 |
| [区间动态规划](#区间动态规划) · 8 | [最短路](#最短路) · 8 | [拓扑排序](#拓扑排序) · 7 |
| [字典树](#字典树) · 7 | [状态压缩](#状态压缩) · 7 | [并发](#并发) · 7 |
| [数组与双指针](#数组与双指针) · 7 | [字典序](#字典序) · 6 | [Morris 遍历](#morris-遍历) · 6 |
| [树状数组](#树状数组) · 6 | [单调队列](#单调队列) · 5 | [双向扫描](#双向扫描) · 5 |
| [归并排序](#归并排序) · 5 | [表达式求值](#表达式求值) · 5 | [递归](#递归) · 5 |
| [差分](#差分) · 5 | [哈希表与链表](#哈希表与链表) · 4 | [背包动态规划](#背包动态规划) · 4 |
| [二叉树](#二叉树) · 4 | [快速幂](#快速幂) · 4 | [计数排序](#计数排序) · 4 |
| [最小生成树](#最小生成树) · 4 | [设计](#设计) · 4 | [选择算法](#选择算法) · 3 |
| [原地哈希](#原地哈希) · 3 | [摩尔投票](#摩尔投票) · 3 | [概率与随机](#概率与随机) · 3 |
| [区间贪心](#区间贪心) · 3 | [桶排序](#桶排序) · 3 | [枚举](#枚举) · 3 |
| [扫描线](#扫描线) · 3 | [日期计算](#日期计算) · 3 | [前缀异或](#前缀异或) · 3 |
| [后序遍历](#后序遍历) · 3 | [贪心与二分](#贪心与二分) · 2 | [有限状态机](#有限状态机) · 2 |
| [矩阵搜索](#矩阵搜索) · 2 | [堆排序](#堆排序) · 2 | [进阶数据结构](#进阶数据结构) · 2 |
| [前缀积与后缀积](#前缀积与后缀积) · 2 | [KMP](#kmp) · 2 | [中序遍历](#中序遍历) · 2 |
| [树旋转](#树旋转) · 2 | [方向扫描](#方向扫描) · 2 | [拒绝采样](#拒绝采样) · 1 |
| [基数排序](#基数排序) · 1 | [前缀和与哈希](#前缀和与哈希) · 1 | [字典树与动态规划](#字典树与动态规划) · 1 |
| [后缀自动机](#后缀自动机) · 1 | [记忆化搜索](#记忆化搜索) · 1 | [数位动态规划](#数位动态规划) · 1 |
| [牛顿迭代](#牛顿迭代) · 1 | [组合数学](#组合数学) · 1 | [槽位计数](#槽位计数) · 1 |
| [蓄水池抽样](#蓄水池抽样) · 1 | [欧拉路径](#欧拉路径) · 1 | [区间合并](#区间合并) · 1 |
| [构造](#构造) · 1 | [最长递增子序列](#最长递增子序列) · 1 | [依赖图](#依赖图) · 1 |
| [候选消除](#候选消除) · 1 | [顺序统计](#顺序统计) · 1 | [倍增](#倍增) · 1 |
| [概率动态规划](#概率动态规划) · 1 | [换根动态规划](#换根动态规划) · 1 | [图遍历](#图遍历) · 1 |
| [前缀和与二分查找](#前缀和与二分查找) · 1 | [极角排序](#极角排序) · 1 | [凸包与二分查找](#凸包与二分查找) · 1 |
| [有序集合](#有序集合) · 1 | [贡献统计](#贡献统计) · 1 | [字符串匹配](#字符串匹配) · 1 |
| [因数分解](#因数分解) · 1 | [传递闭包](#传递闭包) · 1 | [有序映射](#有序映射) · 1 |
| [二维树状数组](#二维树状数组) · 1 | [二分图最大匹配](#二分图最大匹配) · 1 |  |

## 数据库题参考语句

共 21 题、42 份 SQL。在程序里搜索对应的名次，例如 `ct421`。先看三种语言如何分组、排序或连接，再到“题目”里展开“SQL 参考解法”。选择其他解法可对照另一条语句。

表名和列名使用力扣题目的定义。仓库在独立的 SQLite 内存库中核对每份语句，每个输入都重新建表。可查阅[建表与输入转换](../tools/references/database.py)。

**CT 1050 需要删除重复行。请仅在一次性练习表中执行，切勿连接个人学习库或业务数据库。**

| 名次 | 中文题名 | 次数 | 可复制的 SQL |
|---|---|---:|---|
| CT 421 | 学生们参加各科测试的次数 | 7 | [先按学生与科目聚合再补零](../algo-library/src/main/resources/sql/exams-aggregate.sql) · [逐组合关联计数](../algo-library/src/main/resources/sql/exams-correlated.sql) |
| CT 715 | 判断三角形 | 2 | [最长边检查](../algo-library/src/main/resources/sql/ct715-longest.sql) · [三组差值判断](../algo-library/src/main/resources/sql/ct715-subtract.sql) |
| CT 739 | 部门工资最高的员工 | 2 | [分组维护并列名单](../algo-library/src/main/resources/sql/ct739-group.sql) · [逐人排除更高工资](../algo-library/src/main/resources/sql/ct739-exclude.sql) |
| CT 749 | 第二高的薪水 | 2 | [两个不同最大值](../algo-library/src/main/resources/sql/ct749-top.sql) · [排序后跳过重复](../algo-library/src/main/resources/sql/ct749-ordered.sql) |
| CT 752 | 连续出现的数字 | 2 | [连续段计数](../algo-library/src/main/resources/sql/ct752-run.sql) · [三行窗口与排序去重](../algo-library/src/main/resources/sql/ct752-windows.sql) |
| CT 863 | 每台机器的进程平均运行时间 | 1 | [带符号时刻求和](../algo-library/src/main/resources/sql/ct863-sum.sql) · [逐条匹配起止记录](../algo-library/src/main/resources/sql/ct863-pair.sql) |
| CT 885 | 部门工资前三高的所有员工 | 1 | [维护前三种工资](../algo-library/src/main/resources/sql/ct885-rank.sql) · [统计更高工资种类](../algo-library/src/main/resources/sql/ct885-count.sql) |
| CT 907 | 查询活跃业务 | 1 | [分类汇总与业务计数](../algo-library/src/main/resources/sql/ct907-group.sql) · [逐行核对同类记录](../algo-library/src/main/resources/sql/ct907-window.sql) |
| CT 908 | 按日期分组销售产品 | 1 | [每日有序集合](../algo-library/src/main/resources/sql/ct908-group.sql) · [联合排序与分段去重](../algo-library/src/main/resources/sql/ct908-window.sql) |
| CT 972 | 最后一个能上公交车的人 | 1 | [还原队列逐人累计](../algo-library/src/main/resources/sql/ct972-window.sql) · [比较各人前缀总重](../algo-library/src/main/resources/sql/ct972-sum.sql) |
| CT 993 | 查询球队积分 | 1 | [逐场分发主客积分](../algo-library/src/main/resources/sql/ct993-union.sql) · [逐队匹配比赛](../algo-library/src/main/resources/sql/ct993-join.sql) |
| CT 1050 | 删除重复的电子邮箱 | 1 | [分组保留最小编号](../algo-library/src/main/resources/sql/ct1050-min.sql) · [排除存在更小同址行的记录](../algo-library/src/main/resources/sql/ct1050-exists.sql) |
| CT 1053 | 上升的温度 | 1 | [日期索引查找昨天](../algo-library/src/main/resources/sql/ct1053-join.sql) · [日期排序与相邻核对](../algo-library/src/main/resources/sql/ct1053-lag.sql) |
| CT 1055 | 分数排名 | 1 | [降序相邻分档](../algo-library/src/main/resources/sql/ct1055-dense.sql) · [统计更高的不同分数](../algo-library/src/main/resources/sql/ct1055-count.sql) |
| CT 1056 | 第N高的薪水 | 1 | [排序跳过重复档](../algo-library/src/main/resources/sql/ct1056-offset.sql) · [有序集合保留前若干档](../algo-library/src/main/resources/sql/ct1056-rank.sql) |
| CT 1057 | 超过经理收入的员工 | 1 | [按编号建索引并关联](../algo-library/src/main/resources/sql/ct1057-index.sql) · [枚举行对再排序](../algo-library/src/main/resources/sql/ct1057-pairs.sql) |
| CT 1086 | 平面上的最近距离 | 1 | [无序点对平方距离](../algo-library/src/main/resources/sql/ct1086-pairs.sql) · [横坐标排序与局部剪枝](../algo-library/src/main/resources/sql/ct1086-local.sql) |
| CT 1120 | 至少有5名直接下属的经理 | 1 | [按上级编号分组](../algo-library/src/main/resources/sql/ct1120-group.sql) · [逐个经理核对汇报人数](../algo-library/src/main/resources/sql/ct1120-count.sql) |
| CT 1132 | 电影评分 | 1 | [按编号分组累加](../algo-library/src/main/resources/sql/ct1132-aggregate.sql) · [逐人逐片核算与定点比较](../algo-library/src/main/resources/sql/ct1132-candidates.sql) |
| CT 1141 | 每日新用户统计 | 1 | [每人取最早登录日期](../algo-library/src/main/resources/sql/ct1141-min.sql) · [排除更早的登录记录](../algo-library/src/main/resources/sql/ct1141-exists.sql) |
| CT 1150 | 员工薪水中位数 | 1 | [分组定位中间下标](../algo-library/src/main/resources/sql/ct1150-window.sql) · [同公司前后人数平衡](../algo-library/src/main/resources/sql/ct1150-count.sql) |

## 动态规划

[返回分类索引](#分类索引)

**CT 7 · 382 次**　[53 · 最大子数组和](https://leetcode.cn/problems/maximum-subarray/)　·　中等　·　[题目与示例](QUESTIONS.md#007-最大子数组和)　·　[代码随想录](https://programmercarl.com/algo/greedy/0053-maximum-subarray.html)

- **最优解**　维护以当前元素结尾的最大和　[Java](../algo-library/src/main/resources/lessons/max-subarray.algo) · [C++](../algo-library/src/main/resources/cpp/max-subarray.cpp) · [Python](../algo-library/src/main/resources/python/max-subarray.py)
  - 扩展到新位置时只需保留以前一项结尾的最大和。扫描一次就能兼顾全负数组和中途重启的情况，额外空间为常数。
- 前缀和减历史最小值　[Java](../algo-library/src/main/resources/lessons/max-sub-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/max-sub-prefix.cpp) · [Python](../algo-library/src/main/resources/python/max-sub-prefix.py)
- 分治合并四个区间量　[Java](../algo-library/src/main/resources/lessons/max-sub-divide.algo) · [C++](../algo-library/src/main/resources/cpp/max-sub-divide.cpp) · [Python](../algo-library/src/main/resources/python/max-sub-divide.py)
- 逐起点累加　[Java](../algo-library/src/main/resources/lessons/max-sub-enum.algo) · [C++](../algo-library/src/main/resources/cpp/max-sub-enum.cpp) · [Python](../algo-library/src/main/resources/python/max-sub-enum.py)

**CT 29 · 210 次**　[72 · 编辑距离](https://leetcode.cn/problems/edit-distance/)　·　困难　·　[题目与示例](QUESTIONS.md#029-编辑距离)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/0072-edit-distance.html)

- **最优解**　短边滚动编辑距离　[Java](../algo-library/src/main/resources/lessons/edit-row.algo) · [C++](../algo-library/src/main/resources/cpp/edit-row.cpp) · [Python](../algo-library/src/main/resources/python/edit-row.py)
  - 每个编辑距离状态只依赖相邻的三个位置。将短串作为滚动方向，算出相同答案时只保留一排和一个左上角旧值。
- 二维编辑距离动态规划　[Java](../algo-library/src/main/resources/lessons/edit.algo) · [C++](../algo-library/src/main/resources/cpp/edit.cpp) · [Python](../algo-library/src/main/resources/python/edit.py)
- 递归与记忆化　[Java](../algo-library/src/main/resources/lessons/edit-memo.algo) · [C++](../algo-library/src/main/resources/cpp/edit-memo.cpp) · [Python](../algo-library/src/main/resources/python/edit-memo.py)

**CT 31 · 203 次**　[1143 · 最长公共子序列](https://leetcode.cn/problems/longest-common-subsequence/)　·　中等　·　[题目与示例](QUESTIONS.md#031-最长公共子序列)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/1143-longest-common-subsequence.html)

- **最优解**　短边滚动公共子序列　[Java](../algo-library/src/main/resources/lessons/lcs-row.algo) · [C++](../algo-library/src/main/resources/cpp/lcs-row.cpp) · [Python](../algo-library/src/main/resources/python/lcs-row.py)
  - 只需要公共子序列的长度时，一排状态配合一个左上角旧值即可。短边作为列能进一步节省内存。
- 双序列前缀动态规划　[Java](../algo-library/src/main/resources/lessons/lcs.algo) · [C++](../algo-library/src/main/resources/cpp/lcs.cpp) · [Python](../algo-library/src/main/resources/python/lcs.py)
- 记忆化分支　[Java](../algo-library/src/main/resources/lessons/lcs-memo.algo) · [C++](../algo-library/src/main/resources/cpp/lcs-memo.cpp) · [Python](../algo-library/src/main/resources/python/lcs-memo.py)

**CT 51 · 136 次**　[322 · 零钱兑换](https://leetcode.cn/problems/coin-change/)　·　中等　·　[题目与示例](QUESTIONS.md#051-零钱兑换)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/0322-coin-change.html)

- **最优解**　逐金额最少硬币数　[Java](../algo-library/src/main/resources/lessons/coin-change.algo) · [C++](../algo-library/src/main/resources/cpp/coin-change.cpp) · [Python](../algo-library/src/main/resources/python/coin-change.py)
  - 每个金额只保留当前最少枚数，按更小金额的结果递推。与按币种更新的时间和空间同阶，这种写法便于追踪每个金额的来源。
- 按硬币枚数广搜　[Java](../algo-library/src/main/resources/lessons/coin-change-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/coin-change-bfs.cpp) · [Python](../algo-library/src/main/resources/python/coin-change-bfs.py)
- 按币种完全背包　[Java](../algo-library/src/main/resources/lessons/coin-change-first.algo) · [C++](../algo-library/src/main/resources/cpp/coin-change-first.cpp) · [Python](../algo-library/src/main/resources/python/coin-change-first.py)

**CT 69 · 97 次**　[64 · 最小路径和](https://leetcode.cn/problems/minimum-path-sum/)　·　中等　·　[题目与示例](QUESTIONS.md#069-最小路径和)　·　[代码随想录](https://programmercarl.com/hot100/0064.minimum-path-sum.html)

- **最优解**　原地累加最短路径　[Java](../algo-library/src/main/resources/lessons/min-path-inplace.algo) · [C++](../algo-library/src/main/resources/cpp/min-path-inplace.cpp) · [Python](../algo-library/src/main/resources/python/min-path-inplace.py)
  - 左侧与上侧的累计费用已在原矩阵中就绪。允许覆盖输入时，每格计算一次且额外空间为常数。需保留原图时可选短边滚动。
- 网格路径动态规划　[Java](../algo-library/src/main/resources/lessons/min-path.algo) · [C++](../algo-library/src/main/resources/cpp/min-path.cpp) · [Python](../algo-library/src/main/resources/python/min-path.py)
- 滚动保存一行　[Java](../algo-library/src/main/resources/lessons/min-path-row.algo) · [C++](../algo-library/src/main/resources/cpp/min-path-row.cpp) · [Python](../algo-library/src/main/resources/python/min-path-row.py)

**CT 71 · 92 次**　[152 · 乘积最大子数组](https://leetcode.cn/problems/maximum-product-subarray/)　·　中等　·　[题目与示例](QUESTIONS.md#071-乘积最大子数组)　·　[代码随想录](https://programmercarl.com/hot100/0152.maximum-product-subarray.html)

- **最优解**　同时维护最大与最小乘积　[Java](../algo-library/src/main/resources/lessons/max-product.algo) · [C++](../algo-library/src/main/resources/cpp/max-product.cpp) · [Python](../algo-library/src/main/resources/python/max-product.py)
  - 同时保留以本项结尾的最大值和最小值，负数带来的符号翻转就不会丢解。只向前扫描一次，使用常数额外空间。
- 双向累乘遇零重启　[Java](../algo-library/src/main/resources/lessons/product-scan.algo) · [C++](../algo-library/src/main/resources/cpp/product-scan.cpp) · [Python](../algo-library/src/main/resources/python/product-scan.py)
- 枚举连续段乘积　[Java](../algo-library/src/main/resources/lessons/product-enum.algo) · [C++](../algo-library/src/main/resources/cpp/product-enum.cpp) · [Python](../algo-library/src/main/resources/python/product-enum.py)

**CT 75 · 89 次**　[221 · 最大正方形](https://leetcode.cn/problems/maximal-square/)　·　中等　·　原新增　·　[题目与示例](QUESTIONS.md#075-最大正方形)

- **最优解**　短边滚动 DP 与左上角暂存　[Java](../algo-library/src/main/resources/lessons/maximal-square.algo) · [C++](../algo-library/src/main/resources/cpp/maximal-square.cpp) · [Python](../algo-library/src/main/resources/python/maximal-square.py)
  - 状态只依赖上方、左方和左上方。用一排加一个临时值即可完成线性于格子数的计算，空间只随短边增长。
- 完整二维状态表　[Java](../algo-library/src/main/resources/lessons/square-table.algo) · [C++](../algo-library/src/main/resources/cpp/square-table.cpp) · [Python](../algo-library/src/main/resources/python/square-table.py)
- 二维前缀和与二分边长　[Java](../algo-library/src/main/resources/lessons/square-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/square-prefix.cpp) · [Python](../algo-library/src/main/resources/python/square-prefix.py)

**CT 89 · 77 次**　[198 · 打家劫舍](https://leetcode.cn/problems/house-robber/)　·　中等　·　[题目与示例](QUESTIONS.md#089-打家劫舍)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/0198-house-robber.html)

- **最优解**　滚动保存前两项　[Java](../algo-library/src/main/resources/lessons/rob-opt.algo) · [C++](../algo-library/src/main/resources/cpp/rob-opt.cpp) · [Python](../algo-library/src/main/resources/python/rob-opt.py)
  - 只求最大收益时，当前选择只依赖上一间和上两间的结果。线性扫描中保留两项即可，不必存储整张表。
- 逐项动态规划　[Java](../algo-library/src/main/resources/lessons/rob.algo) · [C++](../algo-library/src/main/resources/cpp/rob.cpp) · [Python](../algo-library/src/main/resources/python/rob.py)
- 记忆化递归　[Java](../algo-library/src/main/resources/lessons/rob-memo.algo) · [C++](../algo-library/src/main/resources/cpp/rob-memo.cpp) · [Python](../algo-library/src/main/resources/python/rob-memo.py)
- 递归枚举　[Java](../algo-library/src/main/resources/lessons/rob-rec.algo) · [C++](../algo-library/src/main/resources/cpp/rob-rec.cpp) · [Python](../algo-library/src/main/resources/python/rob-rec.py)

**CT 114 · 56 次**　[123 · 买卖股票的最佳时机 III](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-iii/)　·　困难　·　[题目与示例](QUESTIONS.md#114-买卖股票的最佳时机-iii)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/0123-best-time-to-buy-and-sell-stock-iii.html)

- **最优解**　四个滚动交易状态　[Java](../algo-library/src/main/resources/lessons/stock-two.algo) · [C++](../algo-library/src/main/resources/cpp/stock-two.cpp) · [Python](../algo-library/src/main/resources/python/stock-two.py)
  - 只需保留两次交易的持仓和空仓余额，逐日转移后不依赖更早的历史表。
- 按分割日拼接两笔利润　[Java](../algo-library/src/main/resources/lessons/stock-two-split.algo) · [C++](../algo-library/src/main/resources/cpp/stock-two-split.cpp) · [Python](../algo-library/src/main/resources/python/stock-two-split.py)

**CT 141 · 43 次**　[91 · 解码方法](https://leetcode.cn/problems/decode-ways/)　·　中等　·　[题目与示例](QUESTIONS.md#141-解码方法)

- **最优解**　滚动保存两个前缀计数　[Java](../algo-library/src/main/resources/lessons/decode-rolling.algo) · [C++](../algo-library/src/main/resources/cpp/decode-rolling.cpp) · [Python](../algo-library/src/main/resources/python/decode-rolling.py)
  - 按最后一段使用一位还是两位分类。非零末位可以独立成段，末两位组成 10 到 26 时也可以合并成段。两种末段长度互不相交，删除它们后分别对应前一个或前两个前缀的合法切分，所以贡献可以相加。
- 按首段长度记忆化搜索　[Java](../algo-library/src/main/resources/lessons/decode-memo.algo) · [C++](../algo-library/src/main/resources/cpp/decode-memo.cpp) · [Python](../algo-library/src/main/resources/python/decode-memo.py)

**CT 143 · 42 次**　[213 · 打家劫舍 II](https://leetcode.cn/problems/house-robber-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#143-打家劫舍-ii)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/0213-house-robber-ii.html)

- **最优解**　分成两段滚动递推　[Java](../algo-library/src/main/resources/lessons/rob-cycle.algo) · [C++](../algo-library/src/main/resources/cpp/rob-cycle.cpp) · [Python](../algo-library/src/main/resources/python/rob-cycle.py)
  - 环上的首尾最多选一间，排除一端后成为线性递推。两次扫描仅保留相邻状态。
- 两种禁选条件的状态表　[Java](../algo-library/src/main/resources/lessons/rob-cycle-table.algo) · [C++](../algo-library/src/main/resources/cpp/rob-cycle-table.cpp) · [Python](../algo-library/src/main/resources/python/rob-cycle-table.py)

**CT 149 · 40 次**　[10 · 正则表达式匹配](https://leetcode.cn/problems/regular-expression-matching/)　·　困难　·　[题目与示例](QUESTIONS.md#149-正则表达式匹配)

- **最优解**　一维前缀动态规划　[Java](../algo-library/src/main/resources/lessons/regex-row.algo) · [C++](../algo-library/src/main/resources/cpp/regex-row.cpp) · [Python](../algo-library/src/main/resources/python/regex-row.py)
  - 空文本先匹配能全部省去的重复段。逐个读入文本字符时，普通模式取左上角，星号可以跳过整个单元，也可以再匹配一个字符。更新第 j 列前，旧 dp[j] 表示少一个文本字符的状态，新 dp[j−2] 已表示跳过重复单元的状态。
- 后缀分支与记忆化搜索　[Java](../algo-library/src/main/resources/lessons/regex-cache.algo) · [C++](../algo-library/src/main/resources/cpp/regex-cache.cpp) · [Python](../algo-library/src/main/resources/python/regex-cache.py)

**CT 155 · 38 次**　[剑指 Offer 42 · LCR 161 · 连续子数组的最大和](https://leetcode.cn/problems/lian-xu-zi-shu-zu-de-zui-da-he-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#155-连续子数组的最大和)

- **最优解**　维护以当前元素结尾的最大和　[Java](../algo-library/src/main/resources/lessons/ct155-max-subarray.algo) · [C++](../algo-library/src/main/resources/cpp/ct155-max-subarray.cpp) · [Python](../algo-library/src/main/resources/python/ct155-max-subarray.py)
  - 连续子数组的最大和与最大子数组和采用相同输入约定。扩展到新位置时只需保留以前一项结尾的最大和。扫描一次就能兼顾全负数组和中途重启的情况，额外空间为常数。
- 前缀和减历史最小值　[Java](../algo-library/src/main/resources/lessons/ct155-max-sub-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct155-max-sub-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct155-max-sub-prefix.py)
- 分治合并四个区间量　[Java](../algo-library/src/main/resources/lessons/ct155-max-sub-divide.algo) · [C++](../algo-library/src/main/resources/cpp/ct155-max-sub-divide.cpp) · [Python](../algo-library/src/main/resources/python/ct155-max-sub-divide.py)
- 逐起点累加　[Java](../algo-library/src/main/resources/lessons/ct155-max-sub-enum.algo) · [C++](../algo-library/src/main/resources/cpp/ct155-max-sub-enum.cpp) · [Python](../algo-library/src/main/resources/python/ct155-max-sub-enum.py)

**CT 162 · 35 次**　[120 · 三角形最小路径和](https://leetcode.cn/problems/triangle/)　·　中等　·　[题目与示例](QUESTIONS.md#162-三角形最小路径和)

- **最优解**　原地自底向上归约　[Java](../algo-library/src/main/resources/lessons/triangle-inplace.algo) · [C++](../algo-library/src/main/resources/cpp/triangle-inplace.cpp) · [Python](../algo-library/src/main/resources/python/triangle-inplace.py)
  - 把底边各数看成从它们出发的最短路径和。逐行向上，把当前格改为它自身与下面两个相邻状态较小值之和。从每个格子到下一行只有两个合法选择。
- 从顶向下滚动前缀和　[Java](../algo-library/src/main/resources/lessons/triangle-from-top.algo) · [C++](../algo-library/src/main/resources/cpp/triangle-from-top.cpp) · [Python](../algo-library/src/main/resources/python/triangle-from-top.py)

**CT 164 · 35 次**　[补充题2 · 关联练习 1269 · 圆环回原点问题](https://leetcode.cn/problems/number-of-ways-to-stay-in-the-same-place-after-some-steps/)　·　中等　·　[题目与示例](QUESTIONS.md#164-圆环回原点问题)

- **最优解**　按环位置滚动计数　[Java](../algo-library/src/main/resources/lessons/cycle-return-ways.algo) · [C++](../algo-library/src/main/resources/cpp/cycle-return-ways.cpp) · [Python](../algo-library/src/main/resources/python/cycle-return-ways.py)
  - 维护走完当前步数时各个位置的方案数。下一步落在某处，前一步只能来自它的两个相邻位置。最后一步方向不同的两类路径互不重叠，且包含所有可能来路。
- 按向右步数累加组合数　[Java](../algo-library/src/main/resources/lessons/cycle-return-combos.algo) · [C++](../algo-library/src/main/resources/cpp/cycle-return-combos.cpp) · [Python](../algo-library/src/main/resources/python/cycle-return-combos.py)

**CT 166 · 34 次**　[97 · 交错字符串](https://leetcode.cn/problems/interleaving-string/)　·　中等　·　[题目与示例](QUESTIONS.md#166-交错字符串)

- **最优解**　较短一侧做滚动数组　[Java](../algo-library/src/main/resources/lessons/interleave-row.algo) · [C++](../algo-library/src/main/resources/cpp/interleave-row.cpp) · [Python](../algo-library/src/main/resources/python/interleave-row.py)
  - 先把短串安排为列。用一行可达性表示两个前缀能否凑出目标前缀，向右更新时分别尝试从两个来源取最后一个字符。到达状态 (i,j) 的最后一步只能来自 (i−1,j) 或 (i,j−1)。
- 双起点记忆化搜索　[Java](../algo-library/src/main/resources/lessons/interleave-memo.algo) · [C++](../algo-library/src/main/resources/cpp/interleave-memo.cpp) · [Python](../algo-library/src/main/resources/python/interleave-memo.py)

**CT 187 · 28 次**　[63 · 不同路径 II](https://leetcode.cn/problems/unique-paths-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#187-不同路径-ii)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/0063-unique-paths-ii.html)

- **最优解**　一维滚动路径计数　[Java](../algo-library/src/main/resources/lessons/obstacle-paths-row.algo) · [C++](../algo-library/src/main/resources/cpp/obstacle-paths-row.cpp) · [Python](../algo-library/src/main/resources/python/obstacle-paths-row.py)
  - 逐行更新到达每个位置的路径数。遇到障碍直接将该列计数清零，其他位置加上左边的路径数。更新当前列前，它还保存上方的路径数，左一列已变为本行的路径数。
- 从终点反推记忆化搜索　[Java](../algo-library/src/main/resources/lessons/obstacle-paths-memo.algo) · [C++](../algo-library/src/main/resources/cpp/obstacle-paths-memo.cpp) · [Python](../algo-library/src/main/resources/python/obstacle-paths-memo.py)

**CT 196 · 25 次**　[264 · 丑数 II](https://leetcode.cn/problems/ugly-number-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#196-丑数-ii)

- **最优解**　三指针合并倍数序列　[Java](../algo-library/src/main/resources/lessons/ugly-three.algo) · [C++](../algo-library/src/main/resources/cpp/ugly-three.cpp) · [Python](../algo-library/src/main/resources/python/ugly-three.py)
  - 已知丑数乘以 2、3、5 分别构成三个非递减序列。维护各序列首个未使用候选值，取最小值，并移动全部命中者。除 1 以外，每个丑数都能除去一个允许的质因子而得到更小的丑数。
- 最小堆与去重集合　[Java](../algo-library/src/main/resources/lessons/ugly-min-heap.algo) · [C++](../algo-library/src/main/resources/cpp/ugly-min-heap.cpp) · [Python](../algo-library/src/main/resources/python/ugly-min-heap.py)

**CT 222 · 21 次**　[115 · 不同的子序列](https://leetcode.cn/problems/distinct-subsequences/)　·　困难　·　[题目与示例](QUESTIONS.md#222-不同的子序列)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/0115-distinct-subsequences.html)

- **最优解**　逆序更新一行前缀计数　[Java](../algo-library/src/main/resources/lessons/distinct-subseq-row.algo) · [C++](../algo-library/src/main/resources/cpp/distinct-subseq-row.cpp) · [Python](../algo-library/src/main/resources/python/distinct-subseq-row.py)
  - 令 dp[j] 为当前源前缀形成目标前 j 位的方案数。读取一个新字符时，从长到短更新目标前缀，匹配才累加取用它的方案。一个方案要么不取新字符，要么将它作为目标前缀的最后一个字符。
- 按两个后缀的起点搜索　[Java](../algo-library/src/main/resources/lessons/distinct-subseq-memo.algo) · [C++](../algo-library/src/main/resources/cpp/distinct-subseq-memo.cpp) · [Python](../algo-library/src/main/resources/python/distinct-subseq-memo.py)

**CT 225 · 21 次**　[1444 · 切披萨的方案数](https://leetcode.cn/problems/number-of-ways-of-cutting-a-pizza/)　·　困难　·　[题目与示例](QUESTIONS.md#225-切披萨的方案数)

- **最优解**　首个可切位置与后缀和优化　[Java](../algo-library/src/main/resources/lessons/pizza-fast.algo) · [C++](../algo-library/src/main/resources/cpp/pizza-fast.cpp) · [Python](../algo-library/src/main/resources/python/pizza-fast.py)
  - 从右下角倒推每个起点的首个可横切位置和可竖切位置。合法切口在同一方向形成连续后缀，用上一层的行列后缀和直接得到两类贡献。切走的区域只会随着切口移动而扩大。
- 苹果后缀和与记忆化搜索　[Java](../algo-library/src/main/resources/lessons/pizza-memo.algo) · [C++](../algo-library/src/main/resources/cpp/pizza-memo.cpp) · [Python](../algo-library/src/main/resources/python/pizza-memo.py)

**CT 233 · 20 次**　[面试题 17.24 · 最大子矩阵](https://leetcode.cn/problems/max-submatrix-lcci/)　·　困难　·　[题目与示例](QUESTIONS.md#233-最大子矩阵)

- **最优解**　压缩短边与最大子数组　[Java](../algo-library/src/main/resources/lessons/max-submatrix-kadane.algo) · [C++](../algo-library/src/main/resources/cpp/max-submatrix-kadane.cpp) · [Python](../algo-library/src/main/resources/python/max-submatrix-kadane.py)
  - 固定较短维度的两条边，把之间的数沿另一维累加成一行。每扩展一次边界，就在线性序列上计算非空最大连续和并还原坐标。任意矩形都会对应唯一的一对固定边界和一个连续段。
- 二维前缀和枚举四条边　[Java](../algo-library/src/main/resources/lessons/max-submatrix-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/max-submatrix-prefix.cpp) · [Python](../algo-library/src/main/resources/python/max-submatrix-prefix.py)

**CT 258 · 17 次**　[188 · 买卖股票的最佳时机 IV](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-iv/)　·　困难　·　[题目与示例](QUESTIONS.md#258-买卖股票的最佳时机-iv)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/0188-best-time-to-buy-and-sell-stock-iv.html)

- **最优解**　按交易额度滚动持仓与空仓　[Java](../algo-library/src/main/resources/lessons/stock-k.algo) · [C++](../algo-library/src/main/resources/cpp/stock-k.cpp) · [Python](../algo-library/src/main/resources/python/stock-k.py)
  - 每个额度只依赖上一次的持仓和空仓，逆序更新即可复用同一组状态，空间跟交易上限成正比。
- 枚举卖出日并维护最佳买入余额　[Java](../algo-library/src/main/resources/lessons/stock-k-table.algo) · [C++](../algo-library/src/main/resources/cpp/stock-k-table.cpp) · [Python](../algo-library/src/main/resources/python/stock-k-table.py)

**CT 338 · 12 次**　[剑指 Offer 46 · LCR 165 · 把数字翻译成字符串](https://leetcode.cn/problems/ba-shu-zi-fan-yi-cheng-zi-fu-chuan-lcof/)　·　中等　·　[题目与示例](QUESTIONS.md#338-把数字翻译成字符串)

- **最优解**　从低位向高位滚动计数　[Java](../algo-library/src/main/resources/lessons/translate-rolling.algo) · [C++](../algo-library/src/main/resources/cpp/translate-rolling.cpp) · [Python](../algo-library/src/main/resources/python/translate-rolling.py)
  - 对当前数取最后两位。个位单独翻译时继承一位后的方案，若两位合在一起是十到二十五，还能继承两位后的方案。划分按当前第一段的长度分成互不重叠的两类。
- 前缀方案表　[Java](../algo-library/src/main/resources/lessons/translate-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/translate-prefix.cpp) · [Python](../algo-library/src/main/resources/python/translate-prefix.py)

**CT 349 · 11 次**　[118 · 杨辉三角](https://leetcode.cn/problems/pascals-triangle/)　·　简单　·　[题目与示例](QUESTIONS.md#349-杨辉三角)　·　[代码随想录](https://programmercarl.com/hot100/0118.pascals-triangle.html)

- **最优解**　上一行相邻项相加　[Java](../algo-library/src/main/resources/lessons/triangle.algo) · [C++](../algo-library/src/main/resources/cpp/triangle.cpp) · [Python](../algo-library/src/main/resources/python/triangle.py)
  - 每个内部值由上一行相邻的两个值相加得到。每个输出位置恰好填写一次，无需乘除或额外的组合数表。
- 逐行递推组合数　[Java](../algo-library/src/main/resources/lessons/triangle-combinations.algo) · [C++](../algo-library/src/main/resources/cpp/triangle-combinations.cpp) · [Python](../algo-library/src/main/resources/python/triangle-combinations.py)

**CT 357 · 10 次**　[140 · 单词拆分 II](https://leetcode.cn/problems/word-break-ii/)　·　困难　·　[题目与示例](QUESTIONS.md#357-单词拆分-ii)

- **最优解**　后缀可行性与切分路径　[Java](../algo-library/src/main/resources/lessons/break-sentences-dag.algo) · [C++](../algo-library/src/main/resources/cpp/break-sentences-dag.cpp) · [Python](../algo-library/src/main/resources/python/break-sentences-dag.py)
  - 从右到左计算每个位置可以走向哪些能完成的后缀，把可行切分点记成有向无环图。随后只沿可到达末尾的路径输出句子。若当前词在字典内且剩余后缀能被完整切分，当前这条边就能出现在解中。
- 自底向上拼接后缀句子　[Java](../algo-library/src/main/resources/lessons/break-sentences-table.algo) · [C++](../algo-library/src/main/resources/cpp/break-sentences-table.cpp) · [Python](../algo-library/src/main/resources/python/break-sentences-table.py)

**CT 360 · 10 次**　[剑指 Offer 60 · LCR 185 · n个骰子的点数](https://leetcode.cn/problems/nge-tou-zi-de-dian-shu-lcof/)　·　中等　·　[题目与示例](QUESTIONS.md#360-n个骰子的点数)

- **最优解**　六项滑动和递推　[Java](../algo-library/src/main/resources/lessons/dice-window-count.algo) · [C++](../algo-library/src/main/resources/cpp/dice-window-count.cpp) · [Python](../algo-library/src/main/resources/python/dice-window-count.py)
  - 把每个点数减一，改为统计总偏移 0 到 5n。加入新骰子时，一个偏移量的方案数等于上一层以该下标为终点的连续六项之和，用滑动和维护。每条路径的最后一枚骰子偏移在 0 至 5 之间，对应六个互不相交的来源。
- 逐面分配方案数　[Java](../algo-library/src/main/resources/lessons/dice-distribute-count.algo) · [C++](../algo-library/src/main/resources/cpp/dice-distribute-count.cpp) · [Python](../algo-library/src/main/resources/python/dice-distribute-count.py)

**CT 399 · 8 次**　[918 · 环形子数组的最大和](https://leetcode.cn/problems/maximum-sum-circular-subarray/)　·　中等　·　[题目与示例](QUESTIONS.md#399-环形子数组的最大和)

- **最优解**　同时维护最大和与最小和　[Java](../algo-library/src/main/resources/lessons/circular-subarray-kadane.algo) · [C++](../algo-library/src/main/resources/cpp/circular-subarray-kadane.cpp) · [Python](../algo-library/src/main/resources/python/circular-subarray-kadane.py)
  - 不跨界时使用以当前位置结尾的最大子数组和。跨界的部分则可视为去掉中间最小子数组后的剩余段，同时维护两种状态，最终比较两种选法。环上跨界段的补集是线性数组上的连续段。
- 双倍前缀和与单调队列　[Java](../algo-library/src/main/resources/lessons/circular-subarray-queue.algo) · [C++](../algo-library/src/main/resources/cpp/circular-subarray-queue.cpp) · [Python](../algo-library/src/main/resources/python/circular-subarray-queue.py)

**CT 412 · 7 次**　[714 · 买卖股票的最佳时机含手续费](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-with-transaction-fee/)　·　中等　·　[题目与示例](QUESTIONS.md#412-买卖股票的最佳时机含手续费)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/0714-best-time-to-buy-and-sell-stock-with-transaction-fee-dynamic-programming.html)

- **最优解**　持股和空仓滚动更新　[Java](../algo-library/src/main/resources/lessons/stock-fee.algo) · [C++](../algo-library/src/main/resources/cpp/stock-fee.cpp) · [Python](../algo-library/src/main/resources/python/stock-fee.py)
  - 用两个数记录当日结束时，持股与空仓分别能达到的最大余额。收取一次手续费后，两种状态共同覆盖所有合法交易。
- 动态调整含费成本价　[Java](../algo-library/src/main/resources/lessons/stock-fee-pivot.algo) · [C++](../algo-library/src/main/resources/cpp/stock-fee-pivot.cpp) · [Python](../algo-library/src/main/resources/python/stock-fee-pivot.py)

**CT 415 · 7 次**　[1027 · 最长等差数列](https://leetcode.cn/problems/longest-arithmetic-subsequence/)　·　中等　·　[题目与示例](QUESTIONS.md#415-最长等差数列)

- **最优解**　末项下标与公差状态　[Java](../algo-library/src/main/resources/lessons/arithmetic-seq-last.algo) · [C++](../algo-library/src/main/resources/cpp/arithmetic-seq-last.cpp) · [Python](../algo-library/src/main/resources/python/arithmetic-seq-last.py)
  - 为每个结尾下标建立从公差到最长长度的映射。枚举前驱，用当前值与前驱值之差查找已有序列，能延长就加一，否则从两项起步。任何长度至少二的等差序列都有确定的最后两项。
- 固定前两项向后贪心匹配　[Java](../algo-library/src/main/resources/lessons/arithmetic-seq-first.algo) · [C++](../algo-library/src/main/resources/cpp/arithmetic-seq-first.cpp) · [Python](../algo-library/src/main/resources/python/arithmetic-seq-first.py)

**CT 437 · 6 次**　[309 · 最佳买卖股票时机含冷冻期](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-with-cooldown/)　·　中等　·　[题目与示例](QUESTIONS.md#437-最佳买卖股票时机含冷冻期)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/0309-best-time-to-buy-and-sell-stock-with-cooldown.html)

- **最优解**　持仓、冷冻与可买三状态　[Java](../algo-library/src/main/resources/lessons/stock-cooldown.algo) · [C++](../algo-library/src/main/resources/cpp/stock-cooldown.cpp) · [Python](../algo-library/src/main/resources/python/stock-cooldown.py)
  - 卖出后被冻结一天，把空仓分为刚卖出和已可买入两种情形。配合持股状态，每日只需保留三个余额。
- 按相隔两天的空仓值转移　[Java](../algo-library/src/main/resources/lessons/stock-cooldown-table.algo) · [C++](../algo-library/src/main/resources/cpp/stock-cooldown-table.cpp) · [Python](../algo-library/src/main/resources/python/stock-cooldown-table.py)

**CT 454 · 5 次**　[256 · 粉刷房子](https://leetcode.cn/problems/paint-house/)　·　简单　·　[题目与示例](QUESTIONS.md#454-粉刷房子)

- **最优解**　三种颜色滚动递推　[Java](../algo-library/src/main/resources/lessons/paint-houses-rolling.algo) · [C++](../algo-library/src/main/resources/cpp/paint-houses-rolling.cpp) · [Python](../algo-library/src/main/resources/python/paint-houses-rolling.py)
  - 分别记录前缀最后一座房子刷为红、蓝、绿时的最低总费用。下一座选定颜色后，只能从上一轮另外两种颜色的最小费用转移。任一合法配色的最后两座必异色，去掉最后一座后，剩余配色可取对应颜色下的最优方案。
- 按前一颜色记忆化搜索　[Java](../algo-library/src/main/resources/lessons/paint-houses-memo.algo) · [C++](../algo-library/src/main/resources/cpp/paint-houses-memo.cpp) · [Python](../algo-library/src/main/resources/python/paint-houses-memo.py)

**CT 457 · 5 次**　[1235 · 规划兼职工作](https://leetcode.cn/problems/maximum-profit-in-job-scheduling/)　·　困难　·　[题目与示例](QUESTIONS.md#457-规划兼职工作)

- **最优解**　结束时间排序与二分转移　[Java](../algo-library/src/main/resources/lessons/jobs-finish-dp.algo) · [C++](../algo-library/src/main/resources/cpp/jobs-finish-dp.cpp) · [Python](../algo-library/src/main/resources/python/jobs-finish-dp.py)
  - 按结束时刻排序，令 dp[i] 表示前 i 份工作的最高报酬。要么跳过当前工作，要么二分找到所有能在这份工作开始前完成的前缀，把前缀最优值加上当前收入。最优方案若含当前工作，其余选项只能来自已结束的兼容前缀，该前缀中的最优安排也必与当前兼容。
- 按开始时刻扫描结束事件　[Java](../algo-library/src/main/resources/lessons/jobs-start-heap.algo) · [C++](../algo-library/src/main/resources/cpp/jobs-start-heap.cpp) · [Python](../algo-library/src/main/resources/python/jobs-start-heap.py)

**CT 465 · 5 次**　[983 · 最低票价](https://leetcode.cn/problems/minimum-cost-for-tickets/)　·　中等　·　[题目与示例](QUESTIONS.md#465-最低票价)

- **最优解**　两条有效期队列滚动更新　[Java](../algo-library/src/main/resources/lessons/tickets-live-plans.algo) · [C++](../algo-library/src/main/resources/cpp/tickets-live-plans.cpp) · [Python](../algo-library/src/main/resources/python/tickets-live-plans.py)
  - 按出行日期顺序计算最低费用。每到一天就清除所有已过期的周票和月票方案，用此前最低费用加票价登记今天购票的候选，再与今天买日票的费用比较。覆盖更多出行日的最低费用不会下降，所以同类票方案按加入次序费用非递减。
- 从最后一个出行日向前递推　[Java](../algo-library/src/main/resources/lessons/tickets-next-day.algo) · [C++](../algo-library/src/main/resources/cpp/tickets-next-day.cpp) · [Python](../algo-library/src/main/resources/python/tickets-next-day.py)

**CT 478 · 5 次**　[132 · 分割回文串 II](https://leetcode.cn/problems/palindrome-partitioning-ii/)　·　困难　·　[题目与示例](QUESTIONS.md#478-分割回文串-ii)　·　[代码随想录](https://programmercarl.com/algo/other/0132-palindrome-partitioning-ii.html)

- **最优解**　中心扩展更新前缀切割数　[Java](../algo-library/src/main/resources/lessons/mincut-expand.algo) · [C++](../algo-library/src/main/resources/cpp/mincut-expand.cpp) · [Python](../algo-library/src/main/resources/python/mincut-expand.py)
  - 按中心从左到右枚举奇数和偶数长度的回文。每发现一个回文区间，就用区间左侧前缀的最优切法再加一刀，尝试改进到右端为止的答案。回文左端之前的所有回文中心都更靠左，扩展到该区间时左侧前缀的最优值已经确定。
- 回文区间表与最少分段数　[Java](../algo-library/src/main/resources/lessons/mincut-interval.algo) · [C++](../algo-library/src/main/resources/cpp/mincut-interval.cpp) · [Python](../algo-library/src/main/resources/python/mincut-interval.py)

**CT 485 · 5 次**　[面试题 08.02 · 迷路的机器人](https://leetcode.cn/problems/robot-in-a-grid-lcci/)　·　中等　·　[题目与示例](QUESTIONS.md#485-迷路的机器人)

- **最优解**　从终点逆推再还原路线　[Java](../algo-library/src/main/resources/lessons/robot-suffix.algo) · [C++](../algo-library/src/main/resources/cpp/robot-suffix.cpp) · [Python](../algo-library/src/main/resources/python/robot-suffix.py)
  - 从右下角往左上角倒推。除障碍外，如果当前格是终点，或其下侧、右侧至少有一格能到终点，就把它标记为可达。再从起点沿可达格前进。每条合法路径的下一步只能向下或向右，倒推时这两格的状态已经确定。
- 记录死路的路径回溯　[Java](../algo-library/src/main/resources/lessons/robot-deadend.algo) · [C++](../algo-library/src/main/resources/cpp/robot-deadend.cpp) · [Python](../algo-library/src/main/resources/python/robot-deadend.py)

**CT 503 · 5 次**　[剑指 Offer 19 · LCR 137 · 正则表达式匹配](https://leetcode.cn/problems/zheng-ze-biao-da-shi-pi-pei-lcof/)　·　困难　·　[题目与示例](QUESTIONS.md#503-正则表达式匹配)

- **最优解**　一维前缀动态规划　[Java](../algo-library/src/main/resources/lessons/ct503-regex-row.algo) · [C++](../algo-library/src/main/resources/cpp/ct503-regex-row.cpp) · [Python](../algo-library/src/main/resources/python/ct503-regex-row.py)
  - 把每个模式前缀是否匹配压缩成一行。遇到星号时，当前行向左两列的状态给出零次匹配，上一行的同列给出继续匹配的可能。相较于缓存所有后缀，只需保存一行状态。
- 后缀分支与记忆化搜索　[Java](../algo-library/src/main/resources/lessons/ct503-regex-cache.algo) · [C++](../algo-library/src/main/resources/cpp/ct503-regex-cache.cpp) · [Python](../algo-library/src/main/resources/python/ct503-regex-cache.py)

**CT 506 · 4 次**　[1186 · 删除一次得到子数组最大和](https://leetcode.cn/problems/maximum-subarray-sum-with-one-deletion/)　·　中等　·　[题目与示例](QUESTIONS.md#506-删除一次得到子数组最大和)

- **最优解**　滚动维护两种删除预算　[Java](../algo-library/src/main/resources/lessons/ct506-rolling.algo) · [C++](../algo-library/src/main/resources/cpp/ct506-rolling.cpp) · [Python](../algo-library/src/main/resources/python/ct506-rolling.py)
  - 固定区间右端，分别记录不删除和最多删除一项时的最优和。删除当前项只能接在未删除的前缀之后。每次只依赖上一位置，单趟扫描即可得到结果。
- 拼接左右最优连续段　[Java](../algo-library/src/main/resources/lessons/ct506-sides.algo) · [C++](../algo-library/src/main/resources/cpp/ct506-sides.cpp) · [Python](../algo-library/src/main/resources/python/ct506-sides.py)

**CT 514 · 4 次**　[940 · 不同的子序列 II](https://leetcode.cn/problems/distinct-subsequences-ii/)　·　困难　·　[题目与示例](QUESTIONS.md#514-不同的子序列-ii)

- **最优解**　按末尾字母替换贡献　[Java](../algo-library/src/main/resources/lessons/ct514-ends.algo) · [C++](../algo-library/src/main/resources/cpp/ct514-ends.cpp) · [Python](../algo-library/src/main/resources/python/ct514-ends.py)
  - 把不同的非空子序列按最后一个字母分组。每次加入新字母，只要替换该组的计数并更新总数即可，线性扫描期间只需保存 26 个分组。
- 前缀倍增并减去重复项　[Java](../algo-library/src/main/resources/lessons/ct514-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct514-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct514-prefix.py)

**CT 517 · 4 次**　[740 · 删除与获得点数](https://leetcode.cn/problems/delete-and-earn/)　·　中等　·　[题目与示例](QUESTIONS.md#517-删除与获得点数)

- **最优解**　按值汇总后滚动递推　[Java](../algo-library/src/main/resources/lessons/ct517-dense.algo) · [C++](../algo-library/src/main/resources/cpp/ct517-dense.cpp) · [Python](../algo-library/src/main/resources/python/ct517-dense.py)
  - 相同正整数可以一起获得，冲突仅发生在相邻数值之间。值域较小时直接按值汇总，再用两个滚动状态求解，避免排序；值域稀疏时可改用排序分组。
- 排序分组后按间隔更新取舍状态　[Java](../algo-library/src/main/resources/lessons/ct517-sparse.algo) · [C++](../algo-library/src/main/resources/cpp/ct517-sparse.cpp) · [Python](../algo-library/src/main/resources/python/ct517-sparse.py)

**CT 518 · 4 次**　[1035 · 不相交的线](https://leetcode.cn/problems/uncrossed-lines/)　·　中等　·　[题目与示例](QUESTIONS.md#518-不相交的线)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/1035-uncrossed-lines.html)

- **最优解**　滚动一行计算公共子序列　[Java](../algo-library/src/main/resources/lessons/ct518-row.algo) · [C++](../algo-library/src/main/resources/cpp/ct518-row.cpp) · [Python](../algo-library/src/main/resources/python/ct518-row.py)
  - 不相交意味着被选中的下标在两行中必须同时递增。按前缀长度递推，仅保留一行，时间不受重复数字多少的影响。匹配位置特别稀少时可采用下标二分法。
- 倒序枚举匹配位置并维护最小结尾　[Java](../algo-library/src/main/resources/lessons/ct518-positions.algo) · [C++](../algo-library/src/main/resources/cpp/ct518-positions.cpp) · [Python](../algo-library/src/main/resources/python/ct518-positions.py)

**CT 530 · 4 次**　[746 · 使用最小花费爬楼梯](https://leetcode.cn/problems/min-cost-climbing-stairs/)　·　简单　·　[题目与示例](QUESTIONS.md#530-使用最小花费爬楼梯)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/0746-min-cost-climbing-stairs.html)

- **最优解**　逆向滚动计算剩余费用　[Java](../algo-library/src/main/resources/lessons/ct530-reverse.algo) · [C++](../algo-library/src/main/resources/cpp/ct530-reverse.cpp) · [Python](../algo-library/src/main/resources/python/ct530-reverse.py)
  - 从楼顶向下计算站在每一级还需支付的最低费用。两个滚动变量就能覆盖下一步的两种选择，比较两个合法起点即可得到答案，额外空间恒定。
- 正向记录到达费用表　[Java](../algo-library/src/main/resources/lessons/climb-cost.algo) · [C++](../algo-library/src/main/resources/cpp/climb-cost.cpp) · [Python](../algo-library/src/main/resources/python/climb-cost.py)

**CT 541 · 4 次**　[面试题 17.15 · 最长单词](https://leetcode.cn/problems/longest-word-lcci/)　·　中等　·　[题目与示例](QUESTIONS.md#541-最长单词)

- **最优解**　前缀可达性动态规划　[Java](../algo-library/src/main/resources/lessons/ct541-reach.algo) · [C++](../algo-library/src/main/resources/cpp/ct541-reach.cpp) · [Python](../algo-library/src/main/resources/python/ct541-reach.py)
  - 把词典放入哈希集合。对每个候选词标记能由更短单词拼出的前缀，禁止整词自用。各前缀只需计算一次，避免枚举所有切分组合。
- 枚举字符间切分位置　[Java](../algo-library/src/main/resources/lessons/ct541-cuts.algo) · [C++](../algo-library/src/main/resources/cpp/ct541-cuts.cpp) · [Python](../algo-library/src/main/resources/python/ct541-cuts.py)

**CT 572 · 3 次**　[1062 · 最长重复子串](https://leetcode.cn/problems/longest-repeating-substring/)　·　中等　·　[题目与示例](QUESTIONS.md#572-最长重复子串)

- **最优解**　逐距离扫描相等段　[Java](../algo-library/src/main/resources/lessons/ct572-diagonal.algo) · [C++](../algo-library/src/main/resources/cpp/ct572-diagonal.cpp) · [Python](../algo-library/src/main/resources/python/ct572-diagonal.py)
  - 将文本与自身错开不同距离，沿每条对角线统计连续匹配长度。每对位置只需比较一次，不用保存整张公共后缀表，重叠子串也会参与比较。
- 二分长度并用集合查重　[Java](../algo-library/src/main/resources/lessons/ct572-binary.algo) · [C++](../algo-library/src/main/resources/cpp/ct572-binary.cpp) · [Python](../algo-library/src/main/resources/python/ct572-binary.py)

**CT 585 · 3 次**　[面试题 08.13 · 堆箱子](https://leetcode.cn/problems/pile-box-lcci/)　·　困难　·　[题目与示例](QUESTIONS.md#585-堆箱子)

- **最优解**　按宽度拓扑排序后求最高塔　[Java](../algo-library/src/main/resources/lessons/ct585-order.algo) · [C++](../algo-library/src/main/resources/cpp/ct585-order.cpp) · [Python](../algo-library/src/main/resources/python/ct585-order.py)
  - 将箱子按宽度排列，合法的更小箱子一定先出现。以每只箱子为底，枚举它上面直接放置的那一只，复用已确定的最优高度。每对箱子至多比较一次。
- 限制层数逐轮延长箱塔　[Java](../algo-library/src/main/resources/lessons/ct585-layers.algo) · [C++](../algo-library/src/main/resources/cpp/ct585-layers.cpp) · [Python](../algo-library/src/main/resources/python/ct585-layers.py)

**CT 587 · 3 次**　[1594 · 矩阵的最大非负积](https://leetcode.cn/problems/maximum-non-negative-product-in-a-matrix/)　·　中等　·　[题目与示例](QUESTIONS.md#587-矩阵的最大非负积)

- **最优解**　滚动保存最大积和最小积　[Java](../algo-library/src/main/resources/lessons/ct587-extremes.algo) · [C++](../algo-library/src/main/resources/cpp/ct587-extremes.cpp) · [Python](../algo-library/src/main/resources/python/ct587-extremes.py)
  - 负数会把原来的最小积变成最大积，因此每个格子同时记录两端。利用行优先的更新顺序，只保留每列的两个极值，到达终点后再取模。
- 按方向位枚举所有合法路径　[Java](../algo-library/src/main/resources/lessons/ct587-paths.algo) · [C++](../algo-library/src/main/resources/cpp/ct587-paths.cpp) · [Python](../algo-library/src/main/resources/python/ct587-paths.py)

**CT 590 · 3 次**　[629 · K个逆序对数组](https://leetcode.cn/problems/k-inverse-pairs-array/)　·　困难　·　[题目与示例](QUESTIONS.md#590-k个逆序对数组)

- **最优解**　滚动窗口求连续状态和　[Java](../algo-library/src/main/resources/lessons/ct590-window.algo) · [C++](../algo-library/src/main/resources/cpp/ct590-window.cpp) · [Python](../algo-library/src/main/resources/python/ct590-window.py)
  - 把最大元素插入较短的排列，新增的逆序对数可以从零到当前位置数减一。每个目标对数对应上一行的一段连续求和，用滑动窗口增减端点即可线性生成下一行。
- 逐一枚举最大值插入位置　[Java](../algo-library/src/main/resources/lessons/ct590-insert.algo) · [C++](../algo-library/src/main/resources/cpp/ct590-insert.cpp) · [Python](../algo-library/src/main/resources/python/ct590-insert.py)

**CT 594 · 3 次**　[1277 · 统计全为 1 的正方形子矩阵](https://leetcode.cn/problems/count-square-submatrices-with-all-ones/)　·　中等　·　[题目与示例](QUESTIONS.md#594-统计全为-1-的正方形子矩阵)

- **最优解**　按右下角累加最大边长　[Java](../algo-library/src/main/resources/lessons/ct594-rolling.algo) · [C++](../algo-library/src/main/resources/cpp/ct594-rolling.cpp) · [Python](../algo-library/src/main/resources/python/ct594-rolling.py)
  - 固定右下角时，所有合法边长恰好是从一到最大边长的连续整数。按行滚动计算这个最大值并累加，既没有重复统计，也只需一行额外空间。
- 用矩形前缀和检验面积　[Java](../algo-library/src/main/resources/lessons/ct594-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct594-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct594-prefix.py)

**CT 601 · 3 次**　[剑指 Offer 49 · LCR 168 · 丑数](https://leetcode.cn/problems/chou-shu-lcof/)　·　中等　·　[题目与示例](QUESTIONS.md#601-丑数)

- **最优解**　三指针合并倍数序列　[Java](../algo-library/src/main/resources/lessons/ct601-ugly-three.algo) · [C++](../algo-library/src/main/resources/cpp/ct601-ugly-three.cpp) · [Python](../algo-library/src/main/resources/python/ct601-ugly-three.py)
  - 每个新丑数都可以由一个更小的丑数乘二、三或五生成。合并三个有序序列时只需保存当前候选的位置，遇到相同候选时一起推进即可去重。
- 最小堆与去重集合　[Java](../algo-library/src/main/resources/lessons/ct601-ugly-min-heap.algo) · [C++](../algo-library/src/main/resources/cpp/ct601-ugly-min-heap.cpp) · [Python](../algo-library/src/main/resources/python/ct601-ugly-min-heap.py)

**CT 606 · 3 次**　[813 · 最大平均值和的分组](https://leetcode.cn/problems/largest-sum-of-averages/)　·　中等　·　[题目与示例](QUESTIONS.md#606-最大平均值和的分组)

- **最优解**　前缀最优值与末组起点　[Java](../algo-library/src/main/resources/lessons/ct606-groups.algo) · [C++](../algo-library/src/main/resources/cpp/ct606-groups.cpp) · [Python](../algo-library/src/main/resources/python/ct606-groups.py)
  - 正数段切开后两个均值之和一定更大，所以最优解恰好用完 k 组。固定最后一组的起点即可复用之前各组的最优值，结合前缀和可常数时间计算均值。
- 按切点集合直接评分　[Java](../algo-library/src/main/resources/lessons/ct606-splits.algo) · [C++](../algo-library/src/main/resources/cpp/ct606-splits.cpp) · [Python](../algo-library/src/main/resources/python/ct606-splits.py)

**CT 608 · 3 次**　[583 · 两个字符串的删除操作](https://leetcode.cn/problems/delete-operation-for-two-strings/)　·　中等　·　[题目与示例](QUESTIONS.md#608-两个字符串的删除操作)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/0583-delete-operation-for-two-strings.html)

- **最优解**　滚动求最长共同保留部分　[Java](../algo-library/src/main/resources/lessons/ct608-keep.algo) · [C++](../algo-library/src/main/resources/cpp/ct608-keep.cpp) · [Python](../algo-library/src/main/resources/python/ct608-keep.py)
  - 删除后保留下来的部分一定是公共子序列。用一行状态求能保留的最大长度，再从两个字符串的总长度中减去两份保留长度即可。
- 直接计算前缀删除代价　[Java](../algo-library/src/main/resources/lessons/ct608-remove.algo) · [C++](../algo-library/src/main/resources/cpp/ct608-remove.cpp) · [Python](../algo-library/src/main/resources/python/ct608-remove.py)

**CT 615 · 3 次**　[474 · 一和零](https://leetcode.cn/problems/ones-and-zeroes/)　·　中等　·　[题目与示例](QUESTIONS.md#615-一和零)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/0474-ones-and-zeroes.html)

- **最优解**　双容量倒序背包　[Java](../algo-library/src/main/resources/lessons/ct615-pack.algo) · [C++](../algo-library/src/main/resources/cpp/ct615-pack.cpp) · [Python](../algo-library/src/main/resources/python/ct615-pack.py)
  - 将零和一的数量看作两种独立资源。每次处理一个字符串，并将两个容量都倒序遍历，转移时就不会再次使用本轮已经选过的字符串。
- 直接检查下标集合　[Java](../algo-library/src/main/resources/lessons/ct615-sets.algo) · [C++](../algo-library/src/main/resources/cpp/ct615-sets.cpp) · [Python](../algo-library/src/main/resources/python/ct615-sets.py)

**CT 618 · 3 次**　[1048 · 最长字符串链](https://leetcode.cn/problems/longest-string-chain/)　·　中等　·　[题目与示例](QUESTIONS.md#618-最长字符串链)

- **最优解**　删一字符查前驱　[Java](../algo-library/src/main/resources/lessons/ct618-delete.algo) · [C++](../algo-library/src/main/resources/cpp/ct618-delete.cpp) · [Python](../algo-library/src/main/resources/python/ct618-delete.py)
  - 短词在链中一定先于长词出现。按长度排序后，逐位置删除当前词的一个字符并查找已有的最佳链长，只需枚举当前词本身的删除位置。
- 两指针检验相邻长度词对　[Java](../algo-library/src/main/resources/lessons/ct618-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/ct618-pairs.cpp) · [Python](../algo-library/src/main/resources/python/ct618-pairs.py)

**CT 628 · 3 次**　[1092 · 最短公共超序列](https://leetcode.cn/problems/shortest-common-supersequence/)　·　困难　·　[题目与示例](QUESTIONS.md#628-最短公共超序列)

- **最优解**　后缀长度表与正向构造　[Java](../algo-library/src/main/resources/lessons/ct628-suffix.algo) · [C++](../algo-library/src/main/resources/cpp/ct628-suffix.cpp) · [Python](../algo-library/src/main/resources/python/ct628-suffix.py)
  - 先为所有后缀对计算最短长度，再从头选择能维持该长度的字符。两种选择同样短时总取较小字符，就能稳定返回字典序最小的最短超序列。
- 按字典序广度优先推进前缀　[Java](../algo-library/src/main/resources/lessons/ct628-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/ct628-bfs.cpp) · [Python](../algo-library/src/main/resources/python/ct628-bfs.py)

**CT 632 · 3 次**　[剑指 Offer 47 · LCR 166 · 礼物的最大价值](https://leetcode.cn/problems/li-wu-de-zui-da-jie-zhi-lcof/)　·　中等　·　[题目与示例](QUESTIONS.md#632-礼物的最大价值)

- **最优解**　滚动更新到达每格的最大收益　[Java](../algo-library/src/main/resources/lessons/ct632-row.algo) · [C++](../algo-library/src/main/resources/cpp/ct632-row.cpp) · [Python](../algo-library/src/main/resources/python/ct632-row.py)
  - 每格只能从左方或上方到达。按行扫描时，保留上一行同列与当前行前一列的最大收益即可，不必记录路径或构造整张收益表。
- 枚举下移步所在位置　[Java](../algo-library/src/main/resources/lessons/ct632-routes.algo) · [C++](../algo-library/src/main/resources/cpp/ct632-routes.cpp) · [Python](../algo-library/src/main/resources/python/ct632-routes.py)

**CT 638 · 3 次**　[377 · 组合总和 Ⅳ](https://leetcode.cn/problems/combination-sum-iv/)　·　中等　·　[题目与示例](QUESTIONS.md#638-组合总和-ⅳ)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/0377-combination-sum-iv.html)

- **最优解**　按末项划分有序序列　[Java](../algo-library/src/main/resources/lessons/ct638-last.algo) · [C++](../algo-library/src/main/resources/cpp/ct638-last.cpp) · [Python](../algo-library/src/main/resources/python/ct638-last.py)
  - 按目标和从小到大求解，把所有序列按最后一个数字分组。去掉末位就得到一个已经计算过的较小目标，这样既能重复使用数字，也不会漏掉不同排列。
- 按长度逐轮追加数字　[Java](../algo-library/src/main/resources/lessons/ct638-length.algo) · [C++](../algo-library/src/main/resources/cpp/ct638-length.cpp) · [Python](../algo-library/src/main/resources/python/ct638-length.py)

**CT 641 · 3 次**　[446 · 等差数列划分 II - 子序列](https://leetcode.cn/problems/arithmetic-slices-ii-subsequence/)　·　困难　·　[题目与示例](QUESTIONS.md#641-等差数列划分-ii---子序列)

- **最优解**　按末尾与公差聚合　[Java](../algo-library/src/main/resources/lessons/ct641-diff.algo) · [C++](../algo-library/src/main/resources/cpp/ct641-diff.cpp) · [Python](../algo-library/src/main/resources/python/ct641-diff.py)
  - 用末尾下标和公差汇总已经形成的等差序列。新元素能把匹配的序列全部延长一步，而新建的二元组只为将来提供起点，不能直接计入答案。
- 按最后两个下标枚举前驱　[Java](../algo-library/src/main/resources/lessons/ct641-pair.algo) · [C++](../algo-library/src/main/resources/cpp/ct641-pair.cpp) · [Python](../algo-library/src/main/resources/python/ct641-pair.py)

**CT 653 · 3 次**　[1155 · 掷骰子的N种方法](https://leetcode.cn/problems/number-of-dice-rolls-with-target-sum/)　·　中等　·　[题目与示例](QUESTIONS.md#653-掷骰子的n种方法)

- **最优解**　滚动窗口累计上一层方案　[Java](../algo-library/src/main/resources/lessons/ct653-window.algo) · [C++](../algo-library/src/main/resources/cpp/ct653-window.cpp) · [Python](../algo-library/src/main/resources/python/ct653-window.py)
  - 最后一颗骰子的点数从一到 k，对应上一层连续 k 个和的方案数。将相邻目标的重复求和改为窗口移入一项、移出一项，就能按层线性递推。
- 隔板计数与越界容斥　[Java](../algo-library/src/main/resources/lessons/ct653-exclude.algo) · [C++](../algo-library/src/main/resources/cpp/ct653-exclude.cpp) · [Python](../algo-library/src/main/resources/python/ct653-exclude.py)

**CT 695 · 2 次**　[1567 · 乘积为正数的最长子数组长度](https://leetcode.cn/problems/maximum-length-of-subarray-with-positive-product/)　·　中等　·　[题目与示例](QUESTIONS.md#695-乘积为正数的最长子数组长度)

- **最优解**　正负积后缀长度　[Java](../algo-library/src/main/resources/lessons/ct695-sign.algo) · [C++](../algo-library/src/main/resources/cpp/ct695-sign.cpp) · [Python](../algo-library/src/main/resources/python/ct695-sign.py)
  - 只求乘积符号，无需实际相乘。用两个长度记录以当前位置结尾的正积与负积区间，遇到负数时交换延伸方向，遇到零时清空即可。
- 按负数奇偶性找最早前缀　[Java](../algo-library/src/main/resources/lessons/ct695-parity.algo) · [C++](../algo-library/src/main/resources/cpp/ct695-parity.cpp) · [Python](../algo-library/src/main/resources/python/ct695-parity.py)

**CT 706 · 2 次**　[313 · 超级丑数](https://leetcode.cn/problems/super-ugly-number/)　·　中等　·　[题目与示例](QUESTIONS.md#706-超级丑数)

- **最优解**　并行合并各质数倍数列　[Java](../algo-library/src/main/resources/lessons/ct706-columns.algo) · [C++](../algo-library/src/main/resources/cpp/ct706-columns.cpp) · [Python](../algo-library/src/main/resources/python/ct706-columns.py)
  - 把每个质数与已有序列相乘得到一列有序候选。为每列维护最早尚未输出的下标，选择最小候选并同步推进并列的下标，就能有序去重。
- 最小堆按值展开并去重　[Java](../algo-library/src/main/resources/lessons/ct706-heap.algo) · [C++](../algo-library/src/main/resources/cpp/ct706-heap.cpp) · [Python](../algo-library/src/main/resources/python/ct706-heap.py)

**CT 743 · 2 次**　[338 · 比特位计数](https://leetcode.cn/problems/counting-bits/)　·　中等　·　[题目与示例](QUESTIONS.md#743-比特位计数)

- **最优解**　右移后补上最低位　[Java](../algo-library/src/main/resources/lessons/ct743-half.algo) · [C++](../algo-library/src/main/resources/cpp/ct743-half.cpp) · [Python](../algo-library/src/main/resources/python/ct743-half.py)
  - 正整数右移一位后一定更小，已知的置位数可以直接复用。再把移除的最低位贡献加回来，每个数字只需一次常数时间更新。
- 按最高置位分段复制　[Java](../algo-library/src/main/resources/lessons/ct743-blocks.algo) · [C++](../algo-library/src/main/resources/cpp/ct743-blocks.cpp) · [Python](../algo-library/src/main/resources/python/ct743-blocks.py)

**CT 754 · 2 次**　[712 · 两个字符串的最小ASCII删除和](https://leetcode.cn/problems/minimum-ascii-delete-sum-for-two-strings/)　·　中等　·　[题目与示例](QUESTIONS.md#754-两个字符串的最小ascii删除和)

- **最优解**　按末字符更新删除费用　[Java](../algo-library/src/main/resources/lessons/ct754-delete.algo) · [C++](../algo-library/src/main/resources/cpp/ct754-delete.cpp) · [Python](../algo-library/src/main/resources/python/ct754-delete.py)
  - 前缀末字符相同时可以免费保留。不同则至少要删除其中一个，按各自 ASCII 代价比较两个更短前缀即可直接得到最少支出。
- 最大化保留子序列的字符权重　[Java](../algo-library/src/main/resources/lessons/ct754-keep.algo) · [C++](../algo-library/src/main/resources/cpp/ct754-keep.cpp) · [Python](../algo-library/src/main/resources/python/ct754-keep.py)

**CT 763 · 2 次**　[265 · 粉刷房子 II](https://leetcode.cn/problems/paint-house-ii/)　·　困难　·　[题目与示例](QUESTIONS.md#763-粉刷房子-ii)

- **最优解**　每行保留两个不同颜色的最小值　[Java](../algo-library/src/main/resources/lessons/ct763-minima.algo) · [C++](../algo-library/src/main/resources/cpp/ct763-minima.cpp) · [Python](../algo-library/src/main/resources/python/ct763-minima.py)
  - 相邻房屋颜色不同意味着当前列只需排除上一行的一种颜色。每行维护最小和次小两个不同下标，对任意当前颜色都可以常数时间选出最便宜的前驱。
- 逐色枚举上一栋的可用颜色　[Java](../algo-library/src/main/resources/lessons/ct763-table.algo) · [C++](../algo-library/src/main/resources/cpp/ct763-table.cpp) · [Python](../algo-library/src/main/resources/python/ct763-table.py)

**CT 765 · 2 次**　[960 · 删列造序 III](https://leetcode.cn/problems/delete-columns-to-make-sorted-iii/)　·　困难　·　[题目与示例](QUESTIONS.md#765-删列造序-iii)

- **最优解**　按结束列计算最长兼容链　[Java](../algo-library/src/main/resources/lessons/ct765-chain.algo) · [C++](../algo-library/src/main/resources/cpp/ct765-chain.cpp) · [Python](../algo-library/src/main/resources/python/ct765-chain.py)
  - 把一列看成一个向量，只有在每行都不下降时两列才能先后保留。对每个结束列计算能接出的最长列链，再用原列数减去最长保留列数。
- 枚举保留列并逐行验证　[Java](../algo-library/src/main/resources/lessons/ct765-masks.algo) · [C++](../algo-library/src/main/resources/cpp/ct765-masks.cpp) · [Python](../algo-library/src/main/resources/python/ct765-masks.py)

**CT 778 · 2 次**　[403 · 青蛙过河](https://leetcode.cn/problems/frog-jump/)　·　困难　·　[题目与示例](QUESTIONS.md#778-青蛙过河)

- **最优解**　按最后两块石头更新跳长表　[Java](../algo-library/src/main/resources/lessons/ct778-table.algo) · [C++](../algo-library/src/main/resources/cpp/ct778-table.cpp) · [Python](../algo-library/src/main/resources/python/ct778-table.py)
  - 跳到同一块石头时，前一步距离不同就会有不同的后续选择。把石头下标和上一跳长度一起作为状态，可以直接用石头间距反查三个可能的前驱。
- 按可达状态向前试跳　[Java](../algo-library/src/main/resources/lessons/ct778-queue.algo) · [C++](../algo-library/src/main/resources/cpp/ct778-queue.cpp) · [Python](../algo-library/src/main/resources/python/ct778-queue.py)

**CT 790 · 2 次**　[面试题 08.01 · 三步问题](https://leetcode.cn/problems/three-steps-problem-lcci/)　·　简单　·　[题目与示例](QUESTIONS.md#790-三步问题)

- **最优解**　状态向量与矩阵快速幂　[Java](../algo-library/src/main/resources/lessons/ct790-matrix.algo) · [C++](../algo-library/src/main/resources/cpp/ct790-matrix.cpp) · [Python](../algo-library/src/main/resources/python/ct790-matrix.py)
  - 最后一次可以走一、二或三级，三类方案互斥且穷尽。把相邻三项放进固定维数的状态向量，使用矩阵快速幂跳过大量重复递推。
- 特征多项式降幂　[Java](../algo-library/src/main/resources/lessons/ct790-poly.algo) · [C++](../algo-library/src/main/resources/cpp/ct790-poly.cpp) · [Python](../algo-library/src/main/resources/python/ct790-poly.py)

**CT 793 · 2 次**　[413 · 等差数列划分](https://leetcode.cn/problems/arithmetic-slices/)　·　中等　·　[题目与示例](QUESTIONS.md#793-等差数列划分)

- **最优解**　按右端点滚动递推　[Java](../algo-library/src/main/resources/lessons/ct793-suffix.algo) · [C++](../algo-library/src/main/resources/cpp/ct793-suffix.cpp) · [Python](../algo-library/src/main/resources/python/ct793-suffix.py)
  - 相邻两个差值相等时，以前一个位置结尾的每个等差片段都可以延长一位，还会多出末尾三项形成的新片段。只需保留上一个位置的计数。
- 等差分段与组合计数　[Java](../algo-library/src/main/resources/lessons/ct793-runs.algo) · [C++](../algo-library/src/main/resources/cpp/ct793-runs.cpp) · [Python](../algo-library/src/main/resources/python/ct793-runs.py)

**CT 807 · 2 次**　[799 · 香槟塔](https://leetcode.cn/problems/champagne-tower/)　·　中等　·　[题目与示例](QUESTIONS.md#807-香槟塔)

- **最优解**　逐层分流与原地滚动　[Java](../algo-library/src/main/resources/lessons/ct807-pour.algo) · [C++](../algo-library/src/main/resources/cpp/ct807-pour.cpp) · [Python](../algo-library/src/main/resources/python/ct807-pour.py)
  - 上一行每杯超过一的部分才会平分给下一行的两个杯子。从右向左更新一维数组，能够在覆盖旧值之前用完它，一行空间即可完成模拟。
- 按左右步数计算祖先流量　[Java](../algo-library/src/main/resources/lessons/ct807-paths.algo) · [C++](../algo-library/src/main/resources/cpp/ct807-paths.cpp) · [Python](../algo-library/src/main/resources/python/ct807-paths.py)

**CT 813 · 2 次**　[727 · 最小窗口子序列](https://leetcode.cn/problems/minimum-window-subsequence/)　·　困难　·　[题目与示例](QUESTIONS.md#813-最小窗口子序列)

- **最优解**　滚动记录最晚起点　[Java](../algo-library/src/main/resources/lessons/ct813-dp.algo) · [C++](../algo-library/src/main/resources/cpp/ct813-dp.cpp) · [Python](../algo-library/src/main/resources/python/ct813-dp.py)
  - 保存目标各前缀在已扫描文本中能够取得的最晚起点。倒序更新防止重复使用同一个字符，再按右端点比较窗口长度，自然保留最靠左的并列答案。
- 正向匹配与反向收缩　[Java](../algo-library/src/main/resources/lessons/ct813-scan.algo) · [C++](../algo-library/src/main/resources/cpp/ct813-scan.cpp) · [Python](../algo-library/src/main/resources/python/ct813-scan.py)

**CT 822 · 2 次**　[1139 · 最大的以 1 为边界的正方形](https://leetcode.cn/problems/largest-1-bordered-square/)　·　中等　·　[题目与示例](QUESTIONS.md#822-最大的以-1-为边界的正方形)

- **最优解**　连续边长与右下角枚举　[Java](../algo-library/src/main/resources/lessons/ct822-run.algo) · [C++](../algo-library/src/main/resources/cpp/ct822-run.cpp) · [Python](../algo-library/src/main/resources/python/ct822-run.py)
  - 记录每格向左和向上连续一的长度。固定右下角后两段长度给出边长上限，再用左下角和右上角各查一次就能确认另外两条边。
- 矩形前缀和扣除内部　[Java](../algo-library/src/main/resources/lessons/ct822-ring.algo) · [C++](../algo-library/src/main/resources/cpp/ct822-ring.cpp) · [Python](../algo-library/src/main/resources/python/ct822-ring.py)

**CT 828 · 2 次**　[879 · 盈利计划](https://leetcode.cn/problems/profitable-schemes/)　·　困难　·　[题目与示例](QUESTIONS.md#828-盈利计划)

- **最优解**　倒序背包与最低利润需求　[Java](../algo-library/src/main/resources/lessons/ct828-need.algo) · [C++](../algo-library/src/main/resources/cpp/ct828-need.cpp) · [Python](../algo-library/src/main/resources/python/ct828-need.py)
  - 按参与人数上限和剩余利润要求计数。每个项目可选或不选，选中后扣掉所需人数并降低利润要求。倒序更新人数即可让每个项目只被选择一次。
- 同类项目分组与组合数卷积　[Java](../algo-library/src/main/resources/lessons/ct828-batch.algo) · [C++](../algo-library/src/main/resources/cpp/ct828-batch.cpp) · [Python](../algo-library/src/main/resources/python/ct828-batch.py)

**CT 829 · 2 次**　[931 · 下降路径最小和](https://leetcode.cn/problems/minimum-falling-path-sum/)　·　中等　·　[题目与示例](QUESTIONS.md#829-下降路径最小和)

- **最优解**　自底向上滚动最小代价　[Java](../algo-library/src/main/resources/lessons/ct829-rolling.algo) · [C++](../algo-library/src/main/resources/cpp/ct829-rolling.cpp) · [Python](../algo-library/src/main/resources/python/ct829-rolling.py)
  - 每格的最优后续路径只依赖下一行正下与两侧相邻的三格。从底行向上滚动计算，最终在顶行所有起点中选取最小值。
- 统一平移权重与多源最短路　[Java](../algo-library/src/main/resources/lessons/ct829-heap.algo) · [C++](../algo-library/src/main/resources/cpp/ct829-heap.cpp) · [Python](../algo-library/src/main/resources/python/ct829-heap.py)

**CT 841 · 2 次**　[1411 · 给 N x 3 网格图涂色的方案数](https://leetcode.cn/problems/number-of-ways-to-paint-n-3-grid/)　·　困难　·　[题目与示例](QUESTIONS.md#841-给-n-x-3-网格图涂色的方案数)

- **最优解**　按首尾颜色压缩状态　[Java](../algo-library/src/main/resources/lessons/ct841-pair.algo) · [C++](../algo-library/src/main/resources/cpp/ct841-pair.cpp) · [Python](../algo-library/src/main/resources/python/ct841-pair.py)
  - 每行恰好三格，合法配色按首尾是否相同分成两类。同类方案的后继数量相同，只需维护两个滚动计数就能按行统计所有方案。
- 枚举行配色与相容转移　[Java](../algo-library/src/main/resources/lessons/ct841-rows.algo) · [C++](../algo-library/src/main/resources/cpp/ct841-rows.cpp) · [Python](../algo-library/src/main/resources/python/ct841-rows.py)

**CT 849 · 1 次**　[1125 · 最小的必要团队](https://leetcode.cn/problems/smallest-sufficient-team/)　·　困难　·　[题目与示例](QUESTIONS.md#849-最小的必要团队)

- **最优解**　按技能集合压缩团队状态　[Java](../algo-library/src/main/resources/lessons/ct849-mask.algo) · [C++](../algo-library/src/main/resources/cpp/ct849-mask.cpp) · [Python](../algo-library/src/main/resources/python/ct849-mask.py)
  - 把所需技能映射到二进制位。处理候选人时只需要保存每种已覆盖技能集合的最小团队，由于后续候选都相同，大团队不会比同覆盖的小团队更有优势。
- 枚举人员子集与增量覆盖　[Java](../algo-library/src/main/resources/lessons/ct849-teams.algo) · [C++](../algo-library/src/main/resources/cpp/ct849-teams.cpp) · [Python](../algo-library/src/main/resources/python/ct849-teams.py)

**CT 870 · 1 次**　[568 · 最大休假天数](https://leetcode.cn/problems/maximum-vacation-days/)　·　困难　·　[题目与示例](QUESTIONS.md#870-最大休假天数)

- **最优解**　逐周递推可达城市　[Java](../algo-library/src/main/resources/lessons/ct870-week.algo) · [C++](../algo-library/src/main/resources/cpp/ct870-week.cpp) · [Python](../algo-library/src/main/resources/python/ct870-week.py)
  - 本周结束后，下一周能去哪些城市只与当前城市有关。保留每个城市能取得的最多假期天数，按周滚动计算，避免枚举所有行程。
- 最少损失天数的分层最短路　[Java](../algo-library/src/main/resources/lessons/ct870-loss.algo) · [C++](../algo-library/src/main/resources/cpp/ct870-loss.cpp) · [Python](../algo-library/src/main/resources/python/ct870-loss.py)

**CT 876 · 1 次**　[471 · 编码最短长度的字符串](https://leetcode.cn/problems/encode-string-with-shortest-length/)　·　困难　·　[题目与示例](QUESTIONS.md#876-编码最短长度的字符串)

- **最优解**　区间拼接与重复压缩　[Java](../algo-library/src/main/resources/lessons/ct876-interval.algo) · [C++](../algo-library/src/main/resources/cpp/ct876-interval.cpp) · [Python](../algo-library/src/main/resources/python/ct876-interval.py)
  - 最短编码只有原文、两段拼接或整段重复三种外层结构。按区间长度递增处理，枚举切点和重复块长度，就能复用所有已求出的更短区间编码。
- 重复边建图与最短编码路径　[Java](../algo-library/src/main/resources/lessons/ct876-edges.algo) · [C++](../algo-library/src/main/resources/cpp/ct876-edges.cpp) · [Python](../algo-library/src/main/resources/python/ct876-edges.py)

**CT 877 · 1 次**　[920 · 播放列表的数量](https://leetcode.cn/problems/number-of-music-playlists/)　·　困难　·　[题目与示例](QUESTIONS.md#877-播放列表的数量)

- **最优解**　已用歌曲数滚动递推　[Java](../algo-library/src/main/resources/lessons/ct877-dp.algo) · [C++](../algo-library/src/main/resources/cpp/ct877-dp.cpp) · [Python](../algo-library/src/main/resources/python/ct877-dp.py)
  - 每次只能选择新歌或已出现且不在最近 k 首中的旧歌。最近 k 首互不相同，选择数只与已听过的歌曲数量有关，适合按长度与已用种数递推。
- 容斥排除缺席歌曲　[Java](../algo-library/src/main/resources/lessons/ct877-exclude.algo) · [C++](../algo-library/src/main/resources/cpp/ct877-exclude.cpp) · [Python](../algo-library/src/main/resources/python/ct877-exclude.py)

**CT 878 · 1 次**　[464 · 我能赢吗](https://leetcode.cn/problems/can-i-win/)　·　中等　·　[题目与示例](QUESTIONS.md#878-我能赢吗)

- **最优解**　倒序枚举已选集合　[Java](../algo-library/src/main/resources/lessons/ct878-mask.algo) · [C++](../algo-library/src/main/resources/cpp/ct878-mask.cpp) · [Python](../algo-library/src/main/resources/python/ct878-mask.py)
  - 每个整数只能使用一次，已选集合唯一确定累计分数和剩余选项。把集合编码为位掩码，按集合从大到小递推，存在一步让对手必败时当前玩家就能获胜。
- 从终局反向传播胜负　[Java](../algo-library/src/main/resources/lessons/ct878-queue.algo) · [C++](../algo-library/src/main/resources/cpp/ct878-queue.cpp) · [Python](../algo-library/src/main/resources/python/ct878-queue.py)

**CT 884 · 1 次**　[1191 · K 次串联后最大子数组之和](https://leetcode.cn/problems/k-concatenation-maximum-sum/)　·　中等　·　[题目与示例](QUESTIONS.md#884-k-次串联后最大子数组之和)

- **最优解**　双份扫描与整段贡献　[Java](../algo-library/src/main/resources/lessons/ct884-two.algo) · [C++](../algo-library/src/main/resources/cpp/ct884-two.cpp) · [Python](../algo-library/src/main/resources/python/ct884-two.py)
  - 跨越多份数组的连续段必由尾段、若干完整副本和首段组成。中间整份的贡献只取决于总和的正负，扫描原数组两遍就可以解决大重复次数。
- 区间摘要与倍增合并　[Java](../algo-library/src/main/resources/lessons/ct884-merge.algo) · [C++](../algo-library/src/main/resources/cpp/ct884-merge.cpp) · [Python](../algo-library/src/main/resources/python/ct884-merge.py)

**CT 895 · 1 次**　[1553 · 吃掉 N 个橘子的最少天数](https://leetcode.cn/problems/minimum-number-of-days-to-eat-n-oranges/)　·　困难　·　[题目与示例](QUESTIONS.md#895-吃掉-n-个橘子的最少天数)

- **最优解**　余数决策与稀疏状态表　[Java](../algo-library/src/main/resources/lessons/ct895-remainder.algo) · [C++](../algo-library/src/main/resources/cpp/ct895-remainder.cpp) · [Python](../algo-library/src/main/resources/python/ct895-remainder.py)
  - 第一次使用除法前只需逐个吃掉不足整除的余数。剩余数量只会沿整除二与整除三的路径出现，收集这些子问题并按数量递增求值就可处理十亿级输入。
- 按天数分层搜索剩余量　[Java](../algo-library/src/main/resources/lessons/ct895-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/ct895-bfs.cpp) · [Python](../algo-library/src/main/resources/python/ct895-bfs.py)

**CT 897 · 1 次**　[1671 · 得到山形数组的最少删除次数](https://leetcode.cn/problems/minimum-number-of-removals-to-make-mountain-array/)　·　困难　·　[题目与示例](QUESTIONS.md#897-得到山形数组的最少删除次数)

- **最优解**　双向二分维护最小末项　[Java](../algo-library/src/main/resources/lessons/ct897-tails.algo) · [C++](../algo-library/src/main/resources/cpp/ct897-tails.cpp) · [Python](../algo-library/src/main/resources/python/ct897-tails.py)
  - 把保留的山形序列拆成同一峰顶连接的严格上升段和严格下降段。从两边分别维护各长度子序列的最小末值，用二分求每个位置能达到的长度。
- 双向枚举前驱与后继　[Java](../algo-library/src/main/resources/lessons/ct897-dp.algo) · [C++](../algo-library/src/main/resources/cpp/ct897-dp.cpp) · [Python](../algo-library/src/main/resources/python/ct897-dp.py)

**CT 902 · 1 次**　[823 · 带因子的二叉树](https://leetcode.cn/problems/binary-trees-with-factors/)　·　中等　·　[题目与示例](QUESTIONS.md#902-带因子的二叉树)

- **最优解**　按根查找另一因子　[Java](../algo-library/src/main/resources/lessons/ct902-hash.algo) · [C++](../algo-library/src/main/resources/cpp/ct902-hash.cpp) · [Python](../algo-library/src/main/resources/python/ct902-hash.py)
  - 所有结点值都大于一，子结点数值一定比父结点小。按根值递增计算，用散列表查找配对因子，两个子树计数相乘便得到当前有序因子对的贡献。
- 双指针合并对称因子对　[Java](../algo-library/src/main/resources/lessons/ct902-pair.algo) · [C++](../algo-library/src/main/resources/cpp/ct902-pair.cpp) · [Python](../algo-library/src/main/resources/python/ct902-pair.py)

**CT 932 · 1 次**　[1105 · 填充书架](https://leetcode.cn/problems/filling-bookcase-shelves/)　·　中等　·　[题目与示例](QUESTIONS.md#932-填充书架)

- **最优解**　前缀高度与末层起点　[Java](../algo-library/src/main/resources/lessons/ct932-last.algo) · [C++](../algo-library/src/main/resources/cpp/ct932-last.cpp) · [Python](../algo-library/src/main/resources/python/ct932-last.py)
  - 书不能改变先后次序，每层只可能包含一段连续图书。枚举最后一层的第一本书，边向前扩展边维护总厚度和最大高度，再与前缀最优高度相加。
- 按书间分隔位枚举布局　[Java](../algo-library/src/main/resources/lessons/ct932-cuts.algo) · [C++](../algo-library/src/main/resources/cpp/ct932-cuts.cpp) · [Python](../algo-library/src/main/resources/python/ct932-cuts.py)

**CT 934 · 1 次**　[978 · 最长湍流子数组](https://leetcode.cn/problems/longest-turbulent-subarray/)　·　中等　·　[题目与示例](QUESTIONS.md#934-最长湍流子数组)

- **最优解**　上升下降双状态递推　[Java](../algo-library/src/main/resources/lessons/ct934-ends.algo) · [C++](../algo-library/src/main/resources/cpp/ct934-ends.cpp) · [Python](../algo-library/src/main/resources/python/ct934-ends.py)
  - 以当前元素结尾的湍流段只需分成末次上升和下降两种。符号交替时从相反状态延长，相等时两种都重置，单次扫描即可求最长长度。
- 比较符号与窗口起点　[Java](../algo-library/src/main/resources/lessons/ct934-window.algo) · [C++](../algo-library/src/main/resources/cpp/ct934-window.cpp) · [Python](../algo-library/src/main/resources/python/ct934-window.py)

**CT 935 · 1 次**　[1473 · 给房子涂色 III](https://leetcode.cn/problems/paint-house-iii/)　·　困难　·　[题目与示例](QUESTIONS.md#935-给房子涂色-iii)

- **最优解**　逐间滚动街区与末色　[Java](../algo-library/src/main/resources/lessons/ct935-color.algo) · [C++](../algo-library/src/main/resources/cpp/ct935-color.cpp) · [Python](../algo-library/src/main/resources/python/ct935-color.py)
  - 是否增加街区数只取决于新房颜色和前一间颜色。逐间更新不同末色与街区数的最少费用，预先涂好的房子只允许原色且不再付费。
- 枚举末段同色街区　[Java](../algo-library/src/main/resources/lessons/ct935-block.algo) · [C++](../algo-library/src/main/resources/cpp/ct935-block.cpp) · [Python](../algo-library/src/main/resources/python/ct935-block.py)

**CT 937 · 1 次**　[368 · 最大整除子集](https://leetcode.cn/problems/largest-divisible-subset/)　·　中等　·　[题目与示例](QUESTIONS.md#937-最大整除子集)

- **最优解**　最长整除链与前驱还原　[Java](../algo-library/src/main/resources/lessons/ct937-chain.algo) · [C++](../algo-library/src/main/resources/cpp/ct937-chain.cpp) · [Python](../algo-library/src/main/resources/python/ct937-chain.py)
  - 把整数升序排列后，合法子集一定形成整除链。利用整除的传递性，扩展时只要检查上一项，维护各末项的最长链并沿前驱还原即可。
- 枚举子集验证所有数对　[Java](../algo-library/src/main/resources/lessons/ct937-subsets.algo) · [C++](../algo-library/src/main/resources/cpp/ct937-subsets.cpp) · [Python](../algo-library/src/main/resources/python/ct937-subsets.py)

**CT 953 · 1 次**　[1043 · 分隔数组以得到最大和](https://leetcode.cn/problems/partition-array-for-maximum-sum/)　·　中等　·　[题目与示例](QUESTIONS.md#953-分隔数组以得到最大和)

- **最优解**　前缀最优和与末段长度　[Java](../algo-library/src/main/resources/lessons/ct953-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct953-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct953-prefix.py)
  - 固定前缀的最后一段，最大的元素决定整段贡献。长度最多 k，只需从终点向前扫描 k 项，边更新段内最大值边尝试接上之前前缀的最优和。
- 枚举切分位与逐段结算　[Java](../algo-library/src/main/resources/lessons/ct953-cuts.algo) · [C++](../algo-library/src/main/resources/cpp/ct953-cuts.cpp) · [Python](../algo-library/src/main/resources/python/ct953-cuts.py)

**CT 960 · 1 次**　[1575 · 统计所有可行路径](https://leetcode.cn/problems/count-all-possible-routes/)　·　困难　·　[题目与示例](QUESTIONS.md#960-统计所有可行路径)

- **最优解**　反向路程预算与斜线求和　[Java](../algo-library/src/main/resources/lessons/ct960-budget.algo) · [C++](../algo-library/src/main/resources/cpp/ct960-budget.cpp) · [Python](../algo-library/src/main/resources/python/ct960-budget.py)
  - 把目标方向统一为向右。任何完整路线的额外油耗都是向左距离的两倍。用允许的向左距离作为预算，按坐标倒序求解，同层右侧与低层左侧分别可以用后缀和及散列表批量累加。
- 剩余燃料逐城递推　[Java](../algo-library/src/main/resources/lessons/ct960-fuel.algo) · [C++](../algo-library/src/main/resources/cpp/ct960-fuel.cpp) · [Python](../algo-library/src/main/resources/python/ct960-fuel.py)

**CT 961 · 1 次**　[576 · 出界的路径数](https://leetcode.cn/problems/out-of-boundary-paths/)　·　中等　·　[题目与示例](QUESTIONS.md#961-出界的路径数)

- **最优解**　按剩余步数递推四个方向　[Java](../algo-library/src/main/resources/lessons/ct961-grid.algo) · [C++](../algo-library/src/main/resources/cpp/ct961-grid.cpp) · [Python](../algo-library/src/main/resources/python/ct961-grid.py)
  - 从每个位置按第一步分类，越界的方向贡献一条，仍在网格内则引用少一步的答案。只需上一轮的整张表，就能计算所有起点在下一步数限制下的结果。
- 分轴计数与交错排列　[Java](../algo-library/src/main/resources/lessons/ct961-axes.algo) · [C++](../algo-library/src/main/resources/cpp/ct961-axes.cpp) · [Python](../algo-library/src/main/resources/python/ct961-axes.py)

**CT 962 · 1 次**　[1289 · 下降路径最小和  II](https://leetcode.cn/problems/minimum-falling-path-sum-ii/)　·　困难　·　[题目与示例](QUESTIONS.md#962-下降路径最小和--ii)

- **最优解**　记录两列最小代价　[Java](../algo-library/src/main/resources/lessons/ct962-two.algo) · [C++](../algo-library/src/main/resources/cpp/ct962-two.cpp) · [Python](../algo-library/src/main/resources/python/ct962-two.py)
  - 每一行只禁止沿用上一行相同列。只要保存上一行最小值、所在列与另一列的次小值，就能常数时间求出每个下一格允许的最小代价。
- 前后缀排除同列　[Java](../algo-library/src/main/resources/lessons/ct962-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct962-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct962-prefix.py)

**CT 963 · 1 次**　[1301 · 最大得分的路径数目](https://leetcode.cn/problems/number-of-paths-with-max-score/)　·　困难　·　[题目与示例](QUESTIONS.md#963-最大得分的路径数目)

- **最优解**　反向扫描双状态表　[Java](../algo-library/src/main/resources/lessons/ct963-table.algo) · [C++](../algo-library/src/main/resources/cpp/ct963-table.cpp) · [Python](../algo-library/src/main/resources/python/ct963-table.py)
  - 移动方向固定，处理一个格子时下方、右方和右下方的状态都已经确定。每格同时保存最高分和取得该分数的路径数，便能正确合并并列解。
- 逐行滚动合并　[Java](../algo-library/src/main/resources/lessons/ct963-rolling.algo) · [C++](../algo-library/src/main/resources/cpp/ct963-rolling.cpp) · [Python](../algo-library/src/main/resources/python/ct963-rolling.py)

**CT 964 · 1 次**　[1449 · 数位成本和为目标值的最大数字](https://leetcode.cn/problems/form-largest-integer-with-digits-that-add-up-to-target/)　·　困难　·　[题目与示例](QUESTIONS.md#964-数位成本和为目标值的最大数字)

- **最优解**　完全背包求位数与贪心还原　[Java](../algo-library/src/main/resources/lessons/ct964-length.algo) · [C++](../algo-library/src/main/resources/cpp/ct964-length.cpp) · [Python](../algo-library/src/main/resources/python/ct964-length.py)
  - 数字不含零，因此先把可组成的位数最大化，再从九到一尝试最高位。只有选中后仍能用剩余费用凑足最佳位数的选择才保留。
- 按实际数字串递推择优　[Java](../algo-library/src/main/resources/lessons/ct964-text.algo) · [C++](../algo-library/src/main/resources/cpp/ct964-text.cpp) · [Python](../algo-library/src/main/resources/python/ct964-text.py)

**CT 982 · 1 次**　[926 · 将字符串翻转到单调递增](https://leetcode.cn/problems/flip-string-to-monotone-increasing/)　·　中等　·　[题目与示例](QUESTIONS.md#982-将字符串翻转到单调递增)

- **最优解**　按末位递推代价　[Java](../algo-library/src/main/resources/lessons/ct982-ends.algo) · [C++](../algo-library/src/main/resources/cpp/ct982-ends.cpp) · [Python](../algo-library/src/main/resources/python/ct982-ends.py)
  - 每读入一个字符，要么把它变成零，此时前缀必须全零，要么把它变成一，此时之前任意单调前缀都可以接续。只需保存两种代价。
- 移动零和一的分界点　[Java](../algo-library/src/main/resources/lessons/ct982-cut.algo) · [C++](../algo-library/src/main/resources/cpp/ct982-cut.cpp) · [Python](../algo-library/src/main/resources/python/ct982-cut.py)

**CT 989 · 1 次**　[1681 · 最小不兼容性](https://leetcode.cn/problems/minimum-incompatibility/)　·　困难　·　[题目与示例](QUESTIONS.md#989-最小不兼容性)

- **最优解**　合法组掩码与首位固定　[Java](../algo-library/src/main/resources/lessons/ct989-groups.algo) · [C++](../algo-library/src/main/resources/cpp/ct989-groups.cpp) · [Python](../algo-library/src/main/resources/python/ct989-groups.py)
  - 先枚举所有大小正确、内部没有重复值的下标集合，记录单组的极差。再分组，只考虑含首个未使用下标的组，避免调换整组顺序的重复。
- 组内递增逐个追加　[Java](../algo-library/src/main/resources/lessons/ct989-chain.algo) · [C++](../algo-library/src/main/resources/cpp/ct989-chain.cpp) · [Python](../algo-library/src/main/resources/python/ct989-chain.py)

**CT 992 · 1 次**　[1230 · 抛掷硬币](https://leetcode.cn/problems/toss-strange-coins/)　·　中等　·　[题目与示例](QUESTIONS.md#992-抛掷硬币)

- **最优解**　倒序更新正面个数分布　[Java](../algo-library/src/main/resources/lessons/ct992-dp.algo) · [C++](../algo-library/src/main/resources/cpp/ct992-dp.cpp) · [Python](../algo-library/src/main/resources/python/ct992-dp.py)
  - 每多抛一枚硬币，出现 j 个正面的情况可按当前硬币是正面还是反面拆成两类。只需保存目标以内的概率，并从大到小更新。
- 按正面位置枚举结果　[Java](../algo-library/src/main/resources/lessons/ct992-mask.algo) · [C++](../algo-library/src/main/resources/cpp/ct992-mask.cpp) · [Python](../algo-library/src/main/resources/python/ct992-mask.py)

**CT 995 · 1 次**　[741 · 摘樱桃](https://leetcode.cn/problems/cherry-pickup/)　·　困难　·　[题目与示例](QUESTIONS.md#995-摘樱桃)

- **最优解**　双人同步分层递推　[Java](../algo-library/src/main/resources/lessons/ct995-pair.algo) · [C++](../algo-library/src/main/resources/cpp/ct995-pair.cpp) · [Python](../algo-library/src/main/resources/python/ct995-pair.py)
  - 把返程倒过来看，两条路径都从左上走到右下。处在同一格时必定走过相同步数，用步数和两个行号即可同步计算并避免重复采摘。
- 枚举去程再优化返程　[Java](../algo-library/src/main/resources/lessons/ct995-route.algo) · [C++](../algo-library/src/main/resources/cpp/ct995-route.cpp) · [Python](../algo-library/src/main/resources/python/ct995-route.py)

**CT 996 · 1 次**　[276 · 栅栏涂色](https://leetcode.cn/problems/paint-fence/)　·　简单　·　[题目与示例](QUESTIONS.md#996-栅栏涂色)

- **最优解**　末尾同色与异色状态　[Java](../algo-library/src/main/resources/lessons/ct996-ends.algo) · [C++](../algo-library/src/main/resources/cpp/ct996-ends.cpp) · [Python](../algo-library/src/main/resources/python/ct996-ends.py)
  - 把最后两根是否同色作为状态。不同色时有 k 减一种选择，同色时前两根必须不同。维护这两种计数就可以线性计算。
- 枚举双根色块数量　[Java](../algo-library/src/main/resources/lessons/ct996-blocks.algo) · [C++](../algo-library/src/main/resources/cpp/ct996-blocks.cpp) · [Python](../algo-library/src/main/resources/python/ct996-blocks.py)

**CT 999 · 1 次**　[174 · 地下城游戏](https://leetcode.cn/problems/dungeon-game/)　·　困难　·　[题目与示例](QUESTIONS.md#999-地下城游戏)

- **最优解**　倒推入房生命下限　[Java](../algo-library/src/main/resources/lessons/ct999-reverse.algo) · [C++](../algo-library/src/main/resources/cpp/ct999-reverse.cpp) · [Python](../algo-library/src/main/resources/python/ct999-reverse.py)
  - 倒着走时，离开房间至少要有多少生命已经确定。选择所需生命较小的下一格，减去当前房间的生命变化，再保证进房前至少为一。
- 二分初始生命与正向判定　[Java](../algo-library/src/main/resources/lessons/ct999-search.algo) · [C++](../algo-library/src/main/resources/cpp/ct999-search.cpp) · [Python](../algo-library/src/main/resources/python/ct999-search.py)

**CT 1003 · 1 次**　[LCP 07 · 传递信息](https://leetcode.cn/problems/chuan-di-xin-xi/)　·　简单　·　[题目与示例](QUESTIONS.md#1003-传递信息)

- **最优解**　逐轮沿边累加　[Java](../algo-library/src/main/resources/lessons/ct1003-layers.algo) · [C++](../algo-library/src/main/resources/cpp/ct1003-layers.cpp) · [Python](../algo-library/src/main/resources/python/ct1003-layers.py)
  - 轮数是每条合法路线共同的限制。把恰好走到当前轮的路径按终点合并，再沿每条有向边分发，可以避免枚举所有路径。
- 剩余轮数记忆化　[Java](../algo-library/src/main/resources/lessons/ct1003-memo.algo) · [C++](../algo-library/src/main/resources/cpp/ct1003-memo.cpp) · [Python](../algo-library/src/main/resources/python/ct1003-memo.py)

**CT 1018 · 1 次**　[801 · 使序列递增的最小交换次数](https://leetcode.cn/problems/minimum-swaps-to-make-sequences-increasing/)　·　中等　·　[题目与示例](QUESTIONS.md#1018-使序列递增的最小交换次数)

- **最优解**　末列交换状态递推　[Java](../algo-library/src/main/resources/lessons/ct1018-dp.algo) · [C++](../algo-library/src/main/resources/cpp/ct1018-dp.cpp) · [Python](../algo-library/src/main/resources/python/ct1018-dp.py)
  - 位置 i 只会与前一位置发生大小比较。记录前一列是否交换的两种最小代价，按原序和交叉两种比较结果转移即可。
- 相邻约束分段与互补选择　[Java](../algo-library/src/main/resources/lessons/ct1018-segments.algo) · [C++](../algo-library/src/main/resources/cpp/ct1018-segments.cpp) · [Python](../algo-library/src/main/resources/python/ct1018-segments.py)

**CT 1022 · 1 次**　[1259 · 不相交的握手](https://leetcode.cn/problems/handshakes-that-dont-cross/)　·　困难　·　[题目与示例](QUESTIONS.md#1022-不相交的握手)

- **最优解**　首条弦分割圆周　[Java](../algo-library/src/main/resources/lessons/ct1022-split.algo) · [C++](../algo-library/src/main/resources/cpp/ct1022-split.cpp) · [Python](../algo-library/src/main/resources/python/ct1022-split.py)
  - 固定第一人的握手对象，连线把圆拆成两段。每段只能内部配对，按人数查表并相乘就得到这一条连线对应的全部方案。
- 括号序列高度递推　[Java](../algo-library/src/main/resources/lessons/ct1022-bracket.algo) · [C++](../algo-library/src/main/resources/cpp/ct1022-bracket.cpp) · [Python](../algo-library/src/main/resources/python/ct1022-bracket.py)

**CT 1025 · 1 次**　[656 · 金币路径](https://leetcode.cn/problems/coin-path/)　·　困难　·　[题目与示例](QUESTIONS.md#1025-金币路径)

- **最优解**　倒推后缀并记录下一跳　[Java](../algo-library/src/main/resources/lessons/ct1025-suffix.algo) · [C++](../algo-library/src/main/resources/cpp/ct1025-suffix.cpp) · [Python](../algo-library/src/main/resources/python/ct1025-suffix.py)
  - 从终点倒推每个位置到终点的最低费用。对费用相同的后继总取编号最小者，便可在还原路径时自然满足字典序要求。
- 单调队列维护最优落点　[Java](../algo-library/src/main/resources/lessons/ct1025-deque.algo) · [C++](../algo-library/src/main/resources/cpp/ct1025-deque.cpp) · [Python](../algo-library/src/main/resources/python/ct1025-deque.py)

**CT 1027 · 1 次**　[730 · 统计不同回文子序列](https://leetcode.cn/problems/count-different-palindromic-subsequences/)　·　困难　·　[题目与示例](QUESTIONS.md#1027-统计不同回文子序列)

- **最优解**　按外层字母分类　[Java](../algo-library/src/main/resources/lessons/ct1027-edges.algo) · [C++](../algo-library/src/main/resources/cpp/ct1027-edges.cpp) · [Python](../algo-library/src/main/resources/python/ct1027-edges.py)
  - 按回文的首尾字母分成互斥的四类。每类只需查看区间内最早和最晚的这个字母，二者之间的所有非空回文都可以包上同一对外壳。
- 两端容斥与内部去重　[Java](../algo-library/src/main/resources/lessons/ct1027-both.algo) · [C++](../algo-library/src/main/resources/cpp/ct1027-both.cpp) · [Python](../algo-library/src/main/resources/python/ct1027-both.py)

**CT 1036 · 1 次**　[1458 · 两个子序列的最大点积](https://leetcode.cn/problems/max-dot-product-of-two-subsequences/)　·　困难　·　[题目与示例](QUESTIONS.md#1036-两个子序列的最大点积)

- **最优解**　非空前缀配对递推　[Java](../algo-library/src/main/resources/lessons/ct1036-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct1036-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct1036-prefix.py)
  - 将两数组的前缀长度作为状态。若两末项配对，可以单独开始或接在更短前缀的正收益之后，也可以跳过任意一侧末项。
- 配对坐标链与树状数组　[Java](../algo-library/src/main/resources/lessons/ct1036-tree.algo) · [C++](../algo-library/src/main/resources/cpp/ct1036-tree.cpp) · [Python](../algo-library/src/main/resources/python/ct1036-tree.py)

**CT 1048 · 1 次**　[1218 · 最长定差子序列](https://leetcode.cn/problems/longest-arithmetic-subsequence-of-given-difference/)　·　中等　·　[题目与示例](QUESTIONS.md#1048-最长定差子序列)

- **最优解**　按末值压缩状态　[Java](../algo-library/src/main/resources/lessons/ct1048-hash.algo) · [C++](../algo-library/src/main/resources/cpp/ct1048-hash.cpp) · [Python](../algo-library/src/main/resources/python/ct1048-hash.py)
  - 一个数只有一个可能的前驱值。扫描到当前数时，在哈希表中查询此前以该前驱值结尾的最长长度，接上当前数后更新即可。
- 按下标枚举前驱　[Java](../algo-library/src/main/resources/lessons/ct1048-index.algo) · [C++](../algo-library/src/main/resources/cpp/ct1048-index.cpp) · [Python](../algo-library/src/main/resources/python/ct1048-index.py)

**CT 1065 · 1 次**　[1690 · 石子游戏 VII](https://leetcode.cn/problems/stone-game-vii/)　·　中等　·　[题目与示例](QUESTIONS.md#1065-石子游戏-vii)

- **最优解**　当前得分减对手优势　[Java](../algo-library/src/main/resources/lessons/ct1065-turn.algo) · [C++](../algo-library/src/main/resources/cpp/ct1065-turn.cpp) · [Python](../algo-library/src/main/resources/python/ct1065-turn.py)
  - 每个回合的得分等于移走石子后剩余部分之和。把状态定义为轮到行动者能领先的分数，用本轮得分减去对手在余下区间的最佳领先分即可。
- 合并两回合的极大极小递推　[Java](../algo-library/src/main/resources/lessons/ct1065-round.algo) · [C++](../algo-library/src/main/resources/cpp/ct1065-round.cpp) · [Python](../algo-library/src/main/resources/python/ct1065-round.py)

**CT 1087 · 1 次**　[1504 · 统计全 1 子矩形](https://leetcode.cn/problems/count-submatrices-with-all-ones/)　·　中等　·　[题目与示例](QUESTIONS.md#1087-统计全-1-子矩形)

- **最优解**　柱高单调栈合并左端　[Java](../algo-library/src/main/resources/lessons/ct1087-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct1087-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct1087-stack.py)
  - 把每行当成矩形下边，记录各列向上连续一的高度。固定右边后，所有左端能给出的高度等于这段柱子的最小值，可用单调栈合并计数。
- 按右下角枚举上边　[Java](../algo-library/src/main/resources/lessons/ct1087-width.algo) · [C++](../algo-library/src/main/resources/cpp/ct1087-width.cpp) · [Python](../algo-library/src/main/resources/python/ct1087-width.py)

**CT 1102 · 1 次**　[689 · 三个无重叠子数组的最大和](https://leetcode.cn/problems/maximum-sum-of-3-non-overlapping-subarrays/)　·　困难　·　[题目与示例](QUESTIONS.md#1102-三个无重叠子数组的最大和)

- **最优解**　固定中窗配合左右最优　[Java](../algo-library/src/main/resources/lessons/ct1102-sides.algo) · [C++](../algo-library/src/main/resources/cpp/ct1102-sides.cpp) · [Python](../algo-library/src/main/resources/python/ct1102-sides.py)
  - 固定中间窗口以后，左、右两段互相独立。预先记录每个位置以前和以后的最佳窗口，线性枚举中间窗口并按字典序处理并列方案。
- 按剩余窗口数倒推还原　[Java](../algo-library/src/main/resources/lessons/ct1102-suffix.algo) · [C++](../algo-library/src/main/resources/cpp/ct1102-suffix.cpp) · [Python](../algo-library/src/main/resources/python/ct1102-suffix.py)

**CT 1133 · 1 次**　[514 · 自由之路](https://leetcode.cn/problems/freedom-trail/)　·　困难　·　[题目与示例](QUESTIONS.md#1133-自由之路)

- **最优解**　枚举相邻字符的对齐位置　[Java](../algo-library/src/main/resources/lessons/ct1133-positions.algo) · [C++](../algo-library/src/main/resources/cpp/ct1133-positions.cpp) · [Python](../algo-library/src/main/resources/python/ct1133-positions.py)
  - 同一个字母可能出现在圆环的不同位置，当前就近选择未必有利于下一个字母。按已输入的前缀和当前对齐位置保存最小步数，再比较环上两条旋转方向。
- 沿环双向传播最短距离　[Java](../algo-library/src/main/resources/lessons/ct1133-cycle.algo) · [C++](../algo-library/src/main/resources/cpp/ct1133-cycle.cpp) · [Python](../algo-library/src/main/resources/python/ct1133-cycle.py)

**CT 1142 · 1 次**　[1420 · 生成数组](https://leetcode.cn/problems/build-array-where-you-can-find-the-maximum-exactly-k-comparisons/)　·　困难　·　[题目与示例](QUESTIONS.md#1142-生成数组)

- **最优解**　按末项是否刷新纪录递推　[Java](../algo-library/src/main/resources/lessons/ct1142-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct1142-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct1142-prefix.py)
  - 给定当前最大值时，新元素只会保持纪录或刷新纪录。保持时可选一至当前最大值，刷新时只需汇总旧最大值更小的方案，这个和可以用滚动前缀维护。
- 按最大值首次出现位置分组　[Java](../algo-library/src/main/resources/lessons/ct1142-largest.algo) · [C++](../algo-library/src/main/resources/cpp/ct1142-largest.cpp) · [Python](../algo-library/src/main/resources/python/ct1142-largest.py)

**CT 1156 · 1 次**　[956 · 最高的广告牌](https://leetcode.cn/problems/tallest-billboard/)　·　困难　·　[题目与示例](QUESTIONS.md#1156-最高的广告牌)

- **最优解**　按高度差保存较矮侧　[Java](../algo-library/src/main/resources/lessons/ct1156-difference.algo) · [C++](../algo-library/src/main/resources/cpp/ct1156-difference.cpp) · [Python](../algo-library/src/main/resources/python/ct1156-difference.py)
  - 只保留两侧高度差相同的方案中较矮一侧最高的那一个。每根钢筋可以不用、加在较高侧或加在较矮侧，用这三种选择更新整张表。
- 折半枚举有向高度差　[Java](../algo-library/src/main/resources/lessons/ct1156-halves.algo) · [C++](../algo-library/src/main/resources/cpp/ct1156-halves.cpp) · [Python](../algo-library/src/main/resources/python/ct1156-halves.py)

**CT 1157 · 1 次**　[562 · 矩阵中最长的连续1线段](https://leetcode.cn/problems/longest-line-of-consecutive-one-in-matrix/)　·　中等　·　[题目与示例](QUESTIONS.md#1157-矩阵中最长的连续1线段)

- **最优解**　按方向递推末尾长度　[Java](../algo-library/src/main/resources/lessons/ct1157-dp.algo) · [C++](../algo-library/src/main/resources/cpp/ct1157-dp.cpp) · [Python](../algo-library/src/main/resources/python/ct1157-dp.py)
  - 连续线段可以按终点和方向分类。遇到一时把同方向前驱的长度加一，遇到零自动截断。固定四个方向即可覆盖所有候选。
- 只从线段起点扩展　[Java](../algo-library/src/main/resources/lessons/ct1157-starts.algo) · [C++](../algo-library/src/main/resources/cpp/ct1157-starts.cpp) · [Python](../algo-library/src/main/resources/python/ct1157-starts.py)

## 贪心

[返回分类索引](#分类索引)

**CT 18 · 284 次**　[121 · 买卖股票的最佳时机](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock/)　·　简单　·　[题目与示例](QUESTIONS.md#018-买卖股票的最佳时机)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/0121-best-time-to-buy-and-sell-stock.html)

- **最优解**　维护历史最低价　[Java](../algo-library/src/main/resources/lessons/stock-once.algo) · [C++](../algo-library/src/main/resources/cpp/stock-once.cpp) · [Python](../algo-library/src/main/resources/python/stock-once.py)
  - 每个卖出日只需知道此前最低价。向前扫描一遍即可找出最大差价，不需要保存逐日状态。
- 持股与卖出状态　[Java](../algo-library/src/main/resources/lessons/stock-once-dp.algo) · [C++](../algo-library/src/main/resources/cpp/stock-once-dp.cpp) · [Python](../algo-library/src/main/resources/python/stock-once-dp.py)
- 枚举买卖日期　[Java](../algo-library/src/main/resources/lessons/stock-once-enum.algo) · [C++](../algo-library/src/main/resources/cpp/stock-once-enum.cpp) · [Python](../algo-library/src/main/resources/python/stock-once-enum.py)

**CT 73 · 91 次**　[122 · 买卖股票的最佳时机 II](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-ii/)　·　简单　·　[题目与示例](QUESTIONS.md#073-买卖股票的最佳时机-ii)　·　[代码随想录](https://programmercarl.com/algo/greedy/0122-best-time-to-buy-and-sell-stock-ii.html)

- **最优解**　累加相邻上涨收益　[Java](../algo-library/src/main/resources/lessons/stock-greedy.algo) · [C++](../algo-library/src/main/resources/cpp/stock-greedy.cpp) · [Python](../algo-library/src/main/resources/python/stock-greedy.py)
  - 不限次数又没有额外手续费时，每段上涨都能取得。把所有相邻正差直接相加只需一遍，不必逐日记录持仓状态。
- 持股与空仓状态转移　[Java](../algo-library/src/main/resources/lessons/stock-unlimited.algo) · [C++](../algo-library/src/main/resources/cpp/stock-unlimited.cpp) · [Python](../algo-library/src/main/resources/python/stock-unlimited.py)

**CT 112 · 57 次**　[55 · 跳跃游戏](https://leetcode.cn/problems/jump-game/)　·　中等　·　[题目与示例](QUESTIONS.md#112-跳跃游戏)　·　[代码随想录](https://programmercarl.com/algo/greedy/0055-jump-game.html)

- **最优解**　维护最远可达边界　[Java](../algo-library/src/main/resources/lessons/jump.algo) · [C++](../algo-library/src/main/resources/cpp/jump.cpp) · [Python](../algo-library/src/main/resources/python/jump.py)
  - 能从当前位置跳到任意更短距离，已覆盖区间因此连续。每个下标只访问一次即可判定。
- 倒序移动目标　[Java](../algo-library/src/main/resources/lessons/jump-backward.algo) · [C++](../algo-library/src/main/resources/cpp/jump-backward.cpp) · [Python](../algo-library/src/main/resources/python/jump-backward.py)

**CT 136 · 45 次**　[135 · 分发糖果](https://leetcode.cn/problems/candy/)　·　困难　·　[题目与示例](QUESTIONS.md#136-分发糖果)　·　[代码随想录](https://programmercarl.com/algo/greedy/0135-candy.html)

- **最优解**　单遍统计上坡和下坡　[Java](../algo-library/src/main/resources/lessons/candy-slopes.algo) · [C++](../algo-library/src/main/resources/cpp/candy-slopes.cpp) · [Python](../algo-library/src/main/resources/python/candy-slopes.py)
  - 上坡时按前一人加一，下坡时按下坡长度增量累加。如果下坡长到必须抬高峰顶，就额外补一颗。连续 d 步下降的后 d 人最少需要 d 到 1 颗。
- 双向扫描取较大值　[Java](../algo-library/src/main/resources/lessons/candy-directions.algo) · [C++](../algo-library/src/main/resources/cpp/candy-directions.cpp) · [Python](../algo-library/src/main/resources/python/candy-directions.py)

**CT 147 · 40 次**　[45 · 跳跃游戏 II](https://leetcode.cn/problems/jump-game-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#147-跳跃游戏-ii)　·　[代码随想录](https://programmercarl.com/algo/greedy/0045-jump-game-ii.html)

- **最优解**　按可达层扩张边界　[Java](../algo-library/src/main/resources/lessons/jump2.algo) · [C++](../algo-library/src/main/resources/cpp/jump2.cpp) · [Python](../algo-library/src/main/resources/python/jump2.py)
  - 一跳可达的下标连续，扫描一层只需记录下一层最远边界，首次覆盖终点时所用层数最少。
- 逐点松弛最少跳数　[Java](../algo-library/src/main/resources/lessons/jump2-table.algo) · [C++](../algo-library/src/main/resources/cpp/jump2-table.cpp) · [Python](../algo-library/src/main/resources/python/jump2-table.py)

**CT 156 · 37 次**　[678 · 有效的括号字符串](https://leetcode.cn/problems/valid-parenthesis-string/)　·　中等　·　[题目与示例](QUESTIONS.md#156-有效的括号字符串)

- **最优解**　可行未匹配数区间　[Java](../algo-library/src/main/resources/lessons/wild-brackets-range.algo) · [C++](../algo-library/src/main/resources/cpp/wild-brackets-range.cpp) · [Python](../algo-library/src/main/resources/python/wild-brackets-range.py)
  - 维护读完当前前缀后，未匹配左括号数量的最小值与最大值。星号可以让数量减一、不变或加一，整个可行集合始终连续。从连续区间出发，左右括号平移区间，星号把两端各扩一格。
- 双栈保存括号和星号位置　[Java](../algo-library/src/main/resources/lessons/wild-brackets-indices.algo) · [C++](../algo-library/src/main/resources/cpp/wild-brackets-indices.cpp) · [Python](../algo-library/src/main/resources/python/wild-brackets-indices.py)

**CT 172 · 32 次**　[44 · 通配符匹配](https://leetcode.cn/problems/wildcard-matching/)　·　困难　·　[题目与示例](QUESTIONS.md#172-通配符匹配)

- **最优解**　保留最近星号的贪心回退　[Java](../algo-library/src/main/resources/lessons/glob-backtrack.algo) · [C++](../algo-library/src/main/resources/cpp/glob-backtrack.cpp) · [Python](../algo-library/src/main/resources/python/glob-backtrack.py)
  - 记录最近星号的回退法只需常量额外空间，普通输入可以跳过大量无关状态。长重复前缀会反复匹配，最坏时间与动态规划同阶。
- 滚动前缀动态规划　[Java](../algo-library/src/main/resources/lessons/glob-row.algo) · [C++](../algo-library/src/main/resources/cpp/glob-row.cpp) · [Python](../algo-library/src/main/resources/python/glob-row.py)

**CT 191 · 27 次**　[134 · 加油站](https://leetcode.cn/problems/gas-station/)　·　中等　·　[题目与示例](QUESTIONS.md#191-加油站)　·　[代码随想录](https://programmercarl.com/algo/greedy/0134-gas-station.html)

- **最优解**　油量亏空后重选起点　[Java](../algo-library/src/main/resources/lessons/gas-station.algo) · [C++](../algo-library/src/main/resources/cpp/gas-station.cpp) · [Python](../algo-library/src/main/resources/python/gas-station.py)
  - 一段路线的累计油量第一次为负时，中间各站也不可能作为起点，因此一次扫描就能排除整段。
- 逐站试走一圈　[Java](../algo-library/src/main/resources/lessons/gas-trial.algo) · [C++](../algo-library/src/main/resources/cpp/gas-trial.cpp) · [Python](../algo-library/src/main/resources/python/gas-trial.py)

**CT 202 · 24 次**　[12 · 整数转罗马数字](https://leetcode.cn/problems/integer-to-roman/)　·　中等　·　[题目与示例](QUESTIONS.md#202-整数转罗马数字)

- **最优解**　按面值从大到小扣减　[Java](../algo-library/src/main/resources/lessons/roman-greedy.algo) · [C++](../algo-library/src/main/resources/cpp/roman-greedy.cpp) · [Python](../algo-library/src/main/resources/python/roman-greedy.py)
  - 把六种减法组合视作独立面值，和七个基本符号一起从大到小排列。每次尽量取当前仍可用的最大面值。每一位上，9 和 4 分别优先选减法组合，5 至 8 使用五倍面值再补单位，1 至 3 直接重复单位，正好对应规范写法。
- 千百十个位查表　[Java](../algo-library/src/main/resources/lessons/roman-decimal.algo) · [C++](../algo-library/src/main/resources/cpp/roman-decimal.cpp) · [Python](../algo-library/src/main/resources/python/roman-decimal.py)

**CT 206 · 24 次**　[670 · 最大交换](https://leetcode.cn/problems/maximum-swap/)　·　中等　·　[题目与示例](QUESTIONS.md#206-最大交换)

- **最优解**　逆向维护最右最大位　[Java](../algo-library/src/main/resources/lessons/max-swap-suffix.algo) · [C++](../algo-library/src/main/resources/cpp/max-swap-suffix.cpp) · [Python](../algo-library/src/main/resources/python/max-swap-suffix.py)
  - 从右向左扫描，保留后缀最大的最右位置。当前位置较小时，记下一对可以交换的下标，后发现的更高位候选覆盖旧选择。更高位的一点提升一定胜过低位的所有变化。
- 记录十个数字的末次位置　[Java](../algo-library/src/main/resources/lessons/max-swap-last.algo) · [C++](../algo-library/src/main/resources/cpp/max-swap-last.cpp) · [Python](../algo-library/src/main/resources/python/max-swap-last.py)

**CT 212 · 23 次**　[343 · 整数拆分](https://leetcode.cn/problems/integer-break/)　·　中等　·　[题目与示例](QUESTIONS.md#212-整数拆分)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/0343-integer-break.html)

- **最优解**　优先取三并保留末段四　[Java](../algo-library/src/main/resources/lessons/break-threes.algo) · [C++](../algo-library/src/main/resources/cpp/break-threes.cpp) · [Python](../algo-library/src/main/resources/python/break-threes.py)
  - 大于四的数可以优先拆出 3。若除以 3 余 1，就少拿一个 3，把剩下的 4 保留为两个 2。最后快速计算 3 的幂。任一 x≥5 都满足 3(x−3)>x。
- 枚举首个拆分项　[Java](../algo-library/src/main/resources/lessons/break-best-split.algo) · [C++](../algo-library/src/main/resources/cpp/break-best-split.cpp) · [Python](../algo-library/src/main/resources/python/break-best-split.py)

**CT 218 · 22 次**　[763 · 划分字母区间](https://leetcode.cn/problems/partition-labels/)　·　中等　·　[题目与示例](QUESTIONS.md#218-划分字母区间)　·　[代码随想录](https://programmercarl.com/algo/greedy/0763-partition-labels.html)

- **最优解**　最远末次出现位置　[Java](../algo-library/src/main/resources/lessons/partition.algo) · [C++](../algo-library/src/main/resources/cpp/partition.cpp) · [Python](../algo-library/src/main/resources/python/partition.py)
  - 只有当前片段所有字符的末次出现位置都已扫过才能安全切割。在最早的合法位置切开可得到最多片段。
- 从片段起点逐次探测　[Java](../algo-library/src/main/resources/lessons/partition-intervals.algo) · [C++](../algo-library/src/main/resources/cpp/partition-intervals.cpp) · [Python](../algo-library/src/main/resources/python/partition-intervals.py)

**CT 231 · 20 次**　[1262 · 可被三整除的最大和](https://leetcode.cn/problems/greatest-sum-divisible-by-three/)　·　中等　·　[题目与示例](QUESTIONS.md#231-可被三整除的最大和)

- **最优解**　按余数维护最小删除代价　[Java](../algo-library/src/main/resources/lessons/sum-div3-remove.algo) · [C++](../algo-library/src/main/resources/cpp/sum-div3-remove.cpp) · [Python](../algo-library/src/main/resources/python/sum-div3-remove.py)
  - 把全部数字先选上，再删除尽可能少的总值来消除余数。若总和余 1，可以删一个余 1 的数或两个余 2 的数，余 2 时对称。最小删除集合不会含有和为 3 的倍数的非空子集，否则去掉那部分会更便宜。
- 按模三余数动态规划　[Java](../algo-library/src/main/resources/lessons/sum-div3-states.algo) · [C++](../algo-library/src/main/resources/cpp/sum-div3-states.cpp) · [Python](../algo-library/src/main/resources/python/sum-div3-states.py)

**CT 237 · 20 次**　[剑指 Offer 45 · LCR 164 · 把数组排成最小的数](https://leetcode.cn/problems/ba-shu-zu-pai-cheng-zui-xiao-de-shu-lcof/)　·　中等　·　[题目与示例](QUESTIONS.md#237-把数组排成最小的数)

- **最优解**　拼接比较器与归并排序　[Java](../algo-library/src/main/resources/lessons/min-concat-merge.algo) · [C++](../algo-library/src/main/resources/cpp/min-concat-merge.cpp) · [Python](../algo-library/src/main/resources/python/min-concat-merge.py)
  - 两个片段 a、b 的先后由 a+b 与 b+a 的字典序决定。使用这个比较规则稳定归并排序，最后按顺序连接全部片段。若相邻两项次序错误，交换只会把拼接串变小。
- 逐个插入最合适的位置　[Java](../algo-library/src/main/resources/lessons/min-concat-insert.algo) · [C++](../algo-library/src/main/resources/cpp/min-concat-insert.cpp) · [Python](../algo-library/src/main/resources/python/min-concat-insert.py)

**CT 305 · 13 次**　[628 · 三个数的最大乘积](https://leetcode.cn/problems/maximum-product-of-three-numbers/)　·　简单　·　[题目与示例](QUESTIONS.md#305-三个数的最大乘积)

- **最优解**　一次维护两小和三大　[Java](../algo-library/src/main/resources/lessons/triple-extrema.algo) · [C++](../algo-library/src/main/resources/cpp/triple-extrema.cpp) · [Python](../algo-library/src/main/resources/python/triple-extrema.py)
  - 维护最小的两个数和最大的三个数。最终比较最大三数相乘与最小两数配最大数两种候选。最大正乘积由三个非负数，或两个负数和一个正数组成。
- 排序取两端　[Java](../algo-library/src/main/resources/lessons/triple-sort.algo) · [C++](../algo-library/src/main/resources/cpp/triple-sort.cpp) · [Python](../algo-library/src/main/resources/python/triple-sort.py)

**CT 306 · 13 次**　[68 · 文本左右对齐](https://leetcode.cn/problems/text-justification/)　·　困难　·　[题目与示例](QUESTIONS.md#306-文本左右对齐)

- **最优解**　按商和余数直接分配　[Java](../algo-library/src/main/resources/lessons/justify-division.algo) · [C++](../algo-library/src/main/resources/cpp/justify-division.cpp) · [Python](../algo-library/src/main/resources/python/justify-division.py)
  - 先找出本行最多能放多少个完整单词，再用总空格数除以间隔数。每段拿商个空格，最左若干段各多拿一个。最少间隔条件决定唯一的行末位置。
- 在间隔间轮流补空格　[Java](../algo-library/src/main/resources/lessons/justify-rounds.algo) · [C++](../algo-library/src/main/resources/cpp/justify-rounds.cpp) · [Python](../algo-library/src/main/resources/python/justify-rounds.py)

**CT 312 · 13 次**　[334 · 递增的三元子序列](https://leetcode.cn/problems/increasing-triplet-subsequence/)　·　中等　·　[题目与示例](QUESTIONS.md#312-递增的三元子序列)

- **最优解**　维护两档最小尾值　[Java](../algo-library/src/main/resources/lessons/triplet-tails.algo) · [C++](../algo-library/src/main/resources/cpp/triplet-tails.cpp) · [Python](../algo-library/src/main/resources/python/triplet-tails.py)
  - 保存长度为一和二的递增子序列能达到的最小末尾。新数依次尝试降低它们，若比两者都大就扩展成三元组。第二档只在当前值大于某个已见首项时形成。
- 固定中项检查左右极值　[Java](../algo-library/src/main/resources/lessons/triplet-middle.algo) · [C++](../algo-library/src/main/resources/cpp/triplet-middle.cpp) · [Python](../algo-library/src/main/resources/python/triplet-middle.py)

**CT 359 · 10 次**　[767 · 重构字符串](https://leetcode.cn/problems/reorganize-string/)　·　中等　·　[题目与示例](QUESTIONS.md#359-重构字符串)

- **最优解**　先排最高频字符再隔位填充　[Java](../algo-library/src/main/resources/lessons/reorganize-parity.algo) · [C++](../algo-library/src/main/resources/cpp/reorganize-parity.cpp) · [Python](../algo-library/src/main/resources/python/reorganize-parity.py)
  - 找到出现次数最多的字符，先沿偶数下标排列它。再按字符逐组填入剩余偶数位，偶数位满后从下标一继续填奇数位。需要 k 个相同字母时至少需要 k−1 个别的字母作间隔。
- 暂存上一个字符的优先队列　[Java](../algo-library/src/main/resources/lessons/reorganize-held-heap.algo) · [C++](../algo-library/src/main/resources/cpp/reorganize-held-heap.cpp) · [Python](../algo-library/src/main/resources/python/reorganize-held-heap.py)

**CT 371 · 10 次**　[剑指 Offer 14- I · LCR 131 · 剪绳子](https://leetcode.cn/problems/jian-sheng-zi-lcof/)　·　中等　·　[题目与示例](QUESTIONS.md#371-剪绳子)

- **最优解**　优先取三并保留末段四　[Java](../algo-library/src/main/resources/lessons/ct371-break-threes.algo) · [C++](../algo-library/src/main/resources/cpp/ct371-break-threes.cpp) · [Python](../algo-library/src/main/resources/python/ct371-break-threes.py)
  - 长度至少为五的绳段总能剪出三并增大乘积，最后一段长四时改用两个二。只需要保存余长与已确定部分的乘积。
- 枚举首个拆分项　[Java](../algo-library/src/main/resources/lessons/ct371-break-best-split.algo) · [C++](../algo-library/src/main/resources/cpp/ct371-break-best-split.cpp) · [Python](../algo-library/src/main/resources/python/ct371-break-best-split.py)

**CT 392 · 8 次**　[781 · 森林中的兔子](https://leetcode.cn/problems/rabbits-in-forest/)　·　中等　·　[题目与示例](QUESTIONS.md#392-森林中的兔子)

- **最优解**　按回答补齐同色组　[Java](../algo-library/src/main/resources/lessons/rabbit-group-capacity.algo) · [C++](../algo-library/src/main/resources/cpp/rabbit-group-capacity.cpp) · [Python](../algo-library/src/main/resources/python/rabbit-group-capacity.py)
  - 回答 x 代表整组恰有 x+1 只。对每种回答维护最近一组还可以容纳多少只同样回答的兔子。剩余为零时创建一个新组并把整组人数加入答案。同色兔子的回答相同，且每组至多解释 x+1 次回答。
- 排序后整段向上取整　[Java](../algo-library/src/main/resources/lessons/rabbit-group-sorted.algo) · [C++](../algo-library/src/main/resources/cpp/rabbit-group-sorted.cpp) · [Python](../algo-library/src/main/resources/python/rabbit-group-sorted.py)

**CT 394 · 8 次**　[1013 · 将数组分成和相等的三个部分](https://leetcode.cn/problems/partition-array-into-three-parts-with-equal-sum/)　·　简单　·　[题目与示例](QUESTIONS.md#394-将数组分成和相等的三个部分)

- **最优解**　从左向右尽早切分　[Java](../algo-library/src/main/resources/lessons/three-equal-cuts.algo) · [C++](../algo-library/src/main/resources/cpp/three-equal-cuts.cpp) · [Python](../algo-library/src/main/resources/python/three-equal-cuts.py)
  - 总和必须是三的倍数。每当当前段的和第一次等于总和的三分之一，就结束这一段并清零计数。只要能在最后一个元素之前切出两段就成功。若存在可行的第一刀，选择更早的同和位置仅将一段和为零的元素移给第二段，不会破坏原来的第二刀。
- 两端寻找最短等和段　[Java](../algo-library/src/main/resources/lessons/three-equal-outside.algo) · [C++](../algo-library/src/main/resources/cpp/three-equal-outside.cpp) · [Python](../algo-library/src/main/resources/python/three-equal-outside.py)

**CT 433 · 6 次**　[621 · 任务调度器](https://leetcode.cn/problems/task-scheduler/)　·　中等　·　[题目与示例](QUESTIONS.md#433-任务调度器)

- **最优解**　最高频任务分隔框架　[Java](../algo-library/src/main/resources/lessons/schedule-task-blocks.algo) · [C++](../algo-library/src/main/resources/cpp/schedule-task-blocks.cpp) · [Python](../algo-library/src/main/resources/python/schedule-task-blocks.py)
  - 设最高出现次数为 f，有 c 类任务达到 f。前 f−1 轮每轮至少占 n+1 格，最后一轮至少有 c 个任务。用这个长度与任务总数取较大者。出现最多的任务限定了相邻轮的最小间距，末轮还要容纳每类最高频任务的最后一次出现。
- 最大剩余量与冷却队列　[Java](../algo-library/src/main/resources/lessons/schedule-task-cooling.algo) · [C++](../algo-library/src/main/resources/cpp/schedule-task-cooling.cpp) · [Python](../algo-library/src/main/resources/python/schedule-task-cooling.py)

**CT 445 · 6 次**　[870 · 优势洗牌](https://leetcode.cn/problems/advantage-shuffle/)　·　中等　·　[题目与示例](QUESTIONS.md#445-优势洗牌)

- **最优解**　从强到弱安排对手　[Java](../algo-library/src/main/resources/lessons/advantage-shuffle-ends.algo) · [C++](../algo-library/src/main/resources/cpp/advantage-shuffle-ends.cpp) · [Python](../algo-library/src/main/resources/python/advantage-shuffle-ends.py)
  - 把第一列从小到大排序，第二列记录原位置后从大到小排序。对于当前最大的对手，若我方最大值能赢就配它，否则把最小值交给这一位。若最大值也赢不了，当前这一分注定拿不到，交出最弱值可保留更强选项。
- 逐个寻找最小致胜值　[Java](../algo-library/src/main/resources/lessons/advantage-shuffle-successor.algo) · [C++](../algo-library/src/main/resources/cpp/advantage-shuffle-successor.cpp) · [Python](../algo-library/src/main/resources/python/advantage-shuffle-successor.py)

**CT 447 · 6 次**　[376 · 摆动序列](https://leetcode.cn/problems/wiggle-subsequence/)　·　中等　·　[题目与示例](QUESTIONS.md#447-摆动序列)　·　[代码随想录](https://programmercarl.com/algo/greedy/0376-wiggle-subsequence.html)

- **最优解**　保留每个非平坦转折点　[Java](../algo-library/src/main/resources/lessons/wiggle-turns.algo) · [C++](../algo-library/src/main/resources/cpp/wiggle-turns.cpp) · [Python](../algo-library/src/main/resources/python/wiggle-turns.py)
  - 初始保留一个端点。忽略相等相邻项，每次首次出现方向或在上升和下降之间切换时增加一项。同向延续时隐含地把最后一项换成更极端的数。一段连续上升或下降的部分至多能为摆动增加一个新端点。
- 上升与下降两个状态　[Java](../algo-library/src/main/resources/lessons/wiggle-up-down.algo) · [C++](../algo-library/src/main/resources/cpp/wiggle-up-down.cpp) · [Python](../algo-library/src/main/resources/python/wiggle-up-down.py)

**CT 450 · 6 次**　[915 · 分割数组](https://leetcode.cn/problems/partition-array-into-disjoint-intervals/)　·　中等　·　[题目与示例](QUESTIONS.md#450-分割数组)

- **最优解**　遇到冲突时扩展左段　[Java](../algo-library/src/main/resources/lessons/partition-disjoint-greedy.algo) · [C++](../algo-library/src/main/resources/cpp/partition-disjoint-greedy.cpp) · [Python](../algo-library/src/main/resources/python/partition-disjoint-greedy.py)
  - 最初只把第一个值放进左段。向右扫描时维护全部已读元素的最大值。若当前值比左段最大值小，它不能留在右段，必须把它和前面经过的所有值一并纳入左段。每次发生冲突，任何不超过冲突位置的旧切点都必然失败，因此向右扩展是必要的。
- 后缀最小值与前缀最大值　[Java](../algo-library/src/main/resources/lessons/partition-disjoint-suffix.algo) · [C++](../algo-library/src/main/resources/cpp/partition-disjoint-suffix.cpp) · [Python](../algo-library/src/main/resources/python/partition-disjoint-suffix.py)

**CT 452 · 6 次**　[剑指 Offer 63 · LCR 188 · 股票的最大利润](https://leetcode.cn/problems/gu-piao-de-zui-da-li-run-lcof/)　·　中等　·　[题目与示例](QUESTIONS.md#452-股票的最大利润)

- **最优解**　维护历史最低价　[Java](../algo-library/src/main/resources/lessons/ct452-stock-once.algo) · [C++](../algo-library/src/main/resources/cpp/ct452-stock-once.cpp) · [Python](../algo-library/src/main/resources/python/ct452-stock-once.py)
  - 股票的最大利润与买卖股票的最佳时机采用相同输入约定。每个卖出日只需知道此前最低价。向前扫描一遍即可找出最大差价，不需要保存逐日状态。
- 持股与卖出状态　[Java](../algo-library/src/main/resources/lessons/ct452-stock-once-dp.algo) · [C++](../algo-library/src/main/resources/cpp/ct452-stock-once-dp.cpp) · [Python](../algo-library/src/main/resources/python/ct452-stock-once-dp.py)
- 枚举买卖日期　[Java](../algo-library/src/main/resources/lessons/ct452-stock-once-enum.algo) · [C++](../algo-library/src/main/resources/cpp/ct452-stock-once-enum.cpp) · [Python](../algo-library/src/main/resources/python/ct452-stock-once-enum.py)

**CT 464 · 5 次**　[976 · 三角形的最大周长](https://leetcode.cn/problems/largest-perimeter-triangle/)　·　简单　·　[题目与示例](QUESTIONS.md#464-三角形的最大周长)

- **最优解**　排序后倒序检查相邻三边　[Java](../algo-library/src/main/resources/lessons/triangle-longest-triple.algo) · [C++](../algo-library/src/main/resources/cpp/triangle-longest-triple.cpp) · [Python](../algo-library/src/main/resources/python/triangle-longest-triple.py)
  - 从大到小枚举最长边，另外两条边直接取它之前紧邻的两个最大值。如果这三边可组成三角形，就立刻返回它们的周长。固定最长边时，选择剩余两条最大的边最容易通过三角不等式且周长最大。
- 枚举三条不同线段　[Java](../algo-library/src/main/resources/lessons/triangle-all-triples.algo) · [C++](../algo-library/src/main/resources/cpp/triangle-all-triples.cpp) · [Python](../algo-library/src/main/resources/python/triangle-all-triples.py)

**CT 467 · 5 次**　[738 · 单调递增的数字](https://leetcode.cn/problems/monotone-increasing-digits/)　·　中等　·　[题目与示例](QUESTIONS.md#467-单调递增的数字)　·　[代码随想录](https://programmercarl.com/algo/greedy/0738-monotone-increasing-digits.html)

- **最优解**　贪心叠加末尾全一的整数　[Java](../algo-library/src/main/resources/lessons/monotone-repunits.algo) · [C++](../algo-library/src/main/resources/cpp/monotone-repunits.cpp) · [Python](../algo-library/src/main/resources/python/monotone-repunits.py)
  - 把每个非递减数按数位高度分解为至多九个只由一组成的低位后缀之和。每轮选择当前剩余额度能容纳的最长全一数字，最多取九次。每轮加入一层后缀一，九层以内不会进位，结果各位必然不下降。
- 从低位回退并填九　[Java](../algo-library/src/main/resources/lessons/monotone-decrement.algo) · [C++](../algo-library/src/main/resources/cpp/monotone-decrement.cpp) · [Python](../algo-library/src/main/resources/python/monotone-decrement.py)

**CT 512 · 4 次**　[853 · 车队](https://leetcode.cn/problems/car-fleet/)　·　中等　·　[题目与示例](QUESTIONS.md#512-车队)

- **最优解**　从近到远维护最晚到达时刻　[Java](../algo-library/src/main/resources/lessons/ct512-scan.algo) · [C++](../algo-library/src/main/resources/cpp/ct512-scan.cpp) · [Python](../algo-library/src/main/resources/python/ct512-scan.py)
  - 位置互异，按离终点从近到远处理时，后车能否追上只取决于前一车队的到达时刻。排序后只需保留一个车队的代表下标，省去维护合并栈的开销。
- 从远到近用单调栈合并车队　[Java](../algo-library/src/main/resources/lessons/ct512-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct512-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct512-stack.py)

**CT 516 · 4 次**　[881 · 救生艇](https://leetcode.cn/problems/boats-to-save-people/)　·　中等　·　[题目与示例](QUESTIONS.md#516-救生艇)

- **最优解**　排序后从两端配对　[Java](../algo-library/src/main/resources/lessons/ct516-pair.algo) · [C++](../algo-library/src/main/resources/cpp/ct516-pair.cpp) · [Python](../algo-library/src/main/resources/python/ct516-pair.py)
  - 每艘船至多两人，最重者若能与最轻者同乘，就有一种最优安排会让两人配对。按重量排序后两端向内移动即可，无需为载重上限分配额外的计数表。
- 按体重计数并跳过空桶　[Java](../algo-library/src/main/resources/lessons/ct516-buckets.algo) · [C++](../algo-library/src/main/resources/cpp/ct516-buckets.cpp) · [Python](../algo-library/src/main/resources/python/ct516-buckets.py)

**CT 519 · 4 次**　[455 · 分发饼干](https://leetcode.cn/problems/assign-cookies/)　·　简单　·　[题目与示例](QUESTIONS.md#519-分发饼干)　·　[代码随想录](https://programmercarl.com/algo/greedy/0455-assign-cookies.html)

- **最优解**　升序双指针分发　[Java](../algo-library/src/main/resources/lessons/cookies.algo) · [C++](../algo-library/src/main/resources/cpp/cookies.cpp) · [Python](../algo-library/src/main/resources/python/cookies.py)
  - 按胃口和饼干大小分别排序，可以单向移过不可能再分配的饼干。给胃口最小的孩子留一块刚够的饼干，既保留后续选择，又避免每次从头找候选。
- 保留原顺序并挑选最小可行饼干　[Java](../algo-library/src/main/resources/lessons/ct519-choose.algo) · [C++](../algo-library/src/main/resources/cpp/ct519-choose.cpp) · [Python](../algo-library/src/main/resources/python/ct519-choose.py)

**CT 551 · 4 次**　[1024 · 视频拼接](https://leetcode.cn/problems/video-stitching/)　·　中等　·　[题目与示例](QUESTIONS.md#551-视频拼接)

- **最优解**　按起点记录最远延伸　[Java](../algo-library/src/main/resources/lessons/ct551-reach.algo) · [C++](../algo-library/src/main/resources/cpp/ct551-reach.cpp) · [Python](../algo-library/src/main/resources/python/ct551-reach.py)
  - 对每个起点只记录能到的最远终点。在已覆盖的时间内寻找最远延伸，每到旧边界才增加片段数。整数时间较短时，无需对所有片段排序。
- 枚举覆盖前缀的最后一段　[Java](../algo-library/src/main/resources/lessons/ct551-dp.algo) · [C++](../algo-library/src/main/resources/cpp/ct551-dp.cpp) · [Python](../algo-library/src/main/resources/python/ct551-dp.py)

**CT 555 · 4 次**　[807 · 保持城市天际线](https://leetcode.cn/problems/max-increase-to-keep-city-skyline/)　·　中等　·　[题目与示例](QUESTIONS.md#555-保持城市天际线)

- **最优解**　预存行列最大值　[Java](../algo-library/src/main/resources/lessons/ct555-maxima.algo) · [C++](../algo-library/src/main/resources/cpp/ct555-maxima.cpp) · [Python](../algo-library/src/main/resources/python/ct555-maxima.py)
  - 每栋楼的上界只由原来所在行和列的最高楼决定。预存行列最大值后，每栋楼只需一次比较即可定高，避免反复扫描整行与整列。
- 逐格十字扫描　[Java](../algo-library/src/main/resources/lessons/ct555-cross.algo) · [C++](../algo-library/src/main/resources/cpp/ct555-cross.cpp) · [Python](../algo-library/src/main/resources/python/ct555-cross.py)

**CT 558 · 4 次**　[968 · 监控二叉树](https://leetcode.cn/problems/binary-tree-cameras/)　·　困难　·　[题目与示例](QUESTIONS.md#558-监控二叉树)　·　[代码随想录](https://programmercarl.com/algo/greedy/0968-binary-tree-cameras.html)

- **最优解**　后序贪心补齐未覆盖孩子　[Java](../algo-library/src/main/resources/lessons/ct558-post.algo) · [C++](../algo-library/src/main/resources/cpp/ct558-post.cpp) · [Python](../algo-library/src/main/resources/python/ct558-post.py)
  - 从叶子向上检查是否存在未覆盖的孩子，有则在当前节点安装摄像头。只需维护三种状态，访问每个节点一次即可。
- 三种覆盖条件的树形动态规划　[Java](../algo-library/src/main/resources/lessons/ct558-cost.algo) · [C++](../algo-library/src/main/resources/cpp/ct558-cost.cpp) · [Python](../algo-library/src/main/resources/python/ct558-cost.py)

**CT 579 · 3 次**　[984 · 不含 AAA 或 BBB 的字符串](https://leetcode.cn/problems/string-without-aaa-or-bbb/)　·　中等　·　[题目与示例](QUESTIONS.md#579-不含-aaa-或-bbb-的字符串)

- **最优解**　比较余量并避开三连　[Java](../algo-library/src/main/resources/lessons/ct579-greedy.algo) · [C++](../algo-library/src/main/resources/cpp/ct579-greedy.cpp) · [Python](../algo-library/src/main/resources/python/ct579-greedy.py)
  - 每次优先消耗剩余较多的字符。若末尾已有两个相同字符则改放另一种，以免形成三连。只需记录剩余数量和已生成的末尾，就能在线性时间完成。
- 按数量差拼接长短块　[Java](../algo-library/src/main/resources/lessons/ct579-blocks.algo) · [C++](../algo-library/src/main/resources/cpp/ct579-blocks.cpp) · [Python](../algo-library/src/main/resources/python/ct579-blocks.py)

**CT 633 · 3 次**　[1642 · 可以到达的最远建筑](https://leetcode.cn/problems/furthest-building-you-can-reach/)　·　中等　·　[题目与示例](QUESTIONS.md#633-可以到达的最远建筑)

- **最优解**　最小堆分配梯子　[Java](../algo-library/src/main/resources/lessons/ct633-heap.algo) · [C++](../algo-library/src/main/resources/cpp/ct633-heap.cpp) · [Python](../algo-library/src/main/resources/python/ct633-heap.py)
  - 用最小堆保留适合使用梯子的最大高度差，较小的高度差改用砖块。每次向前一步只需处理新出现的爬升，不必重新规划整段路程。
- 按梯子数动态规划　[Java](../algo-library/src/main/resources/lessons/ct633-budget.algo) · [C++](../algo-library/src/main/resources/cpp/ct633-budget.cpp) · [Python](../algo-library/src/main/resources/python/ct633-budget.py)

**CT 643 · 3 次**　[406 · 根据身高重建队列](https://leetcode.cn/problems/queue-reconstruction-by-height/)　·　中等　·　[题目与示例](QUESTIONS.md#643-根据身高重建队列)　·　[代码随想录](https://programmercarl.com/algo/greedy/0406-queue-reconstruction-by-height.html)

- **最优解**　高个先插入　[Java](../algo-library/src/main/resources/lessons/ct643-insert.algo) · [C++](../algo-library/src/main/resources/cpp/ct643-insert.cpp) · [Python](../algo-library/src/main/resources/python/ct643-insert.py)
  - 先安排身高较高的人，同身高按人数升序插入。已入队的人都不矮于当前人，所以题目给定的计数恰好就是插入位置。
- 矮个先选空位　[Java](../algo-library/src/main/resources/lessons/ct643-vacancy.algo) · [C++](../algo-library/src/main/resources/cpp/ct643-vacancy.cpp) · [Python](../algo-library/src/main/resources/python/ct643-vacancy.py)

**CT 658 · 3 次**　[1363 · 形成三的最大倍数](https://leetcode.cn/problems/largest-multiple-of-three/)　·　困难　·　[题目与示例](QUESTIONS.md#658-形成三的最大倍数)

- **最优解**　按余数删除最小的数字　[Java](../algo-library/src/main/resources/lessons/ct658-greedy.algo) · [C++](../algo-library/src/main/resources/cpp/ct658-greedy.cpp) · [Python](../algo-library/src/main/resources/python/ct658-greedy.py)
  - 数字和决定能否被三整除。优先删除最少数量的数字来修正余数，在删除数量相同的情况下去掉最小的可用数字，最后降序排列剩余项。
- 按余数保留最优降序串　[Java](../algo-library/src/main/resources/lessons/ct658-remainder.algo) · [C++](../algo-library/src/main/resources/cpp/ct658-remainder.cpp) · [Python](../algo-library/src/main/resources/python/ct658-remainder.py)

**CT 680 · 2 次**　[1330 · 翻转子数组得到最大的数组值](https://leetcode.cn/problems/reverse-subarray-to-maximize-array-value/)　·　困难　·　[题目与示例](QUESTIONS.md#680-翻转子数组得到最大的数组值)

- **最优解**　用相邻边区间的极值求增益　[Java](../algo-library/src/main/resources/lessons/ct680-gain.algo) · [C++](../algo-library/src/main/resources/cpp/ct680-gain.cpp) · [Python](../algo-library/src/main/resources/python/ct680-gain.py)
  - 翻转不会改变区间内部相邻差的总和。贴边时只需比较一条边，内部翻转的最大增益取决于两条边所跨数值区间的最大间隔，只需维护两个极值。
- 枚举翻转端点并更新相邻差　[Java](../algo-library/src/main/resources/lessons/ct680-edges.algo) · [C++](../algo-library/src/main/resources/cpp/ct680-edges.cpp) · [Python](../algo-library/src/main/resources/python/ct680-edges.py)

**CT 704 · 2 次**　[910 · 最小差值 II](https://leetcode.cn/problems/smallest-range-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#704-最小差值-ii)

- **最优解**　排序后枚举加减分界　[Java](../algo-library/src/main/resources/lessons/ct704-split.algo) · [C++](../algo-library/src/main/resources/cpp/ct704-split.cpp) · [Python](../algo-library/src/main/resources/python/ct704-split.py)
  - 排序后若较小的数减 k 而较大的数加 k，交换这两个选择不会扩大值域。因此只需枚举一个分界，左半段统一加 k，右半段统一减 k。
- 逐个枚举加减决策　[Java](../algo-library/src/main/resources/lessons/ct704-masks.algo) · [C++](../algo-library/src/main/resources/cpp/ct704-masks.cpp) · [Python](../algo-library/src/main/resources/python/ct704-masks.py)

**CT 707 · 2 次**　[397 · 整数替换](https://leetcode.cn/problems/integer-replacement/)　·　中等　·　[题目与示例](QUESTIONS.md#707-整数替换)

- **最优解**　按最低两位选择加减　[Java](../algo-library/src/main/resources/lessons/ct707-bits.algo) · [C++](../algo-library/src/main/resources/cpp/ct707-bits.cpp) · [Python](../algo-library/src/main/resources/python/ct707-bits.py)
  - 偶数只能折半。大于三的奇数可在加减一后得到四的倍数，让下一次折半仍是偶数。三个单位是需要单独处理的边界，直接减一更快。
- 按二进制前缀维护相邻代价　[Java](../algo-library/src/main/resources/lessons/ct707-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct707-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct707-prefix.py)

**CT 709 · 2 次**　[769 · 最多能完成排序的块](https://leetcode.cn/problems/max-chunks-to-make-sorted/)　·　中等　·　[题目与示例](QUESTIONS.md#709-最多能完成排序的块)

- **最优解**　前缀最大值　[Java](../algo-library/src/main/resources/lessons/ct709-max.algo) · [C++](../algo-library/src/main/resources/cpp/ct709-max.cpp) · [Python](../algo-library/src/main/resources/python/ct709-max.py)
  - 排列没有重复元素，前缀最大值等于末下标就证明前缀恰好拥有所需的全部小值。遇到这样的边界立即切开即可得到最多块数。
- 单调栈合并块　[Java](../algo-library/src/main/resources/lessons/ct709-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct709-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct709-stack.py)

**CT 728 · 2 次**　[1488 · 避免洪水泛滥](https://leetcode.cn/problems/avoid-flood-in-the-city/)　·　中等　·　[题目与示例](QUESTIONS.md#728-避免洪水泛滥)

- **最优解**　截止日最小堆　[Java](../algo-library/src/main/resources/lessons/ct728-urgent.algo) · [C++](../algo-library/src/main/resources/cpp/ct728-urgent.cpp) · [Python](../algo-library/src/main/resources/python/ct728-urgent.py)
  - 把下一次降雨看成排水的截止时间。提前算出每次雨后的下一场同湖降雨，用最小堆优先处理期限最近的湖，可以避免紧急任务被拖到过期。
- 回填最早晴天　[Java](../algo-library/src/main/resources/lessons/ct728-reserve.algo) · [C++](../algo-library/src/main/resources/cpp/ct728-reserve.cpp) · [Python](../algo-library/src/main/resources/python/ct728-reserve.py)

**CT 740 · 2 次**　[1400 · 构造 K 个回文字符串](https://leetcode.cn/problems/construct-k-palindrome-strings/)　·　中等　·　[题目与示例](QUESTIONS.md#740-构造-k-个回文字符串)

- **最优解**　计算必须保留的中心数　[Java](../algo-library/src/main/resources/lessons/ct740-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/ct740-pairs.cpp) · [Python](../algo-library/src/main/resources/python/ct740-pairs.py)
  - 每个出现奇数次的字符至少占用一个回文中心。若奇数种类不多于 k，且字符总数够分成 k 份，就能通过拆开成对字符补足所需的非空回文。
- 翻转奇偶位并消除中心　[Java](../algo-library/src/main/resources/lessons/ct740-mask.algo) · [C++](../algo-library/src/main/resources/cpp/ct740-mask.cpp) · [Python](../algo-library/src/main/resources/python/ct740-mask.py)

**CT 751 · 2 次**　[945 · 使数组唯一的最小增量](https://leetcode.cn/problems/minimum-increment-to-make-array-unique/)　·　中等　·　[题目与示例](QUESTIONS.md#751-使数组唯一的最小增量)

- **最优解**　排序后占用最早可用整数　[Java](../algo-library/src/main/resources/lessons/ct751-sort.algo) · [C++](../algo-library/src/main/resources/cpp/ct751-sort.cpp) · [Python](../algo-library/src/main/resources/python/ct751-sort.py)
  - 先按数值排序，每一项只能保持或增大。把它安排在不小于原值且严格超过前一项的最早位置，就能让每个前缀都达到最小可能的占用值。
- 按值累计并转移多余频次　[Java](../algo-library/src/main/resources/lessons/ct751-carry.algo) · [C++](../algo-library/src/main/resources/cpp/ct751-carry.cpp) · [Python](../algo-library/src/main/resources/python/ct751-carry.py)

**CT 761 · 2 次**　[1090 · 受标签影响的最大值](https://leetcode.cn/problems/largest-values-from-labels/)　·　中等　·　[题目与示例](QUESTIONS.md#761-受标签影响的最大值)

- **最优解**　价值降序与标签计数　[Java](../algo-library/src/main/resources/lessons/ct761-greedy.algo) · [C++](../algo-library/src/main/resources/cpp/ct761-greedy.cpp) · [Python](../algo-library/src/main/resources/python/ct761-greedy.py)
  - 同一标签内，较小价值的物品总可以被该标签下未选择的更大物品替代。按价值降序检查，标签名额已满就跳过，直到总名额也用完。
- 按下标集合验证两重配额　[Java](../algo-library/src/main/resources/lessons/ct761-subset.algo) · [C++](../algo-library/src/main/resources/cpp/ct761-subset.cpp) · [Python](../algo-library/src/main/resources/python/ct761-subset.py)

**CT 775 · 2 次**　[420 · 强密码检验器](https://leetcode.cn/problems/strong-password-checker/)　·　困难　·　[题目与示例](QUESTIONS.md#775-强密码检验器)

- **最优解**　按连续段余数分配删除　[Java](../algo-library/src/main/resources/lessons/ct775-greedy.algo) · [C++](../algo-library/src/main/resources/cpp/ct775-greedy.cpp) · [Python](../algo-library/src/main/resources/python/ct775-greedy.py)
  - 超出二十的字符必须删除。重复段长度除以三的余数决定少做一次替换最少需要几次删除。先把删除投给代价最低的段，再用替换同时打断三连并补充字符类别。
- 动态规划分配重复段的删除预算　[Java](../algo-library/src/main/resources/lessons/ct775-budget.algo) · [C++](../algo-library/src/main/resources/cpp/ct775-budget.cpp) · [Python](../algo-library/src/main/resources/python/ct775-budget.py)

**CT 786 · 2 次**　[991 · 坏了的计算器](https://leetcode.cn/problems/broken-calculator/)　·　中等　·　[题目与示例](QUESTIONS.md#786-坏了的计算器)

- **最优解**　从目标逆推　[Java](../algo-library/src/main/resources/lessons/ct786-back.algo) · [C++](../algo-library/src/main/resources/cpp/ct786-back.cpp) · [Python](../algo-library/src/main/resources/python/ct786-back.py)
  - 逆向从目标出发，奇数只能加一，偶数直接减半不会比先加再减半更差。每两次操作至少缩小一半左右，无需枚举大量计算器状态。
- 倍增后按权值拆分差额　[Java](../algo-library/src/main/resources/lessons/ct786-coin.algo) · [C++](../algo-library/src/main/resources/cpp/ct786-coin.cpp) · [Python](../algo-library/src/main/resources/python/ct786-coin.py)

**CT 830 · 2 次**　[665 · 非递减数列](https://leetcode.cn/problems/non-decreasing-array/)　·　简单　·　[题目与示例](QUESTIONS.md#830-非递减数列)

- **最优解**　优先降低左项　[Java](../algo-library/src/main/resources/lessons/ct830-greedy.algo) · [C++](../algo-library/src/main/resources/cpp/ct830-greedy.cpp) · [Python](../algo-library/src/main/resources/python/ct830-greedy.py)
  - 第一个逆序必须改动相邻两项中的一项。若前面的数允许，降低左值对后续限制最弱。否则只能抬高右值，任何后续冲突都说明一次修改不够。
- 枚举可替换位置　[Java](../algo-library/src/main/resources/lessons/ct830-skip.algo) · [C++](../algo-library/src/main/resources/cpp/ct830-skip.cpp) · [Python](../algo-library/src/main/resources/python/ct830-skip.py)

**CT 836 · 2 次**　[871 · 最低加油次数](https://leetcode.cn/problems/minimum-number-of-refueling-stops/)　·　困难　·　[题目与示例](QUESTIONS.md#836-最低加油次数)

- **最优解**　最大堆延迟决策　[Java](../algo-library/src/main/resources/lessons/ct836-heap.algo) · [C++](../algo-library/src/main/resources/cpp/ct836-heap.cpp) · [Python](../algo-library/src/main/resources/python/ct836-heap.py)
  - 只有当前续航不足才需要多停一次。在已经能经过的油站中，回选储油最多的一站能把下一次可达位置推得最远。用最大堆按需取出最佳候选。
- 按停车次数递推最远距离　[Java](../algo-library/src/main/resources/lessons/ct836-reach.algo) · [C++](../algo-library/src/main/resources/cpp/ct836-reach.cpp) · [Python](../algo-library/src/main/resources/python/ct836-reach.py)

**CT 861 · 1 次**　[561 · 数组拆分 I](https://leetcode.cn/problems/array-partition/)　·　简单　·　[题目与示例](QUESTIONS.md#861-数组拆分-i)

- **最优解**　排序后相邻配对　[Java](../algo-library/src/main/resources/lessons/ct861-sort.algo) · [C++](../algo-library/src/main/resources/cpp/ct861-sort.cpp) · [Python](../algo-library/src/main/resources/python/ct861-sort.py)
  - 升序后让相邻两项配对，较小项正好在偶数下标。相邻配对不会浪费更大的数字，排序后一次跳步求和即可。
- 按频次整批配对　[Java](../algo-library/src/main/resources/lessons/ct861-counts.algo) · [C++](../algo-library/src/main/resources/cpp/ct861-counts.cpp) · [Python](../algo-library/src/main/resources/python/ct861-counts.py)

**CT 865 · 1 次**　[1526 · 形成目标数组的子数组最少增加次数](https://leetcode.cn/problems/minimum-number-of-increments-on-subarrays-to-form-a-target-array/)　·　困难　·　[题目与示例](QUESTIONS.md#865-形成目标数组的子数组最少增加次数)

- **最优解**　累计必须新开的区间数　[Java](../algo-library/src/main/resources/lessons/ct865-rise.algo) · [C++](../algo-library/src/main/resources/cpp/ct865-rise.cpp) · [Python](../algo-library/src/main/resources/python/ct865-rise.py)
  - 从左到右，每个位置需要的增量可以尽量延续前一位置的操作，只有高度增加时才必须新开区间。累加所有正的相邻差就能达到最优。
- 按区间最低层拆分任务　[Java](../algo-library/src/main/resources/lessons/ct865-divide.algo) · [C++](../algo-library/src/main/resources/cpp/ct865-divide.cpp) · [Python](../algo-library/src/main/resources/python/ct865-divide.py)

**CT 866 · 1 次**　[624 · 数组列表中的最大距离](https://leetcode.cn/problems/maximum-distance-in-arrays/)　·　简单　·　[题目与示例](QUESTIONS.md#866-数组列表中的最大距离)

- **最优解**　单次扫描历史极值　[Java](../algo-library/src/main/resources/lessons/ct866-scan.algo) · [C++](../algo-library/src/main/resources/cpp/ct866-scan.cpp) · [Python](../algo-library/src/main/resources/python/ct866-scan.py)
  - 每个有序数组只需读取首尾。先让当前数组与历史最小、最大值配对，再把自己的两端并入历史，可以确保选出的两个数来自不同数组。
- 逐对比较跨数组端点　[Java](../algo-library/src/main/resources/lessons/ct866-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/ct866-pairs.cpp) · [Python](../algo-library/src/main/resources/python/ct866-pairs.py)

**CT 872 · 1 次**　[1561 · 你可以获得的最大硬币数目](https://leetcode.cn/problems/maximum-number-of-coins-you-can-get/)　·　中等　·　[题目与示例](QUESTIONS.md#872-你可以获得的最大硬币数目)

- **最优解**　跳过小堆后隔项取值　[Java](../algo-library/src/main/resources/lessons/ct872-sort.algo) · [C++](../algo-library/src/main/resources/cpp/ct872-sort.cpp) · [Python](../algo-library/src/main/resources/python/ct872-sort.py)
  - 每次得分都需要另一堆至少同样多的硬币。因此在最大部分两两配对，较小者给自己，每次再搭配一堆当前最少的硬币给第三人。
- 按面值降序分组　[Java](../algo-library/src/main/resources/lessons/ct872-buckets.algo) · [C++](../algo-library/src/main/resources/cpp/ct872-buckets.cpp) · [Python](../algo-library/src/main/resources/python/ct872-buckets.py)

**CT 906 · 1 次**　[630 · 课程表 III](https://leetcode.cn/problems/course-schedule-iii/)　·　困难　·　[题目与示例](QUESTIONS.md#906-课程表-iii)

- **最优解**　截止日排序与最大堆替换　[Java](../algo-library/src/main/resources/lessons/ct906-heap.algo) · [C++](../algo-library/src/main/resources/cpp/ct906-heap.cpp) · [Python](../algo-library/src/main/resources/python/ct906-heap.py)
  - 按最晚结束日排序，出现超期时撤掉当前所选课程中耗时最长的一门。这样可以恢复可行性，并给后面课程留下尽可能多的时间。
- 按选课数记录最早完成时间　[Java](../algo-library/src/main/resources/lessons/ct906-dp.algo) · [C++](../algo-library/src/main/resources/cpp/ct906-dp.cpp) · [Python](../algo-library/src/main/resources/python/ct906-dp.py)

**CT 930 · 1 次**　[1648 · 销售价值减少的颜色球](https://leetcode.cn/problems/sell-diminishing-valued-colored-balls/)　·　中等　·　[题目与示例](QUESTIONS.md#930-销售价值减少的颜色球)

- **最优解**　降序合并库存层　[Java](../algo-library/src/main/resources/lessons/ct930-levels.algo) · [C++](../algo-library/src/main/resources/cpp/ct930-levels.cpp) · [Python](../algo-library/src/main/resources/python/ct930-levels.py)
  - 每种颜色的出售价格是从当前库存降到一的连续序列。按库存降序分层处理，把相同高价的一批球用等差数列求和，最后一层不足时再按余数补齐。
- 二分成交价格下界　[Java](../algo-library/src/main/resources/lessons/ct930-price.algo) · [C++](../algo-library/src/main/resources/cpp/ct930-price.cpp) · [Python](../algo-library/src/main/resources/python/ct930-price.py)

**CT 947 · 1 次**　[995 · K 连续位的最小翻转次数](https://leetcode.cn/problems/minimum-number-of-k-consecutive-bit-flips/)　·　困难　·　[题目与示例](QUESTIONS.md#947-k-连续位的最小翻转次数)

- **最优解**　从左向右贪心与到期标记　[Java](../algo-library/src/main/resources/lessons/ct947-expire.algo) · [C++](../algo-library/src/main/resources/cpp/ct947-expire.cpp) · [Python](../algo-library/src/main/resources/python/ct947-expire.py)
  - 处理到某位时，更早的位置都已确定，之后只有从该位开始的窗口还能改变它。用差分记录翻转何时失效，维护当前覆盖次数的奇偶性即可线性完成。
- 二进制布局最短路　[Java](../algo-library/src/main/resources/lessons/ct947-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/ct947-bfs.cpp) · [Python](../algo-library/src/main/resources/python/ct947-bfs.py)

**CT 976 · 1 次**　[1029 · 两地调度](https://leetcode.cn/problems/two-city-scheduling/)　·　简单　·　[题目与示例](QUESTIONS.md#976-两地调度)

- **最优解**　按改派差价选择　[Java](../algo-library/src/main/resources/lessons/ct976-delta.algo) · [C++](../algo-library/src/main/resources/cpp/ct976-delta.cpp) · [Python](../algo-library/src/main/resources/python/ct976-delta.py)
  - 把每个人都先送往乙地，用甲地费用减去乙地费用表示改派的净变化，按变化从小到大选恰好一半人即可。
- 按甲地名额递推　[Java](../algo-library/src/main/resources/lessons/ct976-quota.algo) · [C++](../algo-library/src/main/resources/cpp/ct976-quota.cpp) · [Python](../algo-library/src/main/resources/python/ct976-quota.py)

**CT 984 · 1 次**　[1005 · K 次取反后最大化的数组和](https://leetcode.cn/problems/maximize-sum-of-array-after-k-negations/)　·　简单　·　[题目与示例](QUESTIONS.md#984-k-次取反后最大化的数组和)　·　[代码随想录](https://programmercarl.com/algo/greedy/1005-maximize-sum-of-array-after-k-negations.html)

- **最优解**　按负数收益与剩余奇偶性贪心　[Java](../algo-library/src/main/resources/lessons/ct984-sort.algo) · [C++](../algo-library/src/main/resources/cpp/ct984-sort.cpp) · [Python](../algo-library/src/main/resources/python/ct984-sort.py)
  - 每次翻转负数能增加它绝对值的两倍，先翻最小的负数收益最大。负数耗尽后成对操作可相互抵消，若仍有奇数次就只需承担一次最小损失。
- 最小堆逐次取反　[Java](../algo-library/src/main/resources/lessons/ct984-heap.algo) · [C++](../algo-library/src/main/resources/cpp/ct984-heap.cpp) · [Python](../algo-library/src/main/resources/python/ct984-heap.py)

**CT 990 · 1 次**　[757 · 设置交集大小至少为2](https://leetcode.cn/problems/set-intersection-size-at-least-two/)　·　困难　·　[题目与示例](QUESTIONS.md#990-设置交集大小至少为2)

- **最优解**　按右端点贪心补点　[Java](../algo-library/src/main/resources/lessons/ct990-right.algo) · [C++](../algo-library/src/main/resources/cpp/ct990-right.cpp) · [Python](../algo-library/src/main/resources/python/ct990-right.py)
  - 按右端点从小到大处理。缺几个点就尽量靠右补几个点，让后续区间尽可能复用。只记录已选的最大两个数就能判断缺口。
- 前缀计数差分约束　[Java](../algo-library/src/main/resources/lessons/ct990-bounds.algo) · [C++](../algo-library/src/main/resources/cpp/ct990-bounds.cpp) · [Python](../algo-library/src/main/resources/python/ct990-bounds.py)

**CT 1006 · 1 次**　[860 · 柠檬水找零](https://leetcode.cn/problems/lemonade-change/)　·　简单　·　[题目与示例](QUESTIONS.md#1006-柠檬水找零)　·　[代码随想录](https://programmercarl.com/algo/greedy/0860-lemonade-change.html)

- **最优解**　优先消耗十元钞票　[Java](../algo-library/src/main/resources/lessons/ct1006-cash.algo) · [C++](../algo-library/src/main/resources/cpp/ct1006-cash.cpp) · [Python](../algo-library/src/main/resources/python/ct1006-cash.py)
  - 十元只能用于给二十元找零，五元还要服务付十元的顾客。两种找法都可以时优先花掉一张十元和一张五元，保留灵活性。
- 逐客维护可达零钱状态　[Java](../algo-library/src/main/resources/lessons/ct1006-wallet.algo) · [C++](../algo-library/src/main/resources/cpp/ct1006-wallet.cpp) · [Python](../algo-library/src/main/resources/python/ct1006-wallet.py)

**CT 1013 · 1 次**　[659 · 分割数组为连续子序列](https://leetcode.cn/problems/split-array-into-consecutive-subsequences/)　·　中等　·　[题目与示例](QUESTIONS.md#1013-分割数组为连续子序列)

- **最优解**　剩余频次与尾部需求　[Java](../algo-library/src/main/resources/lessons/ct1013-need.algo) · [C++](../algo-library/src/main/resources/cpp/ct1013-need.cpp) · [Python](../algo-library/src/main/resources/python/ct1013-need.py)
  - 按顺序处理还没用过的最小数字。能续接已有链时就优先续接，否则必须立刻为新链预留后面两个数，这样每条新链一开始就达到最短长度。
- 按连续段维护短链数量　[Java](../algo-library/src/main/resources/lessons/ct1013-runs.algo) · [C++](../algo-library/src/main/resources/cpp/ct1013-runs.cpp) · [Python](../algo-library/src/main/resources/python/ct1013-runs.py)

**CT 1037 · 1 次**　[843 · 猜猜这个单词](https://leetcode.cn/problems/guess-the-word/)　·　困难　·　[题目与示例](QUESTIONS.md#1037-猜猜这个单词)

- **最优解**　最小化最大反馈组　[Java](../algo-library/src/main/resources/lessons/ct1037-minimax.algo) · [C++](../algo-library/src/main/resources/cpp/ct1037-minimax.cpp) · [Python](../algo-library/src/main/resources/python/ct1037-minimax.py)
  - 每次反馈都会把其余候选分成若干组。优先试探最大组最小的候选，可控制当轮最坏情况下还要区分的可能性数量。
- 位置频次评分　[Java](../algo-library/src/main/resources/lessons/ct1037-frequency.algo) · [C++](../algo-library/src/main/resources/cpp/ct1037-frequency.cpp) · [Python](../algo-library/src/main/resources/python/ct1037-frequency.py)

**CT 1044 · 1 次**　[1058 · 最小化舍入误差以满足目标](https://leetcode.cn/problems/minimize-rounding-error-to-meet-target/)　·　中等　·　[题目与示例](QUESTIONS.md#1044-最小化舍入误差以满足目标)

- **最优解**　按小数部分选择上取整　[Java](../algo-library/src/main/resources/lessons/ct1044-greedy.algo) · [C++](../algo-library/src/main/resources/cpp/ct1044-greedy.cpp) · [Python](../algo-library/src/main/resources/python/ct1044-greedy.py)
  - 将价格以千分之一为单位精确计算。全部向下取整后，目标差额决定必须向上取整的个数。小数部分越大，改向上取整越划算。
- 按进位次数递推最小误差　[Java](../algo-library/src/main/resources/lessons/ct1044-dp.algo) · [C++](../algo-library/src/main/resources/cpp/ct1044-dp.cpp) · [Python](../algo-library/src/main/resources/python/ct1044-dp.py)

**CT 1046 · 1 次**　[954 · 二倍数对数组](https://leetcode.cn/problems/array-of-doubled-pairs/)　·　中等　·　[题目与示例](QUESTIONS.md#1046-二倍数对数组)

- **最优解**　绝对值递增匹配双倍　[Java](../algo-library/src/main/resources/lessons/ct1046-small.algo) · [C++](../algo-library/src/main/resources/cpp/ct1046-small.cpp) · [Python](../algo-library/src/main/resources/python/ct1046-small.py)
  - 绝对值最小的剩余非零数不可能再作其他数的两倍。先为它匹配双倍值，负数也能按同一规则处理。
- 大数优先寻找半值　[Java](../algo-library/src/main/resources/lessons/ct1046-large.algo) · [C++](../algo-library/src/main/resources/cpp/ct1046-large.cpp) · [Python](../algo-library/src/main/resources/python/ct1046-large.py)

**CT 1047 · 1 次**　[955 · 删列造序 II](https://leetcode.cn/problems/delete-columns-to-make-sorted-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#1047-删列造序-ii)

- **最优解**　跟踪相邻行判定状态　[Java](../algo-library/src/main/resources/lessons/ct1047-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/ct1047-pairs.cpp) · [Python](../algo-library/src/main/resources/python/ct1047-pairs.py)
  - 从左到右考虑每一列。若已有前缀相同的相邻两行在本列逆序，必须删除本列，否则保留它，并标记已经分出大小的相邻行。
- 枚举保留列集合　[Java](../algo-library/src/main/resources/lessons/ct1047-mask.algo) · [C++](../algo-library/src/main/resources/cpp/ct1047-mask.cpp) · [Python](../algo-library/src/main/resources/python/ct1047-mask.py)

**CT 1060 · 1 次**　[605 · 种花问题](https://leetcode.cn/problems/can-place-flowers/)　·　简单　·　[题目与示例](QUESTIONS.md#1060-种花问题)

- **最优解**　最左可种位置优先　[Java](../algo-library/src/main/resources/lessons/ct1060-plant.algo) · [C++](../algo-library/src/main/resources/cpp/ct1060-plant.cpp) · [Python](../algo-library/src/main/resources/python/ct1060-plant.py)
  - 从左到右尽早放入新花，至多占用右侧紧邻一个位置。将任意方案的首朵新花前移到最早合法处，不会减少剩余可用位置。
- 分段计算容量　[Java](../algo-library/src/main/resources/lessons/ct1060-gaps.algo) · [C++](../algo-library/src/main/resources/cpp/ct1060-gaps.cpp) · [Python](../algo-library/src/main/resources/python/ct1060-gaps.py)

**CT 1072 · 1 次**　[1665 · 完成所有任务的最少初始能量](https://leetcode.cn/problems/minimum-initial-energy-to-finish-tasks/)　·　困难　·　[题目与示例](QUESTIONS.md#1072-完成所有任务的最少初始能量)

- **最优解**　按门槛与消耗差排序　[Java](../algo-library/src/main/resources/lessons/ct1072-reserve.algo) · [C++](../algo-library/src/main/resources/cpp/ct1072-reserve.cpp) · [Python](../algo-library/src/main/resources/python/ct1072-reserve.py)
  - 把门槛减去消耗看成任务完成后仍要求留存的能量。按该差值从大到小安排任务能减少对初始能量的需求，再沿顺序逐项计算下限。
- 枚举首项的子集递推　[Java](../algo-library/src/main/resources/lessons/ct1072-subset.algo) · [C++](../algo-library/src/main/resources/cpp/ct1072-subset.cpp) · [Python](../algo-library/src/main/resources/python/ct1072-subset.py)

**CT 1089 · 1 次**　[1647 · 字符频次唯一的最小删除次数](https://leetcode.cn/problems/minimum-deletions-to-make-character-frequencies-unique/)　·　中等　·　[题目与示例](QUESTIONS.md#1089-字符频次唯一的最小删除次数)

- **最优解**　按频次降序安排上限　[Java](../algo-library/src/main/resources/lessons/ct1089-sort.algo) · [C++](../algo-library/src/main/resources/cpp/ct1089-sort.cpp) · [Python](../algo-library/src/main/resources/python/ct1089-sort.py)
  - 把字符出现次数从大到小处理，每次尽可能多地保留当前字符，同时让正频次严格小于之前保留的频次。频次降为零表示整种字符已经删去。
- 频次桶冲突下移　[Java](../algo-library/src/main/resources/lessons/ct1089-bucket.algo) · [C++](../algo-library/src/main/resources/cpp/ct1089-bucket.cpp) · [Python](../algo-library/src/main/resources/python/ct1089-bucket.py)

**CT 1107 · 1 次**　[1247 · 交换字符使得字符串相同](https://leetcode.cn/problems/minimum-swaps-to-make-strings-equal/)　·　中等　·　[题目与示例](QUESTIONS.md#1107-交换字符使得字符串相同)

- **最优解**　分方向统计错位　[Java](../algo-library/src/main/resources/lessons/ct1107-count.algo) · [C++](../algo-library/src/main/resources/cpp/ct1107-count.cpp) · [Python](../algo-library/src/main/resources/python/ct1107-count.py)
  - 方向相同的两处错位可以一次交换同时消除。按方向统计后分别配对，只需判断最后是否剩下一对相反方向的错位。
- 寻找伙伴并实际交换　[Java](../algo-library/src/main/resources/lessons/ct1107-repair.algo) · [C++](../algo-library/src/main/resources/cpp/ct1107-repair.cpp) · [Python](../algo-library/src/main/resources/python/ct1107-repair.py)

**CT 1109 · 1 次**　[646 · 最长数对链](https://leetcode.cn/problems/maximum-length-of-pair-chain/)　·　中等　·　[题目与示例](QUESTIONS.md#1109-最长数对链)

- **最优解**　最早结束优先　[Java](../algo-library/src/main/resources/lessons/ct1109-end.algo) · [C++](../algo-library/src/main/resources/cpp/ct1109-end.cpp) · [Python](../algo-library/src/main/resources/python/ct1109-end.py)
  - 每次选能接在当前链后且右端点最小的数对，能给后续留出最大的可选范围。按右端点排序后只需线性扫描。
- 按末数对求最长链　[Java](../algo-library/src/main/resources/lessons/ct1109-dp.algo) · [C++](../algo-library/src/main/resources/cpp/ct1109-dp.cpp) · [Python](../algo-library/src/main/resources/python/ct1109-dp.py)

**CT 1111 · 1 次**　[1328 · 破坏回文串](https://leetcode.cn/problems/break-a-palindrome/)　·　中等　·　[题目与示例](QUESTIONS.md#1111-破坏回文串)

- **最优解**　优先降低最早的非首字母　[Java](../algo-library/src/main/resources/lessons/ct1111-first.algo) · [C++](../algo-library/src/main/resources/cpp/ct1111-first.cpp) · [Python](../algo-library/src/main/resources/python/ct1111-first.py)
  - 要让字典序尽量小，应在前半段找到第一个不是 a 的字符并改为 a。若前半段全是 a，最小的合法改动就是把最后一个 a 改为 b。
- 枚举单点替换并比较　[Java](../algo-library/src/main/resources/lessons/ct1111-search.algo) · [C++](../algo-library/src/main/resources/cpp/ct1111-search.cpp) · [Python](../algo-library/src/main/resources/python/ct1111-search.py)

**CT 1113 · 1 次**　[861 · 翻转矩阵后的得分](https://leetcode.cn/problems/score-after-flipping-matrix/)　·　中等　·　[题目与示例](QUESTIONS.md#1113-翻转矩阵后的得分)

- **最优解**　首位归一后逐列择优　[Java](../algo-library/src/main/resources/lessons/ct1113-leading.algo) · [C++](../algo-library/src/main/resources/cpp/ct1113-leading.cpp) · [Python](../algo-library/src/main/resources/python/ct1113-leading.py)
  - 第一列的位权超过同行其他所有位权之和，最优方案中每行首位都为一。确定各行方向后，各列可独立选择保留或翻转，取更多的一。
- 枚举行翻转再优化各列　[Java](../algo-library/src/main/resources/lessons/ct1113-mask.algo) · [C++](../algo-library/src/main/resources/cpp/ct1113-mask.cpp) · [Python](../algo-library/src/main/resources/python/ct1113-mask.py)

**CT 1126 · 1 次**　[1405 · 最长快乐字符串](https://leetcode.cn/problems/longest-happy-string/)　·　中等　·　[题目与示例](QUESTIONS.md#1126-最长快乐字符串)

- **最优解**　逐步优先消耗高频字母　[Java](../algo-library/src/main/resources/lessons/ct1126-greedy.algo) · [C++](../algo-library/src/main/resources/cpp/ct1126-greedy.cpp) · [Python](../algo-library/src/main/resources/python/ct1126-greedy.py)
  - 每步优先消耗剩余最多且不会让末尾出现三个相同字符的字母。若最多的暂时被禁止，就用另一种字母隔开，从而为高频字母保留足够的空隙。
- 剩余配额与末尾状态递推　[Java](../algo-library/src/main/resources/lessons/ct1126-state.algo) · [C++](../algo-library/src/main/resources/cpp/ct1126-state.cpp) · [Python](../algo-library/src/main/resources/python/ct1126-state.py)

**CT 1139 · 1 次**　[765 · 情侣牵手](https://leetcode.cn/problems/couples-holding-hands/)　·　困难　·　[题目与示例](QUESTIONS.md#1139-情侣牵手)

- **最优解**　伴侣定位与原地交换　[Java](../algo-library/src/main/resources/lessons/ct1139-swap.algo) · [C++](../algo-library/src/main/resources/cpp/ct1139-swap.cpp) · [Python](../algo-library/src/main/resources/python/ct1139-swap.py)
  - 固定每对座位的左侧人员，把他的伴侣交换到右边，就能一次修好这一对。位置表让每次寻找和交换都只需常数时间。
- 情侣连通分量计数　[Java](../algo-library/src/main/resources/lessons/ct1139-cycles.algo) · [C++](../algo-library/src/main/resources/cpp/ct1139-cycles.cpp) · [Python](../algo-library/src/main/resources/python/ct1139-cycles.py)

**CT 1158 · 1 次**　[1147 · 段式回文](https://leetcode.cn/problems/longest-chunked-palindrome-decomposition/)　·　困难　·　[题目与示例](QUESTIONS.md#1158-段式回文)

- **最优解**　优先切出最短相等外段　[Java](../algo-library/src/main/resources/lessons/ct1158-greedy.algo) · [C++](../algo-library/src/main/resources/cpp/ct1158-greedy.cpp) · [Python](../algo-library/src/main/resources/python/ct1158-greedy.py)
  - 从剩余字符串两端同时向内找最短的相同非空前后缀。找到就拆出一对，找不到时剩余部分只能成为一个中间块。
- 公共前缀表与对称区间递推　[Java](../algo-library/src/main/resources/lessons/ct1158-lcp.algo) · [C++](../algo-library/src/main/resources/cpp/ct1158-lcp.cpp) · [Python](../algo-library/src/main/resources/python/ct1158-lcp.py)

## 数学

[返回分类索引](#分类索引)

**CT 45 · 150 次**　[69 · x 的平方根](https://leetcode.cn/problems/sqrtx/)　·　简单　·　原新增　·　[题目与示例](QUESTIONS.md#045-x-的平方根)

- **最优解**　按位长设上界的整数牛顿迭代　[Java](../algo-library/src/main/resources/lessons/integer-sqrt.algo) · [C++](../algo-library/src/main/resources/cpp/integer-sqrt.cpp) · [Python](../algo-library/src/main/resources/python/integer-sqrt.py)
  - 由位长给出接近平方根的初始上界，再用整数商迭代收紧。在本题定长整数范围内很快收敛，也避开了试乘溢出。
- 二分可行平方　[Java](../algo-library/src/main/resources/lessons/sqrt-binary.algo) · [C++](../algo-library/src/main/resources/cpp/sqrt-binary.cpp) · [Python](../algo-library/src/main/resources/python/sqrt-binary.py)
- 从高位逐位试根　[Java](../algo-library/src/main/resources/lessons/sqrt-bits.algo) · [C++](../algo-library/src/main/resources/cpp/sqrt-bits.cpp) · [Python](../algo-library/src/main/resources/python/sqrt-bits.py)

**CT 52 · 136 次**　[70 · 爬楼梯](https://leetcode.cn/problems/climbing-stairs/)　·　简单　·　[题目与示例](QUESTIONS.md#052-爬楼梯)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/0070-climbing-stairs.html)

- **最优解**　斐波那契快速倍增　[Java](../algo-library/src/main/resources/lessons/climb-double.algo) · [C++](../algo-library/src/main/resources/cpp/climb-double.cpp) · [Python](../algo-library/src/main/resources/python/climb-double.py)
  - 走法总数就是相邻的斐波那契数。按下标的二进制位倍增，定长整数范围内只需对数轮运算和常数额外空间。
- 相邻两阶的状态转移　[Java](../algo-library/src/main/resources/lessons/climb.algo) · [C++](../algo-library/src/main/resources/cpp/climb.cpp) · [Python](../algo-library/src/main/resources/python/climb.py)
- 滚动两阶状态　[Java](../algo-library/src/main/resources/lessons/climb-roll.algo) · [C++](../algo-library/src/main/resources/cpp/climb-roll.cpp) · [Python](../algo-library/src/main/resources/python/climb-roll.py)
- 记忆化递归　[Java](../algo-library/src/main/resources/lessons/climb-memo.algo) · [C++](../algo-library/src/main/resources/cpp/climb-memo.cpp) · [Python](../algo-library/src/main/resources/python/climb-memo.py)

**CT 88 · 78 次**　[62 · 不同路径](https://leetcode.cn/problems/unique-paths/)　·　中等　·　[题目与示例](QUESTIONS.md#088-不同路径)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/0062-unique-paths.html)

- **最优解**　按短边计算组合数　[Java](../algo-library/src/main/resources/lessons/paths-comb.algo) · [C++](../algo-library/src/main/resources/cpp/paths-comb.cpp) · [Python](../algo-library/src/main/resources/python/paths-comb.py)
  - 只需选出向下或向右的步位即可唯一确定路径。沿较短边递推组合数，在本题范围内安全地用常数个变量完成。
- 网格路径计数　[Java](../algo-library/src/main/resources/lessons/unique-paths.algo) · [C++](../algo-library/src/main/resources/cpp/unique-paths.cpp) · [Python](../algo-library/src/main/resources/python/unique-paths.py)
- 短边滚动路径计数　[Java](../algo-library/src/main/resources/lessons/paths-row.algo) · [C++](../algo-library/src/main/resources/cpp/paths-row.cpp) · [Python](../algo-library/src/main/resources/python/paths-row.py)

**CT 137 · 45 次**　[7 · 整数反转](https://leetcode.cn/problems/reverse-integer/)　·　简单　·　[题目与示例](QUESTIONS.md#137-整数反转)

- **最优解**　逐位弹出与乘前判界　[Java](../algo-library/src/main/resources/lessons/reverse-integer-check.algo) · [C++](../algo-library/src/main/resources/cpp/reverse-integer-check.cpp) · [Python](../algo-library/src/main/resources/python/reverse-integer-check.py)
  - 每次取出末位并向零截断，再把它接到答案末端。乘十之前将前缀和下一位分别与边界比较。已经处理的末位按弹出次序形成当前前缀。
- 逆读十进制字符串　[Java](../algo-library/src/main/resources/lessons/reverse-integer-text.algo) · [C++](../algo-library/src/main/resources/cpp/reverse-integer-text.cpp) · [Python](../algo-library/src/main/resources/python/reverse-integer-text.py)

**CT 170 · 33 次**　[9 · 回文数](https://leetcode.cn/problems/palindrome-number/)　·　简单　·　[题目与示例](QUESTIONS.md#170-回文数)

- **最优解**　只反转后半段　[Java](../algo-library/src/main/resources/lessons/pal-number-half.algo) · [C++](../algo-library/src/main/resources/cpp/pal-number-half.cpp) · [Python](../algo-library/src/main/resources/python/pal-number-half.py)
  - 先排除负数和末位为零的非零整数。逐位把低位移入反向数，到剩余部分不再大于反向数时检查两半。每次循环高位部分少一位、反向部分多一位。
- 十进制文本两端比较　[Java](../algo-library/src/main/resources/lessons/pal-number-ends.algo) · [C++](../algo-library/src/main/resources/cpp/pal-number-ends.cpp) · [Python](../algo-library/src/main/resources/python/pal-number-ends.py)

**CT 173 · 32 次**　[96 · 不同的二叉搜索树](https://leetcode.cn/problems/unique-binary-search-trees/)　·　中等　·　[题目与示例](QUESTIONS.md#173-不同的二叉搜索树)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/0096-unique-binary-search-trees.html)

- **最优解**　卡特兰数相邻项递推　[Java](../algo-library/src/main/resources/lessons/bst-count-catalan.algo) · [C++](../algo-library/src/main/resources/cpp/bst-count-catalan.cpp) · [Python](../algo-library/src/main/resources/python/bst-count-catalan.py)
  - 把按根划分的结构数识别为卡特兰数。从空树的一种方案出发，用相邻两项的比值迭代计算。左右子树大小之和为 n−1，对每个划分把两侧数量相乘再求和，得到卡特兰递推。
- 枚举左右子树大小　[Java](../algo-library/src/main/resources/lessons/bst-count-split.algo) · [C++](../algo-library/src/main/resources/cpp/bst-count-split.cpp) · [Python](../algo-library/src/main/resources/python/bst-count-split.py)

**CT 174 · 32 次**　[剑指 Offer 62 · LCR 187 · 圆圈中最后剩下的数字](https://leetcode.cn/problems/yuan-quan-zhong-zui-hou-sheng-xia-de-shu-zi-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#174-圆圈中最后剩下的数字)

- **最优解**　逆推重编号　[Java](../algo-library/src/main/resources/lessons/josephus-remap.algo) · [C++](../algo-library/src/main/resources/cpp/josephus-remap.cpp) · [Python](../algo-library/src/main/resources/python/josephus-remap.py)
  - 只剩一个人时幸存编号是 0。每恢复一个人，把小圈的幸存者加上 m，再对新圈人数取余。原圈中第一个删除位置是 (m−1) mod size。
- 顺序表逐人出圈　[Java](../algo-library/src/main/resources/lessons/josephus-simulation.algo) · [C++](../algo-library/src/main/resources/cpp/josephus-simulation.cpp) · [Python](../algo-library/src/main/resources/python/josephus-simulation.py)

**CT 182 · 29 次**　[400 · 第N个数字](https://leetcode.cn/problems/nth-digit/)　·　中等　·　[题目与示例](QUESTIONS.md#182-第n个数字)

- **最优解**　按位数整段扣除　[Java](../algo-library/src/main/resources/lessons/nth-digit-block.algo) · [C++](../algo-library/src/main/resources/cpp/nth-digit-block.cpp) · [Python](../algo-library/src/main/resources/python/nth-digit-block.py)
  - 先跳过所有完整的一位数、两位数等区间。在所在位数段中，将剩余位置转为从零开始，再用商确定具体整数、余数确定位序。d 位数共有 9×10ᵈ⁻¹ 个，每个贡献 d 位。
- 二分覆盖该位的整数　[Java](../algo-library/src/main/resources/lessons/nth-digit-search.algo) · [C++](../algo-library/src/main/resources/cpp/nth-digit-search.cpp) · [Python](../algo-library/src/main/resources/python/nth-digit-search.py)

**CT 204 · 24 次**　[279 · 完全平方数](https://leetcode.cn/problems/perfect-squares/)　·　中等　·　[题目与示例](QUESTIONS.md#204-完全平方数)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/0279-perfect-squares.html)

- **最优解**　平方和定理与两数枚举　[Java](../algo-library/src/main/resources/lessons/squares-legendre.algo) · [C++](../algo-library/src/main/resources/cpp/squares-legendre.cpp) · [Python](../algo-library/src/main/resources/python/squares-legendre.py)
  - 四平方和定理给出四项上界。先识别平方数，再用三平方和定理识别必须四项的整数，其余只需判断两项是否可行。正整数除尽因子 4 后余 7 模 8，恰好是不能写成三个非负整数平方和的情形。
- 自底向上最少分拆　[Java](../algo-library/src/main/resources/lessons/squares.algo) · [C++](../algo-library/src/main/resources/cpp/squares.cpp) · [Python](../algo-library/src/main/resources/python/squares.py)

**CT 210 · 24 次**　[补充题14 · 关联练习 273 · 阿拉伯数字转中文数字](https://leetcode.cn/problems/integer-to-english-words/)　·　中等　·　[题目与示例](QUESTIONS.md#210-阿拉伯数字转中文数字)

- **最优解**　四位分节拼接　[Java](../algo-library/src/main/resources/lessons/chinese-number-groups.algo) · [C++](../algo-library/src/main/resources/cpp/chinese-number-groups.cpp) · [Python](../algo-library/src/main/resources/python/chinese-number-groups.py)
  - 从亿、万、个三节依次取出四位数字。在节内按千百十个处理，节间则根据是否跳过整节或新节不足四位来决定是否补零。每一节表示原数除以相应的万次幂后最后四位。
- 按数位扫描延迟补零　[Java](../algo-library/src/main/resources/lessons/chinese-number-stream.algo) · [C++](../algo-library/src/main/resources/cpp/chinese-number-stream.cpp) · [Python](../algo-library/src/main/resources/python/chinese-number-stream.py)

**CT 228 · 21 次**　[168 · Excel表列名称](https://leetcode.cn/problems/excel-sheet-column-title/)　·　简单　·　[题目与示例](QUESTIONS.md#228-excel表列名称)

- **最优解**　先减一的二十六进制转换　[Java](../algo-library/src/main/resources/lessons/sheet-column.algo) · [C++](../algo-library/src/main/resources/cpp/sheet-column.cpp) · [Python](../algo-library/src/main/resources/python/sheet-column.py)
  - 每次先将列号减一，将当前余数映射到 A 至 Z，再把商作为高位的列号继续处理。最后反转得到正常顺序。正整数 n 唯一写成 26q+r，且 1≤r≤26。
- 按名称长度分段定位　[Java](../algo-library/src/main/resources/lessons/sheet-column-block.algo) · [C++](../algo-library/src/main/resources/cpp/sheet-column-block.cpp) · [Python](../algo-library/src/main/resources/python/sheet-column-block.py)

**CT 276 · 15 次**　[233 · 数字 1 的个数](https://leetcode.cn/problems/number-of-digit-one/)　·　困难　·　[题目与示例](QUESTIONS.md#276-数字-1-的个数)

- **最优解**　分离高位当前位和低位　[Java](../algo-library/src/main/resources/lessons/digit-one-cycles.algo) · [C++](../algo-library/src/main/resources/cpp/digit-one-cycles.cpp) · [Python](../algo-library/src/main/resources/python/digit-one-cycles.py)
  - 分别计算个位、十位、百位等位置出现 1 的次数。更高位决定完整周期的数量，当前位与低位决定最后不足一个周期的贡献。位权为 p 时，每 10p 个数中有 p 个在这一位为 1。
- 按上界前缀统计数位　[Java](../algo-library/src/main/resources/lessons/digit-one-tight.algo) · [C++](../algo-library/src/main/resources/cpp/digit-one-tight.cpp) · [Python](../algo-library/src/main/resources/python/digit-one-tight.py)

**CT 284 · 15 次**　[204 · 计数质数](https://leetcode.cn/problems/count-primes/)　·　简单　·　[题目与示例](QUESTIONS.md#284-计数质数)

- **最优解**　欧拉线性筛　[Java](../algo-library/src/main/resources/lessons/primes-euler.algo) · [C++](../algo-library/src/main/resources/cpp/primes-euler.cpp) · [Python](../algo-library/src/main/resources/python/primes-euler.py)
  - 按递增顺序扫描整数。未被标记的数加入质数表，再用不超过当前数最小质因子的质数乘它，标记新合数。每个合数都可唯一写作最小质因子乘余下部分。
- 从平方起步的埃氏筛　[Java](../algo-library/src/main/resources/lessons/primes-eratosthenes.algo) · [C++](../algo-library/src/main/resources/cpp/primes-eratosthenes.cpp) · [Python](../algo-library/src/main/resources/python/primes-eratosthenes.py)

**CT 314 · 13 次**　[172 · 阶乘后的零](https://leetcode.cn/problems/factorial-trailing-zeroes/)　·　简单　·　[题目与示例](QUESTIONS.md#314-阶乘后的零)

- **最优解**　反复除五累加　[Java](../algo-library/src/main/resources/lessons/trailing-fives.algo) · [C++](../algo-library/src/main/resources/cpp/trailing-fives.cpp) · [Python](../algo-library/src/main/resources/python/trailing-fives.py)
  - 阶乘中每个因子 5 都能配到一个因子 2。先统计五的倍数，再用已经缩小的 n 继续数二十五及更高次幂的贡献。含有 k 个因子 5 的数，恰好会在前 k 轮各出现一次。
- 五进制数位和　[Java](../algo-library/src/main/resources/lessons/trailing-base-five.algo) · [C++](../algo-library/src/main/resources/cpp/trailing-base-five.cpp) · [Python](../algo-library/src/main/resources/python/trailing-base-five.py)

**CT 329 · 12 次**　[836 · 矩形重叠](https://leetcode.cn/problems/rectangle-overlap/)　·　简单　·　[题目与示例](QUESTIONS.md#329-矩形重叠)

- **最优解**　相交投影的严格正长度　[Java](../algo-library/src/main/resources/lessons/rect-intersect.algo) · [C++](../algo-library/src/main/resources/cpp/rect-intersect.cpp) · [Python](../algo-library/src/main/resources/python/rect-intersect.py)
  - 分别求水平和垂直方向投影的交集。较大的起点必须小于较小的终点，且两个方向都要成立。轴对齐矩形等于两个区间的直积。
- 排除四个分离方向　[Java](../algo-library/src/main/resources/lessons/rect-separate.algo) · [C++](../algo-library/src/main/resources/cpp/rect-separate.cpp) · [Python](../algo-library/src/main/resources/python/rect-separate.py)

**CT 340 · 12 次**　[171 · Excel表列序号](https://leetcode.cn/problems/excel-sheet-column-number/)　·　简单　·　[题目与示例](QUESTIONS.md#340-excel表列序号)

- **最优解**　从高位逐字累乘　[Java](../algo-library/src/main/resources/lessons/column-horner.algo) · [C++](../algo-library/src/main/resources/cpp/column-horner.cpp) · [Python](../algo-library/src/main/resources/python/column-horner.py)
  - 从左向右把已有列号乘二十六，再加上当前字母在一到二十六中的编号。每在右端增加一位，已有各个字母的权重都变为原来的二十六倍。
- 逆序累加位权　[Java](../algo-library/src/main/resources/lessons/column-place.algo) · [C++](../algo-library/src/main/resources/cpp/column-place.cpp) · [Python](../algo-library/src/main/resources/python/column-place.py)

**CT 346 · 11 次**　[剑指 Offer 57 - II · LCR 180 · 和为s的连续正数序列](https://leetcode.cn/problems/he-wei-sde-lian-xu-zheng-shu-xu-lie-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#346-和为s的连续正数序列)

- **最优解**　按长度反解等差数列首项　[Java](../algo-library/src/main/resources/lessons/consecutive-series.algo) · [C++](../algo-library/src/main/resources/cpp/consecutive-series.cpp) · [Python](../algo-library/src/main/resources/python/consecutive-series.py)
  - 长度确定时，从目标和扣掉 0 到长度减一的增量和，用剩余部分除以长度即可得到首项。先找到最长候选，再从长到短枚举。以一开头的序列是相同长度下和最小的一组。
- 连续正数滑动窗口　[Java](../algo-library/src/main/resources/lessons/consecutive-window.algo) · [C++](../algo-library/src/main/resources/cpp/consecutive-window.cpp) · [Python](../algo-library/src/main/resources/python/consecutive-window.py)

**CT 367 · 10 次**　[剑指 Offer 43 · LCR 162 · 1～n整数中1出现的次数](https://leetcode.cn/problems/1nzheng-shu-zhong-1chu-xian-de-ci-shu-lcof/)　·　困难　·　[题目与示例](QUESTIONS.md#367-1n整数中1出现的次数)

- **最优解**　分离高位当前位和低位　[Java](../algo-library/src/main/resources/lessons/ct367-digit-one-cycles.algo) · [C++](../algo-library/src/main/resources/cpp/ct367-digit-one-cycles.cpp) · [Python](../algo-library/src/main/resources/python/ct367-digit-one-cycles.py)
  - 1～n整数中1出现的次数沿用「数字 1 的个数」的输入约定。分别计算个位、十位、百位等位置出现 1 的次数。更高位决定完整周期的数量，当前位与低位决定最后不足一个周期的贡献。位权为 p 时，每 10p 个数中有 p 个在这一位为 1。
- 按上界前缀统计数位　[Java](../algo-library/src/main/resources/lessons/ct367-digit-one-tight.algo) · [C++](../algo-library/src/main/resources/cpp/ct367-digit-one-tight.cpp) · [Python](../algo-library/src/main/resources/python/ct367-digit-one-tight.py)

**CT 368 · 10 次**　[223 · 矩形面积](https://leetcode.cn/problems/rectangle-area/)　·　中等　·　[题目与示例](QUESTIONS.md#368-矩形面积)

- **最优解**　两矩形面积容斥　[Java](../algo-library/src/main/resources/lessons/union-area-intersection.algo) · [C++](../algo-library/src/main/resources/cpp/union-area-intersection.cpp) · [Python](../algo-library/src/main/resources/python/union-area-intersection.py)
  - 分别计算两个矩形的面积。求出在横纵坐标轴上重叠的长度，负长度按零处理。把两面积相加后减去重叠面积。两个矩形的交集仍是矩形或空集，交集面积等于两个投影公共长度的乘积。
- 按竖直边切分条带　[Java](../algo-library/src/main/resources/lessons/union-area-stripes.algo) · [C++](../algo-library/src/main/resources/cpp/union-area-stripes.cpp) · [Python](../algo-library/src/main/resources/python/union-area-stripes.py)

**CT 377 · 9 次**　[273 · 整数转换英文表示](https://leetcode.cn/problems/integer-to-english-words/)　·　困难　·　[题目与示例](QUESTIONS.md#377-整数转换英文表示)

- **最优解**　三位分组逐段读数　[Java](../algo-library/src/main/resources/lessons/english-number-groups.algo) · [C++](../algo-library/src/main/resources/cpp/english-number-groups.cpp) · [Python](../algo-library/src/main/resources/python/english-number-groups.py)
  - 依次提取十亿、百万、千和个位组。每个非零组先处理百位，余数小于二十时直接查表，否则按整十和个位分开查表，最后追加本组单位。十进制每三位正好构成一个 0 到 999 的组。
- 按最大单位递归拆分　[Java](../algo-library/src/main/resources/lessons/english-number-recursive.algo) · [C++](../algo-library/src/main/resources/cpp/english-number-recursive.cpp) · [Python](../algo-library/src/main/resources/python/english-number-recursive.py)

**CT 380 · 9 次**　[补充题13 · 关联练习 273 · 中文数字转阿拉伯数字](https://leetcode.cn/problems/integer-to-english-words/)　·　中等　·　[题目与示例](QUESTIONS.md#380-中文数字转阿拉伯数字)

- **最优解**　节内累加与大单位结算　[Java](../algo-library/src/main/resources/lessons/parse-chinese-sections.algo) · [C++](../algo-library/src/main/resources/cpp/parse-chinese-sections.cpp) · [Python](../algo-library/src/main/resources/python/parse-chinese-sections.py)
  - 从左到右读，数字暂存到下一单位。遇到十、百、千就把该位乘积计入当前节，遇到万或亿就把整节乘以大单位并累加，最后补上尚未结算的一节。已经结算的大单位不再参与后续计算。
- 按最大单位递归分块　[Java](../algo-library/src/main/resources/lessons/parse-chinese-divide.algo) · [C++](../algo-library/src/main/resources/cpp/parse-chinese-divide.cpp) · [Python](../algo-library/src/main/resources/python/parse-chinese-divide.py)

**CT 407 · 7 次**　[593 · 有效的正方形](https://leetcode.cn/problems/valid-square/)　·　中等　·　[题目与示例](QUESTIONS.md#407-有效的正方形)

- **最优解**　六条平方距离分类　[Java](../algo-library/src/main/resources/lessons/square-six-distances.algo) · [C++](../algo-library/src/main/resources/cpp/square-six-distances.cpp) · [Python](../algo-library/src/main/resources/python/square-six-distances.py)
  - 计算所有六对顶点的距离平方，排序后检查是否存在四条长度相同的非零边，以及两条长度平方都为边长平方两倍的对角线。取最远的一对作对角线。
- 匹配对角线中点与方向　[Java](../algo-library/src/main/resources/lessons/square-diagonal-vectors.algo) · [C++](../algo-library/src/main/resources/cpp/square-diagonal-vectors.cpp) · [Python](../algo-library/src/main/resources/python/square-diagonal-vectors.py)

**CT 448 · 6 次**　[877 · 石子游戏](https://leetcode.cn/problems/stone-game/)　·　中等　·　[题目与示例](QUESTIONS.md#448-石子游戏)

- **最优解**　锁定总量较大的奇偶下标组　[Java](../algo-library/src/main/resources/lessons/stone-game-parity.algo) · [C++](../algo-library/src/main/resources/cpp/stone-game-parity.cpp) · [Python](../algo-library/src/main/resources/python/stone-game-parity.py)
  - 先手可以预先选定所有原偶数位置，或者选定所有原奇数位置。总和为奇数保证两组总量不同，选择较大的一组就能赢。演示逐项计算这两组来说明策略。偶数堆时两端下标奇偶不同。
- 区间最优分差　[Java](../algo-library/src/main/resources/lessons/stone-game-interval.algo) · [C++](../algo-library/src/main/resources/cpp/stone-game-interval.cpp) · [Python](../algo-library/src/main/resources/python/stone-game-interval.py)

**CT 449 · 6 次**　[365 · 水壶问题](https://leetcode.cn/problems/water-and-jug-problem/)　·　中等　·　[题目与示例](QUESTIONS.md#449-水壶问题)

- **最优解**　最大公约数与容量边界　[Java](../algo-library/src/main/resources/lessons/measure-water-gcd.algo) · [C++](../algo-library/src/main/resources/cpp/measure-water-gcd.cpp) · [Python](../algo-library/src/main/resources/python/measure-water-gcd.py)
  - 先排除超过两个壶总容量的目标。反复取余得到两容量的最大公约数，检查目标能否被它整除。从空壶开始，所有操作都保持水量为公约数的倍数。
- 广度搜索两壶水量　[Java](../algo-library/src/main/resources/lessons/measure-water-states.algo) · [C++](../algo-library/src/main/resources/cpp/measure-water-states.cpp) · [Python](../algo-library/src/main/resources/python/measure-water-states.py)

**CT 460 · 5 次**　[263 · 丑数](https://leetcode.cn/problems/ugly-number/)　·　简单　·　[题目与示例](QUESTIONS.md#460-丑数)

- **最优解**　逐类除去允许的因子　[Java](../algo-library/src/main/resources/lessons/ugly-strip-primes.algo) · [C++](../algo-library/src/main/resources/cpp/ugly-strip-primes.cpp) · [Python](../algo-library/src/main/resources/python/ugly-strip-primes.py)
  - 先排除非正数，然后对 2、3、5 依次反复整除，直到不再包含该因子。判断最后是否刚好等于一。除去一个因子不可能凭空引入其他因子。
- 每轮除去与三十的最大公约数　[Java](../algo-library/src/main/resources/lessons/ugly-strip-gcd.algo) · [C++](../algo-library/src/main/resources/cpp/ugly-strip-gcd.cpp) · [Python](../algo-library/src/main/resources/python/ugly-strip-gcd.py)

**CT 534 · 4 次**　[292 · Nim 游戏](https://leetcode.cn/problems/nim-game/)　·　简单　·　[题目与示例](QUESTIONS.md#534-nim-游戏)

- **最优解**　四颗配对策略　[Java](../algo-library/src/main/resources/lessons/ct534-mod.algo) · [C++](../algo-library/src/main/resources/cpp/ct534-mod.cpp) · [Python](../algo-library/src/main/resources/python/ct534-mod.py)
  - 每轮双方合计取走四颗可以把对手反复送到四的倍数。判断余数即可确定先手是否必胜，时间和空间都与石子数量无关。
- 逐堆判断胜负状态　[Java](../algo-library/src/main/resources/lessons/ct534-states.algo) · [C++](../algo-library/src/main/resources/cpp/ct534-states.cpp) · [Python](../algo-library/src/main/resources/python/ct534-states.py)

**CT 537 · 4 次**　[829 · 连续整数求和](https://leetcode.cn/problems/consecutive-numbers-sum/)　·　困难　·　[题目与示例](QUESTIONS.md#537-连续整数求和)

- **最优解**　枚举长度并检验首项　[Java](../algo-library/src/main/resources/lessons/ct537-length.algo) · [C++](../algo-library/src/main/resources/cpp/ct537-length.cpp) · [Python](../algo-library/src/main/resources/python/ct537-length.py)
  - 枚举连续段的长度，先扣除从零开始的递增偏移，再检查其余部分能否均分成正整数。长度最多为二倍目标值的平方根，且不需要枚举起点。
- 分解奇数部分统计约数　[Java](../algo-library/src/main/resources/lessons/ct537-odd.algo) · [C++](../algo-library/src/main/resources/cpp/ct537-odd.cpp) · [Python](../algo-library/src/main/resources/python/ct537-odd.py)

**CT 542 · 4 次**　[1227 · 飞机座位分配概率](https://leetcode.cn/problems/airplane-seat-assignment-probability/)　·　中等　·　[题目与示例](QUESTIONS.md#542-飞机座位分配概率)

- **最优解**　关键座位的对称性　[Java](../algo-library/src/main/resources/lessons/ct542-symmetry.algo) · [C++](../algo-library/src/main/resources/cpp/ct542-symmetry.cpp) · [Python](../algo-library/src/main/resources/python/ct542-symmetry.py)
  - 只要第一位和最后一位的座位都还空着，下一位随机选座的乘客选中它们的机会相同。两座中哪一个先被占用决定结果，因此只需区分是否有多位乘客。
- 按首次选座递推概率　[Java](../algo-library/src/main/resources/lessons/ct542-recurrence.algo) · [C++](../algo-library/src/main/resources/cpp/ct542-recurrence.cpp) · [Python](../algo-library/src/main/resources/python/ct542-recurrence.py)

**CT 550 · 4 次**　[326 · 3的幂](https://leetcode.cn/problems/power-of-three/)　·　简单　·　[题目与示例](QUESTIONS.md#550-3的幂)

- **最优解**　检查最大幂的正因子　[Java](../algo-library/src/main/resources/lessons/ct550-divisor.algo) · [C++](../algo-library/src/main/resources/cpp/ct550-divisor.cpp) · [Python](../algo-library/src/main/resources/python/ct550-divisor.py)
  - 在有符号 32 位范围内，三的十九次幂是最大的合法幂。其正因子恰好是范围内三的各次幂，只需一次取余即可判断。
- 逐个消去因子三　[Java](../algo-library/src/main/resources/lessons/ct550-divide.algo) · [C++](../algo-library/src/main/resources/cpp/ct550-divide.cpp) · [Python](../algo-library/src/main/resources/python/ct550-divide.py)

**CT 552 · 4 次**　[面试题 08.11 · 硬币](https://leetcode.cn/problems/coin-lcci/)　·　中等　·　[题目与示例](QUESTIONS.md#552-硬币)

- **最优解**　固定大硬币并用等差求和　[Java](../algo-library/src/main/resources/lessons/ct552-series.algo) · [C++](../algo-library/src/main/resources/cpp/ct552-series.cpp) · [Python](../algo-library/src/main/resources/python/ct552-series.py)
  - 固定 25 分硬币的数量后，10 分硬币每增加一枚，5 分硬币的可选数量就少两种。利用等差数列求和可以一次统计这一整组，且无须分配数组。
- 完全背包正序累计　[Java](../algo-library/src/main/resources/lessons/ct552-pack.algo) · [C++](../algo-library/src/main/resources/cpp/ct552-pack.cpp) · [Python](../algo-library/src/main/resources/python/ct552-pack.py)

**CT 570 · 3 次**　[1360 · 日期之间隔几天](https://leetcode.cn/problems/number-of-days-between-two-dates/)　·　简单　·　[题目与示例](QUESTIONS.md#570-日期之间隔几天)

- **最优解**　完整年份与月份求日序号　[Java](../algo-library/src/main/resources/lessons/ct570-ordinal.algo) · [C++](../algo-library/src/main/resources/cpp/ct570-ordinal.cpp) · [Python](../algo-library/src/main/resources/python/ct570-ordinal.py)
  - 把两个日期分别换算成从公元元年开始的连续日序号。用整除统计完整年份内的闰日，再加上当年已过月份和当月日号，取两个序号差的绝对值。
- 标准日历日期相减　[Java](../algo-library/src/main/resources/lessons/ct570-calendar.algo) · [C++](../algo-library/src/main/resources/cpp/ct570-calendar.cpp) · [Python](../algo-library/src/main/resources/python/ct570-calendar.py)

**CT 574 · 3 次**　[1154 · 一年中的第几天](https://leetcode.cn/problems/day-of-the-year/)　·　简单　·　[题目与示例](QUESTIONS.md#574-一年中的第几天)

- **最优解**　平年前缀表加闰日修正　[Java](../algo-library/src/main/resources/lessons/ct574-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct574-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct574-prefix.py)
  - 直接根据月份查平年之前各月的天数和，三月之后再按闰年规则补一天。每次只需一次查表，不必从一月开始逐月累积。
- 逐月累加实际天数　[Java](../algo-library/src/main/resources/lessons/ct574-months.algo) · [C++](../algo-library/src/main/resources/cpp/ct574-months.cpp) · [Python](../algo-library/src/main/resources/python/ct574-months.py)

**CT 586 · 3 次**　[319 · 灯泡开关](https://leetcode.cn/problems/bulb-switcher/)　·　中等　·　[题目与示例](QUESTIONS.md#586-灯泡开关)

- **最优解**　因子配对与平方根校验　[Java](../algo-library/src/main/resources/lessons/ct586-root.algo) · [C++](../algo-library/src/main/resources/cpp/ct586-root.cpp) · [Python](../algo-library/src/main/resources/python/ct586-root.py)
  - 只有完全平方数拥有奇数个正因子，因此亮灯数就是整数平方根。在十亿以内用开方取得候选，再做整数检查，计算次数固定。
- 二分最大可行平方根　[Java](../algo-library/src/main/resources/lessons/ct586-binary.algo) · [C++](../algo-library/src/main/resources/cpp/ct586-binary.cpp) · [Python](../algo-library/src/main/resources/python/ct586-binary.py)

**CT 592 · 3 次**　[856 · 括号的分数](https://leetcode.cn/problems/score-of-parentheses/)　·　中等　·　[题目与示例](QUESTIONS.md#592-括号的分数)

- **最优解**　按外层深度累加贡献　[Java](../algo-library/src/main/resources/lessons/ct592-depth.algo) · [C++](../algo-library/src/main/resources/cpp/ct592-depth.cpp) · [Python](../algo-library/src/main/resources/python/ct592-depth.py)
  - 每个最内层空括号对贡献一分，每增加一层外括号就使贡献翻倍。只需一个深度计数器就能直接累加，不必保存各层的得分。
- 栈保存外层累计值　[Java](../algo-library/src/main/resources/lessons/ct592-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct592-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct592-stack.py)

**CT 595 · 3 次**　[剑指 Offer 44 · LCR 163 · 数字序列中某一位的数字](https://leetcode.cn/problems/shu-zi-xu-lie-zhong-mou-yi-wei-de-shu-zi-lcof/)　·　中等　·　[题目与示例](QUESTIONS.md#595-数字序列中某一位的数字)

- **最优解**　从零开始按位宽跳段　[Java](../algo-library/src/main/resources/lessons/ct595-offset.algo) · [C++](../algo-library/src/main/resources/cpp/ct595-offset.cpp) · [Python](../algo-library/src/main/resources/python/ct595-offset.py)
  - 先单独处理从零到九的十个位置，此后同一位数的整数贡献相同数量的字符。跳过完整区间后，利用商找到目标整数，用余数确定其中的位置。
- 二分首次覆盖下标的整数　[Java](../algo-library/src/main/resources/lessons/ct595-cover.algo) · [C++](../algo-library/src/main/resources/cpp/ct595-cover.cpp) · [Python](../algo-library/src/main/resources/python/ct595-cover.py)

**CT 642 · 3 次**　[剑指 Offer 16 · LCR 134 · 数值的整数次方](https://leetcode.cn/problems/shu-zhi-de-zheng-shu-ci-fang-lcof/)　·　中等　·　[题目与示例](QUESTIONS.md#642-数值的整数次方)

- **最优解**　迭代二进制快速幂　[Java](../algo-library/src/main/resources/lessons/ct642-pow-binary.algo) · [C++](../algo-library/src/main/resources/cpp/ct642-pow-binary.cpp) · [Python](../algo-library/src/main/resources/python/ct642-pow-binary.py)
  - 把指数转为宽整数再取绝对值，可以处理最小负指数。迭代时按二进制位决定是否乘入当前底数，每步将指数折半，只使用常数个额外变量。
- 递归折半后回乘　[Java](../algo-library/src/main/resources/lessons/ct642-pow-recursive.algo) · [C++](../algo-library/src/main/resources/cpp/ct642-pow-recursive.cpp) · [Python](../algo-library/src/main/resources/python/ct642-pow-recursive.py)

**CT 659 · 3 次**　[564 · 寻找最近的回文数](https://leetcode.cn/problems/find-the-closest-palindrome/)　·　困难　·　[题目与示例](QUESTIONS.md#659-寻找最近的回文数)

- **最优解**　前缀镜像候选　[Java](../algo-library/src/main/resources/lessons/ct659-mirror.algo) · [C++](../algo-library/src/main/resources/cpp/ct659-mirror.cpp) · [Python](../algo-library/src/main/resources/python/ct659-mirror.py)
  - 同位数的回文由前半段唯一确定，而且前缀越大回文越大。只需要比较前缀附近的三个镜像和跨位数的两个边界，无需按整数距离逐个尝试。
- 二分半径与回文计数　[Java](../algo-library/src/main/resources/lessons/ct659-radius.algo) · [C++](../algo-library/src/main/resources/cpp/ct659-radius.cpp) · [Python](../algo-library/src/main/resources/python/ct659-radius.py)

**CT 671 · 2 次**　[372 · 超级次方](https://leetcode.cn/problems/super-pow/)　·　中等　·　[题目与示例](QUESTIONS.md#671-超级次方)

- **最优解**　按十进制前缀递推　[Java](../algo-library/src/main/resources/lessons/ct671-decimal.algo) · [C++](../algo-library/src/main/resources/cpp/ct671-decimal.cpp) · [Python](../algo-library/src/main/resources/python/ct671-decimal.py)
  - 指数按十进制逐位给出，每读入一位就能用之前结果的十次方乘上底数对应的小次幂。每次乘法立即取余，整个过程无需容纳完整指数。
- 十进制长除二与平方累乘　[Java](../algo-library/src/main/resources/lessons/ct671-binary.algo) · [C++](../algo-library/src/main/resources/cpp/ct671-binary.cpp) · [Python](../algo-library/src/main/resources/python/ct671-binary.py)

**CT 675 · 2 次**　[507 · 完美数](https://leetcode.cn/problems/perfect-number/)　·　简单　·　[题目与示例](QUESTIONS.md#675-完美数)

- **最优解**　平方根以内枚举因子对　[Java](../algo-library/src/main/resources/lessons/ct675-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/ct675-pairs.cpp) · [Python](../algo-library/src/main/resources/python/ct675-pairs.py)
  - 正因子总是成对出现，扫描到平方根就能找到所有配对。排除数字本身并对平方根只计一次，即可直接比较真因子之和。
- 分解质因数并乘各次幂之和　[Java](../algo-library/src/main/resources/lessons/ct675-sigma.algo) · [C++](../algo-library/src/main/resources/cpp/ct675-sigma.cpp) · [Python](../algo-library/src/main/resources/python/ct675-sigma.py)

**CT 676 · 2 次**　[1518 · 换酒问题](https://leetcode.cn/problems/water-bottles/)　·　简单　·　[题目与示例](QUESTIONS.md#676-换酒问题)

- **最优解**　空瓶净消耗公式　[Java](../algo-library/src/main/resources/lessons/ct676-net.algo) · [C++](../algo-library/src/main/resources/cpp/ct676-net.cpp) · [Python](../algo-library/src/main/resources/python/ct676-net.py)
  - 每换一瓶再喝完，空瓶净减少兑换数量减一，最后至少剩一个空瓶。预留这一瓶后做一次整除就能算出额外瓶数。
- 逐轮批量兑换　[Java](../algo-library/src/main/resources/lessons/ct676-rounds.algo) · [C++](../algo-library/src/main/resources/cpp/ct676-rounds.cpp) · [Python](../algo-library/src/main/resources/python/ct676-rounds.py)

**CT 699 · 2 次**　[1073 · 负二进制数相加](https://leetcode.cn/problems/adding-two-negabinary-numbers/)　·　中等　·　[题目与示例](QUESTIONS.md#699-负二进制数相加)

- **最优解**　负基数逐位进位　[Java](../algo-library/src/main/resources/lessons/ct699-carry.algo) · [C++](../algo-library/src/main/resources/cpp/ct699-carry.cpp) · [Python](../algo-library/src/main/resources/python/ct699-carry.py)
  - 逐位相加后，当前位只需保留奇偶性。扣去这一位再除以负二得到精确的向高位进位，因此无需先把整个负二进制数换成普通整数。
- 求出数值再反复取余　[Java](../algo-library/src/main/resources/lessons/ct699-convert.algo) · [C++](../algo-library/src/main/resources/cpp/ct699-convert.cpp) · [Python](../algo-library/src/main/resources/python/ct699-convert.py)

**CT 712 · 2 次**　[357 · 计算各个位数不同的数字个数](https://leetcode.cn/problems/count-numbers-with-unique-digits/)　·　中等　·　[题目与示例](QUESTIONS.md#712-计算各个位数不同的数字个数)

- **最优解**　按实际位数递推排列数　[Java](../algo-library/src/main/resources/lessons/ct712-length.algo) · [C++](../algo-library/src/main/resources/cpp/ct712-length.cpp) · [Python](../algo-library/src/main/resources/python/ct712-length.py)
  - 按实际位数拆分，首位有九种非零数字可以选择，之后每增加一位就比上一层少一个可用数字。逐层相乘并累加即可计入所有长度与零。
- 按选中数字集合排除前导零　[Java](../algo-library/src/main/resources/lessons/ct712-subset.algo) · [C++](../algo-library/src/main/resources/cpp/ct712-subset.cpp) · [Python](../algo-library/src/main/resources/python/ct712-subset.py)

**CT 726 · 2 次**　[812 · 最大三角形面积](https://leetcode.cn/problems/largest-triangle-area/)　·　简单　·　[题目与示例](QUESTIONS.md#726-最大三角形面积)

- **最优解**　向量叉积比较双倍面积　[Java](../algo-library/src/main/resources/lessons/ct726-cross.algo) · [C++](../algo-library/src/main/resources/cpp/ct726-cross.cpp) · [Python](../algo-library/src/main/resources/python/ct726-cross.py)
  - 任取一个顶点作原点，另外两点确定两条向量。整数叉积的绝对值等于双倍面积，比较过程中无需开方，只在返回时除以二。
- 预计算边长平方套用海伦公式　[Java](../algo-library/src/main/resources/lessons/ct726-sides.algo) · [C++](../algo-library/src/main/resources/cpp/ct726-sides.cpp) · [Python](../algo-library/src/main/resources/python/ct726-sides.py)

**CT 764 · 2 次**　[462 · 最少移动次数使数组元素相等 II](https://leetcode.cn/problems/minimum-moves-to-equal-array-elements-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#764-最少移动次数使数组元素相等-ii)

- **最优解**　排序后配对两端求和　[Java](../algo-library/src/main/resources/lessons/ct764-median.algo) · [C++](../algo-library/src/main/resources/cpp/ct764-median.cpp) · [Python](../algo-library/src/main/resources/python/ct764-median.py)
  - 排序后把最小和最大、次小和次大依次配对。每对移到同一目标至少需要两数之差的步数，任意中位数可以让所有配对同时达到这个下界。
- 二分总代价停止下降的位置　[Java](../algo-library/src/main/resources/lessons/ct764-slope.algo) · [C++](../algo-library/src/main/resources/cpp/ct764-slope.cpp) · [Python](../algo-library/src/main/resources/python/ct764-slope.py)

**CT 774 · 2 次**　[754 · 到达终点数字](https://leetcode.cn/problems/reach-a-number/)　·　中等　·　[题目与示例](QUESTIONS.md#774-到达终点数字)

- **最优解**　求解三角数下界并修正奇偶性　[Java](../algo-library/src/main/resources/lessons/ct774-root.algo) · [C++](../algo-library/src/main/resources/cpp/ct774-root.cpp) · [Python](../algo-library/src/main/resources/python/ct774-root.py)
  - 走完前 n 步的总距离是三角数。把某些步改为反向只会减少偶数距离，因此先求总距离首次足够的步数，再按差值奇偶性补至多两步。
- 按步数模四分类二分　[Java](../algo-library/src/main/resources/lessons/ct774-divide.algo) · [C++](../algo-library/src/main/resources/cpp/ct774-divide.cpp) · [Python](../algo-library/src/main/resources/python/ct774-divide.py)

**CT 789 · 2 次**　[剑指 Offer 14- II · LCR 132 · 剪绳子 II](https://leetcode.cn/problems/jian-sheng-zi-ii-lcof/)　·　中等　·　[题目与示例](QUESTIONS.md#789-剪绳子-ii)

- **最优解**　余数分类与快速幂　[Java](../algo-library/src/main/resources/lessons/ct789-power.algo) · [C++](../algo-library/src/main/resources/cpp/ct789-power.cpp) · [Python](../algo-library/src/main/resources/python/ct789-power.py)
  - 最优切法可全部由二和三组成，三个二不如两个三。按长度除三的余数确定二的数量，快速幂在取模下完成大乘积计算。
- 局部交换与逐段切分　[Java](../algo-library/src/main/resources/lessons/ct789-cut.algo) · [C++](../algo-library/src/main/resources/cpp/ct789-cut.cpp) · [Python](../algo-library/src/main/resources/python/ct789-cut.py)

**CT 799 · 2 次**　[396 · 旋转函数](https://leetcode.cn/problems/rotate-function/)　·　中等　·　[题目与示例](QUESTIONS.md#799-旋转函数)

- **最优解**　按移出元素递推　[Java](../algo-library/src/main/resources/lessons/ct799-delta.algo) · [C++](../algo-library/src/main/resources/cpp/ct799-delta.cpp) · [Python](../algo-library/src/main/resources/python/ct799-delta.py)
  - 顺时针转动一格时，所有数的下标都先增加一，只有原末项要再减去数组长度。预先求和后每次只需修正一个越界项。
- 按旋转偏移逐项求和　[Java](../algo-library/src/main/resources/lessons/ct799-offset.algo) · [C++](../algo-library/src/main/resources/cpp/ct799-offset.cpp) · [Python](../algo-library/src/main/resources/python/ct799-offset.py)

**CT 851 · 1 次**　[1131 · 绝对值表达式的最大值](https://leetcode.cn/problems/maximum-of-absolute-value-expression/)　·　中等　·　[题目与示例](QUESTIONS.md#851-绝对值表达式的最大值)

- **最优解**　四种符号组合求极差　[Java](../algo-library/src/main/resources/lessons/ct851-sign.algo) · [C++](../algo-library/src/main/resources/cpp/ct851-sign.cpp) · [Python](../algo-library/src/main/resources/python/ct851-sign.py)
  - 把三个绝对值展开为带符号的差。交换两个下标能同时反转所有符号，所以固定下标项为正，只需扫描四种线性表达式并比较极差。
- 逐对计算三维距离　[Java](../algo-library/src/main/resources/lessons/ct851-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/ct851-pairs.cpp) · [Python](../algo-library/src/main/resources/python/ct851-pairs.py)

**CT 858 · 1 次**　[793 · 阶乘函数后K个零](https://leetcode.cn/problems/preimage-size-of-factorial-zeroes-function/)　·　困难　·　[题目与示例](QUESTIONS.md#858-阶乘函数后k个零)

- **最优解**　五进制权重分解　[Java](../algo-library/src/main/resources/lessons/ct858-digits.algo) · [C++](../algo-library/src/main/resources/cpp/ct858-digits.cpp) · [Python](../algo-library/src/main/resources/python/ct858-digits.py)
  - 连续五个阶乘从五的倍数开始拥有相同尾零数。将组号按五进制展开，每个数位对应一个固定权重，贪心分解目标即可判断某个五元组是否存在。
- 二分阶乘尾零组号　[Java](../algo-library/src/main/resources/lessons/ct858-search.algo) · [C++](../algo-library/src/main/resources/cpp/ct858-search.cpp) · [Python](../algo-library/src/main/resources/python/ct858-search.py)

**CT 899 · 1 次**　[1492 · n 的第 k 个因子](https://leetcode.cn/problems/the-kth-factor-of-n/)　·　中等　·　[题目与示例](QUESTIONS.md#899-n-的第-k-个因子)

- **最优解**　平方根内成对扫描　[Java](../algo-library/src/main/resources/lessons/ct899-pair.algo) · [C++](../algo-library/src/main/resources/cpp/ct899-pair.cpp) · [Python](../algo-library/src/main/resources/python/ct899-pair.py)
  - 因子总是成对出现，每对至少有一个不超过平方根。先按升序扫描小因子，再按逆序取配对的大因子，可以得到完整递增顺序并排除重复平方根。
- 从小到大直接计数　[Java](../algo-library/src/main/resources/lessons/ct899-linear.algo) · [C++](../algo-library/src/main/resources/cpp/ct899-linear.cpp) · [Python](../algo-library/src/main/resources/python/ct899-linear.py)

**CT 914 · 1 次**　[1250 · 检查「好数组」](https://leetcode.cn/problems/check-if-it-is-a-good-array/)　·　困难　·　[题目与示例](QUESTIONS.md#914-检查好数组)

- **最优解**　裴蜀定理与辗转相除　[Java](../algo-library/src/main/resources/lessons/ct914-gcd.algo) · [C++](../algo-library/src/main/resources/cpp/ct914-gcd.cpp) · [Python](../algo-library/src/main/resources/python/ct914-gcd.py)
  - 所有整数线性组合都是数组最大公约数的倍数，裴蜀定理又保证这个最大公约数可以由线性组合得到。顺序折叠最大公约数即可判定一是否可达。
- 消除首项的公共质因子候选　[Java](../algo-library/src/main/resources/lessons/ct914-factors.algo) · [C++](../algo-library/src/main/resources/cpp/ct914-factors.cpp) · [Python](../algo-library/src/main/resources/python/ct914-factors.py)

**CT 927 · 1 次**　[1006 · 笨阶乘](https://leetcode.cn/problems/clumsy-factorial/)　·　中等　·　[题目与示例](QUESTIONS.md#927-笨阶乘)

- **最优解**　按四项周期化简　[Java](../algo-library/src/main/resources/lessons/ct927-period.algo) · [C++](../algo-library/src/main/resources/cpp/ct927-period.cpp) · [Python](../algo-library/src/main/resources/python/ct927-period.py)
  - 把乘除连续项看成一个整体。起始数字至少为五时该整体恰等于起始数加一，借此证明每多四个数答案增加四，可按余数常数时间计算。
- 保留待结算的乘除项　[Java](../algo-library/src/main/resources/lessons/ct927-term.algo) · [C++](../algo-library/src/main/resources/cpp/ct927-term.cpp) · [Python](../algo-library/src/main/resources/python/ct927-term.py)

**CT 939 · 1 次**　[1551 · 使数组中所有元素相等的最小操作数](https://leetcode.cn/problems/minimum-operations-to-make-array-equal/)　·　中等　·　[题目与示例](QUESTIONS.md#939-使数组中所有元素相等的最小操作数)

- **最优解**　对称缺口求和　[Java](../algo-library/src/main/resources/lessons/ct939-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/ct939-pairs.cpp) · [Python](../algo-library/src/main/resources/python/ct939-pairs.py)
  - 首尾对称奇数的平均值恰好是数组长度。把较大值的多余部分直接转给较小值，转移量正好等于所有缺口总和。
- 等差数列求和　[Java](../algo-library/src/main/resources/lessons/ct939-formula.algo) · [C++](../algo-library/src/main/resources/cpp/ct939-formula.cpp) · [Python](../algo-library/src/main/resources/python/ct939-formula.py)

**CT 940 · 1 次**　[453 · 最小移动次数使数组元素相等](https://leetcode.cn/problems/minimum-moves-to-equal-array-elements/)　·　简单　·　[题目与示例](QUESTIONS.md#940-最小移动次数使数组元素相等)

- **最优解**　转化为单点递减　[Java](../algo-library/src/main/resources/lessons/ct940-minimum.algo) · [C++](../algo-library/src/main/resources/cpp/ct940-minimum.cpp) · [Python](../algo-library/src/main/resources/python/ct940-minimum.py)
  - 只关心元素是否相等，整体平移不影响答案。每次给除了一个位置以外的数加一，等价于只将该位置减一。让所有数降到原最小值即可。
- 排序后按相邻高度差累计　[Java](../algo-library/src/main/resources/lessons/ct940-layers.algo) · [C++](../algo-library/src/main/resources/cpp/ct940-layers.cpp) · [Python](../algo-library/src/main/resources/python/ct940-layers.py)

**CT 948 · 1 次**　[1588 · 所有奇数长度子数组的和](https://leetcode.cn/problems/sum-of-all-odd-length-subarrays/)　·　简单　·　[题目与示例](QUESTIONS.md#948-所有奇数长度子数组的和)

- **最优解**　按元素统计覆盖次数　[Java](../algo-library/src/main/resources/lessons/ct948-contrib.algo) · [C++](../algo-library/src/main/resources/cpp/ct948-contrib.cpp) · [Python](../algo-library/src/main/resources/python/ct948-contrib.py)
  - 把逐段求和换成按元素计贡献，左右端点可选数之积就是覆盖该项的区间总数。其中奇数长度区间数恰为乘积的一半向上取整。
- 按下标奇偶汇总前缀和　[Java](../algo-library/src/main/resources/lessons/ct948-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct948-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct948-prefix.py)

**CT 952 · 1 次**　[1012 · 至少有 1 位重复的数字](https://leetcode.cn/problems/numbers-with-repeated-digits/)　·　困难　·　[题目与示例](QUESTIONS.md#952-至少有-1-位重复的数字)

- **最优解**　按前缀分类排列无重复数字　[Java](../algo-library/src/main/resources/lessons/ct952-permutation.algo) · [C++](../algo-library/src/main/resources/cpp/ct952-permutation.cpp) · [Python](../algo-library/src/main/resources/python/ct952-permutation.py)
  - 先统计没有重复数字的正整数，再用 n 减去它们。位数更短时直接用排列数计数，位数相同按与上界首次不同的位置分类，后续空位可以整批计算。
- 数位掩码与重复吸收状态　[Java](../algo-library/src/main/resources/lessons/ct952-digits.algo) · [C++](../algo-library/src/main/resources/cpp/ct952-digits.cpp) · [Python](../algo-library/src/main/resources/python/ct952-digits.py)

**CT 965 · 1 次**　[634 · 寻找数组的错位排列](https://leetcode.cn/problems/find-the-derangement-of-an-array/)　·　中等　·　[题目与示例](QUESTIONS.md#965-寻找数组的错位排列)

- **最优解**　按首元素所在环递推　[Java](../algo-library/src/main/resources/lessons/ct965-cycle.algo) · [C++](../algo-library/src/main/resources/cpp/ct965-cycle.cpp) · [Python](../algo-library/src/main/resources/python/ct965-cycle.py)
  - 先固定第一个元素的去向。与它互换的情形留下 n 减二个元素，其他情形能缩成 n 减一个元素的错位排列。两个相邻规模的计数足以完成递推。
- 容斥消去固定位置　[Java](../algo-library/src/main/resources/lessons/ct965-exclude.algo) · [C++](../algo-library/src/main/resources/cpp/ct965-exclude.cpp) · [Python](../algo-library/src/main/resources/python/ct965-exclude.py)

**CT 988 · 1 次**　[1228 · 等差数列中缺失的数字](https://leetcode.cn/problems/missing-number-in-arithmetic-progression/)　·　简单　·　[题目与示例](QUESTIONS.md#988-等差数列中缺失的数字)

- **最优解**　完整总和减现有和　[Java](../algo-library/src/main/resources/lessons/ct988-sum.algo) · [C++](../algo-library/src/main/resources/cpp/ct988-sum.cpp) · [Python](../algo-library/src/main/resources/python/ct988-sum.py)
  - 缺失项位于中间，首尾两个数依然保留。根据首项、末项和原长度直接求完整数列的总和，减去现有项的总和即可。
- 二分首个错位下标　[Java](../algo-library/src/main/resources/lessons/ct988-binary.algo) · [C++](../algo-library/src/main/resources/cpp/ct988-binary.cpp) · [Python](../algo-library/src/main/resources/python/ct988-binary.py)

**CT 1010 · 1 次**　[1523 · 在区间范围内统计奇数数目](https://leetcode.cn/problems/count-odd-numbers-in-an-interval-range/)　·　简单　·　[题目与示例](QUESTIONS.md#1010-在区间范围内统计奇数数目)

- **最优解**　两个前缀作差　[Java](../algo-library/src/main/resources/lessons/ct1010-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct1010-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct1010-prefix.py)
  - 连续整数每两个必含一个奇数，利用这个周期可直接对闭区间或前缀计数，即使跨度达到十亿也无需遍历。
- 相邻配对与余项　[Java](../algo-library/src/main/resources/lessons/ct1010-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/ct1010-pairs.cpp) · [Python](../algo-library/src/main/resources/python/ct1010-pairs.py)

**CT 1020 · 1 次**　[650 · 只有两个键的键盘](https://leetcode.cn/problems/2-keys-keyboard/)　·　中等　·　[题目与示例](QUESTIONS.md#1020-只有两个键的键盘)

- **最优解**　质因子拆分求和　[Java](../algo-library/src/main/resources/lessons/ct1020-factor.algo) · [C++](../algo-library/src/main/resources/cpp/ct1020-factor.cpp) · [Python](../algo-library/src/main/resources/python/ct1020-factor.py)
  - 把一次全选复制与之后的连续粘贴看成一段，段的操作数恰好是长度的乘数。将合数乘数拆开不会变差，所以结果是全部质因子的和。
- 枚举最后一次复制前的长度　[Java](../algo-library/src/main/resources/lessons/ct1020-divisor.algo) · [C++](../algo-library/src/main/resources/cpp/ct1020-divisor.cpp) · [Python](../algo-library/src/main/resources/python/ct1020-divisor.py)

**CT 1035 · 1 次**　[441 · 排列硬币](https://leetcode.cn/problems/arranging-coins/)　·　简单　·　[题目与示例](QUESTIONS.md#1035-排列硬币)

- **最优解**　二次公式和整数复核　[Java](../algo-library/src/main/resources/lessons/ct1035-root.algo) · [C++](../algo-library/src/main/resources/cpp/ct1035-root.cpp) · [Python](../algo-library/src/main/resources/python/ct1035-root.py)
  - 前 k 行需要 k(k+1)/2 枚。解二次不等式得到最大整行数，再用长整数校验临界点，避免浮点舍入影响答案。
- 二分最后可行行数　[Java](../algo-library/src/main/resources/lessons/ct1035-binary.algo) · [C++](../algo-library/src/main/resources/cpp/ct1035-binary.cpp) · [Python](../algo-library/src/main/resources/python/ct1035-binary.py)

**CT 1051 · 1 次**　[390 · 消除游戏](https://leetcode.cn/problems/elimination-game/)　·　中等　·　[题目与示例](QUESTIONS.md#1051-消除游戏)

- **最优解**　跟踪首项步长与方向　[Java](../algo-library/src/main/resources/lessons/ct1051-head.algo) · [C++](../algo-library/src/main/resources/cpp/ct1051-head.cpp) · [Python](../algo-library/src/main/resources/python/ct1051-head.py)
  - 每轮剩下的数始终构成等差数列，间隔加倍。观察删除方向和剩余个数奇偶性就能判断最小元素是否会被删除。
- 反向编号逐层还原　[Java](../algo-library/src/main/resources/lessons/ct1051-mirror.algo) · [C++](../algo-library/src/main/resources/cpp/ct1051-mirror.cpp) · [Python](../algo-library/src/main/resources/python/ct1051-mirror.py)

**CT 1083 · 1 次**　[1104 · 二叉树寻路](https://leetcode.cn/problems/path-in-zigzag-labelled-binary-tree/)　·　中等　·　[题目与示例](QUESTIONS.md#1083-二叉树寻路)

- **最优解**　逐层镜像找父节点　[Java](../algo-library/src/main/resources/lessons/ct1083-mirror.algo) · [C++](../algo-library/src/main/resources/cpp/ct1083-mirror.cpp) · [Python](../algo-library/src/main/resources/python/ct1083-mirror.py)
  - 每层的编号区间固定，相邻两层编号方向恰好相反。把当前标签按层内中心镜像，再整除二，就可以直接求出父节点。
- 普通编号的二进制前缀　[Java](../algo-library/src/main/resources/lessons/ct1083-bits.algo) · [C++](../algo-library/src/main/resources/cpp/ct1083-bits.cpp) · [Python](../algo-library/src/main/resources/python/ct1083-bits.py)

**CT 1106 · 1 次**　[458 · 可怜的小猪](https://leetcode.cn/problems/poor-pigs/)　·　困难　·　[题目与示例](QUESTIONS.md#1106-可怜的小猪)

- **最优解**　多进制状态容量　[Java](../algo-library/src/main/resources/lessons/ct1106-states.algo) · [C++](../algo-library/src/main/resources/cpp/ct1106-states.cpp) · [Python](../algo-library/src/main/resources/python/ct1106-states.py)
  - 每只小猪的观察结果由若干个轮次和一个始终存活状态构成。计算所有小猪能区分的结果数，首次覆盖桶数就达到了理论下界。
- 按死亡数量分组计数　[Java](../algo-library/src/main/resources/lessons/ct1106-groups.algo) · [C++](../algo-library/src/main/resources/cpp/ct1106-groups.cpp) · [Python](../algo-library/src/main/resources/python/ct1106-groups.py)

**CT 1108 · 1 次**　[296 · 最佳的碰头地点](https://leetcode.cn/problems/best-meeting-point/)　·　困难　·　[题目与示例](QUESTIONS.md#1108-最佳的碰头地点)

- **最优解**　行列有序坐标配对　[Java](../algo-library/src/main/resources/lessons/ct1108-median.algo) · [C++](../algo-library/src/main/resources/cpp/ct1108-median.cpp) · [Python](../algo-library/src/main/resources/python/ct1108-median.py)
  - 曼哈顿距离等于行差和列差绝对值之和，行列可分别优化。一维绝对距离和在中位数处达到最小值。
- 前缀人数与距离递推　[Java](../algo-library/src/main/resources/lessons/ct1108-slope.algo) · [C++](../algo-library/src/main/resources/cpp/ct1108-slope.cpp) · [Python](../algo-library/src/main/resources/python/ct1108-slope.py)

**CT 1124 · 1 次**　[LCP 17 · 速算机器人](https://leetcode.cn/problems/nGK0Fy/)　·　简单　·　[题目与示例](QUESTIONS.md#1124-速算机器人)

- **最优解**　和的倍增规律　[Java](../algo-library/src/main/resources/lessons/ct1124-shift.algo) · [C++](../algo-library/src/main/resources/cpp/ct1124-shift.cpp) · [Python](../algo-library/src/main/resources/python/ct1124-shift.py)
  - 两种指令虽然修改的变量不同，但都会令两数之和翻倍。初始和是一，直接将一左移指令数位即可得到最终结果。
- 逐条执行赋值　[Java](../algo-library/src/main/resources/lessons/ct1124-simulate.algo) · [C++](../algo-library/src/main/resources/cpp/ct1124-simulate.cpp) · [Python](../algo-library/src/main/resources/python/ct1124-simulate.py)

**CT 1137 · 1 次**　[258 · 各位相加](https://leetcode.cn/problems/add-digits/)　·　简单　·　[题目与示例](QUESTIONS.md#1137-各位相加)

- **最优解**　模九数字根　[Java](../algo-library/src/main/resources/lessons/ct1137-root.algo) · [C++](../algo-library/src/main/resources/cpp/ct1137-root.cpp) · [Python](../algo-library/src/main/resources/python/ct1137-root.py)
  - 十的任意非负整数次幂除以九都余一，原数与它的数位和模九相同。正数最终得到一到九中的唯一同余值，零单独处理。
- 反复拆位求和　[Java](../algo-library/src/main/resources/lessons/ct1137-loop.algo) · [C++](../algo-library/src/main/resources/cpp/ct1137-loop.cpp) · [Python](../algo-library/src/main/resources/python/ct1137-loop.py)

**CT 1138 · 1 次**　[598 · 范围求和 II](https://leetcode.cn/problems/range-addition-ii/)　·　简单　·　[题目与示例](QUESTIONS.md#1138-范围求和-ii)

- **最优解**　公共矩形交集　[Java](../algo-library/src/main/resources/lessons/ct1138-intersect.algo) · [C++](../algo-library/src/main/resources/cpp/ct1138-intersect.cpp) · [Python](../algo-library/src/main/resources/python/ct1138-intersect.py)
  - 每次增加一的矩形都包含左上角。这个格子的值必然最大，其他格子只有在全部操作的公共区域内才能达到相同的值。
- 离散边界与二维差分　[Java](../algo-library/src/main/resources/lessons/ct1138-compress.algo) · [C++](../algo-library/src/main/resources/cpp/ct1138-compress.cpp) · [Python](../algo-library/src/main/resources/python/ct1138-compress.py)

**CT 1140 · 1 次**　[728 · 自除数](https://leetcode.cn/problems/self-dividing-numbers/)　·　简单　·　[题目与示例](QUESTIONS.md#1140-自除数)

- **最优解**　逐位整除检验　[Java](../algo-library/src/main/resources/lessons/ct1140-digits.algo) · [C++](../algo-library/src/main/resources/cpp/ct1140-digits.cpp) · [Python](../algo-library/src/main/resources/python/ct1140-digits.py)
  - 逐个检查候选整数，取出每一位并要求非零且能整除原数，遇到第一处不满足条件的数位就停止检查这个数。
- 按数位集合求最小公倍数　[Java](../algo-library/src/main/resources/lessons/ct1140-lcm.algo) · [C++](../algo-library/src/main/resources/cpp/ct1140-lcm.cpp) · [Python](../algo-library/src/main/resources/python/ct1140-lcm.py)

## 广度优先搜索

[返回分类索引](#分类索引)

**CT 12 · 334 次**　[102 · 二叉树层序遍历](https://leetcode.cn/problems/binary-tree-level-order-traversal/)　·　中等　·　[题目与示例](QUESTIONS.md#012-二叉树层序遍历)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/0102-binary-tree-level-order-traversal.html#_102-%E4%BA%8C%E5%8F%89%E6%A0%91%E7%9A%84%E5%B1%82%E5%BA%8F%E9%81%8D%E5%8E%86)

榜单原名为“二叉树的层序遍历”。

- **最优解**　队列分层遍历　[Java](../algo-library/src/main/resources/lessons/level.algo) · [C++](../algo-library/src/main/resources/cpp/level.cpp) · [Python](../algo-library/src/main/resources/python/level.py)
  - 输出本身就是从上到下的一层层节点。队列每轮锁定一层的数量，访问一次即可按目标顺序收集。
- 递归按深度分组　[Java](../algo-library/src/main/resources/lessons/level-dfs.algo) · [C++](../algo-library/src/main/resources/cpp/level-dfs.cpp) · [Python](../algo-library/src/main/resources/python/level-dfs.py)

**CT 21 · 273 次**　[103 · 二叉树的锯齿形层序遍历](https://leetcode.cn/problems/binary-tree-zigzag-level-order-traversal/)　·　中等　·　原新增　·　[题目与示例](QUESTIONS.md#021-二叉树的锯齿形层序遍历)

榜单原名为“二叉树的锯齿形层次遍历”。

- **最优解**　广度优先遍历与镜像下标　[Java](../algo-library/src/main/resources/lessons/zigzag-level.algo) · [C++](../algo-library/src/main/resources/cpp/zigzag-level.cpp) · [Python](../algo-library/src/main/resources/python/zigzag-level.py)
  - 队列按层读取，每个值直接写入正向或镜像下标。每个节点只需出队一次，也无需反转整层结果。
- 双端队列交替取放　[Java](../algo-library/src/main/resources/lessons/zigzag-deque.algo) · [C++](../algo-library/src/main/resources/cpp/zigzag-deque.cpp) · [Python](../algo-library/src/main/resources/python/zigzag-deque.py)
- 按深度收集后翻转奇数层　[Java](../algo-library/src/main/resources/lessons/zigzag-dfs.algo) · [C++](../algo-library/src/main/resources/cpp/zigzag-dfs.cpp) · [Python](../algo-library/src/main/resources/python/zigzag-dfs.py)

**CT 99 · 68 次**　[226 · 翻转二叉树](https://leetcode.cn/problems/invert-binary-tree/)　·　简单　·　[题目与示例](QUESTIONS.md#099-翻转二叉树)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/0226-invert-binary-tree.html)

- **最优解**　按层交换左右孩子　[Java](../algo-library/src/main/resources/lessons/invert.algo) · [C++](../algo-library/src/main/resources/cpp/invert.cpp) · [Python](../algo-library/src/main/resources/python/invert.py)
  - 每个节点只需交换左右孩子一次。队列版没有递归深度风险，空间随层宽变化。宽而浅的树也可选深度优先版本。
- 递归交换左右子树　[Java](../algo-library/src/main/resources/lessons/invert-dfs.algo) · [C++](../algo-library/src/main/resources/cpp/invert-dfs.cpp) · [Python](../algo-library/src/main/resources/python/invert-dfs.py)
- 显式栈交换孩子　[Java](../algo-library/src/main/resources/lessons/invert-stack.algo) · [C++](../algo-library/src/main/resources/cpp/invert-stack.cpp) · [Python](../algo-library/src/main/resources/python/invert-stack.py)

**CT 135 · 47 次**　[958 · 二叉树的完全性检验](https://leetcode.cn/problems/check-completeness-of-a-binary-tree/)　·　中等　·　[题目与示例](QUESTIONS.md#135-二叉树的完全性检验)

- **最优解**　层序扫描空位　[Java](../algo-library/src/main/resources/lessons/complete-gap.algo) · [C++](../algo-library/src/main/resources/cpp/complete-gap.cpp) · [Python](../algo-library/src/main/resources/python/complete-gap.py)
  - 按层序从左到右查看每个孩子。发现第一个空位就切换到只允许空位的阶段，之后遇到实节点立即否决。完全二叉树的层序槽位必为一段连续实节点和一段空位。
- 节点总数与堆下标　[Java](../algo-library/src/main/resources/lessons/complete-index.algo) · [C++](../algo-library/src/main/resources/cpp/complete-index.cpp) · [Python](../algo-library/src/main/resources/python/complete-index.py)

**CT 199 · 25 次**　[剑指 Offer 27 · LCR 144 · 二叉树的镜像](https://leetcode.cn/problems/er-cha-shu-de-jing-xiang-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#199-二叉树的镜像)

- **最优解**　按层交换左右孩子　[Java](../algo-library/src/main/resources/lessons/ct199-invert.algo) · [C++](../algo-library/src/main/resources/cpp/ct199-invert.cpp) · [Python](../algo-library/src/main/resources/python/ct199-invert.py)
  - 二叉树的镜像与翻转二叉树采用相同输入约定。每个节点只需交换左右孩子一次。队列版没有递归深度风险，空间随层宽变化。宽而浅的树也可选深度优先版本。
- 递归交换左右子树　[Java](../algo-library/src/main/resources/lessons/ct199-invert-dfs.algo) · [C++](../algo-library/src/main/resources/cpp/ct199-invert-dfs.cpp) · [Python](../algo-library/src/main/resources/python/ct199-invert-dfs.py)
- 显式栈交换孩子　[Java](../algo-library/src/main/resources/lessons/ct199-invert-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct199-invert-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct199-invert-stack.py)

**CT 213 · 23 次**　[111 · 二叉树的最小深度](https://leetcode.cn/problems/minimum-depth-of-binary-tree/)　·　简单　·　[题目与示例](QUESTIONS.md#213-二叉树的最小深度)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/0111-minimum-depth-of-binary-tree.html)

- **最优解**　层序首次遇到叶子　[Java](../algo-library/src/main/resources/lessons/min-depth-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/min-depth-bfs.cpp) · [Python](../algo-library/src/main/resources/python/min-depth-bfs.py)
  - 广度优先按深度从小到大处理节点。每次开始新一层时深度加一，遇到第一个左右孩子都为空的节点立即返回。所有更浅的节点已经先被检查且不是叶子，所以首个被发现的叶子必在最小可能深度上。
- 递归排除空分支　[Java](../algo-library/src/main/resources/lessons/min-depth-dfs.algo) · [C++](../algo-library/src/main/resources/cpp/min-depth-dfs.cpp) · [Python](../algo-library/src/main/resources/python/min-depth-dfs.py)

**CT 259 · 17 次**　[130 · 被围绕的区域](https://leetcode.cn/problems/surrounded-regions/)　·　中等　·　[题目与示例](QUESTIONS.md#259-被围绕的区域)　·　[代码随想录](https://programmercarl.com/algo/other/0130-surrounded-regions.html)

- **最优解**　边界多源广度优先搜索　[Java](../algo-library/src/main/resources/lessons/surrounded-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/surrounded-bfs.cpp) · [Python](../algo-library/src/main/resources/python/surrounded-bfs.py)
  - 从边缘所有的 O 同时出发，把能抵达的 O 标成临时安全状态。搜索结束后，仍为 O 的格子必然被包围，安全格再恢复成 O。一个区域只要和某个边缘格连通就应保留。
- 并查集连接虚拟边界　[Java](../algo-library/src/main/resources/lessons/surrounded-union.algo) · [C++](../algo-library/src/main/resources/cpp/surrounded-union.cpp) · [Python](../algo-library/src/main/resources/python/surrounded-union.py)

**CT 261 · 17 次**　[863 · 二叉树中所有距离为 K 的结点](https://leetcode.cn/problems/all-nodes-distance-k-in-binary-tree/)　·　中等　·　[题目与示例](QUESTIONS.md#261-二叉树中所有距离为-k-的结点)

- **最优解**　补充父指针后分层搜索　[Java](../algo-library/src/main/resources/lessons/tree-distance-parents.algo) · [C++](../algo-library/src/main/resources/cpp/tree-distance-parents.cpp) · [Python](../algo-library/src/main/resources/python/tree-distance-parents.py)
  - 先遍历树记录每个节点的父节点，并找到目标。随后从目标向左、右、父三个方向做广度优先搜索，恰好展开 k 层后读取当前队列。补上反向边后得到无向树，广度优先搜索第 d 层正好是最短距离 d 的节点。
- 递归回传距离并查旁支　[Java](../algo-library/src/main/resources/lessons/tree-distance-up.algo) · [C++](../algo-library/src/main/resources/cpp/tree-distance-up.cpp) · [Python](../algo-library/src/main/resources/python/tree-distance-up.py)

**CT 267 · 16 次**　[107 · 二叉树的层次遍历 II](https://leetcode.cn/problems/binary-tree-level-order-traversal-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#267-二叉树的层次遍历-ii)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/0102-binary-tree-level-order-traversal.html#_107-%E4%BA%8C%E5%8F%89%E6%A0%91%E7%9A%84%E5%B1%82%E6%AC%A1%E9%81%8D%E5%8E%86-ii)

- **最优解**　按层入队后翻转层次　[Java](../algo-library/src/main/resources/lessons/levels-up-queue.algo) · [C++](../algo-library/src/main/resources/cpp/levels-up-queue.cpp) · [Python](../algo-library/src/main/resources/python/levels-up-queue.py)
  - 按普通层序遍历收集每层结果，孩子始终先左后右入队。完成后只翻转外层列表。同一轮开始时的队列恰好含有一层的全部节点。
- 按深度收集后翻转　[Java](../algo-library/src/main/resources/lessons/levels-up-depth.algo) · [C++](../algo-library/src/main/resources/cpp/levels-up-depth.cpp) · [Python](../algo-library/src/main/resources/python/levels-up-depth.py)

**CT 280 · 15 次**　[994 · 腐烂的橘子](https://leetcode.cn/problems/rotting-oranges/)　·　中等　·　[题目与示例](QUESTIONS.md#280-腐烂的橘子)　·　[代码随想录](https://programmercarl.com/hot100/0994.rotting-oranges.html)

- **最优解**　多源队列分层扩散　[Java](../algo-library/src/main/resources/lessons/oranges.algo) · [C++](../algo-library/src/main/resources/cpp/oranges.cpp) · [Python](../algo-library/src/main/resources/python/oranges.py)
  - 所有初始腐烂位置同时入队。每个新鲜位置首次被访问的层数就是最早腐烂时间，格子最多入队一次。
- 时间戳逐轮扫描　[Java](../algo-library/src/main/resources/lessons/oranges-rounds.algo) · [C++](../algo-library/src/main/resources/cpp/oranges-rounds.cpp) · [Python](../algo-library/src/main/resources/python/oranges-rounds.py)

**CT 287 · 15 次**　[剑指 Offer 32 - III · LCR 151 · 从上到下打印二叉树 III](https://leetcode.cn/problems/cong-shang-dao-xia-da-yin-er-cha-shu-iii-lcof/)　·　中等　·　[题目与示例](QUESTIONS.md#287-从上到下打印二叉树-iii)

- **最优解**　广度优先遍历与镜像下标　[Java](../algo-library/src/main/resources/lessons/ct287-zigzag-level.algo) · [C++](../algo-library/src/main/resources/cpp/ct287-zigzag-level.cpp) · [Python](../algo-library/src/main/resources/python/ct287-zigzag-level.py)
  - 从上到下打印二叉树 III与二叉树的锯齿形层序遍历采用相同输入约定。队列按层读取，每个值直接写入正向或镜像下标。每个节点只需出队一次，也无需反转整层结果。
- 双端队列交替取放　[Java](../algo-library/src/main/resources/lessons/ct287-zigzag-deque.algo) · [C++](../algo-library/src/main/resources/cpp/ct287-zigzag-deque.cpp) · [Python](../algo-library/src/main/resources/python/ct287-zigzag-deque.py)
- 按深度收集后翻转奇数层　[Java](../algo-library/src/main/resources/lessons/ct287-zigzag-dfs.algo) · [C++](../algo-library/src/main/resources/cpp/ct287-zigzag-dfs.cpp) · [Python](../algo-library/src/main/resources/python/ct287-zigzag-dfs.py)

**CT 315 · 13 次**　[752 · 打开转盘锁](https://leetcode.cn/problems/open-the-lock/)　·　中等　·　[题目与示例](QUESTIONS.md#315-打开转盘锁)

- **最优解**　双向广搜扩展较小前沿　[Java](../algo-library/src/main/resources/lessons/lock-meet.algo) · [C++](../algo-library/src/main/resources/cpp/lock-meet.cpp) · [Python](../algo-library/src/main/resources/python/lock-meet.py)
  - 从起点和终点同时出发，每次只扩展当前数量更少的一层。下一步触及另一端的前沿，就得到最短路径长度。两个已搜索区域都按距离逐层扩大。
- 单向队列分层搜索　[Java](../algo-library/src/main/resources/lessons/lock-level.algo) · [C++](../algo-library/src/main/resources/cpp/lock-level.cpp) · [Python](../algo-library/src/main/resources/python/lock-level.py)

**CT 316 · 13 次**　[547 · 省份数量（原朋友圈）](https://leetcode.cn/problems/number-of-provinces/)　·　中等　·　[题目与示例](QUESTIONS.md#316-省份数量原朋友圈)

- **最优解**　逐分量广度搜索　[Java](../algo-library/src/main/resources/lessons/province-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/province-bfs.cpp) · [Python](../algo-library/src/main/resources/python/province-bfs.py)
  - 从每一个还没访问的城市开始，把所有可达邻居加入队列。新的搜索次数就是省份数。一次搜索只会通过已存在的连接扩展，且最终覆盖起点的所有间接邻居。
- 按大小合并并压缩路径　[Java](../algo-library/src/main/resources/lessons/province-union.algo) · [C++](../algo-library/src/main/resources/cpp/province-union.cpp) · [Python](../algo-library/src/main/resources/python/province-union.py)

**CT 323 · 12 次**　[127 · 单词接龙](https://leetcode.cn/problems/word-ladder/)　·　困难　·　[题目与示例](QUESTIONS.md#323-单词接龙)　·　[代码随想录](https://programmercarl.com/algo/other/0127-word-ladder.html)

- **最优解**　替换字符并双向搜索　[Java](../algo-library/src/main/resources/lessons/ladder-mutate.algo) · [C++](../algo-library/src/main/resources/cpp/ladder-mutate.cpp) · [Python](../algo-library/src/main/resources/python/ladder-mutate.py)
  - 用词典集合判断一次单字符改变是否合法。从两端交替选较小的一层逐位尝试字母，若遇到对侧已经访问的词就完成接龙。广搜每次只把一端的最短距离增加一。
- 逐词比较后分层入队　[Java](../algo-library/src/main/resources/lessons/ladder-difference.algo) · [C++](../algo-library/src/main/resources/cpp/ladder-difference.cpp) · [Python](../algo-library/src/main/resources/python/ladder-difference.py)

**CT 354 · 11 次**　[429 · N叉树的层序遍历](https://leetcode.cn/problems/n-ary-tree-level-order-traversal/)　·　中等　·　[题目与示例](QUESTIONS.md#354-n叉树的层序遍历)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/0102-binary-tree-level-order-traversal.html#_429-n%E5%8F%89%E6%A0%91%E7%9A%84%E5%B1%82%E5%BA%8F%E9%81%8D%E5%8E%86)

- **最优解**　队列按层取出　[Java](../algo-library/src/main/resources/lessons/nary-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/nary-bfs.cpp) · [Python](../algo-library/src/main/resources/python/nary-bfs.py)
  - 将根加入队列，每轮固定当前队列长度，把这一层的节点取出并按给定顺序把每个节点的孩子追加到队尾。前一层按照从左到右的顺序出队时，各孩子组追加的先后顺序正好等于下一层的遍历顺序。
- 深搜按层号收集　[Java](../algo-library/src/main/resources/lessons/nary-depth-groups.algo) · [C++](../algo-library/src/main/resources/cpp/nary-depth-groups.cpp) · [Python](../algo-library/src/main/resources/python/nary-depth-groups.py)

**CT 385 · 9 次**　[1293 · 网格中的最短路径](https://leetcode.cn/problems/shortest-path-in-a-grid-with-obstacles-elimination/)　·　困难　·　[题目与示例](QUESTIONS.md#385-网格中的最短路径)

- **最优解**　分层搜索与剩余次数剪枝　[Java](../algo-library/src/main/resources/lessons/grid-break-best.algo) · [C++](../algo-library/src/main/resources/cpp/grid-break-best.cpp) · [Python](../algo-library/src/main/resources/python/grid-break-best.py)
  - 按步数逐层向外搜索，每个格子记录之前到达它时最多还剩几次消除机会。如果新路径用时不短而且剩余次数不更多，就丢弃它。先进先出保证先发现的位置步数不大于当前候选。
- 坐标与预算联合判重　[Java](../algo-library/src/main/resources/lessons/grid-break-states.algo) · [C++](../algo-library/src/main/resources/cpp/grid-break-states.cpp) · [Python](../algo-library/src/main/resources/python/grid-break-states.py)

**CT 458 · 5 次**　[1091 · 二进制矩阵中的最短路径](https://leetcode.cn/problems/shortest-path-in-binary-matrix/)　·　中等　·　[题目与示例](QUESTIONS.md#458-二进制矩阵中的最短路径)

- **最优解**　八邻接广度优先搜索　[Java](../algo-library/src/main/resources/lessons/binary-path-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/binary-path-bfs.cpp) · [Python](../algo-library/src/main/resources/python/binary-path-bfs.py)
  - 从左上角开始按距离扩展，队列记录尚未处理的空格。发现新的空格时立即登记距离并入队。取到右下角时返回其距离。所有移动代价一致，先进先出保证格子第一次被发现时已经走了最短的路线。
- 切比雪夫距离引导的 A* 搜索　[Java](../algo-library/src/main/resources/lessons/binary-path-astar.algo) · [C++](../algo-library/src/main/resources/cpp/binary-path-astar.cpp) · [Python](../algo-library/src/main/resources/python/binary-path-astar.py)

**CT 486 · 5 次**　[1424 · 对角线遍历 II](https://leetcode.cn/problems/diagonal-traverse-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#486-对角线遍历-ii)

- **最优解**　行首引入下一行的广度优先搜索　[Java](../algo-library/src/main/resources/lessons/diagonal-row-heads.algo) · [C++](../algo-library/src/main/resources/cpp/diagonal-row-heads.cpp) · [Python](../algo-library/src/main/resources/python/diagonal-row-heads.py)
  - 让左上角入队。弹出行首时先引入下一行的行首，每个格子随后只把本行右邻居排入队尾。这样无需填补短行，也不会重复加入同一坐标。向右或在行首向下都会使行列和恰好增加一。
- 按行列和分桶再倒读　[Java](../algo-library/src/main/resources/lessons/diagonal-ragged-buckets.algo) · [C++](../algo-library/src/main/resources/cpp/diagonal-ragged-buckets.cpp) · [Python](../algo-library/src/main/resources/python/diagonal-ragged-buckets.py)

**CT 493 · 5 次**　[513 · 找树左下角的值](https://leetcode.cn/problems/find-bottom-left-tree-value/)　·　中等　·　[题目与示例](QUESTIONS.md#493-找树左下角的值)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/0513-find-bottom-left-tree-value.html)

- **最优解**　每层从右向左出队　[Java](../algo-library/src/main/resources/lessons/bottom-left-reverse.algo) · [C++](../algo-library/src/main/resources/cpp/bottom-left-reverse.cpp) · [Python](../algo-library/src/main/resources/python/bottom-left-reverse.py)
  - 从根开始做广度优先遍历，每个节点先将右孩子入队，再将左孩子入队。不断更新最近出队的值，队列清空时这个值就是最深层最左侧的值。队列保证深度单调不减。
- 左优先深搜记录首次新深度　[Java](../algo-library/src/main/resources/lessons/bottom-left-depth.algo) · [C++](../algo-library/src/main/resources/cpp/bottom-left-depth.cpp) · [Python](../algo-library/src/main/resources/python/bottom-left-depth.py)

**CT 494 · 5 次**　[785 · 判断二分图](https://leetcode.cn/problems/is-graph-bipartite/)　·　中等　·　[题目与示例](QUESTIONS.md#494-判断二分图)

- **最优解**　逐个连通分量交替染色　[Java](../algo-library/src/main/resources/lessons/bipartite-queue.algo) · [C++](../algo-library/src/main/resources/cpp/bipartite-queue.cpp) · [Python](../algo-library/src/main/resources/python/bipartite-queue.py)
  - 遍历所有尚未染色的起点，先给它分配第一组。沿队列向外扩展，未分组的邻居必须选择另一组。若邻居已经与当前点同组，立即判定失败。在同一连通分量中，起点的组一旦指定，沿每条边的分组就被强制确定。
- 递归传递邻居的目标颜色　[Java](../algo-library/src/main/resources/lessons/bipartite-depth.algo) · [C++](../algo-library/src/main/resources/cpp/bipartite-depth.cpp) · [Python](../algo-library/src/main/resources/python/bipartite-depth.py)
- 并查集合并同一顶点的所有邻居　[Java](../algo-library/src/main/resources/lessons/bipartite-union.algo) · [C++](../algo-library/src/main/resources/cpp/bipartite-union.cpp) · [Python](../algo-library/src/main/resources/python/bipartite-union.py)

**CT 507 · 4 次**　[1129 · 颜色交替的最短路径](https://leetcode.cn/problems/shortest-path-with-alternating-colors/)　·　中等　·　[题目与示例](QUESTIONS.md#507-颜色交替的最短路径)

- **最优解**　分色状态广度优先搜索　[Java](../algo-library/src/main/resources/lessons/ct507-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/ct507-bfs.cpp) · [Python](../algo-library/src/main/resources/python/ct507-bfs.py)
  - 按下一条允许的边色拆分每个节点。边长均为一，用队列只扩展首次到达的状态，时间与节点和边的总数成正比，代价是额外的邻接表。
- 轮流扫描两色边做松弛　[Java](../algo-library/src/main/resources/lessons/ct507-relax.algo) · [C++](../algo-library/src/main/resources/cpp/ct507-relax.cpp) · [Python](../algo-library/src/main/resources/python/ct507-relax.py)

**CT 522 · 4 次**　[LCP 09 · 最小跳跃次数](https://leetcode.cn/problems/zui-xiao-tiao-yue-ci-shu/)　·　困难　·　[题目与示例](QUESTIONS.md#522-最小跳跃次数)

- **最优解**　广搜与左跳前缀游标　[Java](../algo-library/src/main/resources/lessons/ct522-frontier.algo) · [C++](../algo-library/src/main/resources/cpp/ct522-frontier.cpp) · [Python](../algo-library/src/main/resources/python/ct522-frontier.py)
  - 每次弹射的代价相同，按层搜索能最先找到出口。向左跳跃的候选是嵌套前缀，用一个游标就能避免反复扫描，额外空间为线性。
- 从出口反复松弛代价　[Java](../algo-library/src/main/resources/lessons/ct522-cost.algo) · [C++](../algo-library/src/main/resources/cpp/ct522-cost.cpp) · [Python](../algo-library/src/main/resources/python/ct522-cost.py)

**CT 527 · 4 次**　[886 · 可能的二分法](https://leetcode.cn/problems/possible-bipartition/)　·　中等　·　[题目与示例](QUESTIONS.md#527-可能的二分法)

- **最优解**　邻接表分量染色　[Java](../algo-library/src/main/resources/lessons/ct527-paint.algo) · [C++](../algo-library/src/main/resources/cpp/ct527-paint.cpp) · [Python](../algo-library/src/main/resources/python/ct527-paint.py)
  - 把互斥关系看作无向边，按连通分量交替染色，每个顶点和每条边只处理常数次。需要邻接表，但比逐边重标整组更适合大图。
- 合并带符号的分量标签　[Java](../algo-library/src/main/resources/lessons/ct527-labels.algo) · [C++](../algo-library/src/main/resources/cpp/ct527-labels.cpp) · [Python](../algo-library/src/main/resources/python/ct527-labels.py)

**CT 548 · 4 次**　[剑指 Offer 13 · LCR 130 · 机器人的运动范围](https://leetcode.cn/problems/ji-qi-ren-de-yun-dong-fan-wei-lcof/)　·　中等　·　[题目与示例](QUESTIONS.md#548-机器人的运动范围)

- **最优解**　从原点扩展四邻域　[Java](../algo-library/src/main/resources/lessons/ct548-reach.algo) · [C++](../algo-library/src/main/resources/cpp/ct548-reach.cpp) · [Python](../algo-library/src/main/resources/python/ct548-reach.py)
  - 题目只关心从原点出发的连通区域。利用队列逐格检查四邻域，每个能到达的格子只入队一次，避免对其他孤立区域建边或合并集合。
- 按大小合并相邻区域　[Java](../algo-library/src/main/resources/lessons/ct548-union.algo) · [C++](../algo-library/src/main/resources/cpp/ct548-union.cpp) · [Python](../algo-library/src/main/resources/python/ct548-union.py)

**CT 549 · 4 次**　[967 · 连续差相同的数字](https://leetcode.cn/problems/numbers-with-same-consecutive-differences/)　·　中等　·　[题目与示例](QUESTIONS.md#549-连续差相同的数字)

- **最优解**　按位扩展合法前缀　[Java](../algo-library/src/main/resources/lessons/ct549-level.algo) · [C++](../algo-library/src/main/resources/cpp/ct549-level.cpp) · [Python](../algo-library/src/main/resources/python/ct549-level.py)
  - 逐位向右扩展合法前缀，末位加减指定差就得到至多两个候选。按小到大扩展可直接保持输出顺序，并避免枚举无效数字。
- 深度优先枚举末位　[Java](../algo-library/src/main/resources/lessons/ct549-dfs.algo) · [C++](../algo-library/src/main/resources/cpp/ct549-dfs.cpp) · [Python](../algo-library/src/main/resources/python/ct549-dfs.py)

**CT 560 · 4 次**　[582 · 杀死进程](https://leetcode.cn/problems/kill-process/)　·　中等　·　[题目与示例](QUESTIONS.md#560-杀死进程)

- **最优解**　子进程表逐层扩展　[Java](../algo-library/src/main/resources/lessons/ct560-tree.algo) · [C++](../algo-library/src/main/resources/cpp/ct560-tree.cpp) · [Python](../algo-library/src/main/resources/python/ct560-tree.py)
  - 进程形成一棵树，构建父进程到子进程的索引后，从目标节点向下遍历即可找到所有后代。需要存储索引，但不必反复沿各自的父链检查。
- 逐个进程追溯父链　[Java](../algo-library/src/main/resources/lessons/ct560-parents.algo) · [C++](../algo-library/src/main/resources/cpp/ct560-parents.cpp) · [Python](../algo-library/src/main/resources/python/ct560-parents.py)

**CT 569 · 3 次**　[827 · 最大人工岛](https://leetcode.cn/problems/making-a-large-island/)　·　困难　·　[题目与示例](QUESTIONS.md#569-最大人工岛)　·　[代码随想录](https://programmercarl.com/algo/other/0827-making-a-large-island.html)

- **最优解**　岛屿编号与相邻去重　[Java](../algo-library/src/main/resources/lessons/ct569-labels.algo) · [C++](../algo-library/src/main/resources/cpp/ct569-labels.cpp) · [Python](../algo-library/src/main/resources/python/ct569-labels.py)
  - 先将每片岛屿标成独立编号并记录面积，之后尝试填海只需合并至多四个不同编号。用线性于格数的额外存储换取每格常数次检查。
- 逐个水格试填并搜索　[Java](../algo-library/src/main/resources/lessons/ct569-try.algo) · [C++](../algo-library/src/main/resources/cpp/ct569-try.cpp) · [Python](../algo-library/src/main/resources/python/ct569-try.py)

**CT 581 · 3 次**　[542 · 01 矩阵](https://leetcode.cn/problems/01-matrix/)　·　中等　·　[题目与示例](QUESTIONS.md#581-01-矩阵)

- **最优解**　多源广搜寻找最近零格　[Java](../algo-library/src/main/resources/lessons/ct581-zeros.algo) · [C++](../algo-library/src/main/resources/cpp/ct581-zeros.cpp) · [Python](../algo-library/src/main/resources/python/ct581-zeros.py)
  - 把所有零同时作为源点，一次广搜就能按距离分层覆盖整个矩阵，无需为每个一重复找零。时间与格数成正比，额外保存一个队列。
- 正反两遍传递距离　[Java](../algo-library/src/main/resources/lessons/ct581-passes.algo) · [C++](../algo-library/src/main/resources/cpp/ct581-passes.cpp) · [Python](../algo-library/src/main/resources/python/ct581-passes.py)

**CT 583 · 3 次**　[721 · 账户合并](https://leetcode.cn/problems/accounts-merge/)　·　中等　·　[题目与示例](QUESTIONS.md#583-账户合并)

- **最优解**　邮箱连边与连通分量　[Java](../algo-library/src/main/resources/lessons/ct583-contacts.algo) · [C++](../algo-library/src/main/resources/cpp/ct583-contacts.cpp) · [Python](../algo-library/src/main/resources/python/ct583-contacts.py)
  - 把共用邮箱的账户连接起来，每个邮箱只需连回首次出现的账户。按连通分量合并能完整处理间接关联，额外保存线性数量的联系边。
- 按首次账户编号合并集合　[Java](../algo-library/src/main/resources/lessons/ct583-roots.algo) · [C++](../algo-library/src/main/resources/cpp/ct583-roots.cpp) · [Python](../algo-library/src/main/resources/python/ct583-roots.py)

**CT 588 · 3 次**　[841 · 钥匙和房间](https://leetcode.cn/problems/keys-and-rooms/)　·　中等　·　[题目与示例](QUESTIONS.md#588-钥匙和房间)　·　[代码随想录](https://programmercarl.com/algo/other/0841-keys-and-rooms.html)

- **最优解**　队列逐间收集钥匙　[Java](../algo-library/src/main/resources/lessons/ct588-keys.algo) · [C++](../algo-library/src/main/resources/cpp/ct588-keys.cpp) · [Python](../algo-library/src/main/resources/python/ct588-keys.py)
  - 一把钥匙只需在第一次进入房间时检查。队列记录已经能进入但还没翻找钥匙的房间，可在线性时间内完成遍历，避免每轮重查旧钥匙。
- 反复扩充可进入集合　[Java](../algo-library/src/main/resources/lessons/ct588-rounds.algo) · [C++](../algo-library/src/main/resources/cpp/ct588-rounds.cpp) · [Python](../algo-library/src/main/resources/python/ct588-rounds.py)

**CT 589 · 3 次**　[1162 · 地图分析](https://leetcode.cn/problems/as-far-from-land-as-possible/)　·　中等　·　[题目与示例](QUESTIONS.md#589-地图分析)

- **最优解**　多源广搜从陆地向外扩展　[Java](../algo-library/src/main/resources/lessons/ct589-land.algo) · [C++](../algo-library/src/main/resources/cpp/ct589-land.cpp) · [Python](../algo-library/src/main/resources/python/ct589-land.py)
  - 所有陆地同时入队，每个海格第一次被访问时就知道最近陆地距离。只需一次按层扩展即可找到最大的最近距离，开销与地图格数成正比。
- 正反两遍传递距离　[Java](../algo-library/src/main/resources/lessons/ct589-passes.algo) · [C++](../algo-library/src/main/resources/cpp/ct589-passes.cpp) · [Python](../algo-library/src/main/resources/python/ct589-passes.py)

**CT 598 · 3 次**　[934 · 最短的桥](https://leetcode.cn/problems/shortest-bridge/)　·　中等　·　[题目与示例](QUESTIONS.md#598-最短的桥)

- **最优解**　整岛出发分层扩张　[Java](../algo-library/src/main/resources/lessons/ct598-waves.algo) · [C++](../algo-library/src/main/resources/cpp/ct598-waves.cpp) · [Python](../algo-library/src/main/resources/python/ct598-waves.py)
  - 从第一座岛的所有格子同时扩展，遇到另一座岛时得到最少需要翻转的水格数。每格至多入队常数次，避免成对枚举两座岛上的全部陆格。
- 枚举跨岛端点距离　[Java](../algo-library/src/main/resources/lessons/ct598-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/ct598-pairs.cpp) · [Python](../algo-library/src/main/resources/python/ct598-pairs.py)

**CT 599 · 3 次**　[417 · 太平洋大西洋水流问题](https://leetcode.cn/problems/pacific-atlantic-water-flow/)　·　中等　·　[题目与示例](QUESTIONS.md#599-太平洋大西洋水流问题)　·　[代码随想录](https://programmercarl.com/algo/other/0417-pacific-atlantic-water-flow.html)

- **最优解**　从两片海岸逆流扩展　[Java](../algo-library/src/main/resources/lessons/ct599-reverse.algo) · [C++](../algo-library/src/main/resources/cpp/ct599-reverse.cpp) · [Python](../algo-library/src/main/resources/python/ct599-reverse.py)
  - 从两片海洋的边界反向寻找所有能流入它们的格子，两次线性搜索后取交集，避免从每个格子重复计算相同的下坡路线。
- 逐个水源顺流验证　[Java](../algo-library/src/main/resources/lessons/ct599-down.algo) · [C++](../algo-library/src/main/resources/cpp/ct599-down.cpp) · [Python](../algo-library/src/main/resources/python/ct599-down.py)

**CT 604 · 3 次**　[773 · 滑动谜题](https://leetcode.cn/problems/sliding-puzzle/)　·　困难　·　[题目与示例](QUESTIONS.md#604-滑动谜题)

- **最优解**　双向逐层相遇　[Java](../algo-library/src/main/resources/lessons/ct604-meet.algo) · [C++](../algo-library/src/main/resources/cpp/ct604-meet.cpp) · [Python](../algo-library/src/main/resources/python/ct604-meet.py)
  - 滑动一步和撤销一步代价相同，可以从初始和目标两端按层推进，前沿相遇即得到最少步数，通常比单端展开更少的棋盘。
- 棋盘单向广搜　[Java](../algo-library/src/main/resources/lessons/ct604-breadth.algo) · [C++](../algo-library/src/main/resources/cpp/ct604-breadth.cpp) · [Python](../algo-library/src/main/resources/python/ct604-breadth.py)

**CT 612 · 3 次**　[314 · 二叉树的垂直遍历](https://leetcode.cn/problems/binary-tree-vertical-order-traversal/)　·　中等　·　[题目与示例](QUESTIONS.md#612-二叉树的垂直遍历)

- **最优解**　层序分列追加　[Java](../algo-library/src/main/resources/lessons/ct612-level.algo) · [C++](../algo-library/src/main/resources/cpp/ct612-level.cpp) · [Python](../algo-library/src/main/resources/python/ct612-level.py)
  - 按层从左向右访问时，同一列的节点自然按深度和左右先后出现。分列保存后从最小列到最大列输出，避免同坐标按值误排。
- 先序分列与稳定行排序　[Java](../algo-library/src/main/resources/lessons/ct612-stable.algo) · [C++](../algo-library/src/main/resources/cpp/ct612-stable.cpp) · [Python](../algo-library/src/main/resources/python/ct612-stable.py)

**CT 614 · 3 次**　[490 · 迷宫](https://leetcode.cn/problems/the-maze/)　·　中等　·　[题目与示例](QUESTIONS.md#614-迷宫)

- **最优解**　停点广度搜索　[Java](../algo-library/src/main/resources/lessons/ct614-queue.algo) · [C++](../algo-library/src/main/resources/cpp/ct614-queue.cpp) · [Python](../algo-library/src/main/resources/python/ct614-queue.py)
  - 只把能够停住的位置放入队列，每个停点仅展开一次。分层查看四个方向的滚动终点，便于识别经过目标却停不下来的情形。
- 停点深度搜索　[Java](../algo-library/src/main/resources/lessons/ct614-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct614-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct614-stack.py)

**CT 625 · 3 次**　[剑指 Offer 32 - II · LCR 150 · 从上到下打印二叉树 II](https://leetcode.cn/problems/cong-shang-dao-xia-da-yin-er-cha-shu-ii-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#625-从上到下打印二叉树-ii)

- **最优解**　队列分层遍历　[Java](../algo-library/src/main/resources/lessons/ct625-level.algo) · [C++](../algo-library/src/main/resources/cpp/ct625-level.cpp) · [Python](../algo-library/src/main/resources/python/ct625-level.py)
  - 按行输出意味着先处理完整一层再到下一层。记录层开始时的队列长度，刚加入的孩子自然会留到下一轮。
- 递归按深度分组　[Java](../algo-library/src/main/resources/lessons/ct625-level-dfs.algo) · [C++](../algo-library/src/main/resources/cpp/ct625-level-dfs.cpp) · [Python](../algo-library/src/main/resources/python/ct625-level-dfs.py)

**CT 636 · 3 次**　[1654 · 到家的最少跳跃次数](https://leetcode.cn/problems/minimum-jumps-to-reach-home/)　·　中等　·　[题目与示例](QUESTIONS.md#636-到家的最少跳跃次数)

- **最优解**　方向状态广搜　[Java](../algo-library/src/main/resources/lessons/ct636-states.algo) · [C++](../algo-library/src/main/resources/cpp/ct636-states.cpp) · [Python](../algo-library/src/main/resources/python/ct636-states.py)
  - 用位置和上一步方向组成状态，区分下一步是否还能后跳。每次跳跃计一次，广度优先搜索首次到达家时给出最少次数。
- 分层可达集合　[Java](../algo-library/src/main/resources/lessons/ct636-layers.algo) · [C++](../algo-library/src/main/resources/cpp/ct636-layers.cpp) · [Python](../algo-library/src/main/resources/python/ct636-layers.py)

**CT 637 · 3 次**　[1245 · 树的直径](https://leetcode.cn/problems/tree-diameter/)　·　中等　·　[题目与示例](QUESTIONS.md#637-树的直径)

- **最优解**　两次搜索确定端点　[Java](../algo-library/src/main/resources/lessons/ct637-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/ct637-bfs.cpp) · [Python](../algo-library/src/main/resources/python/ct637-bfs.py)
  - 在无向树中两点间的简单路径唯一。任取起点进行一次广度优先搜索找到直径端点，再从该端点搜索到最远层就能得到直径。
- 逐轮剥叶累计长度　[Java](../algo-library/src/main/resources/lessons/ct637-peel.algo) · [C++](../algo-library/src/main/resources/cpp/ct637-peel.cpp) · [Python](../algo-library/src/main/resources/python/ct637-peel.py)

**CT 639 · 3 次**　[733 · 图像渲染](https://leetcode.cn/problems/flood-fill/)　·　简单　·　[题目与示例](QUESTIONS.md#639-图像渲染)

- **最优解**　队列原地染色　[Java](../algo-library/src/main/resources/lessons/ct639-paint.algo) · [C++](../algo-library/src/main/resources/cpp/ct639-paint.cpp) · [Python](../algo-library/src/main/resources/python/ct639-paint.py)
  - 发现与起点连通的同色像素后立即改色，并把它放入队列。新颜色同时充当访问标记，每个像素至多被加入一次。
- 多轮连通标记　[Java](../algo-library/src/main/resources/lessons/ct639-spread.algo) · [C++](../algo-library/src/main/resources/cpp/ct639-spread.cpp) · [Python](../algo-library/src/main/resources/python/ct639-spread.py)

**CT 655 · 3 次**　[1302 · 层数最深叶子节点的和](https://leetcode.cn/problems/deepest-leaves-sum/)　·　中等　·　[题目与示例](QUESTIONS.md#655-层数最深叶子节点的和)

- **最优解**　逐层覆盖求和　[Java](../algo-library/src/main/resources/lessons/ct655-level.algo) · [C++](../algo-library/src/main/resources/cpp/ct655-level.cpp) · [Python](../algo-library/src/main/resources/python/ct655-level.py)
  - 最深层不可能存在非叶节点。逐层遍历并在每层开始时清零，队列耗尽后保留下来的和就是所有最深叶子的和。
- 深度优先更新最深记录　[Java](../algo-library/src/main/resources/lessons/ct655-depth.algo) · [C++](../algo-library/src/main/resources/cpp/ct655-depth.cpp) · [Python](../algo-library/src/main/resources/python/ct655-depth.py)

**CT 682 · 2 次**　[515 · 在每个树行中找最大值](https://leetcode.cn/problems/find-largest-value-in-each-tree-row/)　·　中等　·　[题目与示例](QUESTIONS.md#682-在每个树行中找最大值)

- **最优解**　逐层扫描求最大值　[Java](../algo-library/src/main/resources/lessons/ct682-level.algo) · [C++](../algo-library/src/main/resources/cpp/ct682-level.cpp) · [Python](../algo-library/src/main/resources/python/ct682-level.py)
  - 答案按层排列，因此每轮固定本层节点数量，逐个比较并追加一次最大值。下一层的孩子在队尾等候，不会提前参与比较。
- 递归按深度更新　[Java](../algo-library/src/main/resources/lessons/ct682-depth.algo) · [C++](../algo-library/src/main/resources/cpp/ct682-depth.cpp) · [Python](../algo-library/src/main/resources/python/ct682-depth.py)

**CT 735 · 2 次**　[1020 · 飞地的数量](https://leetcode.cn/problems/number-of-enclaves/)　·　中等　·　[题目与示例](QUESTIONS.md#735-飞地的数量)　·　[代码随想录](https://programmercarl.com/algo/other/1020-number-of-enclaves.html)

- **最优解**　边界多源广搜　[Java](../algo-library/src/main/resources/lessons/ct735-coast.algo) · [C++](../algo-library/src/main/resources/cpp/ct735-coast.cpp) · [Python](../algo-library/src/main/resources/python/ct735-coast.py)
  - 从所有边界陆格同时向内扩展，删掉的恰好是可以走出地图的陆格。余下的每个陆格都属于飞地，每格只需处理一次。
- 逐岛栈式遍历　[Java](../algo-library/src/main/resources/lessons/ct735-islands.algo) · [C++](../algo-library/src/main/resources/cpp/ct735-islands.cpp) · [Python](../algo-library/src/main/resources/python/ct735-islands.py)

**CT 771 · 2 次**　[1345 · 跳跃游戏 IV](https://leetcode.cn/problems/jump-game-iv/)　·　困难　·　[题目与示例](QUESTIONS.md#771-跳跃游戏-iv)

- **最优解**　同值分组广搜　[Java](../algo-library/src/main/resources/lessons/ct771-groups.algo) · [C++](../algo-library/src/main/resources/cpp/ct771-groups.cpp) · [Python](../algo-library/src/main/resources/python/ct771-groups.py)
  - 把相同数值的所有下标提前分组。广搜第一次展开一个值时已经能访问其整组，之后无需再次扫描，避免大量重复值触发平方级搜索。
- 隐式图逐点检查　[Java](../algo-library/src/main/resources/lessons/ct771-implicit.algo) · [C++](../algo-library/src/main/resources/cpp/ct771-implicit.cpp) · [Python](../algo-library/src/main/resources/python/ct771-implicit.py)

**CT 780 · 2 次**　[1240 · 铺瓷砖](https://leetcode.cn/problems/tiling-a-rectangle-with-the-fewest-squares/)　·　困难　·　[题目与示例](QUESTIONS.md#780-铺瓷砖)

- **最优解**　轮廓状态分层搜索　[Java](../algo-library/src/main/resources/lessons/ct780-skyline.algo) · [C++](../algo-library/src/main/resources/cpp/ct780-skyline.cpp) · [Python](../algo-library/src/main/resources/python/ct780-skyline.py)
  - 把每列从底部连续铺好的高度作为状态。从最低的最左空格尝试所有能放下的正方形，按已用砖数逐层扩展。镜像高度可以合并，首次铺满就是最少块数。
- 行位图与面积界限回溯　[Java](../algo-library/src/main/resources/lessons/ct780-cover.algo) · [C++](../algo-library/src/main/resources/cpp/ct780-cover.cpp) · [Python](../algo-library/src/main/resources/python/ct780-cover.py)

**CT 804 · 2 次**　[剑指 Offer 32 - I · LCR 149 · 从上到下打印二叉树](https://leetcode.cn/problems/cong-shang-dao-xia-da-yin-er-cha-shu-lcof/)　·　中等　·　[题目与示例](QUESTIONS.md#804-从上到下打印二叉树)

- **最优解**　队列按左右顺序展开　[Java](../algo-library/src/main/resources/lessons/ct804-queue.algo) · [C++](../algo-library/src/main/resources/cpp/ct804-queue.cpp) · [Python](../algo-library/src/main/resources/python/ct804-queue.py)
  - 要求把每一层从左到右直接接在前一层之后，先进先出队列的出队顺序恰好一致，无需记录层界。
- 深度分组后顺序拼接　[Java](../algo-library/src/main/resources/lessons/ct804-depth.algo) · [C++](../algo-library/src/main/resources/cpp/ct804-depth.cpp) · [Python](../algo-library/src/main/resources/python/ct804-depth.py)

**CT 823 · 2 次**　[面试题 17.22 · 单词转换](https://leetcode.cn/problems/word-transformer-lcci/)　·　中等　·　[题目与示例](QUESTIONS.md#823-单词转换)

- **最优解**　逐层搜索与前驱回溯　[Java](../algo-library/src/main/resources/lessons/ct823-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/ct823-bfs.cpp) · [Python](../algo-library/src/main/resources/python/ct823-bfs.py)
  - 把每个单词当作一个点，恰好相差一个字母的两个点才能相连。广度搜索时记录首次发现各点的前驱，找到目标就能反推整条转换链。
- 反向距离松弛　[Java](../algo-library/src/main/resources/lessons/ct823-relax.algo) · [C++](../algo-library/src/main/resources/cpp/ct823-relax.cpp) · [Python](../algo-library/src/main/resources/python/ct823-relax.py)

**CT 824 · 2 次**　[529 · 扫雷游戏](https://leetcode.cn/problems/minesweeper/)　·　中等　·　[题目与示例](QUESTIONS.md#824-扫雷游戏)

- **最优解**　按需统计与队列展开　[Java](../algo-library/src/main/resources/lessons/ct824-queue.algo) · [C++](../algo-library/src/main/resources/cpp/ct824-queue.cpp) · [Python](../algo-library/src/main/resources/python/ct824-queue.py)
  - 从点击处逐层展开，只在没有相邻地雷时加入周围未翻开的空格。对每个新位置只入队一次，就能沿着实际揭示顺序展示棋盘变化。
- 预计算雷数与区域扩散　[Java](../algo-library/src/main/resources/lessons/ct824-spread.algo) · [C++](../algo-library/src/main/resources/cpp/ct824-spread.cpp) · [Python](../algo-library/src/main/resources/python/ct824-spread.py)

**CT 834 · 2 次**　[637 · 二叉树的层平均值](https://leetcode.cn/problems/average-of-levels-in-binary-tree/)　·　简单　·　[题目与示例](QUESTIONS.md#834-二叉树的层平均值)

- **最优解**　固定层宽求平均　[Java](../algo-library/src/main/resources/lessons/ct834-queue.algo) · [C++](../algo-library/src/main/resources/cpp/ct834-queue.cpp) · [Python](../algo-library/src/main/resources/python/ct834-queue.py)
  - 队列在每轮开始时恰好装着一层的节点，固定队列长度后即可直接求和并除以这层的节点数，不需要再维护各层的计数表。
- 递归按深度统计　[Java](../algo-library/src/main/resources/lessons/ct834-depth.algo) · [C++](../algo-library/src/main/resources/cpp/ct834-depth.cpp) · [Python](../algo-library/src/main/resources/python/ct834-depth.py)

**CT 840 · 2 次**　[815 · 公交路线](https://leetcode.cn/problems/bus-routes/)　·　困难　·　[题目与示例](QUESTIONS.md#840-公交路线)

- **最优解**　站点索引与线路扩展　[Java](../algo-library/src/main/resources/lessons/ct840-stops.algo) · [C++](../algo-library/src/main/resources/cpp/ct840-stops.cpp) · [Python](../algo-library/src/main/resources/python/ct840-stops.py)
  - 车费按上车次数计，同一条循环线路能到达其中任意站点。给每个站点建立线路索引，再按乘车次数逐层搜索，每条线路只需第一次遇到时展开。
- 换乘图多源搜索　[Java](../algo-library/src/main/resources/lessons/ct840-routes.algo) · [C++](../algo-library/src/main/resources/cpp/ct840-routes.cpp) · [Python](../algo-library/src/main/resources/python/ct840-routes.py)

**CT 871 · 1 次**　[1298 · 你能从盒子里获得的最大糖果数](https://leetcode.cn/problems/maximum-candies-you-can-get-from-boxes/)　·　困难　·　[题目与示例](QUESTIONS.md#871-你能从盒子里获得的最大糖果数)

- **最优解**　条件齐备时入队　[Java](../algo-library/src/main/resources/lessons/ct871-queue.algo) · [C++](../algo-library/src/main/resources/cpp/ct871-queue.cpp) · [Python](../algo-library/src/main/resources/python/ct871-queue.py)
  - 能打开一个盒子必须同时满足已经拿到它、已经解锁它。把这两个条件分别记录，不论钥匙和盒子谁先到，都可以在条件齐备时安排开盒。
- 反复扫描可开盒子　[Java](../algo-library/src/main/resources/lessons/ct871-scan.algo) · [C++](../algo-library/src/main/resources/cpp/ct871-scan.cpp) · [Python](../algo-library/src/main/resources/python/ct871-scan.py)

**CT 874 · 1 次**　[1034 · 边框着色](https://leetcode.cn/problems/coloring-a-border/)　·　中等　·　[题目与示例](QUESTIONS.md#874-边框着色)

- **最优解**　广搜记录边框　[Java](../algo-library/src/main/resources/lessons/ct874-queue.algo) · [C++](../algo-library/src/main/resources/cpp/ct874-queue.cpp) · [Python](../algo-library/src/main/resources/python/ct874-queue.py)
  - 以给定位置为起点搜索同色连通块，观察每个格子的四个方向。只有缺少同色邻居的格子才着色，先标记再改色可以避免污染后续判断。
- 合并同色相邻格　[Java](../algo-library/src/main/resources/lessons/ct874-union.algo) · [C++](../algo-library/src/main/resources/cpp/ct874-union.cpp) · [Python](../algo-library/src/main/resources/python/ct874-union.py)

**CT 890 · 1 次**　[1236 · 网络爬虫](https://leetcode.cn/problems/web-crawler/)　·　中等　·　[题目与示例](QUESTIONS.md#890-网络爬虫)

- **最优解**　离线站内广度搜索　[Java](../algo-library/src/main/resources/lessons/ct890-queue.algo) · [C++](../algo-library/src/main/resources/cpp/ct890-queue.cpp) · [Python](../algo-library/src/main/resources/python/ct890-queue.py)
  - 从给定网页开始，用队列保存新发现的站内页面。先核对完整主机名，再对网址去重，可避免循环链接和站外中转造成的错误访问。
- 站内可达矩阵　[Java](../algo-library/src/main/resources/lessons/ct890-closure.algo) · [C++](../algo-library/src/main/resources/cpp/ct890-closure.cpp) · [Python](../algo-library/src/main/resources/python/ct890-closure.py)

**CT 915 · 1 次**　[286 · 墙与门](https://leetcode.cn/problems/walls-and-gates/)　·　中等　·　[题目与示例](QUESTIONS.md#915-墙与门)

- **最优解**　所有门同时入队　[Java](../algo-library/src/main/resources/lessons/ct915-gates.algo) · [C++](../algo-library/src/main/resources/cpp/ct915-gates.cpp) · [Python](../algo-library/src/main/resources/python/ct915-gates.py)
  - 所有门到自身的距离都是零。把它们同时入队，广度搜索就会按离最近门的距离逐层填充空房间，每个房间只需写一次。
- 反复松弛相邻距离　[Java](../algo-library/src/main/resources/lessons/ct915-relax.algo) · [C++](../algo-library/src/main/resources/cpp/ct915-relax.cpp) · [Python](../algo-library/src/main/resources/python/ct915-relax.py)

**CT 975 · 1 次**　[690 · 员工的重要性](https://leetcode.cn/problems/employee-importance/)　·　简单　·　[题目与示例](QUESTIONS.md#975-员工的重要性)

- **最优解**　按直属下属向下搜索　[Java](../algo-library/src/main/resources/lessons/ct975-queue.algo) · [C++](../algo-library/src/main/resources/cpp/ct975-queue.cpp) · [Python](../algo-library/src/main/resources/python/ct975-queue.py)
  - 按上级建立直属下属列表，从指定员工开始向下搜索。每名员工最多有一位上级，访问到的每个成员都只需计入一次。
- 逐人追溯上级　[Java](../algo-library/src/main/resources/lessons/ct975-ancestors.algo) · [C++](../algo-library/src/main/resources/cpp/ct975-ancestors.cpp) · [Python](../algo-library/src/main/resources/python/ct975-ancestors.py)

**CT 1004 · 1 次**　[面试题 04.01 · 节点间通路](https://leetcode.cn/problems/route-between-nodes-lcci/)　·　中等　·　[题目与示例](QUESTIONS.md#1004-节点间通路)

- **最优解**　起点队列扩展　[Java](../algo-library/src/main/resources/lessons/ct1004-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/ct1004-bfs.cpp) · [Python](../algo-library/src/main/resources/python/ct1004-bfs.py)
  - 有向图可能存在回路和重边。用邻接表按出边搜索，每个顶点在首次发现时标记，既能及时发现目标也能避免重复扩展。
- 终点逆向传播　[Java](../algo-library/src/main/resources/lessons/ct1004-reverse.algo) · [C++](../algo-library/src/main/resources/cpp/ct1004-reverse.cpp) · [Python](../algo-library/src/main/resources/python/ct1004-reverse.py)

**CT 1034 · 1 次**　[1376 · 通知所有员工所需的时间](https://leetcode.cn/problems/time-needed-to-inform-all-employees/)　·　中等　·　[题目与示例](QUESTIONS.md#1034-通知所有员工所需的时间)

- **最优解**　沿下属表传递到达时间　[Java](../algo-library/src/main/resources/lessons/ct1034-queue.algo) · [C++](../algo-library/src/main/resources/cpp/ct1034-queue.cpp) · [Python](../algo-library/src/main/resources/python/ct1034-queue.py)
  - 自上而下构建直属下属表，总负责人从零时刻发起通知。把到达时间沿每条边传递一次，避免逐个员工反复查询整条管理链。
- 逆向追溯与记忆化　[Java](../algo-library/src/main/resources/lessons/ct1034-memo.algo) · [C++](../algo-library/src/main/resources/cpp/ct1034-memo.cpp) · [Python](../algo-library/src/main/resources/python/ct1034-memo.py)

**CT 1049 · 1 次**　[993 · 二叉树的堂兄弟节点](https://leetcode.cn/problems/cousins-in-binary-tree/)　·　简单　·　[题目与示例](QUESTIONS.md#1049-二叉树的堂兄弟节点)

- **最优解**　按层寻找目标父节点　[Java](../algo-library/src/main/resources/lessons/ct1049-level.algo) · [C++](../algo-library/src/main/resources/cpp/ct1049-level.cpp) · [Python](../algo-library/src/main/resources/python/ct1049-level.py)
  - 逐层扫描孩子时直接记录两个目标的父节点。只要一层出现任一目标，就能在该层结束时决定答案，无需建立整棵树的父表。
- 递归记录父值和深度　[Java](../algo-library/src/main/resources/lessons/ct1049-dfs.algo) · [C++](../algo-library/src/main/resources/cpp/ct1049-dfs.cpp) · [Python](../algo-library/src/main/resources/python/ct1049-dfs.py)

**CT 1077 · 1 次**　[1361 · 验证二叉树](https://leetcode.cn/problems/validate-binary-tree-nodes/)　·　中等　·　[题目与示例](QUESTIONS.md#1077-验证二叉树)

- **最优解**　唯一根与覆盖检查　[Java](../algo-library/src/main/resources/lessons/ct1077-root.algo) · [C++](../algo-library/src/main/resources/cpp/ct1077-root.cpp) · [Python](../algo-library/src/main/resources/python/ct1077-root.py)
  - 先统计每个孩子被引用的次数，找出唯一根并排除多个父亲。再从根遍历一次检查覆盖范围，避免误收独立环。
- 并查集逐边排环　[Java](../algo-library/src/main/resources/lessons/ct1077-union.algo) · [C++](../algo-library/src/main/resources/cpp/ct1077-union.cpp) · [Python](../algo-library/src/main/resources/python/ct1077-union.py)

**CT 1103 · 1 次**　[126 · 单词接龙 II](https://leetcode.cn/problems/word-ladder-ii/)　·　困难　·　[题目与示例](QUESTIONS.md#1103-单词接龙-ii)

- **最优解**　保存同层路径的广搜　[Java](../algo-library/src/main/resources/lessons/ct1103-paths.algo) · [C++](../algo-library/src/main/resources/cpp/ct1103-paths.cpp) · [Python](../algo-library/src/main/resources/python/ct1103-paths.py)
  - 队列按路径长度扩展，记录每个词首次到达的层数并允许同层再次进入。这样既避免环，也不会丢掉通向同一个中间词的不同最短前缀。
- 全点距离与最短后缀　[Java](../algo-library/src/main/resources/lessons/ct1103-floyd.algo) · [C++](../algo-library/src/main/resources/cpp/ct1103-floyd.cpp) · [Python](../algo-library/src/main/resources/python/ct1103-floyd.py)

**CT 1110 · 1 次**　[854 · 相似度为 K 的字符串](https://leetcode.cn/problems/k-similar-strings/)　·　困难　·　[题目与示例](QUESTIONS.md#1110-相似度为-k-的字符串)

- **最优解**　首错位分层搜索　[Java](../algo-library/src/main/resources/lessons/ct1110-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/ct1110-bfs.cpp) · [Python](../algo-library/src/main/resources/python/ct1110-bfs.py)
  - 交换两个位置可视为等权状态边。每次优先修正最靠左的错位字符，只尝试能补齐这个位置的候选，广度优先搜索即可找到最少交换次数。
- 下界剪枝深度搜索　[Java](../algo-library/src/main/resources/lessons/ct1110-bound.algo) · [C++](../algo-library/src/main/resources/cpp/ct1110-bound.cpp) · [Python](../algo-library/src/main/resources/python/ct1110-bound.py)

**CT 1127 · 1 次**　[1306 · 跳跃游戏 III](https://leetcode.cn/problems/jump-game-iii/)　·　中等　·　[题目与示例](QUESTIONS.md#1127-跳跃游戏-iii)

- **最优解**　从起点广度优先搜索　[Java](../algo-library/src/main/resources/lessons/ct1127-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/ct1127-bfs.cpp) · [Python](../algo-library/src/main/resources/python/ct1127-bfs.py)
  - 每个下标至多提供两条跳跃边。只扩展首次发现的下标，就能在线性时间内判断从起点是否能到达任意零值位置。
- 从零反向传播　[Java](../algo-library/src/main/resources/lessons/ct1127-reverse.algo) · [C++](../algo-library/src/main/resources/cpp/ct1127-reverse.cpp) · [Python](../algo-library/src/main/resources/python/ct1127-reverse.py)

## 双指针

[返回分类索引](#分类索引)

**CT 6 · 499 次**　[15 · 三数之和](https://leetcode.cn/problems/3sum/)　·　中等　·　[题目与示例](QUESTIONS.md#006-三数之和)　·　[代码随想录](https://programmercarl.com/algo/hash-table/0015-3sum.html)

- **最优解**　排序与双指针去重　[Java](../algo-library/src/main/resources/lessons/three-sum.algo) · [C++](../algo-library/src/main/resources/cpp/three-sum.cpp) · [Python](../algo-library/src/main/resources/python/three-sum.py)
  - 固定首项后，排序让余下两个指针只需相向移动。整体为平方时间，也可以就地跳过重复值，不必再维护去重集合。
- 固定首项与哈希匹配　[Java](../algo-library/src/main/resources/lessons/three-hash.algo) · [C++](../algo-library/src/main/resources/cpp/three-hash.cpp) · [Python](../algo-library/src/main/resources/python/three-hash.py)
- 有序三层枚举　[Java](../algo-library/src/main/resources/lessons/three-enum.algo) · [C++](../algo-library/src/main/resources/cpp/three-enum.cpp) · [Python](../algo-library/src/main/resources/python/three-enum.py)

**CT 14 · 308 次**　[88 · 合并两个有序数组](https://leetcode.cn/problems/merge-sorted-array/)　·　简单　·　[题目与示例](QUESTIONS.md#014-合并两个有序数组)

- **最优解**　从尾端反向归并　[Java](../algo-library/src/main/resources/lessons/merge-arrays.algo) · [C++](../algo-library/src/main/resources/cpp/merge-arrays.cpp) · [Python](../algo-library/src/main/resources/python/merge-arrays.py)
  - 题目已在第一个数组尾部留足空间。从后面写入较大值可以避开未读数据，线性合并且无需副本。
- 复制后正向归并　[Java](../algo-library/src/main/resources/lessons/merge-arrays-copy.algo) · [C++](../algo-library/src/main/resources/cpp/merge-arrays-copy.cpp) · [Python](../algo-library/src/main/resources/python/merge-arrays-copy.py)
- 拼接排序　[Java](../algo-library/src/main/resources/lessons/merge-arrays-sort.algo) · [C++](../algo-library/src/main/resources/cpp/merge-arrays-sort.cpp) · [Python](../algo-library/src/main/resources/python/merge-arrays-sort.py)

**CT 30 · 203 次**　[42 · 接雨水](https://leetcode.cn/problems/trapping-rain-water/)　·　困难　·　[题目与示例](QUESTIONS.md#030-接雨水)　·　[代码随想录](https://programmercarl.com/algo/monotonic-stack/0042-trapping-rain-water.html)

- **最优解**　双指针与两侧最高值　[Java](../algo-library/src/main/resources/lessons/rain.algo) · [C++](../algo-library/src/main/resources/cpp/rain.cpp) · [Python](../algo-library/src/main/resources/python/rain.py)
  - 两端较低的一侧已经有足够高的另一边，可以立即确定水量。左右指针合计处理每根柱一次，不需要前后缀表。
- 左右最高柱预处理　[Java](../algo-library/src/main/resources/lessons/rain-table.algo) · [C++](../algo-library/src/main/resources/cpp/rain-table.cpp) · [Python](../algo-library/src/main/resources/python/rain-table.py)
- 单调栈分层结算　[Java](../algo-library/src/main/resources/lessons/rain-stack.algo) · [C++](../algo-library/src/main/resources/cpp/rain-stack.cpp) · [Python](../algo-library/src/main/resources/python/rain-stack.py)

**CT 32 · 203 次**　[160 · 相交链表](https://leetcode.cn/problems/intersection-of-two-linked-lists/)　·　简单　·　[题目与示例](QUESTIONS.md#032-相交链表)　·　[代码随想录](https://programmercarl.com/hot100/0160.intersection-of-two-linked-lists.html)

- **最优解**　交换起点消除长度差　[Java](../algo-library/src/main/resources/lessons/intersection.algo) · [C++](../algo-library/src/main/resources/cpp/intersection.cpp) · [Python](../algo-library/src/main/resources/python/intersection.py)
  - 两个读头分别走完两条链，自动抵消到交点之前的长度差。无需保存访问集合，也无需提前统计两条链的长度。
- 记录首链节点集合　[Java](../algo-library/src/main/resources/lessons/intersection-set.algo) · [C++](../algo-library/src/main/resources/cpp/intersection-set.cpp) · [Python](../algo-library/src/main/resources/python/intersection-set.py)
- 按长度差对齐　[Java](../algo-library/src/main/resources/lessons/intersection-length.algo) · [C++](../algo-library/src/main/resources/cpp/intersection-length.cpp) · [Python](../algo-library/src/main/resources/python/intersection-length.py)

**CT 39 · 167 次**　[165 · 比较版本号](https://leetcode.cn/problems/compare-version-numbers/)　·　中等　·　原新增　·　[题目与示例](QUESTIONS.md#039-比较版本号)

- **最优解**　双指针逐段去零比较　[Java](../algo-library/src/main/resources/lessons/compare-version.algo) · [C++](../algo-library/src/main/resources/cpp/compare-version.cpp) · [Python](../algo-library/src/main/resources/python/compare-version.py)
  - 版本段可能长于整数类型的范围。跳过前导零，按有效长度和字符顺序比较，每个字符只需访问常数次，避免数值溢出。
- 分段后按长度和字典序比较　[Java](../algo-library/src/main/resources/lessons/version-split.algo) · [C++](../algo-library/src/main/resources/cpp/version-split.cpp) · [Python](../algo-library/src/main/resources/python/version-split.py)

**CT 59 · 107 次**　[151 · 反转字符串中的单词](https://leetcode.cn/problems/reverse-words-in-a-string/)　·　中等　·　原新增　·　[题目与示例](QUESTIONS.md#059-反转字符串中的单词)　·　[代码随想录](https://programmercarl.com/algo/string/0151-reverse-words-in-a-string.html)

榜单原名为“翻转字符串里的单词”。

- **最优解**　从右向左按区间追加　[Java](../algo-library/src/main/resources/lessons/reverse-words.algo) · [C++](../algo-library/src/main/resources/cpp/reverse-words.cpp) · [Python](../algo-library/src/main/resources/python/reverse-words.py)
  - 从尾部定位单词后直接按原方向追加，输出时顺便统一分隔空格。每个字符只扫描常数次，也不必创建完整单词列表。
- 单词表逆序拼接　[Java](../algo-library/src/main/resources/lessons/words-split.algo) · [C++](../algo-library/src/main/resources/cpp/words-split.cpp) · [Python](../algo-library/src/main/resources/python/words-split.py)
- 整体反转再逐词还原　[Java](../algo-library/src/main/resources/lessons/words-flip.algo) · [C++](../algo-library/src/main/resources/cpp/words-flip.cpp) · [Python](../algo-library/src/main/resources/python/words-flip.py)

**CT 98 · 68 次**　[283 · 移动零](https://leetcode.cn/problems/move-zeroes/)　·　简单　·　[题目与示例](QUESTIONS.md#098-移动零)　·　[代码随想录](https://programmercarl.com/algo/other/0283-move-zeroes.html)

- **最优解**　双指针稳定前移　[Java](../algo-library/src/main/resources/lessons/move-zero.algo) · [C++](../algo-library/src/main/resources/cpp/move-zero.cpp) · [Python](../algo-library/src/main/resources/python/move-zero.py)
  - 写指针前方始终是顺序不变的非零项。一次扫描就能把它们和零分开，额外空间为常数。先覆盖后补零也同阶。
- 向前覆盖再补零　[Java](../algo-library/src/main/resources/lessons/zero-fill.algo) · [C++](../algo-library/src/main/resources/cpp/zero-fill.cpp) · [Python](../algo-library/src/main/resources/python/zero-fill.py)
- 缓冲区稳定收集　[Java](../algo-library/src/main/resources/lessons/zero-buffer.algo) · [C++](../algo-library/src/main/resources/cpp/zero-buffer.cpp) · [Python](../algo-library/src/main/resources/python/zero-buffer.py)

**CT 106 · 59 次**　[11 · 盛最多水的容器](https://leetcode.cn/problems/container-with-most-water/)　·　中等　·　[题目与示例](QUESTIONS.md#106-盛最多水的容器)　·　[代码随想录](https://programmercarl.com/hot100/0011.container-with-most-water.html)

- **最优解**　两端相向移动短板　[Java](../algo-library/src/main/resources/lessons/container.algo) · [C++](../algo-library/src/main/resources/cpp/container.cpp) · [Python](../algo-library/src/main/resources/python/container.py)
  - 水位受短板限制，移动长板只会缩小宽度而无法突破当前上限，因此每次都能排除一端。
- 枚举两侧挡板　[Java](../algo-library/src/main/resources/lessons/container-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/container-pairs.cpp) · [Python](../algo-library/src/main/resources/python/container-pairs.py)

**CT 116 · 55 次**　[16 · 最接近的三数之和](https://leetcode.cn/problems/3sum-closest/)　·　中等　·　[题目与示例](QUESTIONS.md#116-最接近的三数之和)

- **最优解**　排序后固定一项并夹逼　[Java](../algo-library/src/main/resources/lessons/three-closest.algo) · [C++](../algo-library/src/main/resources/cpp/three-closest.cpp) · [Python](../algo-library/src/main/resources/python/three-closest.py)
  - 固定排序后的第一项，另两项从两端向内靠拢。和偏小则增大左项，和偏大则减小右项。和偏小时，固定左项并减小右项只会离目标更远。
- 按下标枚举三元组　[Java](../algo-library/src/main/resources/lessons/three-closest-scan.algo) · [C++](../algo-library/src/main/resources/cpp/three-closest-scan.cpp) · [Python](../algo-library/src/main/resources/python/three-closest-scan.py)

**CT 124 · 49 次**　[75 · 颜色分类](https://leetcode.cn/problems/sort-colors/)　·　中等　·　[题目与示例](QUESTIONS.md#124-颜色分类)　·　[代码随想录](https://programmercarl.com/hot100/0075.sort-colors.html)

- **最优解**　荷兰国旗三段划分　[Java](../algo-library/src/main/resources/lessons/sort-colors.algo) · [C++](../algo-library/src/main/resources/cpp/sort-colors.cpp) · [Python](../algo-library/src/main/resources/python/sort-colors.py)
  - 两个边界分别收集零和二，每个元素经过常数次交换就能就位，完成一次线性扫描即可。
- 计数后依次写回　[Java](../algo-library/src/main/resources/lessons/colors-buckets.algo) · [C++](../algo-library/src/main/resources/cpp/colors-buckets.cpp) · [Python](../algo-library/src/main/resources/python/colors-buckets.py)

**CT 133 · 47 次**　[26 · 删除排序数组中的重复项](https://leetcode.cn/problems/remove-duplicates-from-sorted-array/)　·　简单　·　[题目与示例](QUESTIONS.md#133-删除排序数组中的重复项)

- **最优解**　快慢指针压缩前缀　[Java](../algo-library/src/main/resources/lessons/dedup.algo) · [C++](../algo-library/src/main/resources/cpp/dedup.cpp) · [Python](../algo-library/src/main/resources/python/dedup.py)
  - 重复值连续出现，只需和去重前缀末项比较，扫描一次即可原地压缩，无需额外集合。
- 按相等段跳跃　[Java](../algo-library/src/main/resources/lessons/dedup-runs.algo) · [C++](../algo-library/src/main/resources/cpp/dedup-runs.cpp) · [Python](../algo-library/src/main/resources/python/dedup-runs.py)

**CT 138 · 44 次**　[125 · 验证回文串](https://leetcode.cn/problems/valid-palindrome/)　·　简单　·　[题目与示例](QUESTIONS.md#138-验证回文串)

- **最优解**　两端跳过非字母数字　[Java](../algo-library/src/main/resources/lessons/ascii-palindrome.algo) · [C++](../algo-library/src/main/resources/cpp/ascii-palindrome.cpp) · [Python](../algo-library/src/main/resources/python/ascii-palindrome.py)
  - 左右指针从字符串两端出发，各自跳过不参与比较的符号。将有效字符转为同一大小写后配对比较。每轮结束时区间以外的所有有效字符都已成对相等。
- 构造清洗串并反转　[Java](../algo-library/src/main/resources/lessons/ascii-palindrome-clean.algo) · [C++](../algo-library/src/main/resources/cpp/ascii-palindrome-clean.cpp) · [Python](../algo-library/src/main/resources/python/ascii-palindrome-clean.py)

**CT 178 · 30 次**　[611 · 有效三角形的个数](https://leetcode.cn/problems/valid-triangle-number/)　·　中等　·　[题目与示例](QUESTIONS.md#178-有效三角形的个数)

- **最优解**　固定最长边后双指针计数　[Java](../algo-library/src/main/resources/lessons/triangle-count-ends.algo) · [C++](../algo-library/src/main/resources/cpp/triangle-count-ends.cpp) · [Python](../algo-library/src/main/resources/python/triangle-count-ends.py)
  - 排序后倒序固定最长边。若最小候选与较大候选之和已经足够，就把这段内所有可行较小边一次计入，否则增大较小边。排序后只需检查最小两边之和严格大于最长边。
- 固定短边后二分首个无效值　[Java](../algo-library/src/main/resources/lessons/triangle-count-search.algo) · [C++](../algo-library/src/main/resources/cpp/triangle-count-search.cpp) · [Python](../algo-library/src/main/resources/python/triangle-count-search.py)

**CT 180 · 30 次**　[剑指 Offer 21 · LCR 139 · 调整数组顺序使奇数位于偶数前面](https://leetcode.cn/problems/diao-zheng-shu-zu-shun-xu-shi-qi-shu-wei-yu-ou-shu-qian-mian-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#180-调整数组顺序使奇数位于偶数前面)

- **最优解**　左右指针对向交换　[Java](../algo-library/src/main/resources/lessons/odds-partition.algo) · [C++](../algo-library/src/main/resources/cpp/odds-partition.cpp) · [Python](../algo-library/src/main/resources/python/odds-partition.py)
  - 左侧跳过所有已就位的奇数，右侧跳过已就位的偶数。若还存在错放的一对数就交换，再继续向中间扫描。两个指针之前和之后的区间始终分别只含奇数和偶数。
- 两遍收集稳定分组　[Java](../algo-library/src/main/resources/lessons/odds-stable.algo) · [C++](../algo-library/src/main/resources/cpp/odds-stable.cpp) · [Python](../algo-library/src/main/resources/python/odds-stable.py)

**CT 194 · 25 次**　[344 · 反转字符串](https://leetcode.cn/problems/reverse-string/)　·　简单　·　[题目与示例](QUESTIONS.md#194-反转字符串)　·　[代码随想录](https://programmercarl.com/algo/string/0344-reverse-string.html)

- **最优解**　左右指针原地交换　[Java](../algo-library/src/main/resources/lessons/reverse-chars-ends.algo) · [C++](../algo-library/src/main/resources/cpp/reverse-chars-ends.cpp) · [Python](../algo-library/src/main/resources/python/reverse-chars-ends.py)
  - 从首尾向中间成对交换。两端字符到达最终位置后，同时向内移一步，直到指针相遇或交叉。每轮开始时未处理区间外的全部字符都已在镜像位置。
- 显式栈逆序回填　[Java](../algo-library/src/main/resources/lessons/reverse-chars-stack.algo) · [C++](../algo-library/src/main/resources/cpp/reverse-chars-stack.cpp) · [Python](../algo-library/src/main/resources/python/reverse-chars-stack.py)

**CT 211 · 23 次**　[18 · 四数之和](https://leetcode.cn/problems/4sum/)　·　中等　·　[题目与示例](QUESTIONS.md#211-四数之和)　·　[代码随想录](https://programmercarl.com/algo/hash-table/0018-4sum.html)

- **最优解**　固定两项与双指针夹逼　[Java](../algo-library/src/main/resources/lessons/four-sum-pointers.algo) · [C++](../algo-library/src/main/resources/cpp/four-sum-pointers.cpp) · [Python](../algo-library/src/main/resources/python/four-sum-pointers.py)
  - 排序后依次固定前两个数，在剩余后缀两端向中间移动。和过小就增大左项，过大则减小右项，命中后同时跳过重复值。排序保证指针移动可以一次排除一批不可能的组合。
- 三层枚举与末次位置表　[Java](../algo-library/src/main/resources/lessons/four-sum-lookup.algo) · [C++](../algo-library/src/main/resources/cpp/four-sum-lookup.cpp) · [Python](../algo-library/src/main/resources/python/four-sum-lookup.py)

**CT 214 · 23 次**　[443 · 压缩字符串](https://leetcode.cn/problems/string-compression/)　·　中等　·　[题目与示例](QUESTIONS.md#214-压缩字符串)

- **最优解**　读写指针与高位除数　[Java](../algo-library/src/main/resources/lessons/compress-run-place.algo) · [C++](../algo-library/src/main/resources/cpp/compress-run-place.cpp) · [Python](../algo-library/src/main/resources/python/compress-run-place.py)
  - 先找出一整段连续字符，再写一份字符。若次数大于一，找出它的最高十进制位权，从高位向低位把次数逐字写回。长度为 L 的一段压缩后最多仍有 L 格，所以写指针永远不会覆盖下一段尚未读取的字符。
- 按段构造缓冲区后写回　[Java](../algo-library/src/main/resources/lessons/compress-run-extra.algo) · [C++](../algo-library/src/main/resources/cpp/compress-run-extra.cpp) · [Python](../algo-library/src/main/resources/python/compress-run-extra.py)

**CT 221 · 21 次**　[80 · 删除排序数组中的重复项 II](https://leetcode.cn/problems/remove-duplicates-from-sorted-array-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#221-删除排序数组中的重复项-ii)

- **最优解**　与已写入的倒数第二项比较　[Java](../algo-library/src/main/resources/lessons/dedupe-twice.algo) · [C++](../algo-library/src/main/resources/cpp/dedupe-twice.cpp) · [Python](../algo-library/src/main/resources/python/dedupe-twice.py)
  - 读指针顺序取值。若已写入项不足两个，或新数与写指针前两格的值不相等，就允许写入并前移写指针。已写前缀非递减，若倒数第二项已经等于新数，最后两项必定都等于它。
- 整段计数再写回　[Java](../algo-library/src/main/resources/lessons/dedupe-runs.algo) · [C++](../algo-library/src/main/resources/cpp/dedupe-runs.cpp) · [Python](../algo-library/src/main/resources/python/dedupe-runs.py)

**CT 263 · 17 次**　[167 · 两数之和 II - 输入有序数组](https://leetcode.cn/problems/two-sum-ii-input-array-is-sorted/)　·　简单　·　[题目与示例](QUESTIONS.md#263-两数之和-ii---输入有序数组)

- **最优解**　相向双指针　[Java](../algo-library/src/main/resources/lessons/two-sorted-ends.algo) · [C++](../algo-library/src/main/resources/cpp/two-sorted-ends.cpp) · [Python](../algo-library/src/main/resources/python/two-sorted-ends.py)
  - 分别从最小项与最大项开始。两数和过小就增大左项，过大则减小右项，相等时把两个零基下标各加一返回。和过小时，左项和任何更小的右项都达不到目标。
- 逐项固定后二分补数　[Java](../algo-library/src/main/resources/lessons/two-sorted-search.algo) · [C++](../algo-library/src/main/resources/cpp/two-sorted-search.cpp) · [Python](../algo-library/src/main/resources/python/two-sorted-search.py)

**CT 265 · 17 次**　[557 · 反转字符串中的单词 III](https://leetcode.cn/problems/reverse-words-in-a-string-iii/)　·　简单　·　[题目与示例](QUESTIONS.md#265-反转字符串中的单词-iii)

- **最优解**　分段后在字符数组中对换　[Java](../algo-library/src/main/resources/lessons/words-reverse-ends.algo) · [C++](../algo-library/src/main/resources/cpp/words-reverse-ends.cpp) · [Python](../algo-library/src/main/resources/python/words-reverse-ends.py)
  - 先找到当前非空格段的右边界，再从段首和段尾向中间交换字符。跳过分隔空格后，从下一个位置继续。各单词区间互不相交。
- 遇到空格弹空字符栈　[Java](../algo-library/src/main/resources/lessons/words-reverse-stack.algo) · [C++](../algo-library/src/main/resources/cpp/words-reverse-stack.cpp) · [Python](../algo-library/src/main/resources/python/words-reverse-stack.py)

**CT 270 · 16 次**　[977 · 有序数组的平方](https://leetcode.cn/problems/squares-of-a-sorted-array/)　·　简单　·　[题目与示例](QUESTIONS.md#270-有序数组的平方)　·　[代码随想录](https://programmercarl.com/algo/array/0977-squares-of-a-sorted-array.html)

- **最优解**　两端取最大平方倒序写入　[Java](../algo-library/src/main/resources/lessons/square-ends.algo) · [C++](../algo-library/src/main/resources/cpp/square-ends.cpp) · [Python](../algo-library/src/main/resources/python/square-ends.py)
  - 比较区间首尾两数的平方，把较大者写入结果最后一个空位，再把对应指针向内移。有序区间中绝对值最大的元素必位于两端之一。
- 从正负分界双路归并　[Java](../algo-library/src/main/resources/lessons/square-halves.algo) · [C++](../algo-library/src/main/resources/cpp/square-halves.cpp) · [Python](../algo-library/src/main/resources/python/square-halves.py)

**CT 295 · 14 次**　[680 · 验证回文字符串 Ⅱ](https://leetcode.cn/problems/valid-palindrome-ii/)　·　简单　·　[题目与示例](QUESTIONS.md#295-验证回文字符串-ⅱ)

- **最优解**　首次失配时分两支　[Java](../algo-library/src/main/resources/lessons/near-palindrome-ends.algo) · [C++](../algo-library/src/main/resources/cpp/near-palindrome-ends.cpp) · [Python](../algo-library/src/main/resources/python/near-palindrome-ends.py)
  - 从两端跳过已经相同的字符。第一次发现失配时，只可能删掉左边或右边的那个字符，分别用双指针检查余下范围。若两端不同且只允许删除一个字符，删除中间其他字符不能改变这对失配。
- 逐个枚举删除位置　[Java](../algo-library/src/main/resources/lessons/near-palindrome-try.algo) · [C++](../algo-library/src/main/resources/cpp/near-palindrome-try.cpp) · [Python](../algo-library/src/main/resources/python/near-palindrome-try.py)

**CT 345 · 11 次**　[986 · 区间列表的交集](https://leetcode.cn/problems/interval-list-intersections/)　·　中等　·　[题目与示例](QUESTIONS.md#345-区间列表的交集)

- **最优解**　先移走右端更早的区间　[Java](../algo-library/src/main/resources/lessons/interval-meet.algo) · [C++](../algo-library/src/main/resources/cpp/interval-meet.cpp) · [Python](../algo-library/src/main/resources/python/interval-meet.py)
  - 同时查看两组当前区间。公共段从较大左端开始，到较小右端结束。输出有效交集后，先移走右端更早的一方。较早结束的区间不可能再碰到另一组后面的区间，因此可以安全丢弃。
- 固定一区间后逐段筛选　[Java](../algo-library/src/main/resources/lessons/interval-enumerate.algo) · [C++](../algo-library/src/main/resources/cpp/interval-enumerate.cpp) · [Python](../algo-library/src/main/resources/python/interval-enumerate.py)

**CT 347 · 11 次**　[905 · 按奇偶排序数组](https://leetcode.cn/problems/sort-array-by-parity/)　·　简单　·　[题目与示例](QUESTIONS.md#347-按奇偶排序数组)

- **最优解**　两侧指针交换错位值　[Java](../algo-library/src/main/resources/lessons/evens-inplace.algo) · [C++](../algo-library/src/main/resources/cpp/evens-inplace.cpp) · [Python](../algo-library/src/main/resources/python/evens-inplace.py)
  - 左指针越过偶数，右指针越过奇数。两侧都停下且尚未相遇时，将这对错位的数交换到各自应在的一侧。指针外的左侧只包含偶数，右侧只包含奇数，每次交换把一个偶数和一个奇数同时归位。
- 依次写入两类元素　[Java](../algo-library/src/main/resources/lessons/evens-stable.algo) · [C++](../algo-library/src/main/resources/cpp/evens-stable.cpp) · [Python](../algo-library/src/main/resources/python/evens-stable.py)

**CT 364 · 10 次**　[392 · 判断子序列](https://leetcode.cn/problems/is-subsequence/)　·　简单　·　[题目与示例](QUESTIONS.md#364-判断子序列)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/0392-is-subsequence.html)

- **最优解**　双指针向前匹配　[Java](../algo-library/src/main/resources/lessons/subsequence-forward.algo) · [C++](../algo-library/src/main/resources/cpp/subsequence-forward.cpp) · [Python](../algo-library/src/main/resources/python/subsequence-forward.py)
  - 从左向右检查文本。每个待匹配的字符都选择当前位置之后第一个与它相同的字符，然后继续尝试下一个字符。选择最早的可用位置不会减少后缀中的可选字符。
- 字符位置表与二分匹配　[Java](../algo-library/src/main/resources/lessons/subsequence-positions.algo) · [C++](../algo-library/src/main/resources/cpp/subsequence-positions.cpp) · [Python](../algo-library/src/main/resources/python/subsequence-positions.py)

**CT 474 · 5 次**　[633 · 平方数之和](https://leetcode.cn/problems/sum-of-square-numbers/)　·　中等　·　[题目与示例](QUESTIONS.md#474-平方数之和)

- **最优解**　两端逼近平方和　[Java](../algo-library/src/main/resources/lessons/square-pair-pointers.algo) · [C++](../algo-library/src/main/resources/cpp/square-pair-pointers.cpp) · [Python](../algo-library/src/main/resources/python/square-pair-pointers.py)
  - 只考虑非负数，左端从零、右端从不超过目标平方根的最大整数开始。若两数平方和偏小就增加左端，偏大就减少右端，恰好相等便成功。在非负区间平方函数单调。
- 枚举较小根与余量开方　[Java](../algo-library/src/main/resources/lessons/square-pair-remainder.algo) · [C++](../algo-library/src/main/resources/cpp/square-pair-remainder.cpp) · [Python](../algo-library/src/main/resources/python/square-pair-remainder.py)

**CT 487 · 5 次**　[27 · 移除元素](https://leetcode.cn/problems/remove-element/)　·　简单　·　[题目与示例](QUESTIONS.md#487-移除元素)　·　[代码随想录](https://programmercarl.com/algo/array/0027-remove-element.html)

- **最优解**　快慢指针稳定覆盖　[Java](../algo-library/src/main/resources/lessons/remove-value-write.algo) · [C++](../algo-library/src/main/resources/cpp/remove-value-write.cpp) · [Python](../algo-library/src/main/resources/python/remove-value-write.py)
  - 快指针顺序检查原数组，慢指针指向下一个保留位置。遇到目标值就让快指针越过，否则把当前值写到慢指针位置并递增保留长度。慢指针之前的内容始终依次保存已读部分中的全部非目标元素。
- 用尾元素填补空位　[Java](../algo-library/src/main/resources/lessons/remove-value-tail.algo) · [C++](../algo-library/src/main/resources/cpp/remove-value-tail.cpp) · [Python](../algo-library/src/main/resources/python/remove-value-tail.py)

**CT 489 · 5 次**　[面试题 01.05 · 一次编辑](https://leetcode.cn/problems/one-away-lcci/)　·　中等　·　[题目与示例](QUESTIONS.md#489-一次编辑)

- **最优解**　首次失配后重新对齐　[Java](../algo-library/src/main/resources/lessons/edit-once-scan.algo) · [C++](../algo-library/src/main/resources/cpp/edit-once-scan.cpp) · [Python](../algo-library/src/main/resources/python/edit-once-scan.py)
  - 同步比较两串。首次不同时，若等长就分别跳过一个字符，否则只跳过较长串的一个字符。剩余部分必须完全匹配，再遇到失配就返回失败。长度之差决定允许的编辑种类。
- 去掉公共前缀与后缀　[Java](../algo-library/src/main/resources/lessons/edit-once-trim.algo) · [C++](../algo-library/src/main/resources/cpp/edit-once-trim.cpp) · [Python](../algo-library/src/main/resources/python/edit-once-trim.py)

**CT 499 · 5 次**　[剑指 Offer 58 - I · LCR 181 · 翻转单词顺序](https://leetcode.cn/problems/fan-zhuan-dan-ci-shun-xu-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#499-翻转单词顺序)

- **最优解**　从右向左按区间追加　[Java](../algo-library/src/main/resources/lessons/ct499-reverse-words.algo) · [C++](../algo-library/src/main/resources/cpp/ct499-reverse-words.cpp) · [Python](../algo-library/src/main/resources/python/ct499-reverse-words.py)
  - 翻转单词顺序与反转字符串中的单词采用相同输入约定。从尾部定位单词后直接按原方向追加，输出时顺便统一分隔空格。每个字符只扫描常数次，也不必创建完整单词列表。
- 单词表逆序拼接　[Java](../algo-library/src/main/resources/lessons/ct499-words-split.algo) · [C++](../algo-library/src/main/resources/cpp/ct499-words-split.cpp) · [Python](../algo-library/src/main/resources/python/ct499-words-split.py)
- 整体反转再逐词还原　[Java](../algo-library/src/main/resources/lessons/ct499-words-flip.algo) · [C++](../algo-library/src/main/resources/cpp/ct499-words-flip.cpp) · [Python](../algo-library/src/main/resources/python/ct499-words-flip.py)

**CT 529 · 4 次**　[面试题 02.07 · 链表相交](https://leetcode.cn/problems/intersection-of-two-linked-lists-lcci/)　·　简单　·　[题目与示例](QUESTIONS.md#529-链表相交)

- **最优解**　交换起点消除长度差　[Java](../algo-library/src/main/resources/lessons/ct529-intersection.algo) · [C++](../algo-library/src/main/resources/cpp/ct529-intersection.cpp) · [Python](../algo-library/src/main/resources/python/ct529-intersection.py)
  - 两条无环链表的指针交换起点，经过距离相同的路径后在共享节点或空位相遇。既不修改原链，也不必分配额外的节点表。
- 记录首链节点集合　[Java](../algo-library/src/main/resources/lessons/ct529-intersection-set.algo) · [C++](../algo-library/src/main/resources/cpp/ct529-intersection-set.cpp) · [Python](../algo-library/src/main/resources/python/ct529-intersection-set.py)
- 按长度差对齐　[Java](../algo-library/src/main/resources/lessons/ct529-intersection-length.algo) · [C++](../algo-library/src/main/resources/cpp/ct529-intersection-length.cpp) · [Python](../algo-library/src/main/resources/python/ct529-intersection-length.py)

**CT 559 · 4 次**　[922 · 按奇偶排序数组 II](https://leetcode.cn/problems/sort-array-by-parity-ii/)　·　简单　·　[题目与示例](QUESTIONS.md#559-按奇偶排序数组-ii)　·　[代码随想录](https://programmercarl.com/algo/other/0922-sort-array-by-parity-ii.html)

- **最优解**　分两条写入指针稳定填充　[Java](../algo-library/src/main/resources/lessons/ct559-write.algo) · [C++](../algo-library/src/main/resources/cpp/ct559-write.cpp) · [Python](../algo-library/src/main/resources/python/ct559-write.py)
  - 按原序依次访问各项，分别维护奇数和偶数的下一写入位置。用一个结果数组换取线性时间，并保持两类元素内部的相对顺序。
- 原地移动首个匹配项　[Java](../algo-library/src/main/resources/lessons/ct559-shift.algo) · [C++](../algo-library/src/main/resources/cpp/ct559-shift.cpp) · [Python](../algo-library/src/main/resources/python/ct559-shift.py)

**CT 577 · 3 次**　[1099 · 小于 K 的两数之和](https://leetcode.cn/problems/two-sum-less-than-k/)　·　简单　·　[题目与示例](QUESTIONS.md#577-小于-k-的两数之和)

- **最优解**　排序后两端逼近　[Java](../algo-library/src/main/resources/lessons/ct577-pair.algo) · [C++](../algo-library/src/main/resources/cpp/ct577-pair.cpp) · [Python](../algo-library/src/main/resources/python/ct577-pair.py)
  - 排序后可根据两端之和一次排除一个端点。排序占主要成本，随后的双指针扫描为线性时间，避免枚举全部下标对。
- 枚举不同下标对　[Java](../algo-library/src/main/resources/lessons/ct577-enum.algo) · [C++](../algo-library/src/main/resources/cpp/ct577-enum.cpp) · [Python](../algo-library/src/main/resources/python/ct577-enum.py)

**CT 603 · 3 次**　[653 · 两数之和 IV - 输入 BST](https://leetcode.cn/problems/two-sum-iv-input-is-a-bst/)　·　简单　·　[题目与示例](QUESTIONS.md#603-两数之和-iv---输入-bst)

- **最优解**　中序序列双指针　[Java](../algo-library/src/main/resources/lessons/ct603-order.algo) · [C++](../algo-library/src/main/resources/cpp/ct603-order.cpp) · [Python](../algo-library/src/main/resources/python/ct603-order.py)
  - 中序访问得到有序数组，再根据两端之和移动一个指针，就可以在线性时间完成搜索。使用宽整数加法能正确处理两个极端键。
- 栈遍历与补数集合　[Java](../algo-library/src/main/resources/lessons/ct603-seen.algo) · [C++](../algo-library/src/main/resources/cpp/ct603-seen.cpp) · [Python](../algo-library/src/main/resources/python/ct603-seen.py)

**CT 607 · 3 次**　[541 · 反转字符串 II](https://leetcode.cn/problems/reverse-string-ii/)　·　简单　·　[题目与示例](QUESTIONS.md#607-反转字符串-ii)　·　[代码随想录](https://programmercarl.com/algo/string/0541-reverse-string-ii.html)

- **最优解**　按块交换两端　[Java](../algo-library/src/main/resources/lessons/ct607-swap.algo) · [C++](../algo-library/src/main/resources/cpp/ct607-swap.cpp) · [Python](../algo-library/src/main/resources/python/ct607-swap.py)
  - 以两倍步长直接定位每个待反转区间，按实际剩余长度截断右界。在字符数组中就地交换两端，每个位置最多参与一次交换。
- 按输出位置反查原字符　[Java](../algo-library/src/main/resources/lessons/ct607-index.algo) · [C++](../algo-library/src/main/resources/cpp/ct607-index.cpp) · [Python](../algo-library/src/main/resources/python/ct607-index.py)

**CT 617 · 3 次**　[524 · 通过删除字母匹配到字典里最长单词](https://leetcode.cn/problems/longest-word-in-dictionary-through-deleting/)　·　中等　·　[题目与示例](QUESTIONS.md#617-通过删除字母匹配到字典里最长单词)

- **最优解**　逐词扫描原串　[Java](../algo-library/src/main/resources/lessons/ct617-scan.algo) · [C++](../algo-library/src/main/resources/cpp/ct617-scan.cpp) · [Python](../algo-library/src/main/resources/python/ct617-scan.py)
  - 依次用双指针检验字典词是否为原串的子序列，通过时直接比较长度和字典序。无需额外索引，适合字典较小或只查询一次的情况。
- 预计算后继位置表　[Java](../algo-library/src/main/resources/lessons/ct617-next.algo) · [C++](../algo-library/src/main/resources/cpp/ct617-next.cpp) · [Python](../algo-library/src/main/resources/python/ct617-next.py)

**CT 626 · 3 次**　[345 · 反转字符串中的元音字母](https://leetcode.cn/problems/reverse-vowels-of-a-string/)　·　简单　·　[题目与示例](QUESTIONS.md#626-反转字符串中的元音字母)

- **最优解**　两端寻找元音　[Java](../algo-library/src/main/resources/lessons/ct626-ends.algo) · [C++](../algo-library/src/main/resources/cpp/ct626-ends.cpp) · [Python](../algo-library/src/main/resources/python/ct626-ends.py)
  - 元音位置左右成对。双指针各自跳过非元音，找到一对就交换并内移，保持其他字符不动。
- 收集元音再逆序回填　[Java](../algo-library/src/main/resources/lessons/ct626-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct626-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct626-stack.py)

**CT 674 · 2 次**　[面试题 10.01 · 合并排序的数组](https://leetcode.cn/problems/sorted-merge-lcci/)　·　简单　·　[题目与示例](QUESTIONS.md#674-合并排序的数组)

- **最优解**　从尾端反向归并　[Java](../algo-library/src/main/resources/lessons/ct674-merge-arrays.algo) · [C++](../algo-library/src/main/resources/cpp/ct674-merge-arrays.cpp) · [Python](../algo-library/src/main/resources/python/ct674-merge-arrays.py)
  - A 的末端已预留足够空间。从尾部依次挑较大的数回填，可以避开 A 尚未读取的有效元素，只需常数辅助空间。
- 复制后正向归并　[Java](../algo-library/src/main/resources/lessons/ct674-merge-arrays-copy.algo) · [C++](../algo-library/src/main/resources/cpp/ct674-merge-arrays-copy.cpp) · [Python](../algo-library/src/main/resources/python/ct674-merge-arrays-copy.py)
- 拼接排序　[Java](../algo-library/src/main/resources/lessons/ct674-merge-arrays-sort.algo) · [C++](../algo-library/src/main/resources/cpp/ct674-merge-arrays-sort.cpp) · [Python](../algo-library/src/main/resources/python/ct674-merge-arrays-sort.py)

**CT 685 · 2 次**　[1498 · 满足条件的子序列数目](https://leetcode.cn/problems/number-of-subsequences-that-satisfy-the-given-sum-condition/)　·　中等　·　[题目与示例](QUESTIONS.md#685-满足条件的子序列数目)

- **最优解**　排序双指针与二次幂　[Java](../algo-library/src/main/resources/lessons/ct685-ends.algo) · [C++](../algo-library/src/main/resources/cpp/ct685-ends.cpp) · [Python](../algo-library/src/main/resources/python/ct685-ends.py)
  - 排序后固定最小元素，所有可行最大元素构成连续区间。右端只会左移，其余位置可以独立选择，预先计算二的幂即可一次累加整组方案。
- 固定最大值二分最小值范围　[Java](../algo-library/src/main/resources/lessons/ct685-lower.algo) · [C++](../algo-library/src/main/resources/cpp/ct685-lower.cpp) · [Python](../algo-library/src/main/resources/python/ct685-lower.py)

**CT 703 · 2 次**　[LCP 18 · 早餐组合](https://leetcode.cn/problems/2vYnGI/)　·　简单　·　[题目与示例](QUESTIONS.md#703-早餐组合)

- **最优解**　排序双指针　[Java](../algo-library/src/main/resources/lessons/ct703-two.algo) · [C++](../algo-library/src/main/resources/cpp/ct703-two.cpp) · [Python](../algo-library/src/main/resources/python/ct703-two.py)
  - 主食从便宜到昂贵依次处理，可搭配饮料的最高价只会下降。两个价格表排序后，用一个向左移动的指针即可统计每份主食的全部搭配。
- 价格前缀计数　[Java](../algo-library/src/main/resources/lessons/ct703-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct703-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct703-prefix.py)

**CT 760 · 2 次**　[186 · 翻转字符串里的单词 II](https://leetcode.cn/problems/reverse-words-in-a-string-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#760-翻转字符串里的单词-ii)

- **最优解**　整体反转再逐词反转　[Java](../algo-library/src/main/resources/lessons/ct760-flip.algo) · [C++](../algo-library/src/main/resources/cpp/ct760-flip.cpp) · [Python](../algo-library/src/main/resources/python/ct760-flip.py)
  - 整体反转先让单词顺序颠倒，再单独反转各个词就能恢复词内顺序。每个字符最多交换两轮，无需另一个数组。
- 末词逐个移到前端　[Java](../algo-library/src/main/resources/lessons/ct760-rotate.algo) · [C++](../algo-library/src/main/resources/cpp/ct760-rotate.cpp) · [Python](../algo-library/src/main/resources/python/ct760-rotate.py)

**CT 779 · 2 次**　[1089 · 复写零](https://leetcode.cn/problems/duplicate-zeros/)　·　简单　·　[题目与示例](QUESTIONS.md#779-复写零)

- **最优解**　虚拟尾部逆写　[Java](../algo-library/src/main/resources/lessons/ct779-back.algo) · [C++](../algo-library/src/main/resources/cpp/ct779-back.cpp) · [Python](../algo-library/src/main/resources/python/ct779-back.py)
  - 每个零使逻辑长度增加一。先算出虚拟数组的最后写入位置，再从右向左复制，超出原长度的部分跳过，不需要构造扩展数组。
- 待写队列　[Java](../algo-library/src/main/resources/lessons/ct779-queue.algo) · [C++](../algo-library/src/main/resources/cpp/ct779-queue.cpp) · [Python](../algo-library/src/main/resources/python/ct779-queue.py)

**CT 781 · 2 次**　[696 · 计数二进制子串](https://leetcode.cn/problems/count-binary-substrings/)　·　简单　·　[题目与示例](QUESTIONS.md#781-计数二进制子串)

- **最优解**　相邻连续段计数　[Java](../algo-library/src/main/resources/lessons/ct781-runs.algo) · [C++](../algo-library/src/main/resources/cpp/ct781-runs.cpp) · [Python](../algo-library/src/main/resources/python/ct781-runs.py)
  - 每个合法子串横跨唯一的字符分界，相邻两段较短的一段决定可以配出的子串数。只需保留相邻段长，单次扫描即可完成计数。
- 以字符分界为中心扩展　[Java](../algo-library/src/main/resources/lessons/ct781-center.algo) · [C++](../algo-library/src/main/resources/cpp/ct781-center.cpp) · [Python](../algo-library/src/main/resources/python/ct781-center.py)

**CT 791 · 2 次**　[259 · 较小的三数之和](https://leetcode.cn/problems/3sum-smaller/)　·　中等　·　[题目与示例](QUESTIONS.md#791-较小的三数之和)

- **最优解**　排序与双指针　[Java](../algo-library/src/main/resources/lessons/ct791-two.algo) · [C++](../algo-library/src/main/resources/cpp/ct791-two.cpp) · [Python](../algo-library/src/main/resources/python/ct791-two.py)
  - 排序后固定最小的一项，另外两项从两端向中间收拢。三数和满足严格上界时可以成批计入所有较小的右端，避免逐一检查三元组。
- 递增下标枚举　[Java](../algo-library/src/main/resources/lessons/ct791-enum.algo) · [C++](../algo-library/src/main/resources/cpp/ct791-enum.cpp) · [Python](../algo-library/src/main/resources/python/ct791-enum.py)

**CT 808 · 2 次**　[1574 · 删除最短的子数组使剩余数组有序](https://leetcode.cn/problems/shortest-subarray-to-be-removed-to-make-array-sorted/)　·　中等　·　[题目与示例](QUESTIONS.md#808-删除最短的子数组使剩余数组有序)

- **最优解**　双指针拼接有序两端　[Java](../algo-library/src/main/resources/lessons/ct808-merge.algo) · [C++](../algo-library/src/main/resources/cpp/ct808-merge.cpp) · [Python](../algo-library/src/main/resources/python/ct808-merge.py)
  - 删掉一段后只会留下原数组的前缀与后缀。先找最长有序后缀，再枚举有序前缀。前缀末值不降，能拼接的最早后缀起点也不会左移。
- 二分删除长度与前后缀验证　[Java](../algo-library/src/main/resources/lessons/ct808-length.algo) · [C++](../algo-library/src/main/resources/cpp/ct808-length.cpp) · [Python](../algo-library/src/main/resources/python/ct808-length.py)

**CT 811 · 2 次**　[剑指 Offer 06 · LCR 123 · 从尾到头打印链表](https://leetcode.cn/problems/cong-wei-dao-tou-da-yin-lian-biao-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#811-从尾到头打印链表)

- **最优解**　计数后倒填　[Java](../algo-library/src/main/resources/lessons/ct811-backfill.algo) · [C++](../algo-library/src/main/resources/cpp/ct811-backfill.cpp) · [Python](../algo-library/src/main/resources/python/ct811-backfill.py)
  - 单链表只能向后读取。先取得长度，第二次遍历时把每个值填到对称位置，除输出外只要一个游标和一个计数器。
- 栈逆序弹出　[Java](../algo-library/src/main/resources/lessons/ct811-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct811-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct811-stack.py)

**CT 818 · 2 次**　[剑指 Offer 57 · LCR 179 · 和为s的两个数字](https://leetcode.cn/problems/he-wei-sde-liang-ge-shu-zi-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#818-和为s的两个数字)

- **最优解**　相向双指针　[Java](../algo-library/src/main/resources/lessons/ct818-ends.algo) · [C++](../algo-library/src/main/resources/cpp/ct818-ends.cpp) · [Python](../algo-library/src/main/resources/python/ct818-ends.py)
  - 有序数组中，最小值与最大值的和过小就能排除当前最小值，过大就能排除当前最大值。只需一次扫描和常数额外空间。
- 固定左值后二分　[Java](../algo-library/src/main/resources/lessons/ct818-binary.algo) · [C++](../algo-library/src/main/resources/cpp/ct818-binary.cpp) · [Python](../algo-library/src/main/resources/python/ct818-binary.py)

**CT 857 · 1 次**　[1229 · 安排会议日程](https://leetcode.cn/problems/meeting-scheduler/)　·　中等　·　[题目与示例](QUESTIONS.md#857-安排会议日程)

- **最优解**　排序后双指针　[Java](../algo-library/src/main/resources/lessons/ct857-pointers.algo) · [C++](../algo-library/src/main/resources/cpp/ct857-pointers.cpp) · [Python](../algo-library/src/main/resources/python/ct857-pointers.py)
  - 按开始时间排序后，两个当前区间里结束较早的一个不可能和对方后续时段产生更长交集，可以安全前移这个指针。
- 比较全部时段对　[Java](../algo-library/src/main/resources/lessons/ct857-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/ct857-pairs.cpp) · [Python](../algo-library/src/main/resources/python/ct857-pairs.py)

**CT 867 · 1 次**　[925 · 长按键入](https://leetcode.cn/problems/long-pressed-name/)　·　简单　·　[题目与示例](QUESTIONS.md#867-长按键入)　·　[代码随想录](https://programmercarl.com/algo/other/0925-long-pressed-name.html)

- **最优解**　优先匹配必需字母　[Java](../algo-library/src/main/resources/lessons/ct867-match.algo) · [C++](../algo-library/src/main/resources/cpp/ct867-match.cpp) · [Python](../algo-library/src/main/resources/python/ct867-match.py)
  - 一个指针记录姓名中下一个必需字母。键入字符能匹配时优先推进，否则只有重复前一个字母才可能来自长按。
- 逐段核对重复次数　[Java](../algo-library/src/main/resources/lessons/ct867-runs.algo) · [C++](../algo-library/src/main/resources/cpp/ct867-runs.cpp) · [Python](../algo-library/src/main/resources/python/ct867-runs.py)

**CT 887 · 1 次**　[1650 · 二叉树的最近公共祖先 III](https://leetcode.cn/problems/lowest-common-ancestor-of-a-binary-tree-iii/)　·　中等　·　[题目与示例](QUESTIONS.md#887-二叉树的最近公共祖先-iii)

- **最优解**　交换起点抵消深度差　[Java](../algo-library/src/main/resources/lessons/ct887-switch.algo) · [C++](../algo-library/src/main/resources/cpp/ct887-switch.cpp) · [Python](../algo-library/src/main/resources/python/ct887-switch.py)
  - 目标节点已有父指针。将向上路径看作共享尾部的两条链，走完一条后换到另一条起点，能在常数空间内抵消深度差。
- 登记一侧祖先链　[Java](../algo-library/src/main/resources/lessons/ct887-set.algo) · [C++](../algo-library/src/main/resources/cpp/ct887-set.cpp) · [Python](../algo-library/src/main/resources/python/ct887-set.py)

**CT 891 · 1 次**　[1417 · 重新格式化字符串](https://leetcode.cn/problems/reformat-the-string/)　·　简单　·　[题目与示例](QUESTIONS.md#891-重新格式化字符串)

- **最优解**　按奇偶位置分配　[Java](../algo-library/src/main/resources/lessons/ct891-parity.algo) · [C++](../algo-library/src/main/resources/cpp/ct891-parity.cpp) · [Python](../algo-library/src/main/resources/python/ct891-parity.py)
  - 字母和数字必须交替，所以较多的一类从偶数下标起步。数目差不超过一时，按两种下标的奇偶性分别写入就不会冲突。
- 双队列交替取出　[Java](../algo-library/src/main/resources/lessons/ct891-queues.algo) · [C++](../algo-library/src/main/resources/cpp/ct891-queues.cpp) · [Python](../algo-library/src/main/resources/python/ct891-queues.py)

**CT 904 · 1 次**　[246 · 中心对称数](https://leetcode.cn/problems/strobogrammatic-number/)　·　简单　·　[题目与示例](QUESTIONS.md#904-中心对称数)

- **最优解**　两端检查旋转配对　[Java](../algo-library/src/main/resources/lessons/ct904-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/ct904-pairs.cpp) · [Python](../algo-library/src/main/resources/python/ct904-pairs.py)
  - 旋转半圈会同时翻转每个数字的方向和整串次序。逐对核对首尾数字在旋转下能否互相对应，遇到冲突立即结束，无需构造另一串数字。
- 反向重建旋转结果　[Java](../algo-library/src/main/resources/lessons/ct904-build.algo) · [C++](../algo-library/src/main/resources/cpp/ct904-build.cpp) · [Python](../algo-library/src/main/resources/python/ct904-build.py)

**CT 924 · 1 次**　[1163 · 按字典序排在最后的子串](https://leetcode.cn/problems/last-substring-in-lexicographical-order/)　·　困难　·　[题目与示例](QUESTIONS.md#924-按字典序排在最后的子串)

- **最优解**　双指针批量淘汰后缀　[Java](../algo-library/src/main/resources/lessons/ct924-skip.algo) · [C++](../algo-library/src/main/resources/cpp/ct924-skip.cpp) · [Python](../algo-library/src/main/resources/python/ct924-skip.py)
  - 同一起点的所有子串都不大于对应完整后缀。比较两个后缀遇到首个不同字符时，已匹配前缀内一整段较差起点都可以一起跳过。
- 逐个后缀比较首个不同字符　[Java](../algo-library/src/main/resources/lessons/ct924-trial.algo) · [C++](../algo-library/src/main/resources/cpp/ct924-trial.cpp) · [Python](../algo-library/src/main/resources/python/ct924-trial.py)

**CT 1033 · 1 次**　[917 · 仅仅反转字母](https://leetcode.cn/problems/reverse-only-letters/)　·　简单　·　[题目与示例](QUESTIONS.md#1033-仅仅反转字母)

- **最优解**　两端向中间交换　[Java](../algo-library/src/main/resources/lessons/ct1033-ends.algo) · [C++](../algo-library/src/main/resources/cpp/ct1033-ends.cpp) · [Python](../algo-library/src/main/resources/python/ct1033-ends.py)
  - 只有字母位置可以互换。从两端跳过非字母，再交换最外侧的一对字母，就能在字符数组上直接完成反转。
- 字母逆序回填　[Java](../algo-library/src/main/resources/lessons/ct1033-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct1033-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct1033-stack.py)

**CT 1045 · 1 次**　[281 · 锯齿迭代器](https://leetcode.cn/problems/zigzag-iterator/)　·　中等　·　[题目与示例](QUESTIONS.md#1045-锯齿迭代器)

- **最优解**　双游标轮换　[Java](../algo-library/src/main/resources/lessons/ct1045-turn.algo) · [C++](../algo-library/src/main/resources/cpp/ct1045-turn.cpp) · [Python](../algo-library/src/main/resources/python/ct1045-turn.py)
  - 只有两行，用两个游标和一个轮次编号即可交替取值。一行耗尽时自动切换到另一行，每次读写都只需常数时间。
- 活跃行循环队列　[Java](../algo-library/src/main/resources/lessons/ct1045-queue.algo) · [C++](../algo-library/src/main/resources/cpp/ct1045-queue.cpp) · [Python](../algo-library/src/main/resources/python/ct1045-queue.py)

**CT 1070 · 1 次**　[1214 · 查找两棵二叉搜索树之和](https://leetcode.cn/problems/two-sum-bsts/)　·　中等　·　[题目与示例](QUESTIONS.md#1070-查找两棵二叉搜索树之和)

- **最优解**　双栈相向中序扫描　[Java](../algo-library/src/main/resources/lessons/ct1070-streams.algo) · [C++](../algo-library/src/main/resources/cpp/ct1070-streams.cpp) · [Python](../algo-library/src/main/resources/python/ct1070-streams.py)
  - 两棵搜索树分别提供递增流与递减流。用两个栈按需取得下一项，每轮排除一个端点，一次扫描即可判断是否有跨树配对。
- 逐项查找补数　[Java](../algo-library/src/main/resources/lessons/ct1070-lookup.algo) · [C++](../algo-library/src/main/resources/cpp/ct1070-lookup.cpp) · [Python](../algo-library/src/main/resources/python/ct1070-lookup.py)

**CT 1105 · 1 次**　[777 · 在LR字符串中交换相邻字符](https://leetcode.cn/problems/swap-adjacent-in-lr-string/)　·　中等　·　[题目与示例](QUESTIONS.md#1105-在lr字符串中交换相邻字符)

- **最优解**　跳过空位逐项配对　[Java](../algo-library/src/main/resources/lessons/ct1105-pair.algo) · [C++](../algo-library/src/main/resources/cpp/ct1105-pair.cpp) · [Python](../algo-library/src/main/resources/python/ct1105-pair.py)
  - 非空字符不会越过彼此，顺序一旦固定，只需逐个比较对应字符的位置能否按规定方向移动。两根游标分别向前扫描一次。
- 前缀流量与相对顺序　[Java](../algo-library/src/main/resources/lessons/ct1105-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct1105-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct1105-prefix.py)

**CT 1115 · 1 次**　[941 · 有效的山脉数组](https://leetcode.cn/problems/valid-mountain-array/)　·　简单　·　[题目与示例](QUESTIONS.md#1115-有效的山脉数组)　·　[代码随想录](https://programmercarl.com/algo/other/0941-valid-mountain-array.html)

- **最优解**　顺序检查两个斜坡　[Java](../algo-library/src/main/resources/lessons/ct1115-scan.algo) · [C++](../algo-library/src/main/resources/cpp/ct1115-scan.cpp) · [Python](../algo-library/src/main/resources/python/ct1115-scan.py)
  - 从开头严格上升到第一个无法继续的位置，确认峰点不是两端，再要求剩余部分全部严格下降。每个相邻关系只需核对一次。
- 双端向峰顶相遇　[Java](../algo-library/src/main/resources/lessons/ct1115-meet.algo) · [C++](../algo-library/src/main/resources/cpp/ct1115-meet.cpp) · [Python](../algo-library/src/main/resources/python/ct1115-meet.py)

**CT 1116 · 1 次**　[844 · 比较含退格的字符串](https://leetcode.cn/problems/backspace-string-compare/)　·　简单　·　[题目与示例](QUESTIONS.md#1116-比较含退格的字符串)　·　[代码随想录](https://programmercarl.com/algo/other/0844-backspace-string-compare.html)

- **最优解**　逆向跳过删除项　[Java](../algo-library/src/main/resources/lessons/ct1116-reverse.algo) · [C++](../algo-library/src/main/resources/cpp/ct1116-reverse.cpp) · [Python](../algo-library/src/main/resources/python/ct1116-reverse.py)
  - 倒序读取时可以先遇见退格键，再跳过它们删除的字符。只比较真正保留下来的字母，不必保存编辑后的字符串。
- 可变缓冲模拟编辑　[Java](../algo-library/src/main/resources/lessons/ct1116-buffer.algo) · [C++](../algo-library/src/main/resources/cpp/ct1116-buffer.cpp) · [Python](../algo-library/src/main/resources/python/ct1116-buffer.py)

**CT 1149 · 1 次**　[面试题 17.21 · 直方图的水量](https://leetcode.cn/problems/volume-of-histogram-lcci/)　·　困难　·　[题目与示例](QUESTIONS.md#1149-直方图的水量)

- **最优解**　双指针结算低侧　[Java](../algo-library/src/main/resources/lessons/ct1149-rain.algo) · [C++](../algo-library/src/main/resources/cpp/ct1149-rain.cpp) · [Python](../algo-library/src/main/resources/python/ct1149-rain.py)
  - 每格水位由两侧最高柱中较低者决定。双指针从两端向内，优先结算已知较低屏障的一侧，无需为每格保存前后缀最大值。
- 单调栈分层结算　[Java](../algo-library/src/main/resources/lessons/ct1149-rain-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct1149-rain-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct1149-rain-stack.py)

## 哈希表

[返回分类索引](#分类索引)

**CT 15 · 308 次**　[1 · 两数之和](https://leetcode.cn/problems/two-sum/)　·　简单　·　[题目与示例](QUESTIONS.md#015-两数之和)　·　[代码随想录](https://programmercarl.com/algo/hash-table/0001-two-sum.html)

- **最优解**　哈希表查找互补数　[Java](../algo-library/src/main/resources/lessons/two-sum.algo) · [C++](../algo-library/src/main/resources/cpp/two-sum.cpp) · [Python](../algo-library/src/main/resources/python/two-sum.py)
  - 顺序读到一个数时，另一半目标值若已出现就能直接取出下标。期望线性时间，且保留原始位置。
- 枚举配对　[Java](../algo-library/src/main/resources/lessons/two-sum-enum.algo) · [C++](../algo-library/src/main/resources/cpp/two-sum-enum.cpp) · [Python](../algo-library/src/main/resources/python/two-sum-enum.py)
- 排序索引与双指针　[Java](../algo-library/src/main/resources/lessons/two-sum-sorted.algo) · [C++](../algo-library/src/main/resources/cpp/two-sum-sorted.cpp) · [Python](../algo-library/src/main/resources/python/two-sum-sorted.py)

**CT 65 · 98 次**　[128 · 最长连续序列](https://leetcode.cn/problems/longest-consecutive-sequence/)　·　中等　·　[题目与示例](QUESTIONS.md#065-最长连续序列)　·　[代码随想录](https://programmercarl.com/hot100/0128.longest-consecutive-sequence.html)

- **最优解**　哈希集合从序列起点扩展　[Java](../algo-library/src/main/resources/lessons/longest-sequence.algo) · [C++](../algo-library/src/main/resources/cpp/longest-sequence.cpp) · [Python](../algo-library/src/main/resources/python/longest-sequence.py)
  - 只从没有前驱的数字向后扩展，每个不同值最多属于一个被扫描的连续段。期望线性时间，也不需要排序或修改数组。
- 排序后去重计长　[Java](../algo-library/src/main/resources/lessons/sequence-sort.algo) · [C++](../algo-library/src/main/resources/cpp/sequence-sort.cpp) · [Python](../algo-library/src/main/resources/python/sequence-sort.py)
- 哈希表合并连续段　[Java](../algo-library/src/main/resources/lessons/sequence-boundary.algo) · [C++](../algo-library/src/main/resources/cpp/sequence-boundary.cpp) · [Python](../algo-library/src/main/resources/python/sequence-boundary.py)

**CT 131 · 47 次**　[347 · 前 K 个高频元素](https://leetcode.cn/problems/top-k-frequent-elements/)　·　中等　·　[题目与示例](QUESTIONS.md#131-前-k-个高频元素)　·　[代码随想录](https://programmercarl.com/algo/stack-queue/0347-top-k-frequent-elements.html)

- **最优解**　按出现次数分桶　[Java](../algo-library/src/main/resources/lessons/top-frequency.algo) · [C++](../algo-library/src/main/resources/cpp/top-frequency.cpp) · [Python](../algo-library/src/main/resources/python/top-frequency.py)
  - 每个数的频度都不超过输入长度，因此可以直接定位频度桶。按初次出现顺序入桶还能稳定处理并列。
- 逐轮选出当前最高频　[Java](../algo-library/src/main/resources/lessons/top-frequency-select.algo) · [C++](../algo-library/src/main/resources/cpp/top-frequency-select.cpp) · [Python](../algo-library/src/main/resources/python/top-frequency-select.py)

**CT 208 · 24 次**　[349 · 两个数组的交集](https://leetcode.cn/problems/intersection-of-two-arrays/)　·　简单　·　[题目与示例](QUESTIONS.md#208-两个数组的交集)　·　[代码随想录](https://programmercarl.com/algo/hash-table/0349-intersection-of-two-arrays.html)

- **最优解**　哈希集合匹配后移除　[Java](../algo-library/src/main/resources/lessons/arrays-intersection-set.algo) · [C++](../algo-library/src/main/resources/cpp/arrays-intersection-set.cpp) · [Python](../algo-library/src/main/resources/python/arrays-intersection-set.py)
  - 把较短数组的不同数字加到哈希集合中。扫描另一个数组，若当前数字存在就输出，同时将它从集合删除。集合中始终是较短数组里尚未输出的值。
- 两边排序后同步前进　[Java](../algo-library/src/main/resources/lessons/arrays-intersection-merge.algo) · [C++](../algo-library/src/main/resources/cpp/arrays-intersection-merge.cpp) · [Python](../algo-library/src/main/resources/python/arrays-intersection-merge.py)

**CT 219 · 22 次**　[剑指 Offer 61 · LCR 186 · 扑克牌中的顺子](https://leetcode.cn/problems/bu-ke-pai-zhong-de-shun-zi-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#219-扑克牌中的顺子)

- **最优解**　去重并检查最小最大跨度　[Java](../algo-library/src/main/resources/lessons/straight-range.algo) · [C++](../algo-library/src/main/resources/cpp/straight-range.cpp) · [Python](../algo-library/src/main/resources/python/straight-range.py)
  - 跳过大小王，记录其他点数并拒绝重复值。剩余真实点数中最大值与最小值相差不超过四，就能用王补齐缺口。五个连续点数的跨度恰好为四。
- 排序后用王填补间隙　[Java](../algo-library/src/main/resources/lessons/straight-gaps.algo) · [C++](../algo-library/src/main/resources/cpp/straight-gaps.cpp) · [Python](../algo-library/src/main/resources/python/straight-gaps.py)

**CT 224 · 21 次**　[380 · 常数时间插入、删除和获取随机元素](https://leetcode.cn/problems/insert-delete-getrandom-o1/)　·　中等　·　[题目与示例](QUESTIONS.md#224-常数时间插入删除和获取随机元素)

- **最优解**　稠密数组与下标哈希表　[Java](../algo-library/src/main/resources/lessons/random-set-dense.algo) · [C++](../algo-library/src/main/resources/cpp/random-set-dense.cpp) · [Python](../algo-library/src/main/resources/python/random-set-dense.py)
  - 使用无空洞的数组提供下标访问，同时用哈希表记录各值下标。删除时将末项搬到待删位置，修正映射再弹出数组末项。数组与哈希表始终互为索引，每个当前值恰好占一个可抽取位置。
- 顺序查找与末项补位　[Java](../algo-library/src/main/resources/lessons/random-set-scan.algo) · [C++](../algo-library/src/main/resources/cpp/random-set-scan.cpp) · [Python](../algo-library/src/main/resources/python/random-set-scan.py)

**CT 249 · 18 次**　[242 · 有效的字母异位词](https://leetcode.cn/problems/valid-anagram/)　·　简单　·　[题目与示例](QUESTIONS.md#249-有效的字母异位词)　·　[代码随想录](https://programmercarl.com/algo/hash-table/0242-valid-anagram.html)

- **最优解**　字母频次抵消　[Java](../algo-library/src/main/resources/lessons/anagram-freq.algo) · [C++](../algo-library/src/main/resources/cpp/anagram-freq.cpp) · [Python](../algo-library/src/main/resources/python/anagram-freq.py)
  - 先统计第一个串的各字母频次。逐个读第二个串时消费对应的一份计数，只要发现计数不足就立即返回假。长度相等时，第二串没有任何字母超出第一串的数量，就说明所有字母都正好用尽。
- 字符排序后逐位核对　[Java](../algo-library/src/main/resources/lessons/anagram-sorted.algo) · [C++](../algo-library/src/main/resources/cpp/anagram-sorted.cpp) · [Python](../algo-library/src/main/resources/python/anagram-sorted.py)

**CT 256 · 17 次**　[49 · 字母异位词分组](https://leetcode.cn/problems/group-anagrams/)　·　中等　·　[题目与示例](QUESTIONS.md#256-字母异位词分组)　·　[代码随想录](https://programmercarl.com/hot100/0049.group-anagrams.html)

- **最优解**　字符频次向量分组　[Java](../algo-library/src/main/resources/lessons/group-anagrams.algo) · [C++](../algo-library/src/main/resources/cpp/group-anagrams.cpp) · [Python](../algo-library/src/main/resources/python/group-anagrams.py)
  - 长度固定的频次向量能唯一确定小写字母的多重集合，无需在每个单词内部排序。
- 排序后的单词作为键　[Java](../algo-library/src/main/resources/lessons/anagram-groups-sort.algo) · [C++](../algo-library/src/main/resources/cpp/anagram-groups-sort.cpp) · [Python](../algo-library/src/main/resources/python/anagram-groups-sort.py)

**CT 283 · 15 次**　[706 · 设计哈希映射](https://leetcode.cn/problems/design-hashmap/)　·　简单　·　[题目与示例](QUESTIONS.md#283-设计哈希映射)

- **最优解**　分桶与独立冲突链　[Java](../algo-library/src/main/resources/lessons/hashmap-chain.algo) · [C++](../algo-library/src/main/resources/cpp/hashmap-chain.cpp) · [Python](../algo-library/src/main/resources/python/hashmap-chain.py)
  - 根据键对桶数取余，键和值分别放在对应桶的两张同步表里。写入、读取和删除都只需在所属桶内比对真实键。相同键一定落在相同桶，不同键可以共用一个桶。
- 线性探测与墓碑标记　[Java](../algo-library/src/main/resources/lessons/hashmap-probe.algo) · [C++](../algo-library/src/main/resources/cpp/hashmap-probe.cpp) · [Python](../algo-library/src/main/resources/python/hashmap-probe.py)

**CT 289 · 15 次**　[554 · 砖墙](https://leetcode.cn/problems/brick-wall/)　·　中等　·　[题目与示例](QUESTIONS.md#289-砖墙)

- **最优解**　前缀位置统计砖缝频次　[Java](../algo-library/src/main/resources/lessons/brick-boundary-count.algo) · [C++](../algo-library/src/main/resources/cpp/brick-boundary-count.cpp) · [Python](../algo-library/src/main/resources/python/brick-boundary-count.py)
  - 从左到右累加每行砖宽，每个非末尾的前缀和都是一个内部砖缝的位置。找出出现于最多行的缝隙，用行数减去它的频次。每一行里竖线要么经过缝隙，要么恰好穿过一块砖。
- 汇总缝隙排序分组　[Java](../algo-library/src/main/resources/lessons/brick-boundary-sort.algo) · [C++](../algo-library/src/main/resources/cpp/brick-boundary-sort.cpp) · [Python](../algo-library/src/main/resources/python/brick-boundary-sort.py)

**CT 307 · 13 次**　[166 · 分数到小数](https://leetcode.cn/problems/fraction-to-recurring-decimal/)　·　中等　·　[题目与示例](QUESTIONS.md#307-分数到小数)

- **最优解**　余数首次位置表　[Java](../algo-library/src/main/resources/lessons/fraction-remainders.algo) · [C++](../algo-library/src/main/resources/cpp/fraction-remainders.cpp) · [Python](../algo-library/src/main/resources/python/fraction-remainders.py)
  - 先输出符号与整数部分，再逐位做长除法。对每个余数记录产生下一位之前的位置，重复时从记录处插入左括号。余数和分母唯一决定下一位及下一个余数。
- 余数序列快慢指针　[Java](../algo-library/src/main/resources/lessons/fraction-floyd.algo) · [C++](../algo-library/src/main/resources/cpp/fraction-floyd.cpp) · [Python](../algo-library/src/main/resources/python/fraction-floyd.py)

**CT 320 · 12 次**　[剑指 Offer 50 · LCR 169 · 第一个只出现一次的字符](https://leetcode.cn/problems/di-yi-ge-zhi-chu-xian-yi-ci-de-zi-fu-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#320-第一个只出现一次的字符)

- **最优解**　统计频次后按原顺序筛选　[Java](../algo-library/src/main/resources/lessons/first-unique-count.algo) · [C++](../algo-library/src/main/resources/cpp/first-unique-count.cpp) · [Python](../algo-library/src/main/resources/python/first-unique-count.py)
  - 先累计每个字符出现的次数，再按原顺序走一遍，返回最先遇到的频次为一的字符。第二遍开始前每个字符频次都已确定，所以第一个通过频次筛选的位置正好是最早的唯一字符。
- 一遍记首位与重复标记　[Java](../algo-library/src/main/resources/lessons/first-unique-positions.algo) · [C++](../algo-library/src/main/resources/cpp/first-unique-positions.cpp) · [Python](../algo-library/src/main/resources/python/first-unique-positions.py)

**CT 353 · 11 次**　[149 · 直线上最多的点数](https://leetcode.cn/problems/max-points-on-a-line/)　·　困难　·　[题目与示例](QUESTIONS.md#353-直线上最多的点数)

- **最优解**　基准点与最简方向计数　[Java](../algo-library/src/main/resources/lessons/collinear-normal.algo) · [C++](../algo-library/src/main/resources/cpp/collinear-normal.cpp) · [Python](../algo-library/src/main/resources/python/collinear-normal.py)
  - 依次固定最早的点，统计后续各点相对它的整数方向。用最大公约数化简并统一符号，避免浮点比较和竖线除零。与同一基准共线的点差向量互成比例，约分并统一符号后恰好具有相同表示。
- 枚举点对做叉积判定　[Java](../algo-library/src/main/resources/lessons/collinear-cross.algo) · [C++](../algo-library/src/main/resources/cpp/collinear-cross.cpp) · [Python](../algo-library/src/main/resources/python/collinear-cross.py)

**CT 365 · 10 次**　[409 · 最长回文串](https://leetcode.cn/problems/longest-palindrome/)　·　简单　·　[题目与示例](QUESTIONS.md#365-最长回文串)

- **最优解**　出现次数配对　[Java](../algo-library/src/main/resources/lessons/palindrome-letter-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/palindrome-letter-pairs.cpp) · [Python](../algo-library/src/main/resources/python/palindrome-letter-pairs.py)
  - 每个字符尽量成对放在回文两侧，把频次向下取到偶数后累加。仍有未使用字符时，把其中一个放在中间。除中心外，每个位置都要有一个相同字符作对称伙伴。
- 在线抵消未配对字符　[Java](../algo-library/src/main/resources/lessons/palindrome-letter-toggle.algo) · [C++](../algo-library/src/main/resources/cpp/palindrome-letter-toggle.cpp) · [Python](../algo-library/src/main/resources/python/palindrome-letter-toggle.py)

**CT 379 · 9 次**　[381 · O(1) 时间插入、删除和获取随机元素 - 允许重复](https://leetcode.cn/problems/insert-delete-getrandom-o1-duplicates-allowed/)　·　困难　·　[题目与示例](QUESTIONS.md#379-o1-时间插入删除和获取随机元素---允许重复)

- **最优解**　稠密表与副本位置栈　[Java](../algo-library/src/main/resources/lessons/random-multi-index.algo) · [C++](../algo-library/src/main/resources/cpp/random-multi-index.cpp) · [Python](../algo-library/src/main/resources/python/random-multi-index.py)
  - 每个值有一栈当前下标。稠密数组还反向记录每个副本在该栈中的位置。删除时取出目标栈顶，把末尾副本搬到空位，通过反向编号直接更新对应下标。下标栈始终按插入时间排列，副本移动只修改位置，不改变插入先后。
- 时间戳扫描与末项补位　[Java](../algo-library/src/main/resources/lessons/random-multi-stamps.algo) · [C++](../algo-library/src/main/resources/cpp/random-multi-stamps.cpp) · [Python](../algo-library/src/main/resources/python/random-multi-stamps.py)

**CT 398 · 8 次**　[454 · 四数相加 II](https://leetcode.cn/problems/4sum-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#398-四数相加-ii)　·　[代码随想录](https://programmercarl.com/algo/hash-table/0454-4sum-ii.html)

- **最优解**　两两配对与频次映射　[Java](../algo-library/src/main/resources/lessons/four-pair-count.algo) · [C++](../algo-library/src/main/resources/cpp/four-pair-count.cpp) · [Python](../algo-library/src/main/resources/python/four-pair-count.py)
  - 将前两列中所有两数和及其出现次数存入表。遍历后两列的组合，查找相反数出现过的次数，逐次加入答案。四元组的和为零当且仅当前两项之和等于后两项和的相反数。
- 两列配对和排序归并　[Java](../algo-library/src/main/resources/lessons/four-pair-merge.algo) · [C++](../algo-library/src/main/resources/cpp/four-pair-merge.cpp) · [Python](../algo-library/src/main/resources/python/four-pair-merge.py)

**CT 421 · 7 次**　[1280 · 学生们参加各科测试的次数](https://leetcode.cn/problems/students-and-examinations/)　·　简单　·　[题目与示例](QUESTIONS.md#421-学生们参加各科测试的次数)

- **最优解**　先按学生与科目聚合再补零　[Java](../algo-library/src/main/resources/lessons/exams-aggregate.algo) · [C++](../algo-library/src/main/resources/cpp/exams-aggregate.cpp) · [Python](../algo-library/src/main/resources/python/exams-aggregate.py) · [SQL](../algo-library/src/main/resources/sql/exams-aggregate.sql)
  - 先为每名学生建一张科目频次表，逐条累积考试次数。按学号和科目名依次走完两表的笛卡尔积，对缺失的计数使用零。频次表以学号和科目为联合键，每条考试记录都只在这个组合上贡献一次。
- 逐组合关联计数　[Java](../algo-library/src/main/resources/lessons/exams-correlated.algo) · [C++](../algo-library/src/main/resources/cpp/exams-correlated.cpp) · [Python](../algo-library/src/main/resources/python/exams-correlated.py) · [SQL](../algo-library/src/main/resources/sql/exams-correlated.sql)

**CT 422 · 7 次**　[350 · 两个数组的交集 II](https://leetcode.cn/problems/intersection-of-two-arrays-ii/)　·　简单　·　[题目与示例](QUESTIONS.md#422-两个数组的交集-ii)

- **最优解**　剩余次数匹配　[Java](../algo-library/src/main/resources/lessons/intersection-multi-count.algo) · [C++](../algo-library/src/main/resources/cpp/intersection-multi-count.cpp) · [Python](../algo-library/src/main/resources/python/intersection-multi-count.py)
  - 对第一列建立次数表。依次读第二列中的数，只有当表内仍有可用次数时才输出并将该值的次数减少一。表中每一项等于第一列中尚未参与配对的该值数量。
- 排序双指针与顺序还原　[Java](../algo-library/src/main/resources/lessons/intersection-multi-merge.algo) · [C++](../algo-library/src/main/resources/cpp/intersection-multi-merge.cpp) · [Python](../algo-library/src/main/resources/python/intersection-multi-merge.py)

**CT 440 · 6 次**　[187 · 重复的DNA序列](https://leetcode.cn/problems/repeated-dna-sequences/)　·　中等　·　[题目与示例](QUESTIONS.md#440-重复的dna序列)

- **最优解**　二十位滚动编码　[Java](../algo-library/src/main/resources/lessons/repeat-ten-bits.algo) · [C++](../algo-library/src/main/resources/cpp/repeat-ten-bits.cpp) · [Python](../algo-library/src/main/resources/python/repeat-ten-bits.py)
  - 每个字符映射为两位数。窗口右移时把原值左移两位、加入新字符，再保留最低二十位。统计每个完整窗口的出现次数，只在次数达到二时写入结果。十个字符各占两位，编码与十字符窗口一一对应。
- 定长切片与两层去重　[Java](../algo-library/src/main/resources/lessons/repeat-ten-slices.algo) · [C++](../algo-library/src/main/resources/cpp/repeat-ten-slices.cpp) · [Python](../algo-library/src/main/resources/python/repeat-ten-slices.py)

**CT 443 · 6 次**　[873 · 最长的斐波那契子序列的长度](https://leetcode.cn/problems/length-of-longest-fibonacci-subsequence/)　·　中等　·　[题目与示例](QUESTIONS.md#443-最长的斐波那契子序列的长度)

- **最优解**　只从无法继续向前的数对出发　[Java](../algo-library/src/main/resources/lessons/fib-seq-roots.algo) · [C++](../algo-library/src/main/resources/cpp/fib-seq-roots.cpp) · [Python](../algo-library/src/main/resources/python/fib-seq-roots.py)
  - 用集合保存原值。枚举起始两项，若它们之前还存在一个更小的合法前项就跳过。否则反复用当前两项之和向右延伸，统计整条链的长度。所有元素严格递增且互异，每个有序数对至多有一个前驱和一个后继。
- 固定末项与双指针转移　[Java](../algo-library/src/main/resources/lessons/fib-seq-two-pointers.algo) · [C++](../algo-library/src/main/resources/cpp/fib-seq-two-pointers.cpp) · [Python](../algo-library/src/main/resources/python/fib-seq-two-pointers.py)

**CT 446 · 6 次**　[652 · 寻找重复的子树](https://leetcode.cn/problems/find-duplicate-subtrees/)　·　中等　·　[题目与示例](QUESTIONS.md#446-寻找重复的子树)

- **最优解**　后序结构编号与出现次数　[Java](../algo-library/src/main/resources/lessons/repeated-subtree-ids.algo) · [C++](../algo-library/src/main/resources/cpp/repeated-subtree-ids.cpp) · [Python](../algo-library/src/main/resources/python/repeated-subtree-ids.py)
  - 为空子树保留编号零。后序获得左右子树编号后，用根值和两个有序编号组成键，相同的键复用编号。每个编号第二次被遇到时记录当前节点。叶子的结构只由自身值决定。
- 完整序列化与频率统计　[Java](../algo-library/src/main/resources/lessons/repeated-subtree-write.algo) · [C++](../algo-library/src/main/resources/cpp/repeated-subtree-write.cpp) · [Python](../algo-library/src/main/resources/python/repeated-subtree-write.py)

**CT 459 · 5 次**　[1002 · 查找常用字符](https://leetcode.cn/problems/find-common-characters/)　·　简单　·　[题目与示例](QUESTIONS.md#459-查找常用字符)　·　[代码随想录](https://programmercarl.com/algo/other/1002-find-common-characters.html)

- **最优解**　逐词求字母频次下界　[Java](../algo-library/src/main/resources/lessons/common-letters-minimum.algo) · [C++](../algo-library/src/main/resources/cpp/common-letters-minimum.cpp) · [Python](../algo-library/src/main/resources/python/common-letters-minimum.py)
  - 用第一个单词建立公共频率，再分别统计后续单词的频率，把每个字母的公共次数更新为较小的一项。最后按频率展开输出。同一字母可以在所有单词中同时取出的最多份数，就是它在各单词中出现次数的最小值。
- 逐词排序与双指针交集　[Java](../algo-library/src/main/resources/lessons/common-letters-merge.algo) · [C++](../algo-library/src/main/resources/cpp/common-letters-merge.cpp) · [Python](../algo-library/src/main/resources/python/common-letters-merge.py)

**CT 479 · 5 次**　[205 · 同构字符串](https://leetcode.cn/problems/isomorphic-strings/)　·　简单　·　[题目与示例](QUESTIONS.md#479-同构字符串)　·　[代码随想录](https://programmercarl.com/algo/other/0205-isomorphic-strings.html)

- **最优解**　维护相互对应的两张映射表　[Java](../algo-library/src/main/resources/lessons/isomorphic-bijection.algo) · [C++](../algo-library/src/main/resources/cpp/isomorphic-bijection.cpp) · [Python](../algo-library/src/main/resources/python/isomorphic-bijection.py)
  - 从左到右读取两个字符串的对应字符，分别维护正向和反向映射。已有映射若与当前字符对冲突，马上返回失败。否则同时登记这对字符。正向映射确保同一字符始终替换为相同字符，反向映射确保两个不同字符不会共用一个目标。
- 对齐上一次出现的位置　[Java](../algo-library/src/main/resources/lessons/isomorphic-positions.algo) · [C++](../algo-library/src/main/resources/cpp/isomorphic-positions.cpp) · [Python](../algo-library/src/main/resources/python/isomorphic-positions.py)

**CT 480 · 5 次**　[387 · 字符串中的第一个唯一字符](https://leetcode.cn/problems/first-unique-character-in-a-string/)　·　简单　·　[题目与示例](QUESTIONS.md#480-字符串中的第一个唯一字符)

- **最优解**　计数后按原顺序定位　[Java](../algo-library/src/main/resources/lessons/unique-char-count.algo) · [C++](../algo-library/src/main/resources/cpp/unique-char-count.cpp) · [Python](../algo-library/src/main/resources/python/unique-char-count.py)
  - 第一遍为每个字母累加出现次数，第二遍沿原串从左向右查找第一个计数恰好为一的字符，返回下标。计数完成后可以在常数时间内判断任意位置是否唯一。
- 候选下标队列　[Java](../algo-library/src/main/resources/lessons/unique-char-candidates.algo) · [C++](../algo-library/src/main/resources/cpp/unique-char-candidates.cpp) · [Python](../algo-library/src/main/resources/python/unique-char-candidates.py)

**CT 510 · 4 次**　[423 · 从英文中重建数字](https://leetcode.cn/problems/reconstruct-original-digits-from-english/)　·　中等　·　[题目与示例](QUESTIONS.md#510-从英文中重建数字)

- **最优解**　解字母频次方程　[Java](../algo-library/src/main/resources/lessons/ct510-count.algo) · [C++](../algo-library/src/main/resources/cpp/ct510-count.cpp) · [Python](../algo-library/src/main/resources/python/ct510-count.py)
  - 十个英文数词固定，可以把每个数字的出现次数写成少数字母频次的加减式。只扫描一次输入就能求出解，不用在每轮重新寻找能区分单词的字母。
- 动态寻找独占字母并消去数词　[Java](../algo-library/src/main/resources/lessons/ct510-eliminate.algo) · [C++](../algo-library/src/main/resources/cpp/ct510-eliminate.cpp) · [Python](../algo-library/src/main/resources/python/ct510-eliminate.py)

**CT 531 · 4 次**　[398 · 随机数索引](https://leetcode.cn/problems/random-pick-index/)　·　中等　·　[题目与示例](QUESTIONS.md#531-随机数索引)

- **最优解**　预建哈希下标表　[Java](../algo-library/src/main/resources/lessons/ct531-index.algo) · [C++](../algo-library/src/main/resources/cpp/ct531-index.cpp) · [Python](../algo-library/src/main/resources/python/ct531-index.py)
  - 同一数组上有多次查询，按数值预存所有下标后，每次只要在对应列表中抽一个签号。期望常数时间即可回答一次查询，代价是保存全部下标。
- 按签号扫描匹配位置　[Java](../algo-library/src/main/resources/lessons/ct531-scan.algo) · [C++](../algo-library/src/main/resources/cpp/ct531-scan.cpp) · [Python](../algo-library/src/main/resources/python/ct531-scan.py)

**CT 545 · 4 次**　[697 · 数组的度](https://leetcode.cn/problems/degree-of-an-array/)　·　简单　·　[题目与示例](QUESTIONS.md#545-数组的度)

- **最优解**　首次下标与频次同步更新　[Java](../algo-library/src/main/resources/lessons/ct545-first.algo) · [C++](../algo-library/src/main/resources/cpp/ct545-first.cpp) · [Python](../algo-library/src/main/resources/python/ct545-first.py)
  - 在一次遍历中同步更新每个值的首次下标与累计次数。每次出现都可立即算出覆盖该值的最短跨度，期望线性时间即可得到答案，额外空间与不同元素数成正比。
- 逐个起点核对后缀　[Java](../algo-library/src/main/resources/lessons/ct545-suffix.algo) · [C++](../algo-library/src/main/resources/cpp/ct545-suffix.cpp) · [Python](../algo-library/src/main/resources/python/ct545-suffix.py)

**CT 554 · 4 次**　[217 · 存在重复元素](https://leetcode.cn/problems/contains-duplicate/)　·　简单　·　[题目与示例](QUESTIONS.md#554-存在重复元素)

- **最优解**　集合记录已见数值　[Java](../algo-library/src/main/resources/lessons/ct554-seen.algo) · [C++](../algo-library/src/main/resources/cpp/ct554-seen.cpp) · [Python](../algo-library/src/main/resources/python/ct554-seen.py)
  - 判断是否重复只需知道当前值此前是否出现过。集合允许期望常数时间的查询和更新，遇到重复即可提前结束，代价是线性额外空间。
- 排序后比较邻项　[Java](../algo-library/src/main/resources/lessons/ct554-sort.algo) · [C++](../algo-library/src/main/resources/cpp/ct554-sort.cpp) · [Python](../algo-library/src/main/resources/python/ct554-sort.py)

**CT 576 · 3 次**　[299 · 猜数字游戏](https://leetcode.cn/problems/bulls-and-cows/)　·　简单　·　[题目与示例](QUESTIONS.md#576-猜数字游戏)

- **最优解**　差额表即时抵消　[Java](../algo-library/src/main/resources/lessons/ct576-delta.algo) · [C++](../algo-library/src/main/resources/cpp/ct576-delta.cpp) · [Python](../algo-library/src/main/resources/python/ct576-delta.py)
  - 先排除位置完全相同的数字，再利用十个有符号计数器实时匹配另一侧先前留下的数字。只需扫描一次，额外空间固定。
- 分别计数后按位取小　[Java](../algo-library/src/main/resources/lessons/ct576-counts.algo) · [C++](../algo-library/src/main/resources/cpp/ct576-counts.cpp) · [Python](../algo-library/src/main/resources/python/ct576-counts.py)

**CT 610 · 3 次**　[705 · 设计哈希集合](https://leetcode.cn/problems/design-hashset/)　·　简单　·　[题目与示例](QUESTIONS.md#610-设计哈希集合)

- **最优解**　余数分桶与冲突链　[Java](../algo-library/src/main/resources/lessons/ct610-chain.algo) · [C++](../algo-library/src/main/resources/cpp/ct610-chain.cpp) · [Python](../algo-library/src/main/resources/python/ct610-chain.py)
  - 根据操作数设置桶数，按键取余后只在对应桶内比较完整键。键比较稀疏时不用为整个取值范围开辟空间，也能正确处理哈希冲突。
- 有限键域直接寻址　[Java](../algo-library/src/main/resources/lessons/ct610-direct.algo) · [C++](../algo-library/src/main/resources/cpp/ct610-direct.cpp) · [Python](../algo-library/src/main/resources/python/ct610-direct.py)

**CT 621 · 3 次**　[290 · 单词规律](https://leetcode.cn/problems/word-pattern/)　·　简单　·　[题目与示例](QUESTIONS.md#621-单词规律)

- **最优解**　上次出现位置　[Java](../algo-library/src/main/resources/lessons/ct621-previous.algo) · [C++](../algo-library/src/main/resources/cpp/ct621-previous.cpp) · [Python](../algo-library/src/main/resources/python/ct621-previous.py)
  - 两张表分别保存字母与单词的上次出现位置。逐项核对这些位置，一次扫描就能同时检查从字母到单词和反向的唯一性。
- 两两核对　[Java](../algo-library/src/main/resources/lessons/ct621-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/ct621-pairs.cpp) · [Python](../algo-library/src/main/resources/python/ct621-pairs.py)

**CT 629 · 3 次**　[594 · 最长和谐子序列](https://leetcode.cn/problems/longest-harmonious-subsequence/)　·　简单　·　[题目与示例](QUESTIONS.md#629-最长和谐子序列)

- **最优解**　配对相邻整数的频数　[Java](../algo-library/src/main/resources/lessons/ct629-counts.algo) · [C++](../algo-library/src/main/resources/cpp/ct629-counts.cpp) · [Python](../algo-library/src/main/resources/python/ct629-counts.py)
  - 最大值与最小值恰好相差一时，序列只会使用两个相邻整数。按频次表配对相邻值即可选满这两类元素，且无须改变原序列。
- 排序后限制窗口极差　[Java](../algo-library/src/main/resources/lessons/ct629-window.algo) · [C++](../algo-library/src/main/resources/cpp/ct629-window.cpp) · [Python](../algo-library/src/main/resources/python/ct629-window.py)

**CT 631 · 3 次**　[745 · 前缀和后缀搜索](https://leetcode.cn/problems/prefix-and-suffix-search/)　·　困难　·　[题目与示例](QUESTIONS.md#631-前缀和后缀搜索)

- **最优解**　组合键覆盖旧下标　[Java](../algo-library/src/main/resources/lessons/ct631-index.algo) · [C++](../algo-library/src/main/resources/cpp/ct631-index.cpp) · [Python](../algo-library/src/main/resources/python/ct631-index.py)
  - 词典固定且每个词最多七个字母。先按下标从小到大登记所有前后缀组合，后写入的下标覆盖旧值，重复查询只需查一次表。
- 逆序逐词查找　[Java](../algo-library/src/main/resources/lessons/ct631-reverse.algo) · [C++](../algo-library/src/main/resources/cpp/ct631-reverse.cpp) · [Python](../algo-library/src/main/resources/python/ct631-reverse.py)

**CT 634 · 3 次**　[1160 · 拼写单词](https://leetcode.cn/problems/find-words-that-can-be-formed-by-characters/)　·　简单　·　[题目与示例](QUESTIONS.md#634-拼写单词)

- **最优解**　按词复制字母库存　[Java](../algo-library/src/main/resources/lessons/ct634-stock.algo) · [C++](../algo-library/src/main/resources/cpp/ct634-stock.cpp) · [Python](../algo-library/src/main/resources/python/ct634-stock.py)
  - 字母表只有二十六种。一次统计可用数量，每个单词从相同的库存独立检查，按用量递减即可及时发现不足。
- 排序后逐项匹配　[Java](../algo-library/src/main/resources/lessons/ct634-sort.algo) · [C++](../algo-library/src/main/resources/cpp/ct634-sort.cpp) · [Python](../algo-library/src/main/resources/python/ct634-sort.py)

**CT 668 · 3 次**　[面试题 02.01 · 移除重复节点](https://leetcode.cn/problems/remove-duplicate-node-lcci/)　·　简单　·　[题目与示例](QUESTIONS.md#668-移除重复节点)

- **最优解**　集合记录保留值　[Java](../algo-library/src/main/resources/lessons/ct668-seen.algo) · [C++](../algo-library/src/main/resources/cpp/ct668-seen.cpp) · [Python](../algo-library/src/main/resources/python/ct668-seen.py)
  - 链表未排序，相同值可能相距很远。用集合保存已保留的值，沿原链向前扫描，重复节点直接越过，保留首次出现顺序。
- 固定首项扫描后缀　[Java](../algo-library/src/main/resources/lessons/ct668-runner.algo) · [C++](../algo-library/src/main/resources/cpp/ct668-runner.cpp) · [Python](../algo-library/src/main/resources/python/ct668-runner.py)

**CT 679 · 2 次**　[219 · 存在重复元素 II](https://leetcode.cn/problems/contains-duplicate-ii/)　·　简单　·　[题目与示例](QUESTIONS.md#679-存在重复元素-ii)

- **最优解**　最近位置表　[Java](../algo-library/src/main/resources/lessons/ct679-last.algo) · [C++](../algo-library/src/main/resources/cpp/ct679-last.cpp) · [Python](../algo-library/src/main/resources/python/ct679-last.py)
  - 只需记住每个数最近一次出现的下标。若最近的一次都超过允许范围，更早的出现位置也不可能满足距离条件。
- 定宽集合　[Java](../algo-library/src/main/resources/lessons/ct679-window.algo) · [C++](../algo-library/src/main/resources/cpp/ct679-window.cpp) · [Python](../algo-library/src/main/resources/python/ct679-window.py)

**CT 689 · 2 次**　[888 · 公平的糖果交换](https://leetcode.cn/problems/fair-candy-swap/)　·　简单　·　[题目与示例](QUESTIONS.md#689-公平的糖果交换)

- **最优解**　半差匹配　[Java](../algo-library/src/main/resources/lessons/ct689-lookup.algo) · [C++](../algo-library/src/main/resources/cpp/ct689-lookup.cpp) · [Python](../algo-library/src/main/resources/python/ct689-lookup.py)
  - 交换后两人总量之差会改变两倍的糖果差，因此选定甲的糖果后，乙所需的大小也随之确定。建表查询可以避免两两尝试。
- 枚举交换　[Java](../algo-library/src/main/resources/lessons/ct689-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/ct689-pairs.cpp) · [Python](../algo-library/src/main/resources/python/ct689-pairs.py)

**CT 729 · 2 次**　[244 · 最短单词距离 II](https://leetcode.cn/problems/shortest-word-distance-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#729-最短单词距离-ii)

- **最优解**　位置索引与双指针　[Java](../algo-library/src/main/resources/lessons/ct729-lists.algo) · [C++](../algo-library/src/main/resources/cpp/ct729-lists.cpp) · [Python](../algo-library/src/main/resources/python/ct729-lists.py)
  - 词典固定，先按顺序保存每个词出现的全部下标。对每组查询只需用双指针合并两张有序位置表，就能跳过与本组无关的词。
- 逐组追踪最近位置　[Java](../algo-library/src/main/resources/lessons/ct729-scan.algo) · [C++](../algo-library/src/main/resources/cpp/ct729-scan.cpp) · [Python](../algo-library/src/main/resources/python/ct729-scan.py)

**CT 750 · 2 次**　[575 · 分糖果](https://leetcode.cn/problems/distribute-candies/)　·　简单　·　[题目与示例](QUESTIONS.md#750-分糖果)

- **最优解**　集合去重与数量上限　[Java](../algo-library/src/main/resources/lessons/ct750-set.algo) · [C++](../algo-library/src/main/resources/cpp/ct750-set.cpp) · [Python](../algo-library/src/main/resources/python/ct750-set.py)
  - 可吃数量和糖果种类数都限制答案。用集合统计种类，取两个上界的较小者即可，不需要真的安排分配方案。
- 排序后按段选择　[Java](../algo-library/src/main/resources/lessons/ct750-sort.algo) · [C++](../algo-library/src/main/resources/cpp/ct750-sort.cpp) · [Python](../algo-library/src/main/resources/python/ct750-sort.py)

**CT 883 · 1 次**　[面试题 16.02 · 单词频率](https://leetcode.cn/problems/words-frequency-lcci/)　·　中等　·　[题目与示例](QUESTIONS.md#883-单词频率)

- **最优解**　建立词频表　[Java](../algo-library/src/main/resources/lessons/ct883-map.algo) · [C++](../algo-library/src/main/resources/cpp/ct883-map.cpp) · [Python](../algo-library/src/main/resources/python/ct883-map.py)
  - 书的内容固定而查询可以很多。读取全书时把同一个单词的出现次数累加到一个键上，每次查询只需一次查表，不必反复扫描。
- 按查询扫描全书　[Java](../algo-library/src/main/resources/lessons/ct883-scan.algo) · [C++](../algo-library/src/main/resources/cpp/ct883-scan.cpp) · [Python](../algo-library/src/main/resources/python/ct883-scan.py)

**CT 916 · 1 次**　[1590 · 使数组和能被 P 整除](https://leetcode.cn/problems/make-sum-divisible-by-p/)　·　中等　·　[题目与示例](QUESTIONS.md#916-使数组和能被-p-整除)

- **最优解**　前缀余数与最近起点　[Java](../algo-library/src/main/resources/lessons/ct916-index.algo) · [C++](../algo-library/src/main/resources/cpp/ct916-index.cpp) · [Python](../algo-library/src/main/resources/python/ct916-index.py)
  - 删除区间的和与全数组和对 p 同余时，剩下部分恰被整除。把前缀余数映射到最后出现的位置，就能为每个右端点常数时间找到最近起点。
- 按删除长度滚动验证　[Java](../algo-library/src/main/resources/lessons/ct916-length.algo) · [C++](../algo-library/src/main/resources/cpp/ct916-length.cpp) · [Python](../algo-library/src/main/resources/python/ct916-length.py)

**CT 918 · 1 次**　[1640 · 能否连接形成数组](https://leetcode.cn/problems/check-array-formation-through-concatenation/)　·　简单　·　[题目与示例](QUESTIONS.md#918-能否连接形成数组)

- **最优解**　由首元素匹配片段　[Java](../algo-library/src/main/resources/lessons/ct918-head.algo) · [C++](../algo-library/src/main/resources/cpp/ct918-head.cpp) · [Python](../algo-library/src/main/resources/python/ct918-head.py)
  - 每段的首元素互不相同，所以目标数组当前未匹配的第一个数唯一决定了下一段。找到它后只需核对内部元素顺序。
- 目标位置连续性　[Java](../algo-library/src/main/resources/lessons/ct918-position.algo) · [C++](../algo-library/src/main/resources/cpp/ct918-position.cpp) · [Python](../algo-library/src/main/resources/python/ct918-position.py)

**CT 929 · 1 次**　[1624 · 两个相同字符之间的最长子字符串](https://leetcode.cn/problems/largest-substring-between-two-equal-characters/)　·　简单　·　[题目与示例](QUESTIONS.md#929-两个相同字符之间的最长子字符串)

- **最优解**　记录最左出现位置　[Java](../algo-library/src/main/resources/lessons/ct929-first.algo) · [C++](../algo-library/src/main/resources/cpp/ct929-first.cpp) · [Python](../algo-library/src/main/resources/python/ct929-first.py)
  - 固定一个右端点时，最早出现的同字符能给出最大跨度。每个小写字母只需记住一个位置，顺序扫描便能找出最长内部区间。
- 从大到小试验跨度　[Java](../algo-library/src/main/resources/lessons/ct929-gap.algo) · [C++](../algo-library/src/main/resources/cpp/ct929-gap.cpp) · [Python](../algo-library/src/main/resources/python/ct929-gap.py)

**CT 949 · 1 次**　[170 · 两数之和 III - 数据结构设计](https://leetcode.cn/problems/two-sum-iii-data-structure-design/)　·　简单　·　[题目与示例](QUESTIONS.md#949-两数之和-iii---数据结构设计)

- **最优解**　频次表查找补数　[Java](../algo-library/src/main/resources/lessons/ct949-count.algo) · [C++](../algo-library/src/main/resources/cpp/ct949-count.cpp) · [Python](../algo-library/src/main/resources/python/ct949-count.py)
  - 记录每种数的出现次数能让添加保持平均常数时间。查询只需枚举不同的值并检查补数。两个加数相同时必须有两次独立插入。
- 预存所有可达和　[Java](../algo-library/src/main/resources/lessons/ct949-sums.algo) · [C++](../algo-library/src/main/resources/cpp/ct949-sums.cpp) · [Python](../algo-library/src/main/resources/python/ct949-sums.py)

**CT 985 · 1 次**　[676 · 实现一个魔法字典](https://leetcode.cn/problems/implement-magic-dictionary/)　·　中等　·　[题目与示例](QUESTIONS.md#985-实现一个魔法字典)

- **最优解**　单字符遮盖与位集合　[Java](../algo-library/src/main/resources/lessons/ct985-mask.algo) · [C++](../algo-library/src/main/resources/cpp/ct985-mask.cpp) · [Python](../algo-library/src/main/resources/python/ct985-mask.py)
  - 把每个词轮流遮住一位，并记录被遮住的字母集合。查询时找到同一模式下不同的字母，即可保证其他位置都相同，且确实修改了一个字符。
- 逐词计算不同位置数　[Java](../algo-library/src/main/resources/lessons/ct985-compare.algo) · [C++](../algo-library/src/main/resources/cpp/ct985-compare.cpp) · [Python](../algo-library/src/main/resources/python/ct985-compare.py)

**CT 1030 · 1 次**　[1261 · 在受污染的二叉树中查找元素](https://leetcode.cn/problems/find-elements-in-a-contaminated-binary-tree/)　·　中等　·　[题目与示例](QUESTIONS.md#1030-在受污染的二叉树中查找元素)

- **最优解**　按层复原并建立集合　[Java](../algo-library/src/main/resources/lessons/ct1030-set.algo) · [C++](../algo-library/src/main/resources/cpp/ct1030-set.cpp) · [Python](../algo-library/src/main/resources/python/ct1030-set.py)
  - 还原时顺手把所有节点编号插入集合，避免每次查询重新走一条树路径。目标重复时也只需一次集合查找。
- 按编号二进制路径查询　[Java](../algo-library/src/main/resources/lessons/ct1030-bits.algo) · [C++](../algo-library/src/main/resources/cpp/ct1030-bits.cpp) · [Python](../algo-library/src/main/resources/python/ct1030-bits.py)

**CT 1038 · 1 次**　[1487 · 保证文件名唯一](https://leetcode.cn/problems/making-file-names-unique/)　·　中等　·　[题目与示例](QUESTIONS.md#1038-保证文件名唯一)

- **最优解**　按名称记忆下一后缀　[Java](../algo-library/src/main/resources/lessons/ct1038-cursor.algo) · [C++](../algo-library/src/main/resources/cpp/ct1038-cursor.cpp) · [Python](../algo-library/src/main/resources/python/ct1038-cursor.py)
  - 重名时必须寻找最小空闲正整数后缀。为每个基础名保存下次尝试的起点，已经占用的编号就不必反复检查。
- 扫描已分配的后缀　[Java](../algo-library/src/main/resources/lessons/ct1038-blocks.algo) · [C++](../algo-library/src/main/resources/cpp/ct1038-blocks.cpp) · [Python](../algo-library/src/main/resources/python/ct1038-blocks.py)

**CT 1082 · 1 次**　[1282 · 用户分组](https://leetcode.cn/problems/group-the-people-given-the-group-size-they-belong-to/)　·　中等　·　[题目与示例](QUESTIONS.md#1082-用户分组)

- **最优解**　分桶满员即交付　[Java](../algo-library/src/main/resources/lessons/ct1082-bucket.algo) · [C++](../algo-library/src/main/resources/cpp/ct1082-bucket.cpp) · [Python](../algo-library/src/main/resources/python/ct1082-bucket.py)
  - 不同人数的组互不影响。按要求人数建立独立的等待区，每读到一个用户就将其放到对应区域，满员时直接交付这一组。
- 排序切段与完成位置　[Java](../algo-library/src/main/resources/lessons/ct1082-sort.algo) · [C++](../algo-library/src/main/resources/cpp/ct1082-sort.cpp) · [Python](../algo-library/src/main/resources/python/ct1082-sort.py)

**CT 1098 · 1 次**　[1166 · 设计文件系统](https://leetcode.cn/problems/design-file-system/)　·　中等　·　[题目与示例](QUESTIONS.md#1098-设计文件系统)

- **最优解**　完整路径索引　[Java](../algo-library/src/main/resources/lessons/ct1098-map.algo) · [C++](../algo-library/src/main/resources/cpp/ct1098-map.cpp) · [Python](../algo-library/src/main/resources/python/ct1098-map.py)
  - 完整路径天然是唯一键。创建时只需检查父路径存在且目标路径尚未登记，读取时按原路径直接查询。
- 有序路径表二分定位　[Java](../algo-library/src/main/resources/lessons/ct1098-ordered.algo) · [C++](../algo-library/src/main/resources/cpp/ct1098-ordered.cpp) · [Python](../algo-library/src/main/resources/python/ct1098-ordered.py)

**CT 1099 · 1 次**　[648 · 单词替换](https://leetcode.cn/problems/replace-words/)　·　中等　·　[题目与示例](QUESTIONS.md#1099-单词替换)

- **最优解**　枚举前缀查集合　[Java](../algo-library/src/main/resources/lessons/ct1099-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct1099-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct1099-prefix.py)
  - 把词根放入哈希集合，从短到长检查每个词的前缀，第一次命中就能确定替换结果，无需逐个遍历所有词根。
- 按词根长度排序匹配　[Java](../algo-library/src/main/resources/lessons/ct1099-ordered.algo) · [C++](../algo-library/src/main/resources/cpp/ct1099-ordered.cpp) · [Python](../algo-library/src/main/resources/python/ct1099-ordered.py)

**CT 1134 · 1 次**　[1570 · 两个稀疏向量的点积](https://leetcode.cn/problems/dot-product-of-two-sparse-vectors/)　·　中等　·　[题目与示例](QUESTIONS.md#1134-两个稀疏向量的点积)

- **最优解**　遍历较小的坐标表　[Java](../algo-library/src/main/resources/lessons/ct1134-hash.algo) · [C++](../algo-library/src/main/resources/cpp/ct1134-hash.cpp) · [Python](../algo-library/src/main/resources/python/ct1134-hash.py)
  - 零项对点积没有贡献。只保存非零坐标，再遍历非零项更少的一方到另一方查找同一坐标，点积阶段的代价只与较小的非零项数有关。
- 有序坐标双指针归并　[Java](../algo-library/src/main/resources/lessons/ct1134-merge.algo) · [C++](../algo-library/src/main/resources/cpp/ct1134-merge.cpp) · [Python](../algo-library/src/main/resources/python/ct1134-merge.py)

**CT 1148 · 1 次**　[609 · 在系统中查找重复文件](https://leetcode.cn/problems/find-duplicate-file-in-system/)　·　中等　·　[题目与示例](QUESTIONS.md#1148-在系统中查找重复文件)

- **最优解**　按内容建立路径组　[Java](../algo-library/src/main/resources/lessons/ct1148-content.algo) · [C++](../algo-library/src/main/resources/cpp/ct1148-content.cpp) · [Python](../algo-library/src/main/resources/python/ct1148-content.py)
  - 以括号内的完整内容作为分组键，按出现次序把文件路径加入对应组。只保留含多个路径的组，避免逐个文件两两比较。
- 逐组核对未分类文件　[Java](../algo-library/src/main/resources/lessons/ct1148-compare.algo) · [C++](../algo-library/src/main/resources/cpp/ct1148-compare.cpp) · [Python](../algo-library/src/main/resources/python/ct1148-compare.py)

**CT 1152 · 1 次**　[929 · 独特的电子邮件地址](https://leetcode.cn/problems/unique-email-addresses/)　·　简单　·　[题目与示例](QUESTIONS.md#1152-独特的电子邮件地址)

- **最优解**　扫描本地名与集合去重　[Java](../algo-library/src/main/resources/lessons/ct1152-hash.algo) · [C++](../algo-library/src/main/resources/cpp/ct1152-hash.cpp) · [Python](../algo-library/src/main/resources/python/ct1152-hash.py)
  - 先把每个地址转成唯一的真实收件地址，域名原样保留。用集合去重只需一次扫描，平均耗时与输入总字符数成正比。
- 截取规范地址后排序计段　[Java](../algo-library/src/main/resources/lessons/ct1152-sort.algo) · [C++](../algo-library/src/main/resources/cpp/ct1152-sort.cpp) · [Python](../algo-library/src/main/resources/python/ct1152-sort.py)

## 深度优先搜索

[返回分类索引](#分类索引)

**CT 10 · 339 次**　[200 · 岛屿数量](https://leetcode.cn/problems/number-of-islands/)　·　中等　·　[题目与示例](QUESTIONS.md#010-岛屿数量)　·　[代码随想录](https://programmercarl.com/algo/other/0200-number-of-islands-dfs.html)

- **最优解**　原地标记回退方向　[Java](../algo-library/src/main/resources/lessons/islands-path.algo) · [C++](../algo-library/src/main/resources/cpp/islands-path.cpp) · [Python](../algo-library/src/main/resources/python/islands-path.py)
  - 在允许改写网格时，来路方向可以写回已经访问的陆地。每格工作量有上界，也无需单独开栈。需要保留输入时可先复制。
- 递归深搜标记连通块　[Java](../algo-library/src/main/resources/lessons/islands.algo) · [C++](../algo-library/src/main/resources/cpp/islands.cpp) · [Python](../algo-library/src/main/resources/python/islands.py)
- 广度优先搜索　[Java](../algo-library/src/main/resources/lessons/islands-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/islands-bfs.cpp) · [Python](../algo-library/src/main/resources/python/islands-bfs.py)
- 并查集合并陆地　[Java](../algo-library/src/main/resources/lessons/islands-set.algo) · [C++](../algo-library/src/main/resources/cpp/islands-set.cpp) · [Python](../algo-library/src/main/resources/python/islands-set.py)

**CT 22 · 273 次**　[236 · 二叉树的最近公共祖先](https://leetcode.cn/problems/lowest-common-ancestor-of-a-binary-tree/)　·　中等　·　[题目与示例](QUESTIONS.md#022-二叉树的最近公共祖先)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/0236-lowest-common-ancestor-of-a-binary-tree.html)

- **最优解**　后序递归汇合　[Java](../algo-library/src/main/resources/lessons/lca.algo) · [C++](../algo-library/src/main/resources/cpp/lca.cpp) · [Python](../algo-library/src/main/resources/python/lca.py)
  - 后序搜索把左右子树是否已经找到目标一起带回。只需当前路径的递归空间，免去整棵树的父节点表。
- 父指针表与祖先集合　[Java](../algo-library/src/main/resources/lessons/lca-parent.algo) · [C++](../algo-library/src/main/resources/cpp/lca-parent.cpp) · [Python](../algo-library/src/main/resources/python/lca-parent.py)

**CT 36 · 187 次**　[124 · 二叉树中的最大路径和](https://leetcode.cn/problems/binary-tree-maximum-path-sum/)　·　困难　·　[题目与示例](QUESTIONS.md#036-二叉树中的最大路径和)　·　[代码随想录](https://programmercarl.com/hot100/0124.binary-tree-maximum-path-sum.html)

- **最优解**　后序合并左右最大贡献　[Java](../algo-library/src/main/resources/lessons/max-path.algo) · [C++](../algo-library/src/main/resources/cpp/max-path.cpp) · [Python](../algo-library/src/main/resources/python/max-path.py)
  - 最优路径总有一个最高拐点。后序访问时只把能继续向上延长的一侧交给父节点，同时比较两边合并后的整条路径。
- 显式后序栈与贡献表　[Java](../algo-library/src/main/resources/lessons/max-path-stack.algo) · [C++](../algo-library/src/main/resources/cpp/max-path-stack.cpp) · [Python](../algo-library/src/main/resources/python/max-path-stack.py)

**CT 41 · 161 次**　[199 · 二叉树的右视图](https://leetcode.cn/problems/binary-tree-right-side-view/)　·　中等　·　[题目与示例](QUESTIONS.md#041-二叉树的右视图)　·　[代码随想录](https://programmercarl.com/hot100/0199.binary-tree-right-side-view.html)

- **最优解**　先右后左记录首次到达　[Java](../algo-library/src/main/resources/lessons/right-view-dfs.algo) · [C++](../algo-library/src/main/resources/cpp/right-view-dfs.cpp) · [Python](../algo-library/src/main/resources/python/right-view-dfs.py)
  - 先走右子树，每层第一个到达的节点就是右视图。时间线性，宽树上只需保留一条路径。极深的树也可以比较队列方案。
- 逐层记录末节点　[Java](../algo-library/src/main/resources/lessons/right-view.algo) · [C++](../algo-library/src/main/resources/cpp/right-view.cpp) · [Python](../algo-library/src/main/resources/python/right-view.py)

**CT 66 · 98 次**　[101 · 对称二叉树](https://leetcode.cn/problems/symmetric-tree/)　·　简单　·　[题目与示例](QUESTIONS.md#066-对称二叉树)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/0101-symmetric-tree.html)

- **最优解**　成对镜像递归　[Java](../algo-library/src/main/resources/lessons/symmetric.algo) · [C++](../algo-library/src/main/resources/cpp/symmetric.cpp) · [Python](../algo-library/src/main/resources/python/symmetric.py)
  - 一对镜像位置只比较一次，首个冲突即可结束。递归栈随树高变化，宽树上更省空间，极深的树可用队列版。
- 成对入队比较　[Java](../algo-library/src/main/resources/lessons/symmetric-queue.algo) · [C++](../algo-library/src/main/resources/cpp/symmetric-queue.cpp) · [Python](../algo-library/src/main/resources/python/symmetric-queue.py)

**CT 67 · 97 次**　[695 · 岛屿的最大面积](https://leetcode.cn/problems/max-area-of-island/)　·　中等　·　原新增　·　[题目与示例](QUESTIONS.md#067-岛屿的最大面积)　·　[代码随想录](https://programmercarl.com/algo/other/0695-max-area-of-island.html)

- **最优解**　原地深搜与方向标记回退　[Java](../algo-library/src/main/resources/lessons/max-island.algo) · [C++](../algo-library/src/main/resources/cpp/max-island.cpp) · [Python](../algo-library/src/main/resources/python/max-island.py)
  - 能改写网格时，陆地格本身可以保存来路。只访问每个格子常数次，避免大岛带来的递归栈增长。
- 广搜统计连通块　[Java](../algo-library/src/main/resources/lessons/area-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/area-bfs.cpp) · [Python](../algo-library/src/main/resources/python/area-bfs.py)
- 递归淹没陆地　[Java](../algo-library/src/main/resources/lessons/area-dfs.algo) · [C++](../algo-library/src/main/resources/cpp/area-dfs.cpp) · [Python](../algo-library/src/main/resources/python/area-dfs.py)

**CT 72 · 92 次**　[104 · 二叉树的最大深度](https://leetcode.cn/problems/maximum-depth-of-binary-tree/)　·　简单　·　[题目与示例](QUESTIONS.md#072-二叉树的最大深度)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/0104-maximum-depth-of-binary-tree.html)

- **最优解**　合并两侧子树高度　[Java](../algo-library/src/main/resources/lessons/depth.algo) · [C++](../algo-library/src/main/resources/cpp/depth.cpp) · [Python](../algo-library/src/main/resources/python/depth.py)
  - 每个父节点只要左右两棵子树的高度就能算出自身高度。后序访问每个节点一次，额外状态沿当前路径保存。
- 逐层统计树高　[Java](../algo-library/src/main/resources/lessons/depth-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/depth-bfs.cpp) · [Python](../algo-library/src/main/resources/python/depth-bfs.py)
- 显式栈记录深度　[Java](../algo-library/src/main/resources/lessons/depth-stack.algo) · [C++](../algo-library/src/main/resources/cpp/depth-stack.cpp) · [Python](../algo-library/src/main/resources/python/depth-stack.py)

**CT 74 · 90 次**　[110 · 平衡二叉树](https://leetcode.cn/problems/balanced-binary-tree/)　·　简单　·　原新增　·　[题目与示例](QUESTIONS.md#074-平衡二叉树)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/0110-balanced-binary-tree.html)

- **最优解**　后序求高与失衡短路　[Java](../algo-library/src/main/resources/lessons/balanced-tree.algo) · [C++](../algo-library/src/main/resources/cpp/balanced-tree.cpp) · [Python](../algo-library/src/main/resources/python/balanced-tree.py)
  - 求高和判断失衡可以在同一趟后序遍历中完成。一旦某个子树失衡就向上返回标记，无需重新求高或保存全树高度表。
- 自顶向下反复求高　[Java](../algo-library/src/main/resources/lessons/balance-top.algo) · [C++](../algo-library/src/main/resources/cpp/balance-top.cpp) · [Python](../algo-library/src/main/resources/python/balance-top.py)
- 显式后序高度表　[Java](../algo-library/src/main/resources/lessons/balance-stack.algo) · [C++](../algo-library/src/main/resources/cpp/balance-stack.cpp) · [Python](../algo-library/src/main/resources/python/balance-stack.py)

**CT 82 · 84 次**　[662 · 二叉树最大宽度](https://leetcode.cn/problems/maximum-width-of-binary-tree/)　·　中等　·　原新增　·　[题目与示例](QUESTIONS.md#082-二叉树最大宽度)

- **最优解**　深搜记录每层最左位置　[Java](../algo-library/src/main/resources/lessons/width-dfs.algo) · [C++](../algo-library/src/main/resources/cpp/width-dfs.cpp) · [Python](../algo-library/src/main/resources/python/width-dfs.py)
  - 先向左访问，以每层首个节点为参照保留空位跨度。线性处理真实节点，辅助空间只随树高增长，适合很宽的树。
- 分层广搜与相对编号　[Java](../algo-library/src/main/resources/lessons/tree-width.algo) · [C++](../algo-library/src/main/resources/cpp/tree-width.cpp) · [Python](../algo-library/src/main/resources/python/tree-width.py)

**CT 85 · 83 次**　[543 · 二叉树的直径](https://leetcode.cn/problems/diameter-of-binary-tree/)　·　简单　·　[题目与示例](QUESTIONS.md#085-二叉树的直径)　·　[代码随想录](https://programmercarl.com/hot100/0543.diameter-of-binary-tree.html)

- **最优解**　后序合并两侧深度　[Java](../algo-library/src/main/resources/lessons/diameter.algo) · [C++](../algo-library/src/main/resources/cpp/diameter.cpp) · [Python](../algo-library/src/main/resources/python/diameter.py)
  - 每个节点同时提供向下的最大高度和经过它的候选直径。一次后序遍历就能处理所有拐点，无需重复求高。
- 枚举拐点并求子树高度　[Java](../algo-library/src/main/resources/lessons/diameter-top.algo) · [C++](../algo-library/src/main/resources/cpp/diameter-top.cpp) · [Python](../algo-library/src/main/resources/python/diameter-top.py)
- 显式后序合并高度　[Java](../algo-library/src/main/resources/lessons/diameter-stack.algo) · [C++](../algo-library/src/main/resources/cpp/diameter-stack.cpp) · [Python](../algo-library/src/main/resources/python/diameter-stack.py)

**CT 87 · 78 次**　[113 · 路径总和 II](https://leetcode.cn/problems/path-sum-ii/)　·　中等　·　原新增　·　[题目与示例](QUESTIONS.md#087-路径总和-ii)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/0112-path-sum.html#_113-%E8%B7%AF%E5%BE%84%E6%80%BB%E5%92%8Cii)

- **最优解**　深度优先回溯与命中时复制　[Java](../algo-library/src/main/resources/lessons/path-sum-list.algo) · [C++](../algo-library/src/main/resources/cpp/path-sum-list.cpp) · [Python](../algo-library/src/main/resources/python/path-sum-list.py)
  - 复用一条当前路径，只有命中叶子才复制给结果。时间与访问节点数、输出总长度之和同阶，栈上只保存活跃路径。
- 广搜保存路径与累加和　[Java](../algo-library/src/main/resources/lessons/paths-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/paths-bfs.cpp) · [Python](../algo-library/src/main/resources/python/paths-bfs.py)

**CT 93 · 72 次**　[112 · 路径总和](https://leetcode.cn/problems/path-sum/)　·　简单　·　[题目与示例](QUESTIONS.md#093-路径总和)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/0112-path-sum.html)

- **最优解**　递归传递剩余目标　[Java](../algo-library/src/main/resources/lessons/path-sum.algo) · [C++](../algo-library/src/main/resources/cpp/path-sum.cpp) · [Python](../algo-library/src/main/resources/python/path-sum.py)
  - 沿路径扣除已访问的值，叶子处检查剩余值是否为零。找到一条就能结束，栈空间随树高变化，无需复制整条路径。
- 广搜累计路径和　[Java](../algo-library/src/main/resources/lessons/path-sum-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/path-sum-bfs.cpp) · [Python](../algo-library/src/main/resources/python/path-sum-bfs.py)
- 显式栈传递剩余值　[Java](../algo-library/src/main/resources/lessons/path-sum-stack.algo) · [C++](../algo-library/src/main/resources/cpp/path-sum-stack.cpp) · [Python](../algo-library/src/main/resources/python/path-sum-stack.py)

**CT 105 · 60 次**　[297 · 二叉树的序列化与反序列化](https://leetcode.cn/problems/serialize-and-deserialize-binary-tree/)　·　困难　·　[题目与示例](QUESTIONS.md#105-二叉树的序列化与反序列化)

- **最优解**　前序空标记与递归还原　[Java](../algo-library/src/main/resources/lessons/tree-codec-pre.algo) · [C++](../algo-library/src/main/resources/cpp/tree-codec-pre.cpp) · [Python](../algo-library/src/main/resources/python/tree-codec-pre.py)
  - 先写根，再写完整的左右子树。空指针也写入一个标记，读取时每次递归恰好消耗一棵子树。标记唯一说明当前子树是否为空。
- 队列层序存取　[Java](../algo-library/src/main/resources/lessons/tree-codec-level.algo) · [C++](../algo-library/src/main/resources/cpp/tree-codec-level.cpp) · [Python](../algo-library/src/main/resources/python/tree-codec-level.py)

**CT 113 · 56 次**　[剑指 Offer 26 · LCR 143 · 树的子结构](https://leetcode.cn/problems/shu-de-zi-jie-gou-lcof/)　·　中等　·　[题目与示例](QUESTIONS.md#113-树的子结构)

- **最优解**　递归枚举起点并匹配　[Java](../algo-library/src/main/resources/lessons/tree-substructure.algo) · [C++](../algo-library/src/main/resources/cpp/tree-substructure.cpp) · [Python](../algo-library/src/main/resources/python/tree-substructure.py)
  - 依次把每个非空节点当作候选根。从候选处同时向下检查两棵树，模式走完就算成功。候选根只可能在当前节点或它的一棵子树中。
- 按层筛选同值候选　[Java](../algo-library/src/main/resources/lessons/tree-substructure-level.algo) · [C++](../algo-library/src/main/resources/cpp/tree-substructure-level.cpp) · [Python](../algo-library/src/main/resources/python/tree-substructure-level.py)

**CT 146 · 42 次**　[145 · 二叉树的后序遍历](https://leetcode.cn/problems/binary-tree-postorder-traversal/)　·　中等　·　[题目与示例](QUESTIONS.md#146-二叉树的后序遍历)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/recursive-binary-tree-traversal.html)

- **最优解**　递归后序遍历　[Java](../algo-library/src/main/resources/lessons/postorder.algo) · [C++](../algo-library/src/main/resources/cpp/postorder.cpp) · [Python](../algo-library/src/main/resources/python/postorder.py)
  - 左右子树结束后访问根，每个节点恰好访问一次，只需保存当前根到叶路径上的调用。
- 根右左序列反转　[Java](../algo-library/src/main/resources/lessons/postorder-reverse.algo) · [C++](../algo-library/src/main/resources/cpp/postorder-reverse.cpp) · [Python](../algo-library/src/main/resources/python/postorder-reverse.py)

**CT 239 · 20 次**　[剑指 Offer 34 · LCR 153 · 二叉树中和为某一值的路径](https://leetcode.cn/problems/er-cha-shu-zhong-he-wei-mou-yi-zhi-de-lu-jing-lcof/)　·　中等　·　[题目与示例](QUESTIONS.md#239-二叉树中和为某一值的路径)

- **最优解**　深度优先回溯与命中时复制　[Java](../algo-library/src/main/resources/lessons/ct239-path-sum-list.algo) · [C++](../algo-library/src/main/resources/cpp/ct239-path-sum-list.cpp) · [Python](../algo-library/src/main/resources/python/ct239-path-sum-list.py)
  - 二叉树中和为某一值的路径与路径总和 II采用相同输入约定。复用一条当前路径，只有命中叶子才复制给结果。时间与访问节点数、输出总长度之和同阶，栈上只保存活跃路径。
- 广搜保存路径与累加和　[Java](../algo-library/src/main/resources/lessons/ct239-paths-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/ct239-paths-bfs.cpp) · [Python](../algo-library/src/main/resources/python/ct239-paths-bfs.py)

**CT 257 · 17 次**　[257 · 二叉树的所有路径](https://leetcode.cn/problems/binary-tree-paths/)　·　简单　·　[题目与示例](QUESTIONS.md#257-二叉树的所有路径)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/0257-binary-tree-paths.html)

- **最优解**　共用路径栈的回溯　[Java](../algo-library/src/main/resources/lessons/root-leaf-paths.algo) · [C++](../algo-library/src/main/resources/cpp/root-leaf-paths.cpp) · [Python](../algo-library/src/main/resources/python/root-leaf-paths.py)
  - 沿根到当前节点的路径维护一组值。进入节点时压入，只有真正到达叶子才拼出路径，返回父节点前再弹出。进入每层后，栈里的内容恰好是该根到当前节点的所有值。
- 显式栈保存节点与路径副本　[Java](../algo-library/src/main/resources/lessons/root-leaf-iter.algo) · [C++](../algo-library/src/main/resources/cpp/root-leaf-iter.cpp) · [Python](../algo-library/src/main/resources/python/root-leaf-iter.py)

**CT 264 · 17 次**　[100 · 相同的树](https://leetcode.cn/problems/same-tree/)　·　简单　·　[题目与示例](QUESTIONS.md#264-相同的树)　·　[代码随想录](https://programmercarl.com/algo/other/0100-same-tree.html)

- **最优解**　同步递归比较　[Java](../algo-library/src/main/resources/lessons/same-tree-recursive.algo) · [C++](../algo-library/src/main/resources/cpp/same-tree-recursive.cpp) · [Python](../algo-library/src/main/resources/python/same-tree-recursive.py)
  - 同时向下比较两个根。若两个根值相等，还须对两边的左孩子、右孩子分别做同样的判断。树相同恰好等价于两棵树同时为空，或者根值相同且左右子树均对应相同。
- 双队列逐层核对　[Java](../algo-library/src/main/resources/lessons/same-tree-level.algo) · [C++](../algo-library/src/main/resources/cpp/same-tree-level.cpp) · [Python](../algo-library/src/main/resources/python/same-tree-level.py)

**CT 273 · 15 次**　[437 · 路径总和 III](https://leetcode.cn/problems/path-sum-iii/)　·　中等　·　[题目与示例](QUESTIONS.md#273-路径总和-iii)　·　[代码随想录](https://programmercarl.com/hot100/0437.path-sum-iii.html)

- **最优解**　回溯维护路径前缀和　[Java](../algo-library/src/main/resources/lessons/path-count.algo) · [C++](../algo-library/src/main/resources/cpp/path-count.cpp) · [Python](../algo-library/src/main/resources/python/path-count.py)
  - 记录当前祖先链上的前缀和出现次数，同一次访问就能统计所有以当前节点结束的路径，期望时间为线性。
- 枚举起点向下搜索　[Java](../algo-library/src/main/resources/lessons/path-count-start.algo) · [C++](../algo-library/src/main/resources/cpp/path-count-start.cpp) · [Python](../algo-library/src/main/resources/python/path-count-start.py)

**CT 297 · 14 次**　[617 · 合并二叉树](https://leetcode.cn/problems/merge-two-binary-trees/)　·　简单　·　[题目与示例](QUESTIONS.md#297-合并二叉树)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/0617-merge-two-binary-trees.html)

- **最优解**　递归复用独有子树　[Java](../algo-library/src/main/resources/lessons/tree-merge-dfs.algo) · [C++](../algo-library/src/main/resources/cpp/tree-merge-dfs.cpp) · [Python](../algo-library/src/main/resources/python/tree-merge-dfs.py)
  - 同步检查两棵树的对应节点。有一边为空时直接复用另一边，否则把第二棵树的值累加到第一棵，并递归合并同方向孩子。每个位置的定义相互独立。
- 成对排队逐层合并　[Java](../algo-library/src/main/resources/lessons/tree-merge-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/tree-merge-bfs.cpp) · [Python](../algo-library/src/main/resources/python/tree-merge-bfs.py)

**CT 344 · 11 次**　[133 · 克隆图](https://leetcode.cn/problems/clone-graph/)　·　中等　·　[题目与示例](QUESTIONS.md#344-克隆图)

- **最优解**　深搜先登记副本再接边　[Java](../algo-library/src/main/resources/lessons/clone-graph-depth.algo) · [C++](../algo-library/src/main/resources/cpp/clone-graph-depth.cpp) · [Python](../algo-library/src/main/resources/python/clone-graph-depth.py)
  - 每次第一次到达一个节点就新建副本并立刻放入映射，然后递归复制每个邻居。已经登记过的节点直接取回原有副本。登记发生在所有递归之前，沿环返回时会找到已经存在的对象，因此不会无限递归，也不会把一个节点错误地拆成几个。
- 队列广搜逐点补齐邻居　[Java](../algo-library/src/main/resources/lessons/clone-graph-level.algo) · [C++](../algo-library/src/main/resources/cpp/clone-graph-level.cpp) · [Python](../algo-library/src/main/resources/python/clone-graph-level.py)

**CT 403 · 8 次**　[559 · N叉树的最大深度](https://leetcode.cn/problems/maximum-depth-of-n-ary-tree/)　·　简单　·　[题目与示例](QUESTIONS.md#403-n叉树的最大深度)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/0104-maximum-depth-of-binary-tree.html#_559-n%E5%8F%89%E6%A0%91%E7%9A%84%E6%9C%80%E5%A4%A7%E6%B7%B1%E5%BA%A6)

- **最优解**　子树高度取最大　[Java](../algo-library/src/main/resources/lessons/nary-depth-recursive.algo) · [C++](../algo-library/src/main/resources/cpp/nary-depth-recursive.cpp) · [Python](../algo-library/src/main/resources/python/nary-depth-recursive.py)
  - 先算所有孩子为根的子树高度。只保留其中最大值，加上当前节点本身的一层并返回。任意从当前节点到叶子的路径必须经过某个孩子，叶节点没有孩子，高度正好为一。
- 逐层计数到队列清空　[Java](../algo-library/src/main/resources/lessons/nary-depth-levels.algo) · [C++](../algo-library/src/main/resources/cpp/nary-depth-levels.cpp) · [Python](../algo-library/src/main/resources/python/nary-depth-levels.py)

**CT 432 · 6 次**　[694 · 不同岛屿的数量](https://leetcode.cn/problems/number-of-distinct-islands/)　·　中等　·　[题目与示例](QUESTIONS.md#432-不同岛屿的数量)

- **最优解**　深搜方向与回退序列　[Java](../algo-library/src/main/resources/lessons/island-shape-dfs.algo) · [C++](../algo-library/src/main/resources/cpp/island-shape-dfs.cpp) · [Python](../algo-library/src/main/resources/python/island-shape-dfs.py)
  - 固定按行优先寻找每座岛的起点，并以相同方向次序深搜。每走到新格子记下方向，结束一个格子时写回退标志。把得到的形状编码加入集合。平移不改变起点相对于岛的选择，也不改变固定方向遍历的顺序。
- 广搜记录相对坐标　[Java](../algo-library/src/main/resources/lessons/island-shape-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/island-shape-bfs.cpp) · [Python](../algo-library/src/main/resources/python/island-shape-bfs.py)

**CT 462 · 5 次**　[1254 · 统计封闭岛屿的数目](https://leetcode.cn/problems/number-of-closed-islands/)　·　中等　·　[题目与示例](QUESTIONS.md#462-统计封闭岛屿的数目)　·　[代码随想录](https://programmercarl.com/algo/other/1254-number-of-closed-islands.html)

- **最优解**　先消去边界连通分量　[Java](../algo-library/src/main/resources/lessons/closed-island-boundary.algo) · [C++](../algo-library/src/main/resources/cpp/closed-island-boundary.cpp) · [Python](../algo-library/src/main/resources/python/closed-island-boundary.py)
  - 先从四条边出发，把所有与边界相连的陆地通过深搜标作水。随后扫描内部，遇到尚未标记的陆地就记录一座封闭岛，并标记整个连通分量。任何不封闭的岛都至少含一个边界点，会被第一轮完整移除。
- 逐岛广搜检查边界　[Java](../algo-library/src/main/resources/lessons/closed-island-flag.algo) · [C++](../algo-library/src/main/resources/cpp/closed-island-flag.cpp) · [Python](../algo-library/src/main/resources/python/closed-island-flag.py)

**CT 488 · 5 次**　[1325 · 删除给定值的叶子节点](https://leetcode.cn/problems/delete-leaves-with-a-given-value/)　·　中等　·　[题目与示例](QUESTIONS.md#488-删除给定值的叶子节点)

- **最优解**　后序递归归并剪枝结果　[Java](../algo-library/src/main/resources/lessons/remove-leaf-recursive.algo) · [C++](../algo-library/src/main/resources/cpp/remove-leaf-recursive.cpp) · [Python](../algo-library/src/main/resources/python/remove-leaf-recursive.py)
  - 先递归删除两棵子树中的目标叶子，并接回处理后的子树根。接着观察当前节点的新状态，若它已是目标叶子就返回空，否则保留该节点。归来时两个孩子都已经达到不会再删除的状态。
- 哨兵根与显式后序栈　[Java](../algo-library/src/main/resources/lessons/remove-leaf-frames.algo) · [C++](../algo-library/src/main/resources/cpp/remove-leaf-frames.cpp) · [Python](../algo-library/src/main/resources/python/remove-leaf-frames.py)

**CT 498 · 5 次**　[428 · 序列化和反序列化 N 叉树](https://leetcode.cn/problems/serialize-and-deserialize-n-ary-tree/)　·　困难　·　[题目与示例](QUESTIONS.md#498-序列化和反序列化-n-叉树)

- **最优解**　先序写入值和孩子个数　[Java](../algo-library/src/main/resources/lessons/nary-codec-depth.algo) · [C++](../algo-library/src/main/resources/cpp/nary-codec-depth.cpp) · [Python](../algo-library/src/main/resources/python/nary-codec-depth.py)
  - 先按先序写出每个节点的值和孩子个数。解码时保留一个共享的读取位置，先建当前节点，再递归读取指定数量的子树。孩子个数决定了后续需要递归读取几棵子树。
- 层序先写个数再写孩子值　[Java](../algo-library/src/main/resources/lessons/nary-codec-levels.algo) · [C++](../algo-library/src/main/resources/cpp/nary-codec-levels.cpp) · [Python](../algo-library/src/main/resources/python/nary-codec-levels.py)

**CT 500 · 5 次**　[404 · 左叶子之和](https://leetcode.cn/problems/sum-of-left-leaves/)　·　简单　·　[题目与示例](QUESTIONS.md#500-左叶子之和)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/0404-sum-of-left-leaves.html)

- **最优解**　递归传入是否为左孩子　[Java](../algo-library/src/main/resources/lessons/left-leaves-flag.algo) · [C++](../algo-library/src/main/resources/cpp/left-leaves-flag.cpp) · [Python](../algo-library/src/main/resources/python/left-leaves-flag.py)
  - 从根出发，把当前节点是否通过左边到达作为参数。在叶子处仅当标记为真才返回自身值。内部节点分别得到左右子树的贡献，再相加返回。每个非根节点都有唯一的父节点，所以递归参数恰好记录它相对于父节点的位置。
- 层序遍历由父节点识别左叶　[Java](../algo-library/src/main/resources/lessons/left-leaves-parents.algo) · [C++](../algo-library/src/main/resources/cpp/left-leaves-parents.cpp) · [Python](../algo-library/src/main/resources/python/left-leaves-parents.py)

**CT 526 · 4 次**　[951 · 翻转等价二叉树](https://leetcode.cn/problems/flip-equivalent-binary-trees/)　·　中等　·　[题目与示例](QUESTIONS.md#526-翻转等价二叉树)

- **最优解**　按子节点值确定配对方向　[Java](../algo-library/src/main/resources/lessons/ct526-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/ct526-pairs.cpp) · [Python](../algo-library/src/main/resources/python/ct526-pairs.py)
  - 树内节点值互异，孩子的键可以唯一确定两树应配对的方向。同步向下检查即可完成比较，显式递归所需深度不超过树高。
- 比较不分左右的父子关系　[Java](../algo-library/src/main/resources/lessons/ct526-parents.algo) · [C++](../algo-library/src/main/resources/cpp/ct526-parents.cpp) · [Python](../algo-library/src/main/resources/python/ct526-parents.py)

**CT 533 · 4 次**　[1026 · 节点与其祖先之间的最大差值](https://leetcode.cn/problems/maximum-difference-between-node-and-ancestor/)　·　中等　·　[题目与示例](QUESTIONS.md#533-节点与其祖先之间的最大差值)

- **最优解**　向下传递路径极值　[Java](../algo-library/src/main/resources/lessons/ct533-path.algo) · [C++](../algo-library/src/main/resources/cpp/ct533-path.cpp) · [Python](../algo-library/src/main/resources/python/ct533-path.py)
  - 在根到当前点的路径上只需维护最小值和最大值。每次向下传递两个极值即可覆盖全部祖先，无须重新扫描整条路径。
- 后序汇总子树范围　[Java](../algo-library/src/main/resources/lessons/ct533-subtree.algo) · [C++](../algo-library/src/main/resources/cpp/ct533-subtree.cpp) · [Python](../algo-library/src/main/resources/python/ct533-subtree.py)

**CT 536 · 4 次**　[987 · 二叉树的垂序遍历](https://leetcode.cn/problems/vertical-order-traversal-of-a-binary-tree/)　·　中等　·　[题目与示例](QUESTIONS.md#536-二叉树的垂序遍历)

- **最优解**　坐标三元组整体排序　[Java](../algo-library/src/main/resources/lessons/ct536-sort.algo) · [C++](../algo-library/src/main/resources/cpp/ct536-sort.cpp) · [Python](../algo-library/src/main/resources/python/ct536-sort.py)
  - 给访问到的每个节点记录列、行和值，最后按这三个键排序。一次分组扫描即可输出，也可以正确处理同一位置的多个节点和重复值。
- 按列分桶后分别排序　[Java](../algo-library/src/main/resources/lessons/ct536-buckets.algo) · [C++](../algo-library/src/main/resources/cpp/ct536-buckets.cpp) · [Python](../algo-library/src/main/resources/python/ct536-buckets.py)

**CT 622 · 3 次**　[1490 · 克隆 N 叉树](https://leetcode.cn/problems/clone-n-ary-tree/)　·　中等　·　[题目与示例](QUESTIONS.md#622-克隆-n-叉树)

- **最优解**　按子树递归复制　[Java](../algo-library/src/main/resources/lessons/ct622-depth.algo) · [C++](../algo-library/src/main/resources/cpp/ct622-depth.cpp) · [Python](../algo-library/src/main/resources/python/ct622-depth.py)
  - 每棵子树都可以独立复制，按原顺序接到新父节点即可。递归方法只需要维护当前路径，便于检查节点身份和顺序。
- 原节点与副本同步入队　[Java](../algo-library/src/main/resources/lessons/ct622-queue.algo) · [C++](../algo-library/src/main/resources/cpp/ct622-queue.cpp) · [Python](../algo-library/src/main/resources/python/ct622-queue.py)

**CT 640 · 3 次**　[797 · 所有可能的路径](https://leetcode.cn/problems/all-paths-from-source-to-target/)　·　中等　·　[题目与示例](QUESTIONS.md#640-所有可能的路径)　·　[代码随想录](https://programmercarl.com/algo/other/0797-all-paths-from-source-to-target.html)

- **最优解**　显式栈沿路回退　[Java](../algo-library/src/main/resources/lessons/ct640-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct640-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct640-stack.py)
  - 使用显式路径栈，每次只延长或撤销一个顶点。按照邻居编号从小到大尝试，自然得到字典序排列的全部路径，额外存储只依赖路径深度。
- 完整路径广搜　[Java](../algo-library/src/main/resources/lessons/ct640-queue.algo) · [C++](../algo-library/src/main/resources/cpp/ct640-queue.cpp) · [Python](../algo-library/src/main/resources/python/ct640-queue.py)

**CT 670 · 3 次**　[剑指 Offer 55 - I · LCR 175 · 二叉树的深度](https://leetcode.cn/problems/er-cha-shu-de-shen-du-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#670-二叉树的深度)

- **最优解**　合并两侧子树高度　[Java](../algo-library/src/main/resources/lessons/ct670-depth.algo) · [C++](../algo-library/src/main/resources/cpp/ct670-depth.cpp) · [Python](../algo-library/src/main/resources/python/ct670-depth.py)
  - 二叉树的深度等于根节点贡献的一层加上两棵子树深度的较大值。以空树深度为零，每个节点只需合并一次结果。
- 逐层统计树高　[Java](../algo-library/src/main/resources/lessons/ct670-depth-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/ct670-depth-bfs.cpp) · [Python](../algo-library/src/main/resources/python/ct670-depth-bfs.py)
- 显式栈记录深度　[Java](../algo-library/src/main/resources/lessons/ct670-depth-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct670-depth-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct670-depth-stack.py)

**CT 691 · 2 次**　[1123 · 最深叶节点的最近公共祖先](https://leetcode.cn/problems/lowest-common-ancestor-of-deepest-leaves/)　·　中等　·　[题目与示例](QUESTIONS.md#691-最深叶节点的最近公共祖先)

- **最优解**　后序比较两侧最深位置　[Java](../algo-library/src/main/resources/lessons/ct691-post.algo) · [C++](../algo-library/src/main/resources/cpp/ct691-post.cpp) · [Python](../algo-library/src/main/resources/python/ct691-post.py)
  - 在后序遍历中记录每棵子树最深叶子的绝对深度。左右两侧同时达到全局最大深度时，当前节点正好是汇合位置，单个叶子也符合这一规则。
- 末层两端同步回溯　[Java](../algo-library/src/main/resources/lessons/ct691-parents.algo) · [C++](../algo-library/src/main/resources/cpp/ct691-parents.cpp) · [Python](../algo-library/src/main/resources/python/ct691-parents.py)

**CT 717 · 2 次**　[1367 · 二叉树中的列表](https://leetcode.cn/problems/linked-list-in-binary-tree/)　·　中等　·　[题目与示例](QUESTIONS.md#717-二叉树中的列表)

- **最优解**　枚举起点后逐层匹配　[Java](../algo-library/src/main/resources/lessons/ct717-starts.algo) · [C++](../algo-library/src/main/resources/cpp/ct717-starts.cpp) · [Python](../algo-library/src/main/resources/python/ct717-starts.py)
  - 路径可以从任意节点开始。先枚举起点，再逐层匹配链表值，遇到不等立即结束当前分支。把起点枚举和连续匹配分开，能防止错误跳过中间节点。
- 前缀函数沿树匹配　[Java](../algo-library/src/main/resources/lessons/ct717-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct717-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct717-prefix.py)

**CT 719 · 2 次**　[298 · 二叉树最长连续序列](https://leetcode.cn/problems/binary-tree-longest-consecutive-sequence/)　·　中等　·　[题目与示例](QUESTIONS.md#719-二叉树最长连续序列)

- **最优解**　向下传递连续长度　[Java](../algo-library/src/main/resources/lessons/ct719-down.algo) · [C++](../algo-library/src/main/resources/cpp/ct719-down.cpp) · [Python](../algo-library/src/main/resources/python/ct719-down.py)
  - 把父节点处结尾的连续长度传给孩子。恰好增加一就接长，否则从一重新开始。各点作为终点只需计算一次。
- 后序合并起点长度　[Java](../algo-library/src/main/resources/lessons/ct719-up.algo) · [C++](../algo-library/src/main/resources/cpp/ct719-up.cpp) · [Python](../algo-library/src/main/resources/python/ct719-up.py)

**CT 737 · 2 次**　[589 · N叉树的前序遍历](https://leetcode.cn/problems/n-ary-tree-preorder-traversal/)　·　简单　·　[题目与示例](QUESTIONS.md#737-n叉树的前序遍历)

- **最优解**　递归依次展开孩子　[Java](../algo-library/src/main/resources/lessons/ct737-depth.algo) · [C++](../algo-library/src/main/resources/cpp/ct737-depth.cpp) · [Python](../algo-library/src/main/resources/python/ct737-depth.py)
  - 先序定义为先根再依次访问孩子子树，逐个递归恰好体现这个顺序，无须额外登记孩子的访问状态。
- 逆序压入所有孩子　[Java](../algo-library/src/main/resources/lessons/ct737-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct737-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct737-stack.py)

**CT 776 · 2 次**　[剑指 Offer 68 - II · LCR 194 · 二叉树的最近公共祖先](https://leetcode.cn/problems/er-cha-shu-de-zui-jin-gong-gong-zu-xian-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#776-二叉树的最近公共祖先)

- **最优解**　后序递归汇合　[Java](../algo-library/src/main/resources/lessons/ct776-lca.algo) · [C++](../algo-library/src/main/resources/cpp/ct776-lca.cpp) · [Python](../algo-library/src/main/resources/python/ct776-lca.py)
  - 后序访问时，两侧都返回目标说明当前位置正是两条路径首次汇合的节点。若先命中目标本身也可直接返回，能自然处理祖先与后代关系。
- 父指针表与祖先集合　[Java](../algo-library/src/main/resources/lessons/ct776-lca-parent.algo) · [C++](../algo-library/src/main/resources/cpp/ct776-lca-parent.cpp) · [Python](../algo-library/src/main/resources/python/ct776-lca-parent.py)

**CT 794 · 2 次**　[1110 · 删点成林](https://leetcode.cn/problems/delete-nodes-and-return-forest/)　·　中等　·　[题目与示例](QUESTIONS.md#794-删点成林)

- **最优解**　后序修剪与提升孩子　[Java](../algo-library/src/main/resources/lessons/ct794-post.algo) · [C++](../algo-library/src/main/resources/cpp/ct794-post.cpp) · [Python](../algo-library/src/main/resources/python/ct794-post.py)
  - 已删除父节点的每个存活孩子都会成为新树根。后序先让子树完成内部删除，再决定是否向父层返回当前节点，断开链接和收集树根可以一次完成。
- 层序分类保留边　[Java](../algo-library/src/main/resources/lessons/ct794-queue.algo) · [C++](../algo-library/src/main/resources/cpp/ct794-queue.cpp) · [Python](../algo-library/src/main/resources/python/ct794-queue.py)

**CT 806 · 2 次**　[剑指 Offer 55 - II · LCR 176 · 平衡二叉树](https://leetcode.cn/problems/ping-heng-er-cha-shu-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#806-平衡二叉树)

- **最优解**　后序求高与失衡短路　[Java](../algo-library/src/main/resources/lessons/ct806-balanced-tree.algo) · [C++](../algo-library/src/main/resources/cpp/ct806-balanced-tree.cpp) · [Python](../algo-library/src/main/resources/python/ct806-balanced-tree.py)
  - 平衡条件需要在每个节点都成立。后序求高同时检查差值，用负值报告失衡，避免多次计算同一个子树高度。
- 自顶向下反复求高　[Java](../algo-library/src/main/resources/lessons/ct806-balance-top.algo) · [C++](../algo-library/src/main/resources/cpp/ct806-balance-top.cpp) · [Python](../algo-library/src/main/resources/python/ct806-balance-top.py)
- 显式后序高度表　[Java](../algo-library/src/main/resources/lessons/ct806-balance-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct806-balance-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct806-balance-stack.py)

**CT 832 · 2 次**　[剑指 Offer 28 · LCR 145 · 对称的二叉树](https://leetcode.cn/problems/dui-cheng-de-er-cha-shu-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#832-对称的二叉树)

- **最优解**　成对镜像递归　[Java](../algo-library/src/main/resources/lessons/ct832-symmetric.algo) · [C++](../algo-library/src/main/resources/cpp/ct832-symmetric.cpp) · [Python](../algo-library/src/main/resources/python/ct832-symmetric.py)
  - 镜像要求只需逐对核验外侧和内侧的位置。递归可在任意一对空位或数值不一致时提早返回，所需栈空间取决于树高。
- 成对入队比较　[Java](../algo-library/src/main/resources/lessons/ct832-symmetric-queue.algo) · [C++](../algo-library/src/main/resources/cpp/ct832-symmetric-queue.cpp) · [Python](../algo-library/src/main/resources/python/ct832-symmetric-queue.py)

**CT 875 · 1 次**　[606 · 根据二叉树创建字符串](https://leetcode.cn/problems/construct-string-from-binary-tree/)　·　简单　·　[题目与示例](QUESTIONS.md#875-根据二叉树创建字符串)

- **最优解**　递归追加括号　[Java](../algo-library/src/main/resources/lessons/ct875-recursive.algo) · [C++](../algo-library/src/main/resources/cpp/ct875-recursive.cpp) · [Python](../algo-library/src/main/resources/python/ct875-recursive.py)
  - 先序规则与树的递归结构相同。右侧非空时必须保留左侧占位，其他空括号都可省略。用分段缓冲区按访问顺序追加即可。
- 显式栈区分进入与退出　[Java](../algo-library/src/main/resources/lessons/ct875-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct875-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct875-stack.py)

**CT 886 · 1 次**　[1644 · 二叉树的最近公共祖先 II](https://leetcode.cn/problems/lowest-common-ancestor-of-a-binary-tree-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#886-二叉树的最近公共祖先-ii)

- **最优解**　后序统计命中数　[Java](../algo-library/src/main/resources/lessons/ct886-count.algo) · [C++](../algo-library/src/main/resources/cpp/ct886-count.cpp) · [Python](../algo-library/src/main/resources/python/ct886-count.py)
  - 两个目标可能缺失，所以遇见其中一个也要继续查找。后序合并命中数量，第一次得到两个目标的子树根就是所求，若始终不足则返回空。
- 父表验存在后求交　[Java](../algo-library/src/main/resources/lessons/ct886-parents.algo) · [C++](../algo-library/src/main/resources/cpp/ct886-parents.cpp) · [Python](../algo-library/src/main/resources/python/ct886-parents.py)

**CT 888 · 1 次**　[1676 · 二叉树的最近公共祖先 IV](https://leetcode.cn/problems/lowest-common-ancestor-of-a-binary-tree-iv/)　·　中等　·　[题目与示例](QUESTIONS.md#888-二叉树的最近公共祖先-iv)

榜单原名为“Lowest Common Ancestor of a Binary Tree IV”。

- **最优解**　递归合并目标分支　[Java](../algo-library/src/main/resources/lessons/ct888-merge.algo) · [C++](../algo-library/src/main/resources/cpp/ct888-merge.cpp) · [Python](../algo-library/src/main/resources/python/ct888-merge.py)
  - 所有目标都保证在树内。将它们放入身份集合，遇到目标就能代表整个下方分支；当两侧都返回非空代表时，当前节点就是汇合位置。
- 逐条祖先链累计次数　[Java](../algo-library/src/main/resources/lessons/ct888-votes.algo) · [C++](../algo-library/src/main/resources/cpp/ct888-votes.cpp) · [Python](../algo-library/src/main/resources/python/ct888-votes.py)

**CT 978 · 1 次**　[590 · N叉树的后序遍历](https://leetcode.cn/problems/n-ary-tree-postorder-traversal/)　·　简单　·　[题目与示例](QUESTIONS.md#978-n叉树的后序遍历)

- **最优解**　孩子完成后记录根　[Java](../algo-library/src/main/resources/lessons/ct978-children.algo) · [C++](../algo-library/src/main/resources/cpp/ct978-children.cpp) · [Python](../algo-library/src/main/resources/python/ct978-children.py)
  - 后序要求所有孩子子树完成后再访问父亲。按孩子列表顺序逐个递归，返回时追加父节点即可使每个节点只写一次。
- 根优先逆向展开再反转　[Java](../algo-library/src/main/resources/lessons/ct978-reverse.algo) · [C++](../algo-library/src/main/resources/cpp/ct978-reverse.cpp) · [Python](../algo-library/src/main/resources/python/ct978-reverse.py)

**CT 1008 · 1 次**　[1022 · 从根到叶的二进制数之和](https://leetcode.cn/problems/sum-of-root-to-leaf-binary-numbers/)　·　简单　·　[题目与示例](QUESTIONS.md#1008-从根到叶的二进制数之和)

- **最优解**　递归传递二进制前缀　[Java](../algo-library/src/main/resources/lessons/ct1008-dfs.algo) · [C++](../algo-library/src/main/resources/cpp/ct1008-dfs.cpp) · [Python](../algo-library/src/main/resources/python/ct1008-dfs.py)
  - 根到当前节点的路径可以压缩为一个前缀整数。向下走一层时左移一位再加入新位，只有到叶子时才结算，整棵树只访问一次。
- 队列保存各条路径值　[Java](../algo-library/src/main/resources/lessons/ct1008-queue.algo) · [C++](../algo-library/src/main/resources/cpp/ct1008-queue.cpp) · [Python](../algo-library/src/main/resources/python/ct1008-queue.py)

**CT 1155 · 1 次**　[865 · 具有所有最深结点的最小子树](https://leetcode.cn/problems/smallest-subtree-with-all-the-deepest-nodes/)　·　中等　·　[题目与示例](QUESTIONS.md#1155-具有所有最深结点的最小子树)

- **最优解**　后序比较两侧最深位置　[Java](../algo-library/src/main/resources/lessons/ct1155-post.algo) · [C++](../algo-library/src/main/resources/cpp/ct1155-post.cpp) · [Python](../algo-library/src/main/resources/python/ct1155-post.py)
  - 包含所有最深节点的最小子树，根就是这些节点的最近公共祖先。后序合并左右深度，首次确定两侧最深节点汇合处即可，无需保存完整父节点表。
- 末层两端同步回溯　[Java](../algo-library/src/main/resources/lessons/ct1155-parents.algo) · [C++](../algo-library/src/main/resources/cpp/ct1155-parents.cpp) · [Python](../algo-library/src/main/resources/python/ct1155-parents.py)

## 字符串

[返回分类索引](#分类索引)

**CT 8 · 367 次**　[5 · 最长回文子串](https://leetcode.cn/problems/longest-palindromic-substring/)　·　中等　·　[题目与示例](QUESTIONS.md#008-最长回文子串)　·　[代码随想录](https://programmercarl.com/algo/other/0005-longest-palindromic-substring.html)

- **最优解**　Manacher 镜像半径　[Java](../algo-library/src/main/resources/lessons/pal-manacher.algo) · [C++](../algo-library/src/main/resources/cpp/pal-manacher.cpp) · [Python](../algo-library/src/main/resources/python/pal-manacher.py)
  - 镜像位置已经验证过的半径可以复用。只有越过最右边界才需要继续逐字符扩张，总时间为线性。
- 区间动态规划　[Java](../algo-library/src/main/resources/lessons/longest-palindrome.algo) · [C++](../algo-library/src/main/resources/cpp/longest-palindrome.cpp) · [Python](../algo-library/src/main/resources/python/longest-palindrome.py)
- 按中心扩展　[Java](../algo-library/src/main/resources/lessons/pal-center.algo) · [C++](../algo-library/src/main/resources/cpp/pal-center.cpp) · [Python](../algo-library/src/main/resources/python/pal-center.py)

**CT 28 · 246 次**　[415 · 字符串相加](https://leetcode.cn/problems/add-strings/)　·　简单　·　原新增　·　[题目与示例](QUESTIONS.md#028-字符串相加)

- **最优解**　逆向双指针逐位进位　[Java](../algo-library/src/main/resources/lessons/add-strings.algo) · [C++](../algo-library/src/main/resources/cpp/add-strings.cpp) · [Python](../algo-library/src/main/resources/python/add-strings.py)
  - 从两串的最低位对齐，直接处理缺失位和进位。按顺序读完两串即可，不必先创建补零副本。
- 补齐位数再进位　[Java](../algo-library/src/main/resources/lessons/add-strings-pad.algo) · [C++](../algo-library/src/main/resources/cpp/add-strings-pad.cpp) · [Python](../algo-library/src/main/resources/python/add-strings-pad.py)

**CT 50 · 136 次**　[43 · 字符串相乘](https://leetcode.cn/problems/multiply-strings/)　·　中等　·　原新增　·　[题目与示例](QUESTIONS.md#050-字符串相乘)

- **最优解**　按位权合并部分积与单次进位　[Java](../algo-library/src/main/resources/lessons/multiply-strings.algo) · [C++](../algo-library/src/main/resources/cpp/multiply-strings.cpp) · [Python](../algo-library/src/main/resources/python/multiply-strings.py)
  - 在本题的十进制逐位乘法中，按位权累积本列的乘积，每个输出列只结算一次进位。结果之外无需保存多行部分积。
- 竖式逐行相乘并相加　[Java](../algo-library/src/main/resources/lessons/multiply-rows.algo) · [C++](../algo-library/src/main/resources/cpp/multiply-rows.cpp) · [Python](../algo-library/src/main/resources/python/multiply-rows.py)
- 乘积数组归并进位　[Java](../algo-library/src/main/resources/lessons/multiply-cells.algo) · [C++](../algo-library/src/main/resources/cpp/multiply-cells.cpp) · [Python](../algo-library/src/main/resources/python/multiply-cells.py)

**CT 79 · 85 次**　[14 · 最长公共前缀](https://leetcode.cn/problems/longest-common-prefix/)　·　简单　·　原新增　·　[题目与示例](QUESTIONS.md#079-最长公共前缀)

- **最优解**　逐列比较并在首个分歧处停止　[Java](../algo-library/src/main/resources/lessons/common-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/common-prefix.cpp) · [Python](../algo-library/src/main/resources/python/common-prefix.py)
  - 按列检查，发现首个不同字符或词尾时即可停止。总读取量受所有单词总长限制，也不改变输入顺序。
- 横向缩短公共前缀　[Java](../algo-library/src/main/resources/lessons/prefix-shrink.algo) · [C++](../algo-library/src/main/resources/cpp/prefix-shrink.cpp) · [Python](../algo-library/src/main/resources/python/prefix-shrink.py)
- 排序后比较首尾　[Java](../algo-library/src/main/resources/lessons/prefix-sort.algo) · [C++](../algo-library/src/main/resources/cpp/prefix-sort.cpp) · [Python](../algo-library/src/main/resources/python/prefix-sort.py)
- 二分可行前缀长度　[Java](../algo-library/src/main/resources/lessons/prefix-binary.algo) · [C++](../algo-library/src/main/resources/cpp/prefix-binary.cpp) · [Python](../algo-library/src/main/resources/python/prefix-binary.py)

**CT 139 · 43 次**　[572 · 另一个树的子树](https://leetcode.cn/problems/subtree-of-another-tree/)　·　简单　·　[题目与示例](QUESTIONS.md#139-另一个树的子树)

- **最优解**　带空标记的先序序列与 KMP　[Java](../algo-library/src/main/resources/lessons/subtree-kmp.algo) · [C++](../algo-library/src/main/resources/cpp/subtree-kmp.cpp) · [Python](../algo-library/src/main/resources/python/subtree-kmp.py)
  - 先序遍历时把每个空孩子也记录成独立标记，再用 KMP 在主树标记流中搜索目标树的标记序列。含空标记的先序序列可唯一解析成树，每个节点的完整子树恰好是一段连续标记。
- 逐个候选根比较整树　[Java](../algo-library/src/main/resources/lessons/subtree-roots.algo) · [C++](../algo-library/src/main/resources/cpp/subtree-roots.cpp) · [Python](../algo-library/src/main/resources/python/subtree-roots.py)

**CT 197 · 25 次**　[补充题9 · 关联练习 415 · 36进制加法](https://leetcode.cn/problems/add-strings/)　·　中等　·　[题目与示例](QUESTIONS.md#197-36进制加法)

- **最优解**　从低位向高位逐位进位　[Java](../algo-library/src/main/resources/lessons/base36-carry.algo) · [C++](../algo-library/src/main/resources/cpp/base36-carry.cpp) · [Python](../algo-library/src/main/resources/python/base36-carry.py)
  - 用字符表的下标获得数位。由低位相加，除以 36 的商传到下一位，余数映射回字符。最后翻转并去除多余的前导零。算完最低的 k 位后，已有结果对应和除以 36ᵏ 的余数，剩余进位是向更高位传递的商。
- 先对齐累加再统一进位　[Java](../algo-library/src/main/resources/lessons/base36-columns.algo) · [C++](../algo-library/src/main/resources/cpp/base36-columns.cpp) · [Python](../algo-library/src/main/resources/python/base36-columns.py)

**CT 203 · 24 次**　[647 · 回文子串](https://leetcode.cn/problems/palindromic-substrings/)　·　中等　·　[题目与示例](QUESTIONS.md#203-回文子串)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/0647-palindromic-substrings.html)

- **最优解**　Manacher 半径累加　[Java](../algo-library/src/main/resources/lessons/pal-count-manacher.algo) · [C++](../algo-library/src/main/resources/cpp/pal-count-manacher.cpp) · [Python](../algo-library/src/main/resources/python/pal-count-manacher.py)
  - 在相邻字符之间加入分隔符，统一奇偶回文中心。利用当前最右回文的镜像位置初始化半径，再向外扩展，把每个中心覆盖的原串回文数加到总数。镜像半径在已知右边界以内必然可复用，更远部分需重新比较。
- 枚举奇偶中心向外扩展　[Java](../algo-library/src/main/resources/lessons/pal-count-centers.algo) · [C++](../algo-library/src/main/resources/cpp/pal-count-centers.cpp) · [Python](../algo-library/src/main/resources/python/pal-count-centers.py)

**CT 227 · 21 次**　[459 · 重复的子字符串](https://leetcode.cn/problems/repeated-substring-pattern/)　·　简单　·　[题目与示例](QUESTIONS.md#227-重复的子字符串)　·　[代码随想录](https://programmercarl.com/algo/string/0459-repeated-substring-pattern.html)

- **最优解**　前缀函数求最小周期　[Java](../algo-library/src/main/resources/lessons/repeat-pattern-kmp.algo) · [C++](../algo-library/src/main/resources/cpp/repeat-pattern-kmp.cpp) · [Python](../algo-library/src/main/resources/python/repeat-pattern-kmp.py)
  - 构建每个前缀的最长相等真前后缀长度。用总长减去最后的前缀函数值得到最小周期，再检查是否小于总长且能整除。把一个长度为 p 的周期向后对齐，重叠部分恰好构成长度 n−p 的相等前后缀。
- 逐个验证长度因子　[Java](../algo-library/src/main/resources/lessons/repeat-pattern-test.algo) · [C++](../algo-library/src/main/resources/cpp/repeat-pattern-test.cpp) · [Python](../algo-library/src/main/resources/python/repeat-pattern-test.py)

**CT 238 · 20 次**　[6 · Z 字形变换](https://leetcode.cn/problems/zigzag-conversion/)　·　中等　·　[题目与示例](QUESTIONS.md#238-z-字形变换)

- **最优解**　按周期直接定位每行　[Java](../algo-library/src/main/resources/lessons/zigzag-period.algo) · [C++](../algo-library/src/main/resources/cpp/zigzag-period.cpp) · [Python](../algo-library/src/main/resources/python/zigzag-period.py)
  - 一个完整来回的周期是 2×(行数−1)。对每一行分别找出每个周期内的下行字符和可能的斜向上字符，依次加入答案。最上行和最下行每周期各出现一次，中间行有两个互补的偏移。
- 逐行缓冲与方向切换　[Java](../algo-library/src/main/resources/lessons/zigzag-rows.algo) · [C++](../algo-library/src/main/resources/cpp/zigzag-rows.cpp) · [Python](../algo-library/src/main/resources/python/zigzag-rows.py)

**CT 285 · 15 次**　[13 · 罗马数字转整数](https://leetcode.cn/problems/roman-to-integer/)　·　简单　·　[题目与示例](QUESTIONS.md#285-罗马数字转整数)

- **最优解**　逆序维护右侧面值　[Java](../algo-library/src/main/resources/lessons/roman-read-back.algo) · [C++](../algo-library/src/main/resources/cpp/roman-read-back.cpp) · [Python](../algo-library/src/main/resources/python/roman-read-back.py)
  - 从右向左读取。当前符号若比右侧相邻符号小，就从总和中减掉它，否则把它加上。规范减法组合恰好由一个小符号接一个更大符号构成。
- 优先识别减法单元　[Java](../algo-library/src/main/resources/lessons/roman-read-tokens.algo) · [C++](../algo-library/src/main/resources/cpp/roman-read-tokens.cpp) · [Python](../algo-library/src/main/resources/python/roman-read-tokens.py)

**CT 292 · 14 次**　[面试题 01.06 · 字符串压缩](https://leetcode.cn/problems/compress-string-lcci/)　·　简单　·　[题目与示例](QUESTIONS.md#292-字符串压缩)

- **最优解**　按段编码与长度提前退出　[Java](../algo-library/src/main/resources/lessons/compress-shorter.algo) · [C++](../algo-library/src/main/resources/cpp/compress-shorter.cpp) · [Python](../algo-library/src/main/resources/python/compress-shorter.py)
  - 找到每个连续段后，写入段首字符和十进制长度。只要已写出的内容不再比原输入短，就提前返回原串。已经输出的各段长度只会继续增加。
- 先计算长度再决定是否写入　[Java](../algo-library/src/main/resources/lessons/compress-estimate.algo) · [C++](../algo-library/src/main/resources/cpp/compress-estimate.cpp) · [Python](../algo-library/src/main/resources/python/compress-estimate.py)

**CT 313 · 13 次**　[1556 · 千位分隔数](https://leetcode.cn/problems/thousand-separator/)　·　简单　·　[题目与示例](QUESTIONS.md#313-千位分隔数)

- **最优解**　按剩余位数插入分隔符　[Java](../algo-library/src/main/resources/lessons/thousands-forward.algo) · [C++](../algo-library/src/main/resources/cpp/thousands-forward.cpp) · [Python](../algo-library/src/main/resources/python/thousands-forward.py)
  - 先得到整数的十进制文本，从左向右读。除第一位以外，每当包括当前位在内的剩余位数是三的倍数，就在它前面插一个点。右侧必须每三位组成一组，故每个分隔符右方的数字数目正好是三的倍数。
- 逆向取数再翻转　[Java](../algo-library/src/main/resources/lessons/thousands-backward.algo) · [C++](../algo-library/src/main/resources/cpp/thousands-backward.cpp) · [Python](../algo-library/src/main/resources/python/thousands-backward.py)

**CT 317 · 13 次**　[28 · 找出字符串中第一个匹配项的下标](https://leetcode.cn/problems/find-the-index-of-the-first-occurrence-in-a-string/)　·　简单　·　[题目与示例](QUESTIONS.md#317-找出字符串中第一个匹配项的下标)　·　[代码随想录](https://programmercarl.com/algo/string/0028-find-the-index-of-the-first-occurrence-in-a-string.html)

榜单原名为“实现 strStr()”。

- **最优解**　KMP 前缀函数　[Java](../algo-library/src/main/resources/lessons/kmp.algo) · [C++](../algo-library/src/main/resources/cpp/kmp.cpp) · [Python](../algo-library/src/main/resources/python/kmp.py)
  - 先计算模式串的前缀函数。主串扫描时每次失配将模式指针回退到次长可行前缀，已经读过的主串无需再扫描。
- 逐个起点比较　[Java](../algo-library/src/main/resources/lessons/match-naive.algo) · [C++](../algo-library/src/main/resources/cpp/match-naive.cpp) · [Python](../algo-library/src/main/resources/python/match-naive.py)

**CT 336 · 12 次**　[补充题21 · 关联练习 415 · 字符串相减](https://leetcode.cn/problems/add-strings/)　·　中等　·　[题目与示例](QUESTIONS.md#336-字符串相减)

- **最优解**　比较大小后逐位借一　[Java](../algo-library/src/main/resources/lessons/subtract-borrow.algo) · [C++](../algo-library/src/main/resources/cpp/subtract-borrow.cpp) · [Python](../algo-library/src/main/resources/python/subtract-borrow.py)
  - 去除前导零后先按长度再按字典序比较，保证用较大值减较小值。由低位向高位传递一个借位标记，最后按比较结果添加符号。每次借一都等价于本位加十、高位减一。
- 十进制补数加法　[Java](../algo-library/src/main/resources/lessons/subtract-complement.algo) · [C++](../algo-library/src/main/resources/cpp/subtract-complement.cpp) · [Python](../algo-library/src/main/resources/python/subtract-complement.py)

**CT 477 · 5 次**　[补充题11 · 关联练习 151 · 翻转URL字符串里的单词](https://leetcode.cn/problems/reverse-words-in-a-string/)　·　中等　·　[题目与示例](QUESTIONS.md#477-翻转url字符串里的单词)

- **最优解**　从右端识别完整分隔符　[Java](../algo-library/src/main/resources/lessons/url-reverse-scan.algo) · [C++](../algo-library/src/main/resources/cpp/url-reverse-scan.cpp) · [Python](../algo-library/src/main/resources/python/url-reverse-scan.py)
  - 从右向左找完整的 %20。每遇到一处分隔符，把它右边尚未处理的非空片段加入结果，跳过三个字符后继续。最后再补上开头的单词。向左扫描时，每个确定边界的单词正是接下来应该输出的单词。
- 按字面量切分后反转词表　[Java](../algo-library/src/main/resources/lessons/url-reverse-split.algo) · [C++](../algo-library/src/main/resources/cpp/url-reverse-split.cpp) · [Python](../algo-library/src/main/resources/python/url-reverse-split.py)

**CT 513 · 4 次**　[剑指 Offer 67 · LCR 192 · 把字符串转换成整数](https://leetcode.cn/problems/ba-zi-fu-chuan-zhuan-huan-cheng-zheng-shu-lcof/)　·　中等　·　[题目与示例](QUESTIONS.md#513-把字符串转换成整数)

- **最优解**　单次扫描与乘加前溢出检查　[Java](../algo-library/src/main/resources/lessons/ct513-parse-int.algo) · [C++](../algo-library/src/main/resources/cpp/ct513-parse-int.cpp) · [Python](../algo-library/src/main/resources/python/ct513-parse-int.py)
  - 依次处理前导空格、符号和连续数字。在每次追加数位前比较当前值与边界的商和余数，能够在越界前返回，无需构造数字子串或完整的大整数。
- 有限状态机与饱和截断　[Java](../algo-library/src/main/resources/lessons/ct513-atoi-state.algo) · [C++](../algo-library/src/main/resources/cpp/ct513-atoi-state.cpp) · [Python](../algo-library/src/main/resources/python/ct513-atoi-state.py)

**CT 525 · 4 次**　[65 · 有效数字](https://leetcode.cn/problems/valid-number/)　·　困难　·　[题目与示例](QUESTIONS.md#525-有效数字)

- **最优解**　逐项检查语法标记　[Java](../algo-library/src/main/resources/lessons/ct525-flags.algo) · [C++](../algo-library/src/main/resources/cpp/ct525-flags.cpp) · [Python](../algo-library/src/main/resources/python/ct525-flags.py)
  - 只需知道当前部分是否已有数字、是否见过小数点与指数符号，就能单遍判断合法性。与显式状态表相比，这种写法直接体现每条语法限制且所需变量少。
- 有限状态转移表　[Java](../algo-library/src/main/resources/lessons/ct525-dfa.algo) · [C++](../algo-library/src/main/resources/cpp/ct525-dfa.cpp) · [Python](../algo-library/src/main/resources/python/ct525-dfa.py)

**CT 535 · 4 次**　[58 · 最后一个单词的长度](https://leetcode.cn/problems/length-of-last-word/)　·　简单　·　[题目与示例](QUESTIONS.md#535-最后一个单词的长度)

- **最优解**　从右侧确定末词边界　[Java](../algo-library/src/main/resources/lessons/ct535-back.algo) · [C++](../algo-library/src/main/resources/cpp/ct535-back.cpp) · [Python](../algo-library/src/main/resources/python/ct535-back.py)
  - 从右向左跳过末尾空格，遇到末词后再向左找到词首。两次扫描只访问末词和尾部空格，不需要保存其他单词。
- 正向记录当前单词长度　[Java](../algo-library/src/main/resources/lessons/ct535-forward.algo) · [C++](../algo-library/src/main/resources/cpp/ct535-forward.cpp) · [Python](../algo-library/src/main/resources/python/ct535-forward.py)

**CT 584 · 3 次**　[784 · 字母大小写全排列](https://leetcode.cn/problems/letter-case-permutation/)　·　简单　·　[题目与示例](QUESTIONS.md#584-字母大小写全排列)

- **最优解**　逐位扩展有序前缀　[Java](../algo-library/src/main/resources/lessons/ct584-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct584-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct584-prefix.py)
  - 维护已经生成的前缀，遇到数字只追加一次，遇到字母则追加大小写两种结果。相同前缀的计算可以复用，且无须额外排序。
- 按高位优先枚举二进制选择　[Java](../algo-library/src/main/resources/lessons/ct584-mask.algo) · [C++](../algo-library/src/main/resources/cpp/ct584-mask.cpp) · [Python](../algo-library/src/main/resources/python/ct584-mask.py)

**CT 619 · 3 次**　[1410 · HTML 实体解析器](https://leetcode.cn/problems/html-entity-parser/)　·　中等　·　[题目与示例](QUESTIONS.md#619-html-实体解析器)

- **最优解**　原文逐段匹配　[Java](../algo-library/src/main/resources/lessons/ct619-scan.algo) · [C++](../algo-library/src/main/resources/cpp/ct619-scan.cpp) · [Python](../algo-library/src/main/resources/python/ct619-scan.py)
  - 六个实体的长度有固定上界。在原文的当前位置依次尝试，命中就消费完整实体，避免重新解析已经输出的字符。
- 最后替换与号　[Java](../algo-library/src/main/resources/lessons/ct619-passes.algo) · [C++](../algo-library/src/main/resources/cpp/ct619-passes.cpp) · [Python](../algo-library/src/main/resources/python/ct619-passes.py)

**CT 620 · 3 次**　[1358 · 包含所有三种字符的子字符串数目](https://leetcode.cn/problems/number-of-substrings-containing-all-three-characters/)　·　中等　·　[题目与示例](QUESTIONS.md#620-包含所有三种字符的子字符串数目)

- **最优解**　取三种末次位置的最小值　[Java](../algo-library/src/main/resources/lessons/ct620-last.algo) · [C++](../algo-library/src/main/resources/cpp/ct620-last.cpp) · [Python](../algo-library/src/main/resources/python/ct620-last.py)
  - 固定右端点后，合法起点不能晚于三种字符各自最后一次出现的位置。取三者的最小值即可一次算出当前位置贡献的所有子串数量。
- 收缩至缺少一种字符　[Java](../algo-library/src/main/resources/lessons/ct620-window.algo) · [C++](../algo-library/src/main/resources/cpp/ct620-window.cpp) · [Python](../algo-library/src/main/resources/python/ct620-window.py)

**CT 656 · 3 次**　[补充题10 · 关联练习 415 · 36进制减法](https://leetcode.cn/problems/add-strings/)　·　中等　·　[题目与示例](QUESTIONS.md#656-36进制减法)

- **最优解**　由低向高逐位借一　[Java](../algo-library/src/main/resources/lessons/ct656-borrow.algo) · [C++](../algo-library/src/main/resources/cpp/ct656-borrow.cpp) · [Python](../algo-library/src/main/resources/python/ct656-borrow.py)
  - 数位字符按数值从小到大排列，去掉多余前导零后可以先比较长度再比较字典序。大数减小数逐位借三十六，只传一个借位标记。
- 固定位宽补数加法　[Java](../algo-library/src/main/resources/lessons/ct656-complement.algo) · [C++](../algo-library/src/main/resources/cpp/ct656-complement.cpp) · [Python](../algo-library/src/main/resources/python/ct656-complement.py)

**CT 662 · 3 次**　[剑指 Offer 05 · LCR 122 · 替换空格](https://leetcode.cn/problems/ti-huan-kong-ge-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#662-替换空格)

- **最优解**　顺序追加　[Java](../algo-library/src/main/resources/lessons/ct662-append.algo) · [C++](../algo-library/src/main/resources/cpp/ct662-append.cpp) · [Python](../algo-library/src/main/resources/python/ct662-append.py)
  - 顺着原串逐个读取，遇到普通空格就追加三个替代字符，其他字符照原样保留。一次扫描即可完成，连续和首尾空格无需额外处理。
- 定长逆向填充　[Java](../algo-library/src/main/resources/lessons/ct662-backfill.algo) · [C++](../algo-library/src/main/resources/cpp/ct662-backfill.cpp) · [Python](../algo-library/src/main/resources/python/ct662-backfill.py)

**CT 665 · 3 次**　[842 · 将数组拆分成斐波那契序列](https://leetcode.cn/problems/split-array-into-fibonacci-sequence/)　·　中等　·　[题目与示例](QUESTIONS.md#665-将数组拆分成斐波那契序列)

- **最优解**　枚举开头两项后逐和匹配　[Java](../algo-library/src/main/resources/lessons/ct665-first.algo) · [C++](../algo-library/src/main/resources/cpp/ct665-first.cpp) · [Python](../algo-library/src/main/resources/python/ct665-first.py)
  - 一旦前两项确定，后续每一项都只能是前两项之和。按切点顺序枚举开头，再用十进制表示核对剩余文本，不需要继续猜测数字边界。
- 显式栈回退数字边界　[Java](../algo-library/src/main/resources/lessons/ct665-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct665-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct665-stack.py)

**CT 705 · 2 次**　[1668 · 最大重复子字符串](https://leetcode.cn/problems/maximum-repeating-substring/)　·　简单　·　[题目与示例](QUESTIONS.md#705-最大重复子字符串)

- **最优解**　按结束位置拼接相邻匹配　[Java](../algo-library/src/main/resources/lessons/ct705-ends.algo) · [C++](../algo-library/src/main/resources/cpp/ct705-ends.cpp) · [Python](../algo-library/src/main/resources/python/ct705-ends.py)
  - 若某个位置恰好以目标单词结尾，就能把前面紧邻的完整重复段延长一次。用结束位置记录重复次数，可以直接覆盖所有起点和重叠匹配。
- 逐次加长重复串并查找　[Java](../algo-library/src/main/resources/lessons/ct705-repeat.algo) · [C++](../algo-library/src/main/resources/cpp/ct705-repeat.cpp) · [Python](../algo-library/src/main/resources/python/ct705-repeat.py)

**CT 721 · 2 次**　[859 · 亲密字符串](https://leetcode.cn/problems/buddy-strings/)　·　简单　·　[题目与示例](QUESTIONS.md#721-亲密字符串)

- **最优解**　定位差异并交叉核对　[Java](../algo-library/src/main/resources/lessons/ct721-diff.algo) · [C++](../algo-library/src/main/resources/cpp/ct721-diff.cpp) · [Python](../algo-library/src/main/resources/python/ct721-diff.py)
  - 一次交换最多改变两个位置。记录不匹配下标，恰有两处时交叉比较，全相同时则检查能否交换两个相同字母。
- 逐对试交换　[Java](../algo-library/src/main/resources/lessons/ct721-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/ct721-pairs.cpp) · [Python](../algo-library/src/main/resources/python/ct721-pairs.py)

**CT 723 · 2 次**　[1087 · 字母切换](https://leetcode.cn/problems/brace-expansion/)　·　中等　·　[题目与示例](QUESTIONS.md#723-字母切换)

- **最优解**　逐组扩展有序前缀　[Java](../algo-library/src/main/resources/lessons/ct723-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct723-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct723-prefix.py)
  - 把每个固定字母视作只有一种选择的组，同位置的可选字母先升序排列。按从左到右扩展已有前缀就能直接产生字典序答案，不需要对所有结果再次排序。
- 按混合进制直接还原每个编号　[Java](../algo-library/src/main/resources/lessons/ct723-radix.algo) · [C++](../algo-library/src/main/resources/cpp/ct723-radix.cpp) · [Python](../algo-library/src/main/resources/python/ct723-radix.py)

**CT 758 · 2 次**　[38 · 外观数列](https://leetcode.cn/problems/count-and-say/)　·　简单　·　[题目与示例](QUESTIONS.md#758-外观数列)

- **最优解**　按连续段生成下一串　[Java](../algo-library/src/main/resources/lessons/ct758-scan.algo) · [C++](../algo-library/src/main/resources/cpp/ct758-scan.cpp) · [Python](../algo-library/src/main/resources/python/ct758-scan.py)
  - 每个连续相同数字段恰好产生一组次数与数字。用两个下标确定段首和段尾，追加该组后从下一段继续，每一项只读一遍。
- 直接合并相邻描述片段　[Java](../algo-library/src/main/resources/lessons/ct758-runs.algo) · [C++](../algo-library/src/main/resources/cpp/ct758-runs.cpp) · [Python](../algo-library/src/main/resources/python/ct758-runs.py)

**CT 797 · 2 次**　[482 · 密钥格式化](https://leetcode.cn/problems/license-key-formatting/)　·　简单　·　[题目与示例](QUESTIONS.md#797-密钥格式化)

- **最优解**　从右向左填满每组　[Java](../algo-library/src/main/resources/lessons/ct797-reverse.algo) · [C++](../algo-library/src/main/resources/cpp/ct797-reverse.cpp) · [Python](../algo-library/src/main/resources/python/ct797-reverse.py)
  - 只有第一组可以不足 k 个字符，因此从右边开始每满 k 个就在下一有效字符之前加入短横线，最后整体翻转。
- 先计算首组宽度　[Java](../algo-library/src/main/resources/lessons/ct797-forward.algo) · [C++](../algo-library/src/main/resources/cpp/ct797-forward.cpp) · [Python](../algo-library/src/main/resources/python/ct797-forward.py)

**CT 798 · 2 次**　[剑指 Offer 20 · LCR 138 · 表示数值的字符串](https://leetcode.cn/problems/biao-shi-shu-zhi-de-zi-fu-chuan-lcof/)　·　中等　·　[题目与示例](QUESTIONS.md#798-表示数值的字符串)

- **最优解**　维护数字与符号状态　[Java](../algo-library/src/main/resources/lessons/ct798-flags.algo) · [C++](../algo-library/src/main/resources/cpp/ct798-flags.cpp) · [Python](../algo-library/src/main/resources/python/ct798-flags.py)
  - 数字、小数点和指数各有明确的出现条件。一次扫描用三个标志记住这些条件，可以直接说明每个非法字符被拒绝的原因。
- 分段扫描语法　[Java](../algo-library/src/main/resources/lessons/ct798-parts.algo) · [C++](../algo-library/src/main/resources/cpp/ct798-parts.cpp) · [Python](../algo-library/src/main/resources/python/ct798-parts.py)

**CT 812 · 2 次**　[880 · 索引处的解码字符串](https://leetcode.cn/problems/decoded-string-at-index/)　·　中等　·　[题目与示例](QUESTIONS.md#812-索引处的解码字符串)

- **最优解**　逆序撤销解码操作　[Java](../algo-library/src/main/resources/lessons/ct812-undo.algo) · [C++](../algo-library/src/main/resources/cpp/ct812-undo.cpp) · [Python](../algo-library/src/main/resources/python/ct812-undo.py)
  - 解码长度首次覆盖目标时，之后追加的内容不会影响答案。从该处逆序撤销重复和追加操作，用取余把位置映回原段，始终无需展开长串。
- 前缀长度二分定位　[Java](../algo-library/src/main/resources/lessons/ct812-jump.algo) · [C++](../algo-library/src/main/resources/cpp/ct812-jump.cpp) · [Python](../algo-library/src/main/resources/python/ct812-jump.py)

**CT 845 · 2 次**　[剑指 Offer 58 - II · LCR 182 · 左旋转字符串](https://leetcode.cn/problems/zuo-xuan-zhuan-zi-fu-chuan-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#845-左旋转字符串)

- **最优解**　切分后交换两段　[Java](../algo-library/src/main/resources/lessons/ct845-cut.algo) · [C++](../algo-library/src/main/resources/cpp/ct845-cut.cpp) · [Python](../algo-library/src/main/resources/python/ct845-cut.py)
  - 左移相当于将前段剪下并接到末尾。以移动量为唯一切点，保留两段内部顺序，再将后段放到前段之前就能直接得到结果。
- 循环下标读取　[Java](../algo-library/src/main/resources/lessons/ct845-cycle.algo) · [C++](../algo-library/src/main/resources/cpp/ct845-cycle.cpp) · [Python](../algo-library/src/main/resources/python/ct845-cycle.py)

**CT 898 · 1 次**　[1408 · 数组中的字符串匹配](https://leetcode.cn/problems/string-matching-in-an-array/)　·　简单　·　[题目与示例](QUESTIONS.md#898-数组中的字符串匹配)

- **最优解**　前缀函数与逐词匹配　[Java](../algo-library/src/main/resources/lessons/ct898-kmp.algo) · [C++](../algo-library/src/main/resources/cpp/ct898-kmp.cpp) · [Python](../algo-library/src/main/resources/python/ct898-kmp.py)
  - 固定一个待查词，先建立可复用的前缀表，再去其他较长词中线性匹配。遇到重复前缀时不必回退文本位置，同一待查词命中一次就可以结束。
- 枚举起点逐字验证　[Java](../algo-library/src/main/resources/lessons/ct898-offset.algo) · [C++](../algo-library/src/main/resources/cpp/ct898-offset.cpp) · [Python](../algo-library/src/main/resources/python/ct898-offset.py)

**CT 910 · 1 次**　[1071 · 字符串的最大公因子](https://leetcode.cn/problems/greatest-common-divisor-of-strings/)　·　简单　·　[题目与示例](QUESTIONS.md#910-字符串的最大公因子)

- **最优解**　拼接判等与长度最大公约数　[Java](../algo-library/src/main/resources/lessons/ct910-gcd.algo) · [C++](../algo-library/src/main/resources/cpp/ct910-gcd.cpp) · [Python](../algo-library/src/main/resources/python/ct910-gcd.py)
  - 两串若有公共重复块，交换拼接顺序后内容一定不变。反过来拼接可交换时，长度辗转相除的同时能消去相同前缀，最长重复块长度就是两串长度的最大公约数。
- 降序试验公共周期　[Java](../algo-library/src/main/resources/lessons/ct910-trial.algo) · [C++](../algo-library/src/main/resources/cpp/ct910-trial.cpp) · [Python](../algo-library/src/main/resources/python/ct910-trial.py)

**CT 919 · 1 次**　[面试题 16.18 · 模式匹配](https://leetcode.cn/problems/pattern-matching-lcci/)　·　中等　·　[题目与示例](QUESTIONS.md#919-模式匹配)

- **最优解**　按出现次数求解映射长度　[Java](../algo-library/src/main/resources/lessons/ct919-length.algo) · [C++](../algo-library/src/main/resources/cpp/ct919-length.cpp) · [Python](../algo-library/src/main/resources/python/ct919-length.py)
  - 统计两种模式字符出现次数，固定一种映射长度便能推算另一种。只需沿模式验证每次出现是否指向相同内容，并检查两个实际出现的映射不能相同。
- 显式栈搜索首次绑定　[Java](../algo-library/src/main/resources/lessons/ct919-bind.algo) · [C++](../algo-library/src/main/resources/cpp/ct919-bind.cpp) · [Python](../algo-library/src/main/resources/python/ct919-bind.py)

**CT 977 · 1 次**　[720 · 词典中最长的单词](https://leetcode.cn/problems/longest-word-in-dictionary/)　·　简单　·　[题目与示例](QUESTIONS.md#977-词典中最长的单词)

- **最优解**　排序后接续可构造前缀　[Java](../algo-library/src/main/resources/lessons/ct977-built.algo) · [C++](../algo-library/src/main/resources/cpp/ct977-built.cpp) · [Python](../algo-library/src/main/resources/python/ct977-built.py)
  - 字典序中一个单词的真前缀总在它之前。只要去掉末字母后已能构造，就能接上这一位。按字典序遍历也自然处理了同长度时的选择。
- 字典树沿途检查词尾　[Java](../algo-library/src/main/resources/lessons/ct977-trie.algo) · [C++](../algo-library/src/main/resources/cpp/ct977-trie.cpp) · [Python](../algo-library/src/main/resources/python/ct977-trie.py)

**CT 1001 · 1 次**　[466 · 统计重复个数](https://leetcode.cn/problems/count-the-repetitions/)　·　困难　·　[题目与示例](QUESTIONS.md#1001-统计重复个数)

- **最优解**　匹配位置判环跳跃　[Java](../algo-library/src/main/resources/lessons/ct1001-cycle.algo) · [C++](../algo-library/src/main/resources/cpp/ct1001-cycle.cpp) · [Python](../algo-library/src/main/resources/python/ct1001-cycle.py)
  - 每读完一份源串，只需要记下目标串下一次等待的下标。两次遇到同一下标时，中间的匹配过程必然重复，可把后面的整轮一次跳过。
- 倍增组合匹配转移　[Java](../algo-library/src/main/resources/lessons/ct1001-lift.algo) · [C++](../algo-library/src/main/resources/cpp/ct1001-lift.cpp) · [Python](../algo-library/src/main/resources/python/ct1001-lift.py)

**CT 1016 · 1 次**　[面试题 01.03 · URL化](https://leetcode.cn/problems/string-to-url-lcci/)　·　简单　·　[题目与示例](QUESTIONS.md#1016-url化)

- **最优解**　顺序追加编码　[Java](../algo-library/src/main/resources/lessons/ct1016-append.algo) · [C++](../algo-library/src/main/resources/cpp/ct1016-append.cpp) · [Python](../algo-library/src/main/resources/python/ct1016-append.py)
  - 有效长度已经给出，逐个读取前缀字符并写入相应编码，既能保留连续空格，也能直接忽略预留的尾部空间。
- 预先计数再逆向填充　[Java](../algo-library/src/main/resources/lessons/ct1016-backfill.algo) · [C++](../algo-library/src/main/resources/cpp/ct1016-backfill.cpp) · [Python](../algo-library/src/main/resources/python/ct1016-backfill.py)

**CT 1054 · 1 次**　[1542 · 找出最长的超赞子字符串](https://leetcode.cn/problems/find-longest-awesome-substring/)　·　困难　·　[题目与示例](QUESTIONS.md#1054-找出最长的超赞子字符串)

- **最优解**　前缀奇偶掩码　[Java](../algo-library/src/main/resources/lessons/ct1054-mask.algo) · [C++](../algo-library/src/main/resources/cpp/ct1054-mask.cpp) · [Python](../algo-library/src/main/resources/python/ct1054-mask.py)
  - 重排成回文只要求至多一种数字出现奇数次。用十位掩码记录前缀奇偶性，每个右端只需查相同状态或相差一位的最早前缀。
- 枚举左端维护奇数计数　[Java](../algo-library/src/main/resources/lessons/ct1054-odd.algo) · [C++](../algo-library/src/main/resources/cpp/ct1054-odd.cpp) · [Python](../algo-library/src/main/resources/python/ct1054-odd.py)

**CT 1058 · 1 次**　[1096 · 花括号展开 II](https://leetcode.cn/problems/brace-expansion-ii/)　·　困难　·　[题目与示例](QUESTIONS.md#1058-花括号展开-ii)

- **最优解**　分层维护并集与拼接　[Java](../algo-library/src/main/resources/lessons/ct1058-frames.algo) · [C++](../algo-library/src/main/resources/cpp/ct1058-frames.cpp) · [Python](../algo-library/src/main/resources/python/ct1058-frames.py)
  - 把逗号看成集合并集，相邻表达式看成字符串拼接。每层花括号保存已完成的备选集合和正在拼接的一项，闭合时再把结果作为外层的一个因子。
- 最内层替换与显式搜索　[Java](../algo-library/src/main/resources/lessons/ct1058-expand.algo) · [C++](../algo-library/src/main/resources/cpp/ct1058-expand.cpp) · [Python](../algo-library/src/main/resources/python/ct1058-expand.py)

**CT 1066 · 1 次**　[472 · 连接词](https://leetcode.cn/problems/concatenated-words/)　·　困难　·　[题目与示例](QUESTIONS.md#1066-连接词)

- **最优解**　前缀最大分段数　[Java](../algo-library/src/main/resources/lessons/ct1066-pieces.algo) · [C++](../algo-library/src/main/resources/cpp/ct1066-pieces.cpp) · [Python](../algo-library/src/main/resources/python/ct1066-pieces.py)
  - 逐个判断候选词能否切成词典中的若干段。把前缀最多能切成的段数记录下来，最后至少两段才合格，这样无需把候选词从词典删除。
- 前缀树与切点广度搜索　[Java](../algo-library/src/main/resources/lessons/ct1066-trie.algo) · [C++](../algo-library/src/main/resources/cpp/ct1066-trie.cpp) · [Python](../algo-library/src/main/resources/python/ct1066-trie.py)

**CT 1071 · 1 次**　[面试题 16.20 · T9键盘](https://leetcode.cn/problems/t9-lcci/)　·　中等　·　[题目与示例](QUESTIONS.md#1071-t9键盘)

- **最优解**　逐词查表与提前停止　[Java](../algo-library/src/main/resources/lessons/ct1071-lookup.algo) · [C++](../algo-library/src/main/resources/cpp/ct1071-lookup.cpp) · [Python](../algo-library/src/main/resources/python/ct1071-lookup.py)
  - 字母所属的数字键固定。逐词检查长度与每一位的对应关系，遇到不匹配立即停下，无需展开按键对应的所有字母组合。
- 按数字逐列筛选候选　[Java](../algo-library/src/main/resources/lessons/ct1071-filter.algo) · [C++](../algo-library/src/main/resources/cpp/ct1071-filter.cpp) · [Python](../algo-library/src/main/resources/python/ct1071-filter.py)

**CT 1081 · 1 次**　[555 · 分割连接字符串](https://leetcode.cn/problems/split-concatenated-strings/)　·　中等　·　[题目与示例](QUESTIONS.md#1081-分割连接字符串)

- **最优解**　固定切口贪心选方向　[Java](../algo-library/src/main/resources/lessons/ct1081-cut.algo) · [C++](../algo-library/src/main/resources/cpp/ct1081-cut.cpp) · [Python](../algo-library/src/main/resources/python/ct1081-cut.py)
  - 固定切口所在的单词后，其余单词会完整地出现在结果中，所以每个都可独立选字典序较大的方向。只有被切开的单词还需尝试两个方向和全部切点。
- 枚举翻转集合与旋转　[Java](../algo-library/src/main/resources/lessons/ct1081-mask.algo) · [C++](../algo-library/src/main/resources/cpp/ct1081-mask.cpp) · [Python](../algo-library/src/main/resources/python/ct1081-mask.py)

**CT 1114 · 1 次**　[1446 · 连续字符](https://leetcode.cn/problems/consecutive-characters/)　·　简单　·　[题目与示例](QUESTIONS.md#1114-连续字符)

- **最优解**　维护同字符后缀长度　[Java](../algo-library/src/main/resources/lessons/ct1114-rolling.algo) · [C++](../algo-library/src/main/resources/cpp/ct1114-rolling.cpp) · [Python](../algo-library/src/main/resources/python/ct1114-rolling.py)
  - 以当前位置结尾的同字符段只可能延长上一段或重新开始。只保存当前段长和历史最长值，一次扫描即可完成。
- 按极大段跳跃　[Java](../algo-library/src/main/resources/lessons/ct1114-groups.algo) · [C++](../algo-library/src/main/resources/cpp/ct1114-groups.cpp) · [Python](../algo-library/src/main/resources/python/ct1114-groups.py)

## 二分查找

[返回分类索引](#分类索引)

**CT 13 · 325 次**　[33 · 搜索旋转排序数组](https://leetcode.cn/problems/search-in-rotated-sorted-array/)　·　中等　·　[题目与示例](QUESTIONS.md#013-搜索旋转排序数组)　·　[代码随想录](https://programmercarl.com/hot100/0033.search-in-rotated-sorted-array.html)

- **最优解**　识别有序半区的二分　[Java](../algo-library/src/main/resources/lessons/rotated.algo) · [C++](../algo-library/src/main/resources/cpp/rotated.cpp) · [Python](../algo-library/src/main/resources/python/rotated.py)
  - 每次先识别有序的半边，再判断目标是否属于它。互异元素保证每轮都能排除约半数位置。
- 先找断点再二分　[Java](../algo-library/src/main/resources/lessons/rotated-pivot.algo) · [C++](../algo-library/src/main/resources/cpp/rotated-pivot.cpp) · [Python](../algo-library/src/main/resources/python/rotated-pivot.py)
- 顺序定位　[Java](../algo-library/src/main/resources/lessons/rotated-scan.algo) · [C++](../algo-library/src/main/resources/cpp/rotated-scan.cpp) · [Python](../algo-library/src/main/resources/python/rotated-scan.py)

**CT 37 · 175 次**　[4 · 寻找两个正序数组的中位数](https://leetcode.cn/problems/median-of-two-sorted-arrays/)　·　困难　·　[题目与示例](QUESTIONS.md#037-寻找两个正序数组的中位数)　·　[代码随想录](https://programmercarl.com/hot100/0004.median-of-two-sorted-arrays.html)

- **最优解**　短数组二分分割　[Java](../algo-library/src/main/resources/lessons/median-two.algo) · [C++](../algo-library/src/main/resources/cpp/median-two.cpp) · [Python](../algo-library/src/main/resources/python/median-two.py)
  - 二分的对象是较短数组中的分割位置。另一个分割位置由左侧总数直接确定，对数次调整即可得到中间值。
- 归并到中点　[Java](../algo-library/src/main/resources/lessons/median-merge.algo) · [C++](../algo-library/src/main/resources/cpp/median-merge.cpp) · [Python](../algo-library/src/main/resources/python/median-merge.py)
- 二分排除第K小的前缀　[Java](../algo-library/src/main/resources/lessons/median-drop.algo) · [C++](../algo-library/src/main/resources/cpp/median-drop.cpp) · [Python](../algo-library/src/main/resources/python/median-drop.py)

**CT 43 · 153 次**　[704 · 二分查找](https://leetcode.cn/problems/binary-search/)　·　简单　·　[题目与示例](QUESTIONS.md#043-二分查找)　·　[代码随想录](https://programmercarl.com/algo/array/0704-binary-search.html)

- **最优解**　左闭右开二分查找　[Java](../algo-library/src/main/resources/lessons/binary.algo) · [C++](../algo-library/src/main/resources/cpp/binary.cpp) · [Python](../algo-library/src/main/resources/python/binary.py)
  - 半开区间始终保留第一个不小于目标的候选。二分后核对等号即可兼顾重复输入，时间为对数级，额外空间为常数。
- 闭区间二分　[Java](../algo-library/src/main/resources/lessons/binary-closed.algo) · [C++](../algo-library/src/main/resources/cpp/binary-closed.cpp) · [Python](../algo-library/src/main/resources/python/binary-closed.py)
- 递归二分　[Java](../algo-library/src/main/resources/lessons/binary-rec.algo) · [C++](../algo-library/src/main/resources/cpp/binary-rec.cpp) · [Python](../algo-library/src/main/resources/python/binary-rec.py)

**CT 60 · 104 次**　[34 · 查找元素的第一个和最后一个位置](https://leetcode.cn/problems/find-first-and-last-position-of-element-in-sorted-array/)　·　中等　·　[题目与示例](QUESTIONS.md#060-查找元素的第一个和最后一个位置)　·　[代码随想录](https://programmercarl.com/algo/other/0034-find-first-and-last-position-of-element-in-sorted-array.html)

榜单原名为“在排序数组中查找元素的第一个和最后一个位置”。

- **最优解**　左右边界二分　[Java](../algo-library/src/main/resources/lessons/range-search.algo) · [C++](../algo-library/src/main/resources/cpp/range-search.cpp) · [Python](../algo-library/src/main/resources/python/range-search.py)
  - 两次二分分别定位第一个不小于目标和第一个大于目标的位置。即使整行元素相同，仍能用对数时间找到两端。
- 找到任意命中后左右扩展　[Java](../algo-library/src/main/resources/lessons/range-spread.algo) · [C++](../algo-library/src/main/resources/cpp/range-spread.cpp) · [Python](../algo-library/src/main/resources/python/range-spread.py)

**CT 86 · 80 次**　[162 · 寻找峰值](https://leetcode.cn/problems/find-peak-element/)　·　中等　·　原新增　·　[题目与示例](QUESTIONS.md#086-寻找峰值)

- **最优解**　斜率二分　[Java](../algo-library/src/main/resources/lessons/find-peak.algo) · [C++](../algo-library/src/main/resources/cpp/find-peak.cpp) · [Python](../algo-library/src/main/resources/python/find-peak.py)
  - 上升方向一侧必有峰，下降时可保留另一侧。每次排除约半个区间，时间为对数级，题目允许返回任意峰。
- 线性寻找首个下降沿　[Java](../algo-library/src/main/resources/lessons/peak-linear.algo) · [C++](../algo-library/src/main/resources/cpp/peak-linear.cpp) · [Python](../algo-library/src/main/resources/python/peak-linear.py)
- 扫描全局最高点　[Java](../algo-library/src/main/resources/lessons/peak-max.algo) · [C++](../algo-library/src/main/resources/cpp/peak-max.cpp) · [Python](../algo-library/src/main/resources/python/peak-max.py)

**CT 107 · 59 次**　[153 · 寻找旋转排序数组中的最小值](https://leetcode.cn/problems/find-minimum-in-rotated-sorted-array/)　·　中等　·　[题目与示例](QUESTIONS.md#107-寻找旋转排序数组中的最小值)　·　[代码随想录](https://programmercarl.com/hot100/0153.find-minimum-in-rotated-sorted-array.html)

- **最优解**　用末项区分两个有序段　[Java](../algo-library/src/main/resources/lessons/rotated-min.algo) · [C++](../algo-library/src/main/resources/cpp/rotated-min.cpp) · [Python](../algo-library/src/main/resources/python/rotated-min.py)
  - 数组值互异，旋转后与末项的大小关系只改变一次。二分定位分界点即可得到最小值。
- 与动态右端比较　[Java](../algo-library/src/main/resources/lessons/rotated-min-right.algo) · [C++](../algo-library/src/main/resources/cpp/rotated-min-right.cpp) · [Python](../algo-library/src/main/resources/python/rotated-min-right.py)

**CT 122 · 49 次**　[74 · 搜索二维矩阵](https://leetcode.cn/problems/search-a-2d-matrix/)　·　中等　·　[题目与示例](QUESTIONS.md#122-搜索二维矩阵)　·　[代码随想录](https://programmercarl.com/hot100/0074.search-a-2d-matrix.html)

- **最优解**　展平区间二分　[Java](../algo-library/src/main/resources/lessons/search-matrix.algo) · [C++](../algo-library/src/main/resources/cpp/search-matrix.cpp) · [Python](../algo-library/src/main/resources/python/search-matrix.py)
  - 连续两行的交界处也保持有序，使用除法和取余定位二维下标，一次二分可以覆盖所有元素。
- 先定位行再定位列　[Java](../algo-library/src/main/resources/lessons/matrix-binary-twice.algo) · [C++](../algo-library/src/main/resources/cpp/matrix-binary-twice.cpp) · [Python](../algo-library/src/main/resources/python/matrix-binary-twice.py)

**CT 200 · 24 次**　[528 · 按权重随机选择](https://leetcode.cn/problems/random-pick-with-weight/)　·　中等　·　[题目与示例](QUESTIONS.md#200-按权重随机选择)

- **最优解**　前缀权重与二分定位　[Java](../algo-library/src/main/resources/lessons/weighted-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/weighted-prefix.cpp) · [Python](../algo-library/src/main/resources/python/weighted-prefix.py)
  - 用前缀和把所有签号连续分给各个下标。对每张签找第一个大于等于它的前缀和，所在下标即为选择结果。相邻前缀差正好等于当前权重，因而区间里恰有这么多等概率签号。
- 沿权重逐段扣减　[Java](../algo-library/src/main/resources/lessons/weighted-subtract.algo) · [C++](../algo-library/src/main/resources/cpp/weighted-subtract.cpp) · [Python](../algo-library/src/main/resources/python/weighted-subtract.py)

**CT 230 · 20 次**　[154 · 寻找旋转排序数组中的最小值 II](https://leetcode.cn/problems/find-minimum-in-rotated-sorted-array-ii/)　·　困难　·　[题目与示例](QUESTIONS.md#230-寻找旋转排序数组中的最小值-ii)

- **最优解**　比较中点与右端的二分　[Java](../algo-library/src/main/resources/lessons/rotated-min-ii.algo) · [C++](../algo-library/src/main/resources/cpp/rotated-min-ii.cpp) · [Python](../algo-library/src/main/resources/python/rotated-min-ii.py)
  - 比较中点值与右端点值。中点更大时最小值在其右方，较小时保留中点和左方，相等时只缩去一个右端点。中点和右端相等时，即使右端是最小值，中点也保留了一个相同的候选。
- 线性定位下降点　[Java](../algo-library/src/main/resources/lessons/rotated-min-ii-drop.algo) · [C++](../algo-library/src/main/resources/cpp/rotated-min-ii-drop.cpp) · [Python](../algo-library/src/main/resources/python/rotated-min-ii-drop.py)

**CT 244 · 19 次**　[剑指 Offer 53 - I · LCR 172 · 在排序数组中查找数字 I](https://leetcode.cn/problems/zai-pai-xu-shu-zu-zhong-cha-zhao-shu-zi-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#244-在排序数组中查找数字-i)

- **最优解**　两次二分确定左右边界　[Java](../algo-library/src/main/resources/lessons/sorted-count-bounds.algo) · [C++](../algo-library/src/main/resources/cpp/sorted-count-bounds.cpp) · [Python](../algo-library/src/main/resources/python/sorted-count-bounds.py)
  - 二分查找第一个大于等于目标的位置，再查找第一个严格大于目标的位置。两者之差就是相等区间的长度。有序数组中所有目标值构成连续区间。
- 顺序计数遇大即停　[Java](../algo-library/src/main/resources/lessons/sorted-count-scan.algo) · [C++](../algo-library/src/main/resources/cpp/sorted-count-scan.cpp) · [Python](../algo-library/src/main/resources/python/sorted-count-scan.py)

**CT 254 · 18 次**　[222 · 完全二叉树的节点个数](https://leetcode.cn/problems/count-complete-tree-nodes/)　·　中等　·　[题目与示例](QUESTIONS.md#254-完全二叉树的节点个数)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/0222-count-complete-tree-nodes.html)

- **最优解**　末层二分与位路径定位　[Java](../algo-library/src/main/resources/lessons/count-complete-search.algo) · [C++](../algo-library/src/main/resources/cpp/count-complete-search.cpp) · [Python](../algo-library/src/main/resources/python/count-complete-search.py)
  - 先沿最左路径求高度。完全树的堆式编号从 1 开始连续，在末层编号 [first, 2×first) 内二分第一个不存在的节点，利用编号的各位决定向左或向右。二进制堆编号删去最高位后，每一位分别表示一次向左或向右的选择。
- 比较左右子树的左链高度　[Java](../algo-library/src/main/resources/lessons/count-complete-levels.algo) · [C++](../algo-library/src/main/resources/cpp/count-complete-levels.cpp) · [Python](../algo-library/src/main/resources/python/count-complete-levels.py)

**CT 255 · 18 次**　[剑指 Offer 11 · LCR 128 · 旋转数组的最小数字](https://leetcode.cn/problems/xuan-zhuan-shu-zu-de-zui-xiao-shu-zi-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#255-旋转数组的最小数字)

- **最优解**　比较中点与右端的二分　[Java](../algo-library/src/main/resources/lessons/offer-rotated-min.algo) · [C++](../algo-library/src/main/resources/cpp/offer-rotated-min.cpp) · [Python](../algo-library/src/main/resources/python/offer-rotated-min.py)
  - 把可能的最小值保留在闭区间中。若中点大于右端，旋转点在中点右侧。两者相等时仍有同值候选，可安全删去右端。大量重复值会使查找退化为线性扫描。
- 线性定位下降点　[Java](../algo-library/src/main/resources/lessons/offer-rotated-min-drop.algo) · [C++](../algo-library/src/main/resources/cpp/offer-rotated-min-drop.cpp) · [Python](../algo-library/src/main/resources/python/offer-rotated-min-drop.py)

**CT 281 · 15 次**　[540 · 有序数组中的单一元素](https://leetcode.cn/problems/single-element-in-a-sorted-array/)　·　中等　·　[题目与示例](QUESTIONS.md#281-有序数组中的单一元素)

- **最优解**　按偶数下标二分配对　[Java](../algo-library/src/main/resources/lessons/single-pairs-binary.algo) · [C++](../algo-library/src/main/resources/cpp/single-pairs-binary.cpp) · [Python](../algo-library/src/main/resources/python/single-pairs-binary.py)
  - 让中点始终对齐到偶数下标。若它与右边相等，这一整对仍在单次值之前，否则配对已错位，答案在当前点或更靠左的位置。单次值前每对从偶数下标开始，单次值后每对从奇数下标开始。
- 异或消去成对值　[Java](../algo-library/src/main/resources/lessons/single-pairs-xor.algo) · [C++](../algo-library/src/main/resources/cpp/single-pairs-xor.cpp) · [Python](../algo-library/src/main/resources/python/single-pairs-xor.py)

**CT 300 · 14 次**　[面试题 10.03 · 搜索旋转数组](https://leetcode.cn/problems/search-rotate-array-lcci/)　·　中等　·　[题目与示例](QUESTIONS.md#300-搜索旋转数组)

- **最优解**　优先确认左端的分段二分　[Java](../algo-library/src/main/resources/lessons/rotated-first-search.algo) · [C++](../algo-library/src/main/resources/cpp/rotated-first-search.cpp) · [Python](../algo-library/src/main/resources/python/rotated-first-search.py)
  - 每轮先检查当前左端是否就是目标。若中点命中，暂存下标并继续向左查找。没有命中时，按有序半段和目标范围排除一边。当前左端命中时它一定是未排除位置中最早的目标。
- 找出下降点后分段找左界　[Java](../algo-library/src/main/resources/lessons/rotated-first-segments.algo) · [C++](../algo-library/src/main/resources/cpp/rotated-first-segments.cpp) · [Python](../algo-library/src/main/resources/python/rotated-first-segments.py)

**CT 301 · 14 次**　[1095 · 山脉数组中查找目标值](https://leetcode.cn/problems/find-in-mountain-array/)　·　困难　·　[题目与示例](QUESTIONS.md#301-山脉数组中查找目标值)

- **最优解**　定位峰顶后分侧二分　[Java](../algo-library/src/main/resources/lessons/mountain-sides.algo) · [C++](../algo-library/src/main/resources/cpp/mountain-sides.cpp) · [Python](../algo-library/src/main/resources/python/mountain-sides.py)
  - 比较中点与右邻找出峰顶。优先在含峰顶的递增段寻找目标，仅在失败时再查递减段。相邻元素的大小关系只在峰顶切换一次，两个半段各自严格单调。
- 按下标顺序读取　[Java](../algo-library/src/main/resources/lessons/mountain-scan.algo) · [C++](../algo-library/src/main/resources/cpp/mountain-scan.cpp) · [Python](../algo-library/src/main/resources/python/mountain-scan.py)

**CT 331 · 12 次**　[658 · 找到 K 个最接近的元素](https://leetcode.cn/problems/find-k-closest-elements/)　·　中等　·　[题目与示例](QUESTIONS.md#331-找到-k-个最接近的元素)

- **最优解**　二分固定长度窗口起点　[Java](../algo-library/src/main/resources/lessons/closest-window.algo) · [C++](../algo-library/src/main/resources/cpp/closest-window.cpp) · [Python](../algo-library/src/main/resources/python/closest-window.py)
  - 最近的 k 个元素可以在一个连续窗口内取得。相邻窗口只相差两个端点，根据应舍弃哪个端点来移动左边界。随窗口右移，x 减左端单调不增，右侧新元素减 x 单调不减。
- 从两端剔除更远元素　[Java](../algo-library/src/main/resources/lessons/closest-trim.algo) · [C++](../algo-library/src/main/resources/cpp/closest-trim.cpp) · [Python](../algo-library/src/main/resources/python/closest-trim.py)

**CT 363 · 10 次**　[57 · 插入区间](https://leetcode.cn/problems/insert-interval/)　·　困难　·　[题目与示例](QUESTIONS.md#363-插入区间)

- **最优解**　二分定位受影响的区间　[Java](../algo-library/src/main/resources/lessons/insert-segment-bounds.algo) · [C++](../algo-library/src/main/resources/cpp/insert-segment-bounds.cpp) · [Python](../algo-library/src/main/resources/python/insert-segment-bounds.py)
  - 先在右端点中寻找第一个不小于新起点的位置，再在左端点中寻找第一个严格大于新终点的位置。两位置之间的所有旧段合并为一段。有序互斥保证两列端点都严格递增。
- 三段式顺序扫描　[Java](../algo-library/src/main/resources/lessons/insert-segment-scan.algo) · [C++](../algo-library/src/main/resources/cpp/insert-segment-scan.cpp) · [Python](../algo-library/src/main/resources/python/insert-segment-scan.py)

**CT 383 · 9 次**　[852 · 山脉数组的峰顶索引](https://leetcode.cn/problems/peak-index-in-a-mountain-array/)　·　简单　·　[题目与示例](QUESTIONS.md#383-山脉数组的峰顶索引)

- **最优解**　二分首个下坡位置　[Java](../algo-library/src/main/resources/lessons/mountain-peak-bisect.algo) · [C++](../algo-library/src/main/resources/cpp/mountain-peak-bisect.cpp) · [Python](../algo-library/src/main/resources/python/mountain-peak-bisect.py)
  - 利用相邻元素的趋势，在内部下标上找第一个比右邻居大的位置。中点处于上坡时向右缩小，处于下坡时连同中点一起保留左侧。在峰顶之前向右一步总是升高，从峰顶开始向右一步总是下降。
- 沿上坡扫描　[Java](../algo-library/src/main/resources/lessons/mountain-peak-ascent.algo) · [C++](../algo-library/src/main/resources/cpp/mountain-peak-ascent.cpp) · [Python](../algo-library/src/main/resources/python/mountain-peak-ascent.py)

**CT 384 · 9 次**　[补充题17 · 关联练习 4 · 两个有序数组第k小的数](https://leetcode.cn/problems/median-of-two-sorted-arrays/)　·　困难　·　[题目与示例](QUESTIONS.md#384-两个有序数组第k小的数)

- **最优解**　二分两列的分割点　[Java](../algo-library/src/main/resources/lessons/kth-sorted-partition.algo) · [C++](../algo-library/src/main/resources/cpp/kth-sorted-partition.cpp) · [Python](../algo-library/src/main/resources/python/kth-sorted-partition.py)
  - 设排名靠前的 k 个元素中有 i 个来自第一列，另外 k−i 个来自第二列。二分查找最小的 i，使第一列右侧首项不小于第二列左侧末项，再取左侧较大的末项。增加 i 时第一列右侧首项不会变小，第二列左侧末项不会变大。
- 按剩余排名折半排除　[Java](../algo-library/src/main/resources/lessons/kth-sorted-halves.algo) · [C++](../algo-library/src/main/resources/cpp/kth-sorted-halves.cpp) · [Python](../algo-library/src/main/resources/python/kth-sorted-halves.py)
- 双指针取前 k 项　[Java](../algo-library/src/main/resources/lessons/kth-sorted-cursors.algo) · [C++](../algo-library/src/main/resources/cpp/kth-sorted-cursors.cpp) · [Python](../algo-library/src/main/resources/python/kth-sorted-cursors.py)

**CT 396 · 8 次**　[1146 · 快照数组](https://leetcode.cn/problems/snapshot-array/)　·　中等　·　[题目与示例](QUESTIONS.md#396-快照数组)

- **最优解**　各下标的版本记录与二分　[Java](../algo-library/src/main/resources/lessons/snapshot-history.algo) · [C++](../algo-library/src/main/resources/cpp/snapshot-history.cpp) · [Python](../algo-library/src/main/resources/python/snapshot-history.py)
  - 在每个下标单独记录有变化的版本号和新值。同一版本再次修改就覆盖末项。保存快照只增加版本号，查询时二分找到不超过目标版本的最后一条记录。变更未发生的版本会沿用之前的值。
- 整表复制留存快照　[Java](../algo-library/src/main/resources/lessons/snapshot-copy.algo) · [C++](../algo-library/src/main/resources/cpp/snapshot-copy.cpp) · [Python](../algo-library/src/main/resources/python/snapshot-copy.py)

**CT 400 · 8 次**　[35 · 搜索插入位置](https://leetcode.cn/problems/search-insert-position/)　·　简单　·　[题目与示例](QUESTIONS.md#400-搜索插入位置)　·　[代码随想录](https://programmercarl.com/algo/other/0035-search-insert-position.html)

- **最优解**　左闭右开区间找下界　[Java](../algo-library/src/main/resources/lessons/search-insert-bound.algo) · [C++](../algo-library/src/main/resources/cpp/search-insert-bound.cpp) · [Python](../algo-library/src/main/resources/python/search-insert-bound.py)
  - 插入下标就是第一个不小于目标的元素位置。用左闭右开区间查找，若中点偏小就排除它和左半部分，否则把右边界移动到中点。左边界之前的值总是小于目标，右边界及以后的值总是不小于目标。
- 倍增探测与回退　[Java](../algo-library/src/main/resources/lessons/search-insert-jump.algo) · [C++](../algo-library/src/main/resources/cpp/search-insert-jump.cpp) · [Python](../algo-library/src/main/resources/python/search-insert-jump.py)

**CT 414 · 7 次**　[面试题 16.06 · 最小差](https://leetcode.cn/problems/smallest-difference-lcci/)　·　中等　·　[题目与示例](QUESTIONS.md#414-最小差)

- **最优解**　短数组排序与二分近邻　[Java](../algo-library/src/main/resources/lessons/min-difference-neighbors.algo) · [C++](../algo-library/src/main/resources/cpp/min-difference-neighbors.cpp) · [Python](../algo-library/src/main/resources/python/min-difference-neighbors.py)
  - 只排序较短的数组。对另一数组的每个值，二分找到第一个不小于它的数，同时检查这个位置和它的左邻居，取所有差值的最小者。在有序数组中，某个目标左侧最接近的值就是最后一个较小值，右侧最接近的是第一个不小于它的值。
- 两列排序后同步扫描　[Java](../algo-library/src/main/resources/lessons/min-difference-merge.algo) · [C++](../algo-library/src/main/resources/cpp/min-difference-merge.cpp) · [Python](../algo-library/src/main/resources/python/min-difference-merge.py)

**CT 504 · 5 次**　[剑指 Offer 53 - II · LCR 173 · 0～n-1中缺失的数字](https://leetcode.cn/problems/que-shi-de-shu-zi-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#504-0n-1中缺失的数字)

- **最优解**　二分定位首个错位　[Java](../algo-library/src/main/resources/lessons/ct504-gap-binary.algo) · [C++](../algo-library/src/main/resources/cpp/ct504-gap-binary.cpp) · [Python](../algo-library/src/main/resources/python/ct504-gap-binary.py)
  - 升序且只缺一个数字时，下标与数值的关系只改变一次。二分查找第一处不相等的位置，无需额外数组，查找仅需对数次比较。
- 异或抵消完整区间　[Java](../algo-library/src/main/resources/lessons/ct504-gap-xor.algo) · [C++](../algo-library/src/main/resources/cpp/ct504-gap-xor.cpp) · [Python](../algo-library/src/main/resources/python/ct504-gap-xor.py)

**CT 524 · 4 次**　[1539 · 第 k 个缺失的正整数](https://leetcode.cn/problems/kth-missing-positive-number/)　·　简单　·　[题目与示例](QUESTIONS.md#524-第-k-个缺失的正整数)

- **最优解**　二分定位缺口累计数　[Java](../algo-library/src/main/resources/lessons/ct524-binary.algo) · [C++](../algo-library/src/main/resources/cpp/ct524-binary.cpp) · [Python](../algo-library/src/main/resources/python/ct524-binary.py)
  - 每个下标之前缺少的正整数个数可以由该位置的数值减去已出现的个数得到。缺失数单调不减，二分定位第一个累计缺失达到 k 的位置即可。
- 遇到已占数字就顺延候选　[Java](../algo-library/src/main/resources/lessons/ct524-shift.algo) · [C++](../algo-library/src/main/resources/cpp/ct524-shift.cpp) · [Python](../algo-library/src/main/resources/python/ct524-shift.py)

**CT 573 · 3 次**　[1268 · 搜索推荐系统](https://leetcode.cn/problems/search-suggestions-system/)　·　中等　·　[题目与示例](QUESTIONS.md#573-搜索推荐系统)

- **最优解**　排序后二分定位前缀　[Java](../algo-library/src/main/resources/lessons/ct573-lower.algo) · [C++](../algo-library/src/main/resources/cpp/ct573-lower.cpp) · [Python](../algo-library/src/main/resources/python/ct573-lower.py)
  - 相同前缀的商品在排序后连续出现。先排序一次，再对每个前缀二分查找首个候选，只需核对之后至多三项，适合商品较多的情形。
- 逐项保留最小三项　[Java](../algo-library/src/main/resources/lessons/ct573-keep.algo) · [C++](../algo-library/src/main/resources/cpp/ct573-keep.cpp) · [Python](../algo-library/src/main/resources/python/ct573-keep.py)

**CT 578 · 3 次**　[1631 · 最小体力消耗路径](https://leetcode.cn/problems/path-with-minimum-effort/)　·　中等　·　[题目与示例](QUESTIONS.md#578-最小体力消耗路径)

- **最优解**　二分落差上限与广搜　[Java](../algo-library/src/main/resources/lessons/ct578-threshold.algo) · [C++](../algo-library/src/main/resources/cpp/ct578-threshold.cpp) · [Python](../algo-library/src/main/resources/python/ct578-threshold.py)
  - 体力上限提高时能通过的边只会增加，因此可以二分最小可行上限。一次广搜就能判定是否可达，避免逐个扫描全部未定格找最小候选距离。
- 逐格确定最小瓶颈值　[Java](../algo-library/src/main/resources/lessons/ct578-minimax.algo) · [C++](../algo-library/src/main/resources/cpp/ct578-minimax.cpp) · [Python](../algo-library/src/main/resources/python/ct578-minimax.py)

**CT 580 · 3 次**　[81 · 搜索旋转排序数组 II](https://leetcode.cn/problems/search-in-rotated-sorted-array-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#580-搜索旋转排序数组-ii)

- **最优解**　消除重复端点后二分　[Java](../algo-library/src/main/resources/lessons/ct580-binary.algo) · [C++](../algo-library/src/main/resources/cpp/ct580-binary.cpp) · [Python](../algo-library/src/main/resources/python/ct580-binary.py)
  - 利用至少一个有序半段缩小范围。重复值遮住旋转点时仅剔除已经验证不是目标的端点，通常能比逐项扫描更早结束，最坏仍需线性时间。
- 顺序扫描提前返回　[Java](../algo-library/src/main/resources/lessons/ct580-scan.algo) · [C++](../algo-library/src/main/resources/cpp/ct580-scan.cpp) · [Python](../algo-library/src/main/resources/python/ct580-scan.py)

**CT 609 · 3 次**　[792 · 匹配子序列的单词数](https://leetcode.cn/problems/number-of-matching-subsequences/)　·　中等　·　[题目与示例](QUESTIONS.md#609-匹配子序列的单词数)

- **最优解**　位置索引与二分　[Java](../algo-library/src/main/resources/lessons/ct609-positions.algo) · [C++](../algo-library/src/main/resources/cpp/ct609-positions.cpp) · [Python](../algo-library/src/main/resources/python/ct609-positions.py)
  - 主串固定而查询单词较多，为每个字母保留出现位置即可反复二分定位。每个查询字符都无需从头扫描主串。
- 逐词双指针　[Java](../algo-library/src/main/resources/lessons/ct609-scan.algo) · [C++](../algo-library/src/main/resources/cpp/ct609-scan.cpp) · [Python](../algo-library/src/main/resources/python/ct609-scan.py)

**CT 635 · 3 次**　[475 · 供暖器](https://leetcode.cn/problems/heaters/)　·　简单　·　[题目与示例](QUESTIONS.md#635-供暖器)

- **最优解**　逐屋二分最近供暖器　[Java](../algo-library/src/main/resources/lessons/ct635-lower.algo) · [C++](../algo-library/src/main/resources/cpp/ct635-lower.cpp) · [Python](../algo-library/src/main/resources/python/ct635-lower.py)
  - 每间房只需找到最近的供暖器。排序供暖器后，房屋左右最近的两个候选由一次二分确定。全部最近距离的最大值就是所需的统一半径。
- 排序后单向移动最近位置　[Java](../algo-library/src/main/resources/lessons/ct635-sweep.algo) · [C++](../algo-library/src/main/resources/cpp/ct635-sweep.cpp) · [Python](../algo-library/src/main/resources/python/ct635-sweep.py)

**CT 657 · 3 次**　[1060 · 有序数组中的缺失元素](https://leetcode.cn/problems/missing-element-in-sorted-array/)　·　中等　·　[题目与示例](QUESTIONS.md#657-有序数组中的缺失元素)

- **最优解**　二分累计缺失量　[Java](../algo-library/src/main/resources/lessons/ct657-search.algo) · [C++](../algo-library/src/main/resources/cpp/ct657-search.cpp) · [Python](../algo-library/src/main/resources/python/ct657-search.py)
  - 第 i 项与首项之间原本有固定长度，扣掉已经出现的下标数就是累计缺失量。这个量单调不减，因此可以二分找到目标落入的第一处缺口。
- 逐段扣除相邻缺口　[Java](../algo-library/src/main/resources/lessons/ct657-gaps.algo) · [C++](../algo-library/src/main/resources/cpp/ct657-gaps.cpp) · [Python](../algo-library/src/main/resources/python/ct657-gaps.py)

**CT 669 · 3 次**　[668 · 乘法表中第k小的数](https://leetcode.cn/problems/kth-smallest-number-in-multiplication-table/)　·　困难　·　[题目与示例](QUESTIONS.md#669-乘法表中第k小的数)

- **最优解**　按行计数二分候选值　[Java](../algo-library/src/main/resources/lessons/ct669-value.algo) · [C++](../algo-library/src/main/resources/cpp/ct669-value.cpp) · [Python](../algo-library/src/main/resources/python/ct669-value.py)
  - 乘法表第 i 行是有序的 i 的倍数。给定候选值时可以直接计算每行不超过它的项数，合计后的计数单调不减，适合二分第一个达到 k 的值。
- 按乘积频数累计排名　[Java](../algo-library/src/main/resources/lessons/ct669-buckets.algo) · [C++](../algo-library/src/main/resources/cpp/ct669-buckets.cpp) · [Python](../algo-library/src/main/resources/python/ct669-buckets.py)

**CT 692 · 2 次**　[1482 · 制作 m 束花所需的最少天数](https://leetcode.cn/problems/minimum-number-of-days-to-make-m-bouquets/)　·　中等　·　[题目与示例](QUESTIONS.md#692-制作-m-束花所需的最少天数)

- **最优解**　二分日期与贪心　[Java](../algo-library/src/main/resources/lessons/ct692-days.algo) · [C++](../algo-library/src/main/resources/cpp/ct692-days.cpp) · [Python](../algo-library/src/main/resources/python/ct692-days.py)
  - 日期越晚，可用的花只会增加。固定日期后从左向右贪心凑束就能判定可行性，因此可以二分第一次能凑够花束的日期。
- 前缀最早日期规划　[Java](../algo-library/src/main/resources/lessons/ct692-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct692-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct692-prefix.py)

**CT 702 · 2 次**　[719 · 找出第 k 小的距离对](https://leetcode.cn/problems/find-k-th-smallest-pair-distance/)　·　困难　·　[题目与示例](QUESTIONS.md#702-找出第-k-小的距离对)

- **最优解**　距离二分与滑窗　[Java](../algo-library/src/main/resources/lessons/ct702-binary.algo) · [C++](../algo-library/src/main/resources/cpp/ct702-binary.cpp) · [Python](../algo-library/src/main/resources/python/ct702-binary.py)
  - 排序后，距离不超过给定值的数对数量可以用两个单调移动的指针在线性时间内算出。对距离二分，避免生成和排序全部数对。
- 有序距离流归并　[Java](../algo-library/src/main/resources/lessons/ct702-merge.algo) · [C++](../algo-library/src/main/resources/cpp/ct702-merge.cpp) · [Python](../algo-library/src/main/resources/python/ct702-merge.py)

**CT 711 · 2 次**　[275 · H指数 II](https://leetcode.cn/problems/h-index-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#711-h指数-ii)

- **最优解**　二分最早达标位置　[Java](../algo-library/src/main/resources/lessons/ct711-boundary.algo) · [C++](../algo-library/src/main/resources/cpp/ct711-boundary.cpp) · [Python](../algo-library/src/main/resources/python/ct711-boundary.py)
  - 引用次数已有序。若下标 i 的引用数至少为 n−i，则从此处开始的所有论文都达到门槛。该条件从假变真，只需对数次比较即可确定最早位置。
- 按二进制位构造答案　[Java](../algo-library/src/main/resources/lessons/ct711-bits.algo) · [C++](../algo-library/src/main/resources/cpp/ct711-bits.cpp) · [Python](../algo-library/src/main/resources/python/ct711-bits.py)

**CT 757 · 2 次**　[1231 · 分享巧克力](https://leetcode.cn/problems/divide-chocolate/)　·　困难　·　[题目与示例](QUESTIONS.md#757-分享巧克力)

- **最优解**　二分甜度下限与最早切分　[Java](../algo-library/src/main/resources/lessons/ct757-search.algo) · [C++](../algo-library/src/main/resources/cpp/ct757-search.cpp) · [Python](../algo-library/src/main/resources/python/ct757-search.py)
  - 设定每段至少需要的甜度，从左到右一达标就切开，可以为后面留下尽量多的巧克力。能切出的段数随要求提高而减少，适合二分最大可行下限。
- 按段数和末段起点动态规划　[Java](../algo-library/src/main/resources/lessons/ct757-parts.algo) · [C++](../algo-library/src/main/resources/cpp/ct757-parts.cpp) · [Python](../algo-library/src/main/resources/python/ct757-parts.py)

**CT 839 · 2 次**　[278 · 第一个错误的版本](https://leetcode.cn/problems/first-bad-version/)　·　简单　·　[题目与示例](QUESTIONS.md#839-第一个错误的版本)

- **最优解**　闭区间二分　[Java](../algo-library/src/main/resources/lessons/ct839-binary.algo) · [C++](../algo-library/src/main/resources/cpp/ct839-binary.cpp) · [Python](../algo-library/src/main/resources/python/ct839-binary.py)
  - 版本是否出错具有单调性。维护一个必含首个错误版本的闭区间，查询中点后丢弃不可能包含答案的一半，能以对数次查询定位边界。
- 按位构造最后正常版本　[Java](../algo-library/src/main/resources/lessons/ct839-lifting.algo) · [C++](../algo-library/src/main/resources/cpp/ct839-lifting.cpp) · [Python](../algo-library/src/main/resources/python/ct839-lifting.py)

**CT 846 · 2 次**　[1201 · 丑数 III](https://leetcode.cn/problems/ugly-number-iii/)　·　中等　·　[题目与示例](QUESTIONS.md#846-丑数-iii)

- **最优解**　容斥计数与二分下界　[Java](../algo-library/src/main/resources/lessons/ct846-search.algo) · [C++](../algo-library/src/main/resources/cpp/ct846-search.cpp) · [Python](../algo-library/src/main/resources/python/ct846-search.py)
  - 用容斥原理统计不超过某个值的合格整数，重叠部分由最小公倍数决定。计数单调不减，二分寻找计数首次达到目标的整数即可。
- 密度下界与倍数归并　[Java](../algo-library/src/main/resources/lessons/ct846-density.algo) · [C++](../algo-library/src/main/resources/cpp/ct846-density.cpp) · [Python](../algo-library/src/main/resources/python/ct846-density.py)

**CT 856 · 1 次**　[面试题 10.05 · 稀疏数组搜索](https://leetcode.cn/problems/sparse-array-search-lcci/)　·　简单　·　[题目与示例](QUESTIONS.md#856-稀疏数组搜索)

- **最优解**　中点向左探测　[Java](../algo-library/src/main/resources/lessons/ct856-mid.algo) · [C++](../algo-library/src/main/resources/cpp/ct856-mid.cpp) · [Python](../algo-library/src/main/resources/python/ct856-mid.py)
  - 忽略空串后数组仍然有序。中点若为空就向左寻找可比较的词，利用中间的连续空区直接跳过无效位置。稀疏程度低时只需少量比较。
- 正向匹配　[Java](../algo-library/src/main/resources/lessons/ct856-scan.algo) · [C++](../algo-library/src/main/resources/cpp/ct856-scan.cpp) · [Python](../algo-library/src/main/resources/python/ct856-scan.py)

**CT 880 · 1 次**　[LCP 12 · 小张刷题计划](https://leetcode.cn/problems/xiao-zhang-shua-ti-ji-hua/)　·　中等　·　[题目与示例](QUESTIONS.md#880-小张刷题计划)

- **最优解**　二分时间与按天贪心　[Java](../algo-library/src/main/resources/lessons/ct880-search.algo) · [C++](../algo-library/src/main/resources/cpp/ct880-search.cpp) · [Python](../algo-library/src/main/resources/python/ct880-search.py)
  - 固定每天自己最多花的时间时，每天都应把最耗时的一题交给帮助者。区间延长后的净耗时不降，可以贪心向后装题，再二分最小可行时间。
- 按天分段求最小峰值　[Java](../algo-library/src/main/resources/lessons/ct880-days.algo) · [C++](../algo-library/src/main/resources/cpp/ct880-days.cpp) · [Python](../algo-library/src/main/resources/python/ct880-days.py)

**CT 922 · 1 次**　[1064 · 不动点](https://leetcode.cn/problems/fixed-point/)　·　简单　·　[题目与示例](QUESTIONS.md#922-不动点)

- **最优解**　首个非负差值　[Java](../algo-library/src/main/resources/lessons/ct922-binary.algo) · [C++](../algo-library/src/main/resources/cpp/ct922-binary.cpp) · [Python](../algo-library/src/main/resources/python/ct922-binary.py)
  - 严格递增的整数数组中，元素每前进一步至少增加一，所以元素值减去下标不会下降。找第一个差值非负的位置，再检查是否为零。
- 顺序扫描与提前停止　[Java](../algo-library/src/main/resources/lessons/ct922-jump.algo) · [C++](../algo-library/src/main/resources/cpp/ct922-jump.cpp) · [Python](../algo-library/src/main/resources/python/ct922-jump.py)

**CT 987 · 1 次**　[729 · 我的日程安排表 I](https://leetcode.cn/problems/my-calendar-i/)　·　中等　·　[题目与示例](QUESTIONS.md#987-我的日程安排表-i)

- **最优解**　二分定位相邻预约　[Java](../algo-library/src/main/resources/lessons/ct987-adjacent.algo) · [C++](../algo-library/src/main/resources/cpp/ct987-adjacent.cpp) · [Python](../algo-library/src/main/resources/python/ct987-adjacent.py)
  - 所有已接受预约互不重叠。维护按开始时间递增的列表，新区间只需与插入位置的前后两项检查冲突，二分定位还可让失败预约提前结束。
- 按接受顺序逐项查交　[Java](../algo-library/src/main/resources/lessons/ct987-scan.algo) · [C++](../algo-library/src/main/resources/cpp/ct987-scan.cpp) · [Python](../algo-library/src/main/resources/python/ct987-scan.py)

**CT 1024 · 1 次**　[436 · 寻找右区间](https://leetcode.cn/problems/find-right-interval/)　·　中等　·　[题目与示例](QUESTIONS.md#1024-寻找右区间)

- **最优解**　起点下界二分　[Java](../algo-library/src/main/resources/lessons/ct1024-lower.algo) · [C++](../algo-library/src/main/resources/cpp/ct1024-lower.cpp) · [Python](../algo-library/src/main/resources/python/ct1024-lower.py)
  - 区间起点互异，因此对任意终点，满足条件的最小起点唯一。排序后查找第一个不小于终点的起点即可取得原下标。
- 双序扫描　[Java](../algo-library/src/main/resources/lessons/ct1024-sweep.algo) · [C++](../algo-library/src/main/resources/cpp/ct1024-sweep.cpp) · [Python](../algo-library/src/main/resources/python/ct1024-sweep.py)

**CT 1031 · 1 次**　[374 · 猜数字大小](https://leetcode.cn/problems/guess-number-higher-or-lower/)　·　简单　·　[题目与示例](QUESTIONS.md#1031-猜数字大小)

- **最优解**　闭区间折半　[Java](../algo-library/src/main/resources/lessons/ct1031-binary.algo) · [C++](../algo-library/src/main/resources/cpp/ct1031-binary.cpp) · [Python](../algo-library/src/main/resources/python/ct1031-binary.py)
  - 一次猜测就能排除某侧的全部整数。每次猜剩余区间的中点，最多三十一次询问即可确定任意正的三十二位整数。
- 从高位试探　[Java](../algo-library/src/main/resources/lessons/ct1031-bits.algo) · [C++](../algo-library/src/main/resources/cpp/ct1031-bits.cpp) · [Python](../algo-library/src/main/resources/python/ct1031-bits.py)

**CT 1128 · 1 次**　[367 · 有效的完全平方数](https://leetcode.cn/problems/valid-perfect-square/)　·　简单　·　[题目与示例](QUESTIONS.md#1128-有效的完全平方数)

- **最优解**　比较平方二分　[Java](../algo-library/src/main/resources/lessons/ct1128-binary.algo) · [C++](../algo-library/src/main/resources/cpp/ct1128-binary.cpp) · [Python](../algo-library/src/main/resources/python/ct1128-binary.py)
  - 正整数的平方严格递增，适合二分定位整数平方根。比较时使用宽整数保存乘积，覆盖三十二位整数上界。
- 整数牛顿迭代　[Java](../algo-library/src/main/resources/lessons/ct1128-newton.algo) · [C++](../algo-library/src/main/resources/cpp/ct1128-newton.cpp) · [Python](../algo-library/src/main/resources/python/ct1128-newton.py)

## 栈与队列

[返回分类索引](#分类索引)

**CT 17 · 303 次**　[20 · 有效的括号](https://leetcode.cn/problems/valid-parentheses/)　·　简单　·　[题目与示例](QUESTIONS.md#017-有效的括号)　·　[代码随想录](https://programmercarl.com/algo/stack-queue/0020-valid-parentheses.html)

- **最优解**　预存闭括号的栈匹配　[Java](../algo-library/src/main/resources/lessons/valid-brackets.algo) · [C++](../algo-library/src/main/resources/cpp/valid-brackets.cpp) · [Python](../algo-library/src/main/resources/python/valid-brackets.py)
  - 未闭合的括号有后进先出的顺序。直接把期待的右括号压栈，读到闭括号时比较一次即可确定当前配对。
- 相邻括号反复消去　[Java](../algo-library/src/main/resources/lessons/valid-reduce.algo) · [C++](../algo-library/src/main/resources/cpp/valid-reduce.cpp) · [Python](../algo-library/src/main/resources/python/valid-reduce.py)

**CT 48 · 143 次**　[232 · 用栈实现队列](https://leetcode.cn/problems/implement-queue-using-stacks/)　·　简单　·　原新增　·　[题目与示例](QUESTIONS.md#048-用栈实现队列)　·　[代码随想录](https://programmercarl.com/algo/stack-queue/0232-implement-queue-using-stacks.html)

- **最优解**　双栈惰性倒入　[Java](../algo-library/src/main/resources/lessons/two-stack-queue.algo) · [C++](../algo-library/src/main/resources/cpp/two-stack-queue.cpp) · [Python](../algo-library/src/main/resources/python/two-stack-queue.py)
  - 只有出队栈空时才搬运数据。每个元素在两栈之间至多移动一次，因此一系列操作的均摊时间为常数。
- 入队时调整双栈　[Java](../algo-library/src/main/resources/lessons/queue-costly.algo) · [C++](../algo-library/src/main/resources/cpp/queue-costly.cpp) · [Python](../algo-library/src/main/resources/python/queue-costly.py)

**CT 56 · 118 次**　[105 · 从前序与中序遍历序列构造二叉树](https://leetcode.cn/problems/construct-binary-tree-from-preorder-and-inorder-traversal/)　·　中等　·　[题目与示例](QUESTIONS.md#056-从前序与中序遍历序列构造二叉树)　·　[代码随想录](https://programmercarl.com/hot100/0105.construct-binary-tree-from-preorder-and-inorder-traversal.html)

- **最优解**　前序入栈与中序出栈　[Java](../algo-library/src/main/resources/lessons/build-tree-stack.algo) · [C++](../algo-library/src/main/resources/cpp/build-tree-stack.cpp) · [Python](../algo-library/src/main/resources/python/build-tree-stack.py)
  - 题目保证节点值互异，用前序决定创建顺序、中序决定出栈时机。核心建树过程线性，栈上仅保留待完成的祖先，无需全局下标表。
- 前序定根、中序划分　[Java](../algo-library/src/main/resources/lessons/build-tree.algo) · [C++](../algo-library/src/main/resources/cpp/build-tree.cpp) · [Python](../algo-library/src/main/resources/python/build-tree.py)
- 递归线性查根　[Java](../algo-library/src/main/resources/lessons/build-tree-scan.algo) · [C++](../algo-library/src/main/resources/cpp/build-tree-scan.cpp) · [Python](../algo-library/src/main/resources/python/build-tree-scan.py)

**CT 61 · 103 次**　[394 · 字符串解码](https://leetcode.cn/problems/decode-string/)　·　中等　·　[题目与示例](QUESTIONS.md#061-字符串解码)　·　[代码随想录](https://programmercarl.com/hot100/0394.decode-string.html)

- **最优解**　在同一结果缓冲中复制片段　[Java](../algo-library/src/main/resources/lessons/decode-output.algo) · [C++](../algo-library/src/main/resources/cpp/decode-output.cpp) · [Python](../algo-library/src/main/resources/python/decode-output.py)
  - 把第一份片段直接写进最终缓冲，右括号处只追加缺少的份数。每个输出字符只写一次，深层嵌套也不必把已有片段逐层搬移。
- 嵌套前缀和倍数栈　[Java](../algo-library/src/main/resources/lessons/decode-string.algo) · [C++](../algo-library/src/main/resources/cpp/decode-string.cpp) · [Python](../algo-library/src/main/resources/python/decode-string.py)
- 递归下降解析　[Java](../algo-library/src/main/resources/lessons/decode-rec.algo) · [C++](../algo-library/src/main/resources/cpp/decode-rec.cpp) · [Python](../algo-library/src/main/resources/python/decode-rec.py)

**CT 64 · 99 次**　[155 · 最小栈](https://leetcode.cn/problems/min-stack/)　·　简单　·　[题目与示例](QUESTIONS.md#064-最小栈)　·　[代码随想录](https://programmercarl.com/hot100/0155.min-stack.html)

- **最优解**　单栈存相对最小值的差　[Java](../algo-library/src/main/resources/lessons/min-stack-delta.algo) · [C++](../algo-library/src/main/resources/cpp/min-stack-delta.cpp) · [Python](../algo-library/src/main/resources/python/min-stack-delta.py)
  - 这三种写法每次操作均为常数时间。差值法只维护一个栈和一个最小值，代价是差值要用 64 位，实际字节数未必更少。
- 同步最小值栈　[Java](../algo-library/src/main/resources/lessons/min-stack.algo) · [C++](../algo-library/src/main/resources/cpp/min-stack.cpp) · [Python](../algo-library/src/main/resources/python/min-stack.py)
- 每项保存同步最小值　[Java](../algo-library/src/main/resources/lessons/min-stack-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/min-stack-pairs.cpp) · [Python](../algo-library/src/main/resources/python/min-stack-pairs.py)

**CT 109 · 58 次**　[224 · 基本计算器](https://leetcode.cn/problems/basic-calculator/)　·　困难　·　[题目与示例](QUESTIONS.md#109-基本计算器)

- **最优解**　符号环境栈　[Java](../algo-library/src/main/resources/lessons/calculator-signs.algo) · [C++](../algo-library/src/main/resources/cpp/calculator-signs.cpp) · [Python](../algo-library/src/main/resources/python/calculator-signs.py)
  - 把括号前面的符号向里面分配。栈顶表示当前括号层对内部各项施加的整体符号。每读完一个数，累加器就含有已读项乘上所有外层符号后的代数和。
- 保存括号外部分和　[Java](../algo-library/src/main/resources/lessons/calculator-frames.algo) · [C++](../algo-library/src/main/resources/cpp/calculator-frames.cpp) · [Python](../algo-library/src/main/resources/python/calculator-frames.py)

**CT 125 · 48 次**　[剑指 Offer 09 · LCR 125 · 用两个栈实现队列](https://leetcode.cn/problems/yong-liang-ge-zhan-shi-xian-dui-lie-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#125-用两个栈实现队列)

- **最优解**　双栈惰性倒入　[Java](../algo-library/src/main/resources/lessons/ct125-two-stack-queue.algo) · [C++](../algo-library/src/main/resources/cpp/ct125-two-stack-queue.cpp) · [Python](../algo-library/src/main/resources/python/ct125-two-stack-queue.py)
  - 用两个栈实现队列与用栈实现队列采用相同输入约定。只有出队栈空时才搬运数据。每个元素在两栈之间至多移动一次，因此一系列操作的均摊时间为常数。
- 入队时调整双栈　[Java](../algo-library/src/main/resources/lessons/ct125-queue-costly.algo) · [C++](../algo-library/src/main/resources/cpp/ct125-queue-costly.cpp) · [Python](../algo-library/src/main/resources/python/ct125-queue-costly.py)

**CT 160 · 36 次**　[225 · 用队列实现栈](https://leetcode.cn/problems/implement-stack-using-queues/)　·　简单　·　[题目与示例](QUESTIONS.md#160-用队列实现栈)　·　[代码随想录](https://programmercarl.com/algo/stack-queue/0225-implement-stack-using-queues.html)

- **最优解**　入队时旋转旧元素　[Java](../algo-library/src/main/resources/lessons/queue-as-stack-rotate.algo) · [C++](../algo-library/src/main/resources/cpp/queue-as-stack-rotate.cpp) · [Python](../algo-library/src/main/resources/python/queue-as-stack-rotate.py)
  - 新元素先放到队尾，把之前的全部旧元素依次出队再入队。这样队首始终是栈顶，查看和弹出都只需常量时间。旋转前队列从头到尾已是栈顶到栈底的顺序。
- 出栈时搬移前缀　[Java](../algo-library/src/main/resources/lessons/queue-as-stack-lazy.algo) · [C++](../algo-library/src/main/resources/cpp/queue-as-stack-lazy.cpp) · [Python](../algo-library/src/main/resources/python/queue-as-stack-lazy.py)

**CT 205 · 24 次**　[71 · 简化路径](https://leetcode.cn/problems/simplify-path/)　·　中等　·　[题目与示例](QUESTIONS.md#205-简化路径)

- **最优解**　目录分段与栈　[Java](../algo-library/src/main/resources/lessons/unix-path-stack.algo) · [C++](../algo-library/src/main/resources/cpp/unix-path-stack.cpp) · [Python](../algo-library/src/main/resources/python/unix-path-stack.py)
  - 按斜杠拆分路径，空段和单点直接跳过，遇到两点就弹出最近目录，普通名称压栈。最后以根斜杠为前缀连接。栈内目录按从根到当前路径的顺序排列，处理一个新路径段时只会影响最末一层。
- 字符扫描与写指针回退　[Java](../algo-library/src/main/resources/lessons/unix-path-buffer.algo) · [C++](../algo-library/src/main/resources/cpp/unix-path-buffer.cpp) · [Python](../algo-library/src/main/resources/python/unix-path-buffer.py)

**CT 229 · 21 次**　[1047 · 删除字符串中的所有相邻重复项](https://leetcode.cn/problems/remove-all-adjacent-duplicates-in-string/)　·　简单　·　[题目与示例](QUESTIONS.md#229-删除字符串中的所有相邻重复项)　·　[代码随想录](https://programmercarl.com/algo/stack-queue/1047-remove-all-adjacent-duplicates-in-string.html)

- **最优解**　栈顶匹配立即消除　[Java](../algo-library/src/main/resources/lessons/adjacent-cancel.algo) · [C++](../algo-library/src/main/resources/cpp/adjacent-cancel.cpp) · [Python](../algo-library/src/main/resources/python/adjacent-cancel.py)
  - 顺序读取字符。若当前字符与栈顶相同则弹出栈顶，两者抵消，否则将当前字符压入栈中。处理完整个前缀后，栈内已经没有相邻重复项。
- 逐轮成对消除　[Java](../algo-library/src/main/resources/lessons/adjacent-rounds.algo) · [C++](../algo-library/src/main/resources/cpp/adjacent-rounds.cpp) · [Python](../algo-library/src/main/resources/python/adjacent-rounds.py)

**CT 250 · 18 次**　[622 · 设计循环队列](https://leetcode.cn/problems/design-circular-queue/)　·　中等　·　[题目与示例](QUESTIONS.md#250-设计循环队列)

- **最优解**　首指针和有效元素数　[Java](../algo-library/src/main/resources/lessons/ring-queue-count.algo) · [C++](../algo-library/src/main/resources/cpp/ring-queue-count.cpp) · [Python](../algo-library/src/main/resources/python/ring-queue-count.py)
  - 记录队头位置 head 与现有元素数 size。入队下标为 (head+size) 对容量取余，出队后只需前移队头并减少计数。有效元素在环上从 head 起连续占用 size 个格子，因此队尾和下一个可写位置都由这两个数唯一确定。
- 头尾双指针预留一格　[Java](../algo-library/src/main/resources/lessons/ring-queue-spare.algo) · [C++](../algo-library/src/main/resources/cpp/ring-queue-spare.cpp) · [Python](../algo-library/src/main/resources/python/ring-queue-spare.py)

**CT 268 · 16 次**　[150 · 逆波兰表达式求值](https://leetcode.cn/problems/evaluate-reverse-polish-notation/)　·　中等　·　[题目与示例](QUESTIONS.md#268-逆波兰表达式求值)　·　[代码随想录](https://programmercarl.com/algo/stack-queue/0150-evaluate-reverse-polish-notation.html)

- **最优解**　操作数栈逐项求值　[Java](../algo-library/src/main/resources/lessons/postfix-stack-eval.algo) · [C++](../algo-library/src/main/resources/cpp/postfix-stack-eval.cpp) · [Python](../algo-library/src/main/resources/python/postfix-stack-eval.py)
  - 遇到整数直接压栈。遇到操作符先弹出右操作数、再弹出左操作数，按照原次序运算，把结果重新压回。每读完一个完整的子表达式，栈顶都保存它的值。
- 逆向递归解析表达式树　[Java](../algo-library/src/main/resources/lessons/postfix-reverse-parse.algo) · [C++](../algo-library/src/main/resources/cpp/postfix-reverse-parse.cpp) · [Python](../algo-library/src/main/resources/python/postfix-reverse-parse.py)

**CT 277 · 15 次**　[946 · 验证栈序列](https://leetcode.cn/problems/validate-stack-sequences/)　·　中等　·　[题目与示例](QUESTIONS.md#277-验证栈序列)

- **最优解**　复用已读前缀模拟栈　[Java](../algo-library/src/main/resources/lessons/stack-sequence-inplace.algo) · [C++](../algo-library/src/main/resources/cpp/stack-sequence-inplace.cpp) · [Python](../algo-library/src/main/resources/python/stack-sequence-inplace.py)
  - 让 pushed 的前 size 项充当临时栈。每读一个数就覆盖到栈尾，然后只要栈顶符合下一待弹值，就持续缩短栈长。元素互异，目标下一项一旦出现在栈顶就可以立即弹出。
- 按弹出目标驱动压栈　[Java](../algo-library/src/main/resources/lessons/stack-sequence-read.algo) · [C++](../algo-library/src/main/resources/cpp/stack-sequence-read.cpp) · [Python](../algo-library/src/main/resources/python/stack-sequence-read.py)

**CT 308 · 13 次**　[735 · 行星碰撞](https://leetcode.cn/problems/asteroid-collision/)　·　中等　·　[题目与示例](QUESTIONS.md#308-行星碰撞)

- **最优解**　幸存栈逐次抵消　[Java](../algo-library/src/main/resources/lessons/asteroid-stack.algo) · [C++](../algo-library/src/main/resources/cpp/asteroid-stack.cpp) · [Python](../algo-library/src/main/resources/python/asteroid-stack.py)
  - 从左到右处理，栈里是左侧已经稳定的行星。新来的负数只可能和栈顶的正数碰撞，按大小决定继续碰撞、共同消失还是停止。左边已经稳定时，唯一新增冲突就在序列末端和新行星之间。
- 反复消除相邻碰撞　[Java](../algo-library/src/main/resources/lessons/asteroid-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/asteroid-pairs.cpp) · [Python](../algo-library/src/main/resources/python/asteroid-pairs.py)

**CT 318 · 13 次**　[剑指 Offer 31 · LCR 148 · 栈的压入、弹出序列](https://leetcode.cn/problems/zhan-de-ya-ru-dan-chu-xu-lie-lcof/)　·　中等　·　[题目与示例](QUESTIONS.md#318-栈的压入弹出序列)

- **最优解**　复用已读前缀模拟栈　[Java](../algo-library/src/main/resources/lessons/ct318-stack-sequence-inplace.algo) · [C++](../algo-library/src/main/resources/cpp/ct318-stack-sequence-inplace.cpp) · [Python](../algo-library/src/main/resources/python/ct318-stack-sequence-inplace.py)
  - 按顺序读入待压入的值，栈顶一旦等于当前要求的弹出值就立即弹出。所有元素不同，错过此时再压入新值就无法先弹出这个元素。输入前缀可用作模拟栈。
- 按弹出目标驱动压栈　[Java](../algo-library/src/main/resources/lessons/ct318-stack-sequence-read.algo) · [C++](../algo-library/src/main/resources/cpp/ct318-stack-sequence-read.cpp) · [Python](../algo-library/src/main/resources/python/ct318-stack-sequence-read.py)

**CT 319 · 13 次**　[剑指 Offer 07 · LCR 124 · 重建二叉树](https://leetcode.cn/problems/zhong-jian-er-cha-shu-lcof/)　·　中等　·　[题目与示例](QUESTIONS.md#319-重建二叉树)

- **最优解**　前序入栈与中序出栈　[Java](../algo-library/src/main/resources/lessons/ct319-build-tree-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct319-build-tree-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct319-build-tree-stack.py)
  - 前序决定下一个创建的节点，中序确定何时已走完一棵左子树。用栈记下还没确定右子树的祖先，入栈出栈各一次即可完成重建。
- 前序定根、中序划分　[Java](../algo-library/src/main/resources/lessons/ct319-build-tree.algo) · [C++](../algo-library/src/main/resources/cpp/ct319-build-tree.cpp) · [Python](../algo-library/src/main/resources/python/ct319-build-tree.py)
- 递归线性查根　[Java](../algo-library/src/main/resources/lessons/ct319-build-tree-scan.algo) · [C++](../algo-library/src/main/resources/cpp/ct319-build-tree-scan.cpp) · [Python](../algo-library/src/main/resources/python/ct319-build-tree-scan.py)

**CT 355 · 10 次**　[889 · 根据前序和后序遍历构造二叉树](https://leetcode.cn/problems/construct-binary-tree-from-preorder-and-postorder-traversal/)　·　中等　·　[题目与示例](QUESTIONS.md#355-根据前序和后序遍历构造二叉树)

- **最优解**　前序建点与后序退栈　[Java](../algo-library/src/main/resources/lessons/prepost-stack.algo) · [C++](../algo-library/src/main/resources/cpp/prepost-stack.cpp) · [Python](../algo-library/src/main/resources/python/prepost-stack.py)
  - 按前序创建节点，栈顶代表尚未完成的最近祖先。每接入一个节点后，根据后序开头连续弹出已经处理完的子树。前序在第一次遇到节点时记录它，后序在离开节点时才记录它。
- 后序位置表划分子树　[Java](../algo-library/src/main/resources/lessons/prepost-position.algo) · [C++](../algo-library/src/main/resources/cpp/prepost-position.cpp) · [Python](../algo-library/src/main/resources/python/prepost-position.py)

**CT 375 · 9 次**　[726 · 原子的数量](https://leetcode.cn/problems/number-of-atoms/)　·　困难　·　[题目与示例](QUESTIONS.md#375-原子的数量)

- **最优解**　逆向扫描维护嵌套倍数　[Java](../algo-library/src/main/resources/lessons/atom-suffix-scale.algo) · [C++](../algo-library/src/main/resources/cpp/atom-suffix-scale.cpp) · [Python](../algo-library/src/main/resources/python/atom-suffix-scale.py)
  - 从右向左读，先读出紧随符号或括号的倍数。遇到右括号就记录旧倍率，把当前倍率乘上组倍数；遇到左括号时恢复。每个元素直接乘上所有外层倍数后累加。逆向扫描保证遇到元素时，包含它的所有闭合组都已进入倍率栈，且其他组都已离开。
- 正向分词与区间放大　[Java](../algo-library/src/main/resources/lessons/atom-group-tokens.algo) · [C++](../algo-library/src/main/resources/cpp/atom-group-tokens.cpp) · [Python](../algo-library/src/main/resources/python/atom-group-tokens.py)

**CT 382 · 9 次**　[895 · 最大频率栈](https://leetcode.cn/problems/maximum-frequency-stack/)　·　困难　·　[题目与示例](QUESTIONS.md#382-最大频率栈)

- **最优解**　按频率分层的栈　[Java](../algo-library/src/main/resources/lessons/freq-stack-levels.algo) · [C++](../algo-library/src/main/resources/cpp/freq-stack-levels.cpp) · [Python](../algo-library/src/main/resources/python/freq-stack-levels.py)
  - 记录每个值当前的出现频率。把每次压入事件放到它刚达到的频率层。弹出最高非空层的最后一次事件，更新该值频率并在必要时删掉空层。若一个值当前出现 f 次，它在第一到第 f 层各留下一个尚未撤销的事件。
- 频率与时间双关键字堆　[Java](../algo-library/src/main/resources/lessons/freq-stack-heap.algo) · [C++](../algo-library/src/main/resources/cpp/freq-stack-heap.cpp) · [Python](../algo-library/src/main/resources/python/freq-stack-heap.py)

**CT 405 · 8 次**　[补充题24 · 关联练习 面试题 03.05 · 双栈排序](https://leetcode.cn/problems/sort-of-stacks-lcci/)　·　中等　·　[题目与示例](QUESTIONS.md#405-双栈排序)

- **最优解**　辅助栈有序插入　[Java](../algo-library/src/main/resources/lessons/two-stacks-insertion.algo) · [C++](../algo-library/src/main/resources/cpp/two-stacks-insertion.cpp) · [Python](../algo-library/src/main/resources/python/two-stacks-insertion.py)
  - 依次从原栈取数。辅助栈中比它大的栈顶元素先退回原栈，直到可以把当前值放入合适的位置。所有数进入辅助栈后再统一倒回原栈。辅助栈一直保持从底到顶非递减。
- 逐轮选最大值沉底　[Java](../algo-library/src/main/resources/lessons/two-stacks-selection.algo) · [C++](../algo-library/src/main/resources/cpp/two-stacks-selection.cpp) · [Python](../algo-library/src/main/resources/python/two-stacks-selection.py)

**CT 461 · 5 次**　[1249 · 移除无效的括号](https://leetcode.cn/problems/minimum-remove-to-make-valid-parentheses/)　·　中等　·　[题目与示例](QUESTIONS.md#461-移除无效的括号)

- **最优解**　栈记录未配对的位置　[Java](../algo-library/src/main/resources/lessons/remove-parentheses-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/remove-parentheses-pairs.cpp) · [Python](../algo-library/src/main/resources/python/remove-parentheses-pairs.py)
  - 从左到右遇到左括号就记录位置，遇到右括号就与最近未匹配的左括号配对。找不到左括号的右括号需要删除，最后栈中剩余的左括号也要删除。一个右括号在它之前没有可用左括号时，后面的字符无法弥补这个缺口。
- 正反两次计数过滤　[Java](../algo-library/src/main/resources/lessons/remove-parentheses-sweeps.algo) · [C++](../algo-library/src/main/resources/cpp/remove-parentheses-sweeps.cpp) · [Python](../algo-library/src/main/resources/python/remove-parentheses-sweeps.py)

**CT 476 · 5 次**　[1209 · 删除字符串中的所有相邻重复项 II](https://leetcode.cn/problems/remove-all-adjacent-duplicates-in-string-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#476-删除字符串中的所有相邻重复项-ii)

- **最优解**　字符段与计数栈　[Java](../algo-library/src/main/resources/lessons/erase-groups-stack.algo) · [C++](../algo-library/src/main/resources/cpp/erase-groups-stack.cpp) · [Python](../algo-library/src/main/resources/python/erase-groups-stack.py)
  - 在栈里分开保存每一段的字符和数量。新字符与栈顶相同时增加计数，否则开启新段。计数恰好达到 k 就立刻弹出整段，最后按栈中记录拼回结果。栈在读完每个前缀时都表示其无法继续消去的部分。
- 写指针回退与连续长度　[Java](../algo-library/src/main/resources/lessons/erase-groups-write.algo) · [C++](../algo-library/src/main/resources/cpp/erase-groups-write.cpp) · [Python](../algo-library/src/main/resources/python/erase-groups-write.py)

**CT 515 · 4 次**　[341 · 扁平化嵌套列表迭代器](https://leetcode.cn/problems/flatten-nested-list-iterator/)　·　中等　·　[题目与示例](QUESTIONS.md#515-扁平化嵌套列表迭代器)

- **最优解**　逆序压栈按需展开　[Java](../algo-library/src/main/resources/lessons/ct515-lazy.algo) · [C++](../algo-library/src/main/resources/cpp/ct515-lazy.cpp) · [Python](../algo-library/src/main/resources/python/ct515-lazy.py)
  - 按需展开栈顶列表，保留未读取的整数。对提前停止的请求，可避免遍历未进入的深层子树。若总要遍历到底，可预先展平以换取更稳定的单次查询时间。
- 逐层保存游标并预先展平　[Java](../algo-library/src/main/resources/lessons/ct515-eager.algo) · [C++](../algo-library/src/main/resources/cpp/ct515-eager.cpp) · [Python](../algo-library/src/main/resources/python/ct515-eager.py)

**CT 520 · 4 次**　[1190 · 反转每对括号间的子串](https://leetcode.cn/problems/reverse-substrings-between-each-pair-of-parentheses/)　·　中等　·　[题目与示例](QUESTIONS.md#520-反转每对括号间的子串)

- **最优解**　括号配对后跳转并改变方向　[Java](../algo-library/src/main/resources/lessons/ct520-jump.algo) · [C++](../algo-library/src/main/resources/cpp/ct520-jump.cpp) · [Python](../algo-library/src/main/resources/python/ct520-jump.py)
  - 用栈找出每对括号的两个位置。再次遍历时通过配对位置切换方向，每个字母只需输出一次。即使括号层层嵌套也能保持线性时间。
- 用栈记录起点并原地反转已写内容　[Java](../algo-library/src/main/resources/lessons/ct520-swap.algo) · [C++](../algo-library/src/main/resources/cpp/ct520-swap.cpp) · [Python](../algo-library/src/main/resources/python/ct520-swap.py)

**CT 688 · 2 次**　[1381 · 设计一个支持增量操作的栈](https://leetcode.cn/problems/design-a-stack-with-increment-operation/)　·　中等　·　[题目与示例](QUESTIONS.md#688-设计一个支持增量操作的栈)

- **最优解**　前缀增量延迟下传　[Java](../algo-library/src/main/resources/lessons/ct688-lazy.algo) · [C++](../algo-library/src/main/resources/cpp/ct688-lazy.cpp) · [Python](../algo-library/src/main/resources/python/ct688-lazy.py)
  - 每次加法只影响从栈底开始的一段。在这段的最高位置记下增量，弹出时把它传到下一层，三类操作都能常数时间完成。
- 逐项更新栈底元素　[Java](../algo-library/src/main/resources/lessons/ct688-direct.algo) · [C++](../algo-library/src/main/resources/cpp/ct688-direct.cpp) · [Python](../algo-library/src/main/resources/python/ct688-direct.py)

**CT 724 · 2 次**　[388 · 文件的最长绝对路径](https://leetcode.cn/problems/longest-absolute-file-path/)　·　中等　·　[题目与示例](QUESTIONS.md#724-文件的最长绝对路径)

- **最优解**　按深度保存路径前缀长度　[Java](../algo-library/src/main/resources/lessons/ct724-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct724-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct724-prefix.py)
  - 按先后顺序读取目录时，当前项的父目录就是最近一个深度小一的目录。按深度保存含分隔符的路径长度，新项只需要读取一项并加上自身长度。
- 路径栈回退至父目录　[Java](../algo-library/src/main/resources/lessons/ct724-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct724-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct724-stack.py)

**CT 755 · 2 次**　[430 · 扁平化多级双向链表](https://leetcode.cn/problems/flatten-a-multilevel-doubly-linked-list/)　·　中等　·　[题目与示例](QUESTIONS.md#755-扁平化多级双向链表)

- **最优解**　栈保存待接回的后继　[Java](../algo-library/src/main/resources/lessons/ct755-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct755-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct755-stack.py)
  - 遇到子链就优先沿它走，同时把原来的后继压到栈里。子链结束时弹出最近挂起的后继继续，依次修复前驱和后继，不再需要回头扫描。
- 原地拼接子链尾部　[Java](../algo-library/src/main/resources/lessons/ct755-splice.algo) · [C++](../algo-library/src/main/resources/cpp/ct755-splice.cpp) · [Python](../algo-library/src/main/resources/python/ct755-splice.py)

**CT 825 · 2 次**　[770 · 基本计算器 IV](https://leetcode.cn/problems/basic-calculator-iv/)　·　困难　·　[题目与示例](QUESTIONS.md#825-基本计算器-iv)

- **最优解**　后缀表达式与有序系数表　[Java](../algo-library/src/main/resources/lessons/ct825-postfix.algo) · [C++](../algo-library/src/main/resources/cpp/ct825-postfix.cpp) · [Python](../algo-library/src/main/resources/python/ct825-postfix.py)
  - 先用运算符栈把表达式整理成后缀顺序，再对多项式做栈运算。每次合并都把变量排序后登记系数，可尽早压缩同类项，并自然处理括号和乘法优先级。
- 区间分解与逐项展开　[Java](../algo-library/src/main/resources/lessons/ct825-split.algo) · [C++](../algo-library/src/main/resources/cpp/ct825-split.cpp) · [Python](../algo-library/src/main/resources/python/ct825-split.py)

**CT 852 · 1 次**　[面试题 03.04 · 化栈为队](https://leetcode.cn/problems/implement-queue-using-stacks-lcci/)　·　简单　·　[题目与示例](QUESTIONS.md#852-化栈为队)

- **最优解**　双栈惰性倒入　[Java](../algo-library/src/main/resources/lessons/ct852-two-stack-queue.algo) · [C++](../algo-library/src/main/resources/cpp/ct852-two-stack-queue.cpp) · [Python](../algo-library/src/main/resources/python/ct852-two-stack-queue.py)
  - 一个栈接收新元素，另一个只在空时从前者倒入。每个元素最多转移一次，使用基本栈操作即可做到均摊常数时间。
- 入队时调整双栈　[Java](../algo-library/src/main/resources/lessons/ct852-queue-costly.algo) · [C++](../algo-library/src/main/resources/cpp/ct852-queue-costly.cpp) · [Python](../algo-library/src/main/resources/python/ct852-queue-costly.py)

**CT 855 · 1 次**　[1544 · 整理字符串](https://leetcode.cn/problems/make-the-string-great/)　·　简单　·　[题目与示例](QUESTIONS.md#855-整理字符串)

- **最优解**　栈顶抵消　[Java](../algo-library/src/main/resources/lessons/ct855-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct855-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct855-stack.py)
  - 只要已处理前缀没有冲突，新字符就只可能与栈顶构成抵消对。每个字符至多压入和弹出一次，可以在线性时间内得到结果。
- 删除后回看左邻　[Java](../algo-library/src/main/resources/lessons/ct855-erase.algo) · [C++](../algo-library/src/main/resources/cpp/ct855-erase.cpp) · [Python](../algo-library/src/main/resources/python/ct855-erase.py)

**CT 1015 · 1 次**　[面试题 03.02 · 栈的最小值](https://leetcode.cn/problems/min-stack-lcci/)　·　简单　·　[题目与示例](QUESTIONS.md#1015-栈的最小值)

- **最优解**　单栈存相对最小值的差　[Java](../algo-library/src/main/resources/lessons/ct1015-min-stack-delta.algo) · [C++](../algo-library/src/main/resources/cpp/ct1015-min-stack-delta.cpp) · [Python](../algo-library/src/main/resources/python/ct1015-min-stack-delta.py)
  - 在栈内保存当前元素与旧最小值之差。差为负时能从新最小值还原旧值，每次操作都是常数时间，使用长整数避免极值相减溢出。
- 同步最小值栈　[Java](../algo-library/src/main/resources/lessons/ct1015-min-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct1015-min-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct1015-min-stack.py)
- 每项保存同步最小值　[Java](../algo-library/src/main/resources/lessons/ct1015-min-stack-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/ct1015-min-stack-pairs.cpp) · [Python](../algo-library/src/main/resources/python/ct1015-min-stack-pairs.py)

**CT 1017 · 1 次**　[385 · 迷你语法分析器](https://leetcode.cn/problems/mini-parser/)　·　中等　·　[题目与示例](QUESTIONS.md#1017-迷你语法分析器)

- **最优解**　显式栈逐层封装　[Java](../algo-library/src/main/resources/lessons/ct1017-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct1017-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct1017-stack.py)
  - 左括号开始新列表，右括号让最近的列表完工，栈正好保存这些等待闭合的层级。使用显式栈还能避免解析时递归过深。
- 递归下降与共享游标　[Java](../algo-library/src/main/resources/lessons/ct1017-recursive.algo) · [C++](../algo-library/src/main/resources/cpp/ct1017-recursive.cpp) · [Python](../algo-library/src/main/resources/python/ct1017-recursive.py)

**CT 1064 · 1 次**　[面试题 03.05 · 栈排序](https://leetcode.cn/problems/sort-of-stacks-lcci/)　·　中等　·　[题目与示例](QUESTIONS.md#1064-栈排序)

- **最优解**　插入时完整恢复主栈　[Java](../algo-library/src/main/resources/lessons/ct1064-restore.algo) · [C++](../algo-library/src/main/resources/cpp/ct1064-restore.cpp) · [Python](../algo-library/src/main/resources/python/ct1064-restore.py)
  - 每次插入前将比新值小的元素暂存到唯一的辅助栈，放入新值后倒回。主栈始终栈顶最小，查询和删除都只需常数时间。
- 保留有序分界并延迟归并　[Java](../algo-library/src/main/resources/lessons/ct1064-lazy.algo) · [C++](../algo-library/src/main/resources/cpp/ct1064-lazy.cpp) · [Python](../algo-library/src/main/resources/python/ct1064-lazy.py)

**CT 1078 · 1 次**　[剑指 Offer 30 · LCR 147 · 包含min函数的栈](https://leetcode.cn/problems/bao-han-minhan-shu-de-zhan-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#1078-包含min函数的栈)

- **最优解**　单栈存相对最小值的差　[Java](../algo-library/src/main/resources/lessons/ct1078-min-stack-delta.algo) · [C++](../algo-library/src/main/resources/cpp/ct1078-min-stack-delta.cpp) · [Python](../algo-library/src/main/resources/python/ct1078-min-stack-delta.py)
  - 保存每项入栈时相对最小值的差。负差表明最小值曾改变，弹栈时可以直接恢复，min 与 top 都只需常数时间。计算差值需使用宽整数。
- 同步最小值栈　[Java](../algo-library/src/main/resources/lessons/ct1078-min-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct1078-min-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct1078-min-stack.py)
- 每项保存同步最小值　[Java](../algo-library/src/main/resources/lessons/ct1078-min-stack-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/ct1078-min-stack-pairs.cpp) · [Python](../algo-library/src/main/resources/python/ct1078-min-stack-pairs.py)

**CT 1097 · 1 次**　[1003 · 检查替换后的词是否有效](https://leetcode.cn/problems/check-if-word-is-valid-after-substitutions/)　·　中等　·　[题目与示例](QUESTIONS.md#1097-检查替换后的词是否有效)

- **最优解**　读到末字母立即归约　[Java](../algo-library/src/main/resources/lessons/ct1097-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct1097-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct1097-stack.py)
  - 把插入过程倒过来看，每遇到一个 c 就必须在当前未消去的末尾找到 a 和 b。用栈记录仍需配对的字符，可以一次扫描完成。
- 逐轮删除完整片段　[Java](../algo-library/src/main/resources/lessons/ct1097-round.algo) · [C++](../algo-library/src/main/resources/cpp/ct1097-round.cpp) · [Python](../algo-library/src/main/resources/python/ct1097-round.py)

**CT 1119 · 1 次**　[950 · 按递增顺序显示卡牌](https://leetcode.cn/problems/reveal-cards-in-increasing-order/)　·　中等　·　[题目与示例](QUESTIONS.md#1119-按递增顺序显示卡牌)

- **最优解**　模拟空位翻牌　[Java](../algo-library/src/main/resources/lessons/ct1119-slots.algo) · [C++](../algo-library/src/main/resources/cpp/ct1119-slots.cpp) · [Python](../algo-library/src/main/resources/python/ct1119-slots.py)
  - 翻牌和移底只改变位置顺序，与牌面值无关。用下标队列模拟每轮将被翻开的位置，依次填入排好序的牌即可。
- 逆序撤销翻牌　[Java](../algo-library/src/main/resources/lessons/ct1119-undo.algo) · [C++](../algo-library/src/main/resources/cpp/ct1119-undo.cpp) · [Python](../algo-library/src/main/resources/python/ct1119-undo.py)

**CT 1129 · 1 次**　[面试题 03.03 · 堆盘子](https://leetcode.cn/problems/stack-of-plates-lcci/)　·　中等　·　[题目与示例](QUESTIONS.md#1129-堆盘子)

- **最优解**　每堆独立存储　[Java](../algo-library/src/main/resources/lessons/ct1129-stacks.algo) · [C++](../algo-library/src/main/resources/cpp/ct1129-stacks.cpp) · [Python](../algo-library/src/main/resources/python/ct1129-stacks.py)
  - 每一堆使用一个独立的栈。压入仅检查末堆，弹出指定堆时只在堆变空时删除它，不需要搬动其他盘子。
- 连续存储与分段边界　[Java](../algo-library/src/main/resources/lessons/ct1129-flat.algo) · [C++](../algo-library/src/main/resources/cpp/ct1129-flat.cpp) · [Python](../algo-library/src/main/resources/python/ct1129-flat.py)

**CT 1154 · 1 次**　[919 · 完全二叉树插入器](https://leetcode.cn/problems/complete-binary-tree-inserter/)　·　中等　·　[题目与示例](QUESTIONS.md#1154-完全二叉树插入器)

- **最优解**　维护缺少孩子的候选队列　[Java](../algo-library/src/main/resources/lessons/ct1154-queue.algo) · [C++](../algo-library/src/main/resources/cpp/ct1154-queue.cpp) · [Python](../algo-library/src/main/resources/python/ct1154-queue.py)
  - 初始按层收集还缺孩子的节点，队首始终是下一个新节点的父亲。每次只需新增一个候选且最多移除一个，插入可以均摊常数时间完成。
- 按层序编号的路径位定位　[Java](../algo-library/src/main/resources/lessons/ct1154-bits.algo) · [C++](../algo-library/src/main/resources/cpp/ct1154-bits.cpp) · [Python](../algo-library/src/main/resources/python/ct1154-bits.py)

**CT 1159 · 1 次**　[636 · 函数的独占时间](https://leetcode.cn/problems/exclusive-time-of-functions/)　·　中等　·　[题目与示例](QUESTIONS.md#1159-函数的独占时间)

- **最优解**　按栈顶划分时间片　[Java](../algo-library/src/main/resources/lessons/ct1159-slice.algo) · [C++](../algo-library/src/main/resources/cpp/ct1159-slice.cpp) · [Python](../algo-library/src/main/resources/python/ct1159-slice.py)
  - 单线程同一时刻只有栈顶函数在运行。用相邻事件分割时间轴，把经过的时间记到当时的栈顶，就可以直接累计各个函数的独占时间。
- 整段时长扣除子调用　[Java](../algo-library/src/main/resources/lessons/ct1159-frames.algo) · [C++](../algo-library/src/main/resources/cpp/ct1159-frames.cpp) · [Python](../algo-library/src/main/resources/python/ct1159-frames.py)

## 位运算

[返回分类索引](#分类索引)

**CT 119 · 53 次**　[136 · 只出现一次的数字](https://leetcode.cn/problems/single-number/)　·　简单　·　[题目与示例](QUESTIONS.md#119-只出现一次的数字)　·　[代码随想录](https://programmercarl.com/hot100/0136.single-number.html)

- **最优解**　异或抵消成对数字　[Java](../algo-library/src/main/resources/lessons/single-number.algo) · [C++](../algo-library/src/main/resources/cpp/single-number.cpp) · [Python](../algo-library/src/main/resources/python/single-number.py)
  - 异或满足交换律和结合律。相等的项成对抵消，固定字长下只要一个累加器。
- 集合记录未配对的数　[Java](../algo-library/src/main/resources/lessons/single-number-set.algo) · [C++](../algo-library/src/main/resources/cpp/single-number-set.cpp) · [Python](../algo-library/src/main/resources/python/single-number-set.py)

**CT 234 · 20 次**　[260 · 只出现一次的数字 III](https://leetcode.cn/problems/single-number-iii/)　·　中等　·　[题目与示例](QUESTIONS.md#234-只出现一次的数字-iii)

- **最优解**　异或最低差异位分组　[Java](../algo-library/src/main/resources/lessons/two-single-xor.algo) · [C++](../algo-library/src/main/resources/cpp/two-single-xor.cpp) · [Python](../algo-library/src/main/resources/python/two-single-xor.py)
  - 对所有数异或得到两个单次值的异或结果。取其中最低的置位，按该位是否为一分成两组，每组独立做异或。成对出现的数在同组内互相抵消。
- 频次表筛选单次值　[Java](../algo-library/src/main/resources/lessons/two-single-count.algo) · [C++](../algo-library/src/main/resources/cpp/two-single-count.cpp) · [Python](../algo-library/src/main/resources/python/two-single-count.py)

**CT 235 · 20 次**　[191 · 位1的个数](https://leetcode.cn/problems/number-of-1-bits/)　·　简单　·　[题目与示例](QUESTIONS.md#235-位1的个数)

- **最优解**　每轮清除最低置位　[Java](../algo-library/src/main/resources/lessons/hamming-clear.algo) · [C++](../algo-library/src/main/resources/cpp/hamming-clear.cpp) · [Python](../algo-library/src/main/resources/python/hamming-clear.py)
  - 每轮执行 n 与 n−1 的按位与。这个操作正好清掉最低的一个 1，直到没有剩余置位。减一会把最低的 1 变零、把它右侧的零变一，更高位不变。
- 逐位掩码检测　[Java](../algo-library/src/main/resources/lessons/hamming-mask.algo) · [C++](../algo-library/src/main/resources/cpp/hamming-mask.cpp) · [Python](../algo-library/src/main/resources/python/hamming-mask.py)

**CT 247 · 18 次**　[补充题22 · 关联练习 468 · IP地址与整数的转换](https://leetcode.cn/problems/validate-ip-address/)　·　中等　·　[题目与示例](QUESTIONS.md#247-ip地址与整数的转换)

- **最优解**　移位与字节掩码　[Java](../algo-library/src/main/resources/lessons/ip-byte-shifts.algo) · [C++](../algo-library/src/main/resources/cpp/ip-byte-shifts.cpp) · [Python](../algo-library/src/main/resources/python/ip-byte-shifts.py)
  - 将四段从左到右依次读入，每次左移八位后合入下一段。反向转换按 24、16、8、0 位移取出各段并与 255 相与。每次移位会为下一字节空出八个零位，已有部分不会重叠。
- 按二百五十六进制转换　[Java](../algo-library/src/main/resources/lessons/ip-radix-256.algo) · [C++](../algo-library/src/main/resources/cpp/ip-radix-256.cpp) · [Python](../algo-library/src/main/resources/python/ip-radix-256.py)

**CT 272 · 16 次**　[268 · 缺失数字](https://leetcode.cn/problems/missing-number/)　·　简单　·　[题目与示例](QUESTIONS.md#272-缺失数字)

- **最优解**　完整区间与数组异或　[Java](../algo-library/src/main/resources/lessons/missing-number-xor.algo) · [C++](../algo-library/src/main/resources/cpp/missing-number-xor.cpp) · [Python](../algo-library/src/main/resources/python/missing-number-xor.py)
  - 先把数组长度 n 放入累加器，再把每个下标和对应数值都异或进去。存在的数字会成对抵消，仅剩缺失的一项。下标加上初始值 n 恰好覆盖 0 至 n。
- 等差数列总和减实际和　[Java](../algo-library/src/main/resources/lessons/missing-number-sum.algo) · [C++](../algo-library/src/main/resources/cpp/missing-number-sum.cpp) · [Python](../algo-library/src/main/resources/python/missing-number-sum.py)

**CT 304 · 13 次**　[29 · 两数相除](https://leetcode.cn/problems/divide-two-integers/)　·　中等　·　[题目与示例](QUESTIONS.md#304-两数相除)

- **最优解**　从最高位试商　[Java](../algo-library/src/main/resources/lessons/divide-binary.algo) · [C++](../algo-library/src/main/resources/cpp/divide-binary.cpp) · [Python](../algo-library/src/main/resources/python/divide-binary.py)
  - 把除数左移不同位数，从最大的权值起试减。某一份能从剩余值中扣除，就把商的对应位设为一。试过第 i 位以后剩余量小于除数的 2ⁱ 倍。
- 倍增加法逐块扣除　[Java](../algo-library/src/main/resources/lessons/divide-double.algo) · [C++](../algo-library/src/main/resources/cpp/divide-double.cpp) · [Python](../algo-library/src/main/resources/python/divide-double.py)

**CT 326 · 12 次**　[137 · 只出现一次的数字 II](https://leetcode.cn/problems/single-number-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#326-只出现一次的数字-ii)

- **最优解**　并行维护模三状态　[Java](../algo-library/src/main/resources/lessons/singleton-fsm.algo) · [C++](../algo-library/src/main/resources/cpp/singleton-fsm.cpp) · [Python](../algo-library/src/main/resources/python/singleton-fsm.py)
  - 用两个位掩码分别表示各位累计出现一次和两次的状态。对新数先更新一次状态，再用新的状态更新两次状态。任意位在读入一个一时都会经历零、一次、两次、零的循环。
- 逐位统计对三取余　[Java](../algo-library/src/main/resources/lessons/singleton-bitcount.algo) · [C++](../algo-library/src/main/resources/cpp/singleton-bitcount.cpp) · [Python](../algo-library/src/main/resources/python/singleton-bitcount.py)

**CT 348 · 11 次**　[36 · 有效的数独](https://leetcode.cn/problems/valid-sudoku/)　·　中等　·　[题目与示例](QUESTIONS.md#348-有效的数独)

- **最优解**　行列宫位掩码　[Java](../algo-library/src/main/resources/lessons/valid-board-mask.algo) · [C++](../algo-library/src/main/resources/cpp/valid-board-mask.cpp) · [Python](../algo-library/src/main/resources/python/valid-board-mask.py)
  - 行、列和宫分别用一个九位整数记录已有数字。每读入一个数字，就检查三个掩码的对应位是否已经置一。每张掩码恰好表示所负责区域内已扫到的数字集合。
- 逐组独立检查二十七个区域　[Java](../algo-library/src/main/resources/lessons/valid-board-regions.algo) · [C++](../algo-library/src/main/resources/cpp/valid-board-regions.cpp) · [Python](../algo-library/src/main/resources/python/valid-board-regions.py)

**CT 372 · 10 次**　[405 · 数字转换为十六进制数](https://leetcode.cn/problems/convert-a-number-to-hexadecimal/)　·　简单　·　[题目与示例](QUESTIONS.md#372-数字转换为十六进制数)

- **最优解**　从高位提取四位组　[Java](../algo-library/src/main/resources/lessons/hex-nibbles.algo) · [C++](../algo-library/src/main/resources/cpp/hex-nibbles.cpp) · [Python](../algo-library/src/main/resources/python/hex-nibbles.py)
  - 从最高的四位组开始，把这一组右移到最低位，再与 15 做按位与。第一个非零组出现后按顺序把各组映射到十六进制字符。每个十六进制位对应四个二进制位。
- 转无符号值后反复除十六　[Java](../algo-library/src/main/resources/lessons/hex-division.algo) · [C++](../algo-library/src/main/resources/cpp/hex-division.cpp) · [Python](../algo-library/src/main/resources/python/hex-division.py)

**CT 376 · 9 次**　[231 · 2的幂](https://leetcode.cn/problems/power-of-two/)　·　简单　·　[题目与示例](QUESTIONS.md#376-2的幂)

- **最优解**　消去最低的一位一　[Java](../algo-library/src/main/resources/lessons/power-two-low-bit.algo) · [C++](../algo-library/src/main/resources/cpp/power-two-low-bit.cpp) · [Python](../algo-library/src/main/resources/python/power-two-low-bit.py)
  - 先排除非正数，再计算 n 与 n−1 的按位与。如果结果恰好为零，原二进制表示就只含一个一。正数减一会把末尾第一个一变零，把它后面的零变一，其余高位保持不变。
- 反复除去因子二　[Java](../algo-library/src/main/resources/lessons/power-two-divide.algo) · [C++](../algo-library/src/main/resources/cpp/power-two-divide.cpp) · [Python](../algo-library/src/main/resources/python/power-two-divide.py)

**CT 388 · 9 次**　[剑指 Offer 65 · LCR 190 · 不用加减乘除做加法](https://leetcode.cn/problems/bu-yong-jia-jian-cheng-chu-zuo-jia-fa-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#388-不用加减乘除做加法)

- **最优解**　并行前缀进位　[Java](../algo-library/src/main/resources/lessons/add-bits-lookahead.algo) · [C++](../algo-library/src/main/resources/cpp/add-bits-lookahead.cpp) · [Python](../algo-library/src/main/resources/python/add-bits-lookahead.py)
  - 用异或标明可以传播进位的位置，用按位与标明自身就会产生进位的位置。依次合并长度为 1、2、4、8、16 的相邻区块，确定所有位置的进位后再与原始异或结果合并。一段位区间向外产生进位，可能由高半段直接产生，也可能由低半段产生并穿透整个高半段。
- 异或求和与逐轮进位　[Java](../algo-library/src/main/resources/lessons/add-bits-carry.algo) · [C++](../algo-library/src/main/resources/cpp/add-bits-carry.cpp) · [Python](../algo-library/src/main/resources/python/add-bits-carry.py)

**CT 417 · 7 次**　[421 · 数组中两个数的最大异或值](https://leetcode.cn/problems/maximum-xor-of-two-numbers-in-an-array/)　·　中等　·　[题目与示例](QUESTIONS.md#417-数组中两个数的最大异或值)

- **最优解**　高位贪心与前缀集合　[Java](../algo-library/src/main/resources/lessons/max-xor-prefixes.algo) · [C++](../algo-library/src/main/resources/cpp/max-xor-prefixes.cpp) · [Python](../algo-library/src/main/resources/python/max-xor-prefixes.py)
  - 从最高有效位向右逐次扩展已经确定的最大异或前缀。每轮都先尝试把新位设成一，用前缀集合检查是否存在两数的高位异或恰好为候选。更高位的一必然胜过低位的任意组合。
- 二进制字典树逐位择路　[Java](../algo-library/src/main/resources/lessons/max-xor-trie.algo) · [C++](../algo-library/src/main/resources/cpp/max-xor-trie.cpp) · [Python](../algo-library/src/main/resources/python/max-xor-trie.py)
- 直接枚举整数对　[Java](../algo-library/src/main/resources/lessons/max-xor-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/max-xor-pairs.cpp) · [Python](../algo-library/src/main/resources/python/max-xor-pairs.py)

**CT 438 · 6 次**　[89 · 格雷编码](https://leetcode.cn/problems/gray-code/)　·　中等　·　[题目与示例](QUESTIONS.md#438-格雷编码)

- **最优解**　序号与右移值异或　[Java](../algo-library/src/main/resources/lessons/gray-code-xor.algo) · [C++](../algo-library/src/main/resources/cpp/gray-code-xor.cpp) · [Python](../algo-library/src/main/resources/python/gray-code-xor.py)
  - 按顺序枚举所有 n 位整数，将每个整数与它右移一位得到的数按位异或，就得到对应的格雷码。相邻序号做普通加一时，最低位开始的一段连续位会同时翻转。
- 反向镜像增加最高位　[Java](../algo-library/src/main/resources/lessons/gray-code-reflect.algo) · [C++](../algo-library/src/main/resources/cpp/gray-code-reflect.cpp) · [Python](../algo-library/src/main/resources/python/gray-code-reflect.py)

**CT 473 · 5 次**　[52 · N皇后 II](https://leetcode.cn/problems/n-queens-ii/)　·　困难　·　[题目与示例](QUESTIONS.md#473-n皇后-ii)　·　[代码随想录](https://programmercarl.com/algo/other/0052-n-queens-ii.html)

- **最优解**　首行镜像剪枝与位掩码　[Java](../algo-library/src/main/resources/lessons/queen-count-halves.algo) · [C++](../algo-library/src/main/resources/cpp/queen-count-halves.cpp) · [Python](../algo-library/src/main/resources/python/queen-count-halves.py)
  - 列占用和两条方向的斜线分别用二进制位表示，逐行枚举可放置的位置。第一行只尝试左半边的列，利用左右镜像把这些方案数翻倍。若 n 为奇数再单独计算中间列。水平反射把首行左侧和右侧的布局一一对应，且不会引入攻击关系。
- 逐行回溯统计完整布局　[Java](../algo-library/src/main/resources/lessons/queen-count-arrays.algo) · [C++](../algo-library/src/main/resources/cpp/queen-count-arrays.cpp) · [Python](../algo-library/src/main/resources/python/queen-count-arrays.py)

**CT 491 · 5 次**　[393 · UTF-8 编码验证](https://leetcode.cn/problems/utf-8-validation/)　·　中等　·　[题目与示例](QUESTIONS.md#491-utf-8-编码验证)

- **最优解**　待接收字节计数　[Java](../algo-library/src/main/resources/lessons/utf8-needed.algo) · [C++](../algo-library/src/main/resources/cpp/utf8-needed.cpp) · [Python](../algo-library/src/main/resources/python/utf8-needed.py)
  - 维护当前字符还缺多少个以 10 开头的字节。当缺口为零时根据首字节的高位确定新长度，否则只接受正确的后续字节并把缺口减一。计数为零表示已读部分恰好完整。
- 数前导一并整组核对　[Java](../algo-library/src/main/resources/lessons/utf8-leading-ones.algo) · [C++](../algo-library/src/main/resources/cpp/utf8-leading-ones.cpp) · [Python](../algo-library/src/main/resources/python/utf8-leading-ones.py)

**CT 496 · 5 次**　[剑指 Offer 15 · LCR 133 · 二进制中1的个数](https://leetcode.cn/problems/er-jin-zhi-zhong-1de-ge-shu-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#496-二进制中1的个数)

- **最优解**　每轮清除最低置位　[Java](../algo-library/src/main/resources/lessons/ct496-hamming-clear.algo) · [C++](../algo-library/src/main/resources/cpp/ct496-hamming-clear.cpp) · [Python](../algo-library/src/main/resources/python/ct496-hamming-clear.py)
  - 二进制中1的个数沿用「位1的个数」的输入约定。每轮执行 n 与 n−1 的按位与。这个操作正好清掉最低的一个 1，直到没有剩余置位。减一会把最低的 1 变零、把它右侧的零变一，更高位不变。
- 逐位掩码检测　[Java](../algo-library/src/main/resources/lessons/ct496-hamming-mask.algo) · [C++](../algo-library/src/main/resources/cpp/ct496-hamming-mask.cpp) · [Python](../algo-library/src/main/resources/python/ct496-hamming-mask.py)

**CT 571 · 3 次**　[面试题 17.19 · 消失的两个数字](https://leetcode.cn/problems/missing-two-lcci/)　·　困难　·　[题目与示例](QUESTIONS.md#571-消失的两个数字)

- **最优解**　按最低不同位分组异或　[Java](../algo-library/src/main/resources/lessons/ct571-xor.algo) · [C++](../algo-library/src/main/resources/cpp/ct571-xor.cpp) · [Python](../algo-library/src/main/resources/python/ct571-xor.py)
  - 将完整编号区间和数组一起异或，两个缺失值的异或结果一定非零。任选一个不同位将所有值分成两组，组内抵消后就能分别取得两个缺失值，额外空间固定。
- 求和后按平均值分组　[Java](../algo-library/src/main/resources/lessons/ct571-sum.algo) · [C++](../algo-library/src/main/resources/cpp/ct571-sum.cpp) · [Python](../algo-library/src/main/resources/python/ct571-sum.py)

**CT 596 · 3 次**　[318 · 最大单词长度乘积](https://leetcode.cn/problems/maximum-product-of-word-lengths/)　·　中等　·　[题目与示例](QUESTIONS.md#596-最大单词长度乘积)

- **最优解**　用字母集合比较单词对　[Java](../algo-library/src/main/resources/lessons/ct596-masks.algo) · [C++](../algo-library/src/main/resources/cpp/ct596-masks.cpp) · [Python](../algo-library/src/main/resources/python/ct596-masks.py)
  - 只需判断是否有公共字母，单词内每个字母出现几次不影响冲突。把每个单词压缩成一个 26 位整数后，任意一对单词只需一次按位与就能检验。
- 按字母索引排除冲突单词　[Java](../algo-library/src/main/resources/lessons/ct596-index.algo) · [C++](../algo-library/src/main/resources/cpp/ct596-index.cpp) · [Python](../algo-library/src/main/resources/python/ct596-index.py)

**CT 649 · 3 次**　[剑指 Offer 56 - II · LCR 178 · 数组中数字出现的次数 II](https://leetcode.cn/problems/shu-zu-zhong-shu-zi-chu-xian-de-ci-shu-ii-lcof/)　·　中等　·　[题目与示例](QUESTIONS.md#649-数组中数字出现的次数-ii)

- **最优解**　并行维护模三状态　[Java](../algo-library/src/main/resources/lessons/ct649-singleton-fsm.algo) · [C++](../algo-library/src/main/resources/cpp/ct649-singleton-fsm.cpp) · [Python](../algo-library/src/main/resources/python/ct649-singleton-fsm.py)
  - 每一位的出现次数只需保留除以三的余数。用两个整数并行表示所有位的三种状态，每个数字只需固定次数的位运算。
- 逐位统计对三取余　[Java](../algo-library/src/main/resources/lessons/ct649-singleton-bitcount.algo) · [C++](../algo-library/src/main/resources/cpp/ct649-singleton-bitcount.cpp) · [Python](../algo-library/src/main/resources/python/ct649-singleton-bitcount.py)

**CT 663 · 3 次**　[190 · 颠倒二进制位](https://leetcode.cn/problems/reverse-bits/)　·　简单　·　[题目与示例](QUESTIONS.md#663-颠倒二进制位)

- **最优解**　位组对换　[Java](../algo-library/src/main/resources/lessons/ct663-groups.algo) · [C++](../algo-library/src/main/resources/cpp/ct663-groups.cpp) · [Python](../algo-library/src/main/resources/python/ct663-groups.py)
  - 按一位、两位、四位、八位和十六位分组交换，每一轮同时处理多个位置。固定五轮就能完成全部三十二位的反转。
- 逐位取出　[Java](../algo-library/src/main/resources/lessons/ct663-shift.algo) · [C++](../algo-library/src/main/resources/cpp/ct663-shift.cpp) · [Python](../algo-library/src/main/resources/python/ct663-shift.py)

**CT 701 · 2 次**　[面试题 16.01 · 交换数字](https://leetcode.cn/problems/swap-numbers-lcci/)　·　中等　·　[题目与示例](QUESTIONS.md#701-交换数字)

- **最优解**　连续异或消去原值　[Java](../algo-library/src/main/resources/lessons/ct701-xor.algo) · [C++](../algo-library/src/main/resources/cpp/ct701-xor.cpp) · [Python](../algo-library/src/main/resources/python/ct701-xor.py)
  - 异或同一数两次会还原原值。先把两数的异或写回第一项，再依次消去第二项和第一项，就能在不引入临时存储的情况下交换。
- 按符号选择和或差　[Java](../algo-library/src/main/resources/lessons/ct701-sum.algo) · [C++](../algo-library/src/main/resources/cpp/ct701-sum.cpp) · [Python](../algo-library/src/main/resources/python/ct701-sum.py)

**CT 714 · 2 次**　[477 · 汉明距离总和](https://leetcode.cn/problems/total-hamming-distance/)　·　中等　·　[题目与示例](QUESTIONS.md#714-汉明距离总和)

- **最优解**　按二进制位统计不同值对　[Java](../algo-library/src/main/resources/lessons/ct714-columns.algo) · [C++](../algo-library/src/main/resources/cpp/ct714-columns.cpp) · [Python](../algo-library/src/main/resources/python/ct714-columns.py)
  - 把每一对数字之间的差异拆到各个二进制位。某一位为一的项数与该位为零的项数相乘，恰好是这一位产生的不同下标对数量。
- 逐对异或统计置位数　[Java](../algo-library/src/main/resources/lessons/ct714-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/ct714-pairs.cpp) · [Python](../algo-library/src/main/resources/python/ct714-pairs.py)

**CT 746 · 2 次**　[751 · IP 到 CIDR](https://leetcode.cn/problems/ip-to-cidr/)　·　简单　·　[题目与示例](QUESTIONS.md#746-ip-到-cidr)

- **最优解**　对齐贪心扩块　[Java](../algo-library/src/main/resources/lessons/ct746-align.algo) · [C++](../algo-library/src/main/resources/cpp/ct746-align.cpp) · [Python](../algo-library/src/main/resources/python/ct746-align.py)
  - 一个地址块的大小既不能超过当前位置的二进制对齐能力，也不能超过剩余地址数。每次选择满足两项限制的最大块，就能得到最少的前缀列表。
- 二叉前缀区间细分　[Java](../algo-library/src/main/resources/lessons/ct746-split.algo) · [C++](../algo-library/src/main/resources/cpp/ct746-split.cpp) · [Python](../algo-library/src/main/resources/python/ct746-split.py)

**CT 747 · 2 次**　[461 · 汉明距离](https://leetcode.cn/problems/hamming-distance/)　·　简单　·　[题目与示例](QUESTIONS.md#747-汉明距离)

- **最优解**　异或后逐个清除置位　[Java](../algo-library/src/main/resources/lessons/ct747-clear.algo) · [C++](../algo-library/src/main/resources/cpp/ct747-clear.cpp) · [Python](../algo-library/src/main/resources/python/ct747-clear.py)
  - 按位异或恰好在两个输入取值不同的位置留下一个一。每轮用异或结果与它减一后的值按位与，就能直接去掉一个差异位。
- 逐位对照最低位　[Java](../algo-library/src/main/resources/lessons/ct747-scan.algo) · [C++](../algo-library/src/main/resources/cpp/ct747-scan.cpp) · [Python](../algo-library/src/main/resources/python/ct747-scan.py)

**CT 759 · 2 次**　[面试题 01.01 · 判定字符是否唯一](https://leetcode.cn/problems/is-unique-lcci/)　·　简单　·　[题目与示例](QUESTIONS.md#759-判定字符是否唯一)

- **最优解**　整数位标记已见字母　[Java](../algo-library/src/main/resources/lessons/ct759-bits.algo) · [C++](../algo-library/src/main/resources/cpp/ct759-bits.cpp) · [Python](../algo-library/src/main/resources/python/ct759-bits.py)
  - 小写字母只有二十六种，可以用一个整数保存全部出现情况。每读一个字母就检查对应位，已置位说明出现重复。
- 逐字符回查前缀　[Java](../algo-library/src/main/resources/lessons/ct759-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/ct759-pairs.cpp) · [Python](../algo-library/src/main/resources/python/ct759-pairs.py)

**CT 792 · 2 次**　[779 · 第K个语法符号](https://leetcode.cn/problems/k-th-symbol-in-grammar/)　·　中等　·　[题目与示例](QUESTIONS.md#792-第k个语法符号)

- **最优解**　统计翻转位的奇偶性　[Java](../algo-library/src/main/resources/lessons/ct792-bits.algo) · [C++](../algo-library/src/main/resources/cpp/ct792-bits.cpp) · [Python](../algo-library/src/main/resources/python/ct792-bits.py)
  - 每个符号生成与自身相同的左孩子和取反的右孩子。从根到指定位置的右转次数等于零基下标中一的数量，只需判断奇偶性。
- 逐层定位左右半行　[Java](../algo-library/src/main/resources/lessons/ct792-half.algo) · [C++](../algo-library/src/main/resources/cpp/ct792-half.cpp) · [Python](../algo-library/src/main/resources/python/ct792-half.py)

**CT 814 · 2 次**　[342 · 4的幂](https://leetcode.cn/problems/power-of-four/)　·　简单　·　[题目与示例](QUESTIONS.md#814-4的幂)

- **最优解**　单比特与偶数位掩码　[Java](../algo-library/src/main/resources/lessons/ct814-mask.algo) · [C++](../algo-library/src/main/resources/cpp/ct814-mask.cpp) · [Python](../algo-library/src/main/resources/python/ct814-mask.py)
  - 四的每个幂在二进制中都只有一个一，且位号为偶数。用去掉最低位一的公式和固定掩码就能分别检查这两个条件。
- 连续整除四　[Java](../algo-library/src/main/resources/lessons/ct814-divide.algo) · [C++](../algo-library/src/main/resources/cpp/ct814-divide.cpp) · [Python](../algo-library/src/main/resources/python/ct814-divide.py)

**CT 816 · 2 次**　[201 · 数字范围按位与](https://leetcode.cn/problems/bitwise-and-of-numbers-range/)　·　中等　·　[题目与示例](QUESTIONS.md#816-数字范围按位与)

- **最优解**　右移寻找公共前缀　[Java](../algo-library/src/main/resources/lessons/ct816-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct816-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct816-prefix.py)
  - 同一高位前缀对应连续的整数区间。两端最高不同位决定中间跨越的二进制边界，该位和所有更低位都无法在整个区间保持一。
- 逐次清除右端最低置位　[Java](../algo-library/src/main/resources/lessons/ct816-clear.algo) · [C++](../algo-library/src/main/resources/cpp/ct816-clear.cpp) · [Python](../algo-library/src/main/resources/python/ct816-clear.py)

**CT 821 · 2 次**　[剑指 Offer 64 · LCR 189 · 求1+2+…+n](https://leetcode.cn/problems/qiu-12n-lcof/)　·　中等　·　[题目与示例](QUESTIONS.md#821-求12n)

- **最优解**　移位累加与短路递归　[Java](../algo-library/src/main/resources/lessons/ct821-bits.algo) · [C++](../algo-library/src/main/resources/cpp/ct821-bits.cpp) · [Python](../algo-library/src/main/resources/python/ct821-bits.py)
  - 等差和写成 n 与 n+1 的乘积的一半。逐位移位累加并用短路递归控制终止，可以只做对数次运算且避开乘除号与分支语句。
- 逐项累加与逻辑短路　[Java](../algo-library/src/main/resources/lessons/ct821-short.algo) · [C++](../algo-library/src/main/resources/cpp/ct821-short.cpp) · [Python](../algo-library/src/main/resources/python/ct821-short.py)

**CT 838 · 2 次**　[剑指 Offer 56 - I · LCR 177 · 数组中数字出现的次数](https://leetcode.cn/problems/shu-zu-zhong-shu-zi-chu-xian-de-ci-shu-lcof/)　·　中等　·　[题目与示例](QUESTIONS.md#838-数组中数字出现的次数)

- **最优解**　异或最低差异位分组　[Java](../algo-library/src/main/resources/lessons/ct838-two-single-xor.algo) · [C++](../algo-library/src/main/resources/cpp/ct838-two-single-xor.cpp) · [Python](../algo-library/src/main/resources/python/ct838-two-single-xor.py)
  - 题目要求常数额外空间。利用异或抵消成对出现的值，再取两个单次值不同的一位分组，能在线性时间内分别还原两个值。
- 频次表筛选单次值　[Java](../algo-library/src/main/resources/lessons/ct838-two-single-count.algo) · [C++](../algo-library/src/main/resources/cpp/ct838-two-single-count.cpp) · [Python](../algo-library/src/main/resources/python/ct838-two-single-count.py)

**CT 848 · 1 次**　[693 · 交替位二进制数](https://leetcode.cn/problems/binary-number-with-alternating-bits/)　·　简单　·　[题目与示例](QUESTIONS.md#848-交替位二进制数)

- **最优解**　异或后检验连续一　[Java](../algo-library/src/main/resources/lessons/ct848-xor.algo) · [C++](../algo-library/src/main/resources/cpp/ct848-xor.cpp) · [Python](../algo-library/src/main/resources/python/ct848-xor.py)
  - 相邻二进制位逐对异或，不同得一。将原数与右移一位的数异或后只需判断结果是否为从最低位开始的连续一串 1。
- 逐位比较　[Java](../algo-library/src/main/resources/lessons/ct848-adjacent.algo) · [C++](../algo-library/src/main/resources/cpp/ct848-adjacent.cpp) · [Python](../algo-library/src/main/resources/python/ct848-adjacent.py)

**CT 854 · 1 次**　[面试题 16.07 · 最大数值](https://leetcode.cn/problems/maximum-lcci/)　·　简单　·　[题目与示例](QUESTIONS.md#854-最大数值)

- **最优解**　符号位选择　[Java](../algo-library/src/main/resources/lessons/ct854-sign.algo) · [C++](../algo-library/src/main/resources/cpp/ct854-sign.cpp) · [Python](../algo-library/src/main/resources/python/ct854-sign.py)
  - 把两数差加宽后提取符号位，便能在不使用比较或条件运算的情况下选择较大者。即使输入分别是最小和最大整数，差值也不会溢出。
- 和与绝对差　[Java](../algo-library/src/main/resources/lessons/ct854-absolute.algo) · [C++](../algo-library/src/main/resources/cpp/ct854-absolute.cpp) · [Python](../algo-library/src/main/resources/python/ct854-absolute.py)

**CT 881 · 1 次**　[371 · 两整数之和](https://leetcode.cn/problems/sum-of-two-integers/)　·　简单　·　[题目与示例](QUESTIONS.md#881-两整数之和)

- **最优解**　异或与进位迭代　[Java](../algo-library/src/main/resources/lessons/ct881-carry.algo) · [C++](../algo-library/src/main/resources/cpp/ct881-carry.cpp) · [Python](../algo-library/src/main/resources/python/ct881-carry.py)
  - 同位异或表示不考虑进位的结果，同位与再左移一位表示进位。反复把这两部分合并，所有进位最终都会在三十二位范围内消失。
- 逐位全加器　[Java](../algo-library/src/main/resources/lessons/ct881-adder.algo) · [C++](../algo-library/src/main/resources/cpp/ct881-adder.cpp) · [Python](../algo-library/src/main/resources/python/ct881-adder.py)

**CT 892 · 1 次**　[1386 · 安排电影院座位](https://leetcode.cn/problems/cinema-seat-allocation/)　·　中等　·　[题目与示例](QUESTIONS.md#892-安排电影院座位)

- **最优解**　稀疏排号位掩码　[Java](../algo-library/src/main/resources/lessons/ct892-masks.algo) · [C++](../algo-library/src/main/resources/cpp/ct892-masks.cpp) · [Python](../algo-library/src/main/resources/python/ct892-masks.py)
  - 空排固定能坐两组家庭。只记录有预订的排，并用位掩码检查每排三种有效的四连座，避免按可能高达十亿的排数分配空间。
- 排序后按排扫描　[Java](../algo-library/src/main/resources/lessons/ct892-sorted.algo) · [C++](../algo-library/src/main/resources/cpp/ct892-sorted.cpp) · [Python](../algo-library/src/main/resources/python/ct892-sorted.py)

**CT 923 · 1 次**　[982 · 按位与为零的三元组](https://leetcode.cn/problems/triples-with-bitwise-and-equal-to-zero/)　·　困难　·　[题目与示例](QUESTIONS.md#923-按位与为零的三元组)

- **最优解**　超集计数与位集合容斥　[Java](../algo-library/src/main/resources/lessons/ct923-superset.algo) · [C++](../algo-library/src/main/resources/cpp/ct923-superset.cpp) · [Python](../algo-library/src/main/resources/python/ct923-superset.py)
  - 三项按位与全为零等价于没有任何一个位在三项中同时为一。先通过超集求和得到包含各位集合的元素数，再用容斥加减计数的立方，避免枚举全部三元组。
- 合并前两项按位与频数　[Java](../algo-library/src/main/resources/lessons/ct923-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/ct923-pairs.cpp) · [Python](../algo-library/src/main/resources/python/ct923-pairs.py)

**CT 957 · 1 次**　[1178 · 猜字谜](https://leetcode.cn/problems/number-of-valid-words-for-each-puzzle/)　·　困难　·　[题目与示例](QUESTIONS.md#957-猜字谜)

- **最优解**　枚举首字母固定的子集　[Java](../algo-library/src/main/resources/lessons/ct957-subset.algo) · [C++](../algo-library/src/main/resources/cpp/ct957-subset.cpp) · [Python](../algo-library/src/main/resources/python/ct957-subset.py)
  - 七个互异字母中首字母必选，余下六个可以自由选择，因此每道谜面只有六十四个候选字母集合。提前统计各单词字母掩码的频数即可快速查表。
- 逐词判断掩码包含　[Java](../algo-library/src/main/resources/lessons/ct957-filter.algo) · [C++](../algo-library/src/main/resources/cpp/ct957-filter.cpp) · [Python](../algo-library/src/main/resources/python/ct957-filter.py)

**CT 1067 · 1 次**　[389 · 找不同](https://leetcode.cn/problems/find-the-difference/)　·　简单　·　[题目与示例](QUESTIONS.md#1067-找不同)

- **最优解**　相同编码异或消去　[Java](../algo-library/src/main/resources/lessons/ct1067-xor.algo) · [C++](../algo-library/src/main/resources/cpp/ct1067-xor.cpp) · [Python](../algo-library/src/main/resources/python/ct1067-xor.py)
  - 两个字符串的共同字符按出现次数成对抵消。对所有字符编码做异或后只剩新增字符，与顺序和重复次数无关。
- 频数余额查找　[Java](../algo-library/src/main/resources/lessons/ct1067-count.algo) · [C++](../algo-library/src/main/resources/cpp/ct1067-count.cpp) · [Python](../algo-library/src/main/resources/python/ct1067-count.py)

## 链表

[返回分类索引](#分类索引)

**CT 3 · 766 次**　[206 · 反转链表](https://leetcode.cn/problems/reverse-linked-list/)　·　简单　·　[题目与示例](QUESTIONS.md#003-反转链表)　·　[代码随想录](https://programmercarl.com/algo/linked-list/0206-reverse-linked-list.html)

- **最优解**　原地反转指针　[Java](../algo-library/src/main/resources/lessons/reverse.algo) · [C++](../algo-library/src/main/resources/cpp/reverse.cpp) · [Python](../algo-library/src/main/resources/python/reverse.py)
  - 每次只改一条 next 边。遍历一遍即可反转整条链，额外只需常数个指针。
- 递归反转　[Java](../algo-library/src/main/resources/lessons/reverse-rec.algo) · [C++](../algo-library/src/main/resources/cpp/reverse-rec.cpp) · [Python](../algo-library/src/main/resources/python/reverse-rec.py)
- 辅助栈倒序接链　[Java](../algo-library/src/main/resources/lessons/reverse-stack.algo) · [C++](../algo-library/src/main/resources/cpp/reverse-stack.cpp) · [Python](../algo-library/src/main/resources/python/reverse-stack.py)

**CT 5 · 543 次**　[25 · K 个一组翻转链表](https://leetcode.cn/problems/reverse-nodes-in-k-group/)　·　困难　·　[题目与示例](QUESTIONS.md#005-k-个一组翻转链表)　·　[代码随想录](https://programmercarl.com/hot100/0025.reverse-nodes-in-k-group.html)

- **最优解**　固定分组原地改边　[Java](../algo-library/src/main/resources/lessons/reverse-k.algo) · [C++](../algo-library/src/main/resources/cpp/reverse-k.cpp) · [Python](../algo-library/src/main/resources/python/reverse-k.py)
  - 先确认一组有足够节点，再就地改边。每个节点至多经历常数次访问，最后不足一组的尾段保持不变。
- 递归分组翻转　[Java](../algo-library/src/main/resources/lessons/reverse-k-rec.algo) · [C++](../algo-library/src/main/resources/cpp/reverse-k-rec.cpp) · [Python](../algo-library/src/main/resources/python/reverse-k-rec.py)
- 分组压栈再接回　[Java](../algo-library/src/main/resources/lessons/reverse-k-stack.algo) · [C++](../algo-library/src/main/resources/cpp/reverse-k-stack.cpp) · [Python](../algo-library/src/main/resources/python/reverse-k-stack.py)

**CT 11 · 337 次**　[21 · 合并两个有序链表](https://leetcode.cn/problems/merge-two-sorted-lists/)　·　简单　·　[题目与示例](QUESTIONS.md#011-合并两个有序链表)　·　[代码随想录](https://programmercarl.com/hot100/0021.merge-two-sorted-lists.html)

- **最优解**　双链归并　[Java](../algo-library/src/main/resources/lessons/merge-lists.algo) · [C++](../algo-library/src/main/resources/cpp/merge-lists.cpp) · [Python](../algo-library/src/main/resources/python/merge-lists.py)
  - 每次摘下较小的头节点，剩下一条链时直接接到末尾。只扫描一次，复用全部原节点。
- 递归归并　[Java](../algo-library/src/main/resources/lessons/merge-lists-rec.algo) · [C++](../algo-library/src/main/resources/cpp/merge-lists-rec.cpp) · [Python](../algo-library/src/main/resources/python/merge-lists-rec.py)

**CT 20 · 276 次**　[92 · 反转链表 II](https://leetcode.cn/problems/reverse-linked-list-ii/)　·　中等　·　原新增　·　[题目与示例](QUESTIONS.md#020-反转链表-ii)

- **最优解**　区间头插原地翻转　[Java](../algo-library/src/main/resources/lessons/reverse-between.algo) · [C++](../algo-library/src/main/resources/cpp/reverse-between.cpp) · [Python](../algo-library/src/main/resources/python/reverse-between.py)
  - 固定区间之前的节点，逐个把后面的节点提到区间首部。只改变局部连接，一遍扫描且不需要数组或递归栈。
- 区间逐边反转再拼接　[Java](../algo-library/src/main/resources/lessons/reverse-between-cut.algo) · [C++](../algo-library/src/main/resources/cpp/reverse-between-cut.cpp) · [Python](../algo-library/src/main/resources/python/reverse-between-cut.py)
- 栈存区间节点　[Java](../algo-library/src/main/resources/lessons/reverse-between-stack.algo) · [C++](../algo-library/src/main/resources/cpp/reverse-between-stack.cpp) · [Python](../algo-library/src/main/resources/python/reverse-between-stack.py)

**CT 25 · 260 次**　[143 · 重排链表](https://leetcode.cn/problems/reorder-list/)　·　中等　·　原新增　·　[题目与示例](QUESTIONS.md#025-重排链表)　·　[代码随想录](https://programmercarl.com/algo/other/0143-reorder-list.html)

- **最优解**　快慢指针分半、原地逆序与交织　[Java](../algo-library/src/main/resources/lessons/reorder-list.algo) · [C++](../algo-library/src/main/resources/cpp/reorder-list.cpp) · [Python](../algo-library/src/main/resources/python/reorder-list.py)
  - 从中点断开后，后半段原地逆序，再交错接回。每个阶段都是线性扫描，额外只用常数个指针。
- 节点表两端交织　[Java](../algo-library/src/main/resources/lessons/reorder-buffer.algo) · [C++](../algo-library/src/main/resources/cpp/reorder-buffer.cpp) · [Python](../algo-library/src/main/resources/python/reorder-buffer.py)

**CT 34 · 188 次**　[82 · 删除排序链表中的重复元素 II](https://leetcode.cn/problems/remove-duplicates-from-sorted-list-ii/)　·　中等　·　原新增　·　[题目与示例](QUESTIONS.md#034-删除排序链表中的重复元素-ii)

- **最优解**　哨兵定位与整段跳过　[Java](../algo-library/src/main/resources/lessons/dedup-list-all.algo) · [C++](../algo-library/src/main/resources/cpp/dedup-list-all.cpp) · [Python](../algo-library/src/main/resources/python/dedup-list-all.py)
  - 有序性保证重复值连成整段。用哨兵保留前驱，每段只过一遍，重复的整段可以直接跳过。
- 递归跳过整段　[Java](../algo-library/src/main/resources/lessons/dedup-all-rec.algo) · [C++](../algo-library/src/main/resources/cpp/dedup-all-rec.cpp) · [Python](../algo-library/src/main/resources/python/dedup-all-rec.py)
- 统计频次再筛选　[Java](../algo-library/src/main/resources/lessons/dedup-all-map.algo) · [C++](../algo-library/src/main/resources/cpp/dedup-all-map.cpp) · [Python](../algo-library/src/main/resources/python/dedup-all-map.py)

**CT 55 · 133 次**　[2 · 两数相加](https://leetcode.cn/problems/add-two-numbers/)　·　中等　·　[题目与示例](QUESTIONS.md#055-两数相加)　·　[代码随想录](https://programmercarl.com/hot100/0002.add-two-numbers.html)

- **最优解**　双链同步推进与进位　[Java](../algo-library/src/main/resources/lessons/add-lists.algo) · [C++](../algo-library/src/main/resources/cpp/add-lists.cpp) · [Python](../algo-library/src/main/resources/python/add-lists.py)
  - 输入已经按低位在前排列。两条链同步向前，只需保留进位和结果尾指针，不需要为每一位保留递归层。
- 递归传递进位　[Java](../algo-library/src/main/resources/lessons/add-lists-rec.algo) · [C++](../algo-library/src/main/resources/cpp/add-lists-rec.cpp) · [Python](../algo-library/src/main/resources/python/add-lists-rec.py)

**CT 76 · 88 次**　[234 · 回文链表](https://leetcode.cn/problems/palindrome-linked-list/)　·　简单　·　[题目与示例](QUESTIONS.md#076-回文链表)　·　[代码随想录](https://programmercarl.com/algo/other/0234-palindrome-linked-list.html)

- **最优解**　反转半链与逐项比较　[Java](../algo-library/src/main/resources/lessons/palindrome-list.algo) · [C++](../algo-library/src/main/resources/cpp/palindrome-list.cpp) · [Python](../algo-library/src/main/resources/python/palindrome-list.py)
  - 找到中点后反转半链，两个读头即可比较对称位置。线性时间、常数额外空间，返回前把链恢复原样。
- 节点数组相向比较　[Java](../algo-library/src/main/resources/lessons/palindrome-buffer.algo) · [C++](../algo-library/src/main/resources/cpp/palindrome-buffer.cpp) · [Python](../algo-library/src/main/resources/python/palindrome-buffer.py)
- 递归回程比较　[Java](../algo-library/src/main/resources/lessons/palindrome-rec.algo) · [C++](../algo-library/src/main/resources/cpp/palindrome-rec.cpp) · [Python](../algo-library/src/main/resources/python/palindrome-rec.py)

**CT 91 · 73 次**　[24 · 两两交换链表中的节点](https://leetcode.cn/problems/swap-nodes-in-pairs/)　·　中等　·　[题目与示例](QUESTIONS.md#091-两两交换链表中的节点)　·　[代码随想录](https://programmercarl.com/algo/other/0024-swap-nodes-in-pairs.html)

- **最优解**　前驱定位与成对换边　[Java](../algo-library/src/main/resources/lessons/swap-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/swap-pairs.cpp) · [Python](../algo-library/src/main/resources/python/swap-pairs.py)
  - 用前驱定位每一对，在局部修改三条连接。每对只处理一次，最后的单节点自动保留，也无需递归栈。
- 递归交换相邻节点　[Java](../algo-library/src/main/resources/lessons/swap-pairs-rec.algo) · [C++](../algo-library/src/main/resources/cpp/swap-pairs-rec.cpp) · [Python](../algo-library/src/main/resources/python/swap-pairs-rec.py)

**CT 97 · 69 次**　[83 · 删除排序链表中的重复元素](https://leetcode.cn/problems/remove-duplicates-from-sorted-list/)　·　简单　·　原新增　·　[题目与示例](QUESTIONS.md#097-删除排序链表中的重复元素)

- **最优解**　相邻比较与原地旁路　[Java](../algo-library/src/main/resources/lessons/dedup-list.algo) · [C++](../algo-library/src/main/resources/cpp/dedup-list.cpp) · [Python](../algo-library/src/main/resources/python/dedup-list.py)
  - 相同值在有序链中连续出现。相邻比较后原地改边，每个节点至多跳过一次，额外空间为常数。
- 递归合并相邻等值节点　[Java](../algo-library/src/main/resources/lessons/dedup-rec.algo) · [C++](../algo-library/src/main/resources/cpp/dedup-rec.cpp) · [Python](../algo-library/src/main/resources/python/dedup-rec.py)

**CT 108 · 59 次**　[138 · 复制带随机指针的链表](https://leetcode.cn/problems/copy-list-with-random-pointer/)　·　中等　·　[题目与示例](QUESTIONS.md#108-复制带随机指针的链表)　·　[代码随想录](https://programmercarl.com/hot100/0138.copy-list-with-random-pointer.html)

- **最优解**　交织复制与拆分　[Java](../algo-library/src/main/resources/lessons/copy-interleaved.algo) · [C++](../algo-library/src/main/resources/cpp/copy-interleaved.cpp) · [Python](../algo-library/src/main/resources/python/copy-interleaved.py)
  - 先把副本插在原节点后，再让副本的随机边指向原目标的后继，最后恢复原链。每个原节点的直接后继始终是自己的副本，随机边可以前指或后指。
- 哈希表映射旧节点到副本　[Java](../algo-library/src/main/resources/lessons/random-copy.algo) · [C++](../algo-library/src/main/resources/cpp/random-copy.cpp) · [Python](../algo-library/src/main/resources/python/random-copy.py)

**CT 120 · 51 次**　[61 · 旋转链表](https://leetcode.cn/problems/rotate-list/)　·　中等　·　[题目与示例](QUESTIONS.md#120-旋转链表)

- **最优解**　闭环后定位新尾　[Java](../algo-library/src/main/resources/lessons/list-rotate-ring.algo) · [C++](../algo-library/src/main/resources/cpp/list-rotate-ring.cpp) · [Python](../algo-library/src/main/resources/python/list-rotate-ring.py)
  - 先让尾节点接回头节点，再从原头向后数到新的尾节点，取其后继作新头并断开环。右移 k 位等价于从第 n−k 个位置开始读取环上连续 n 个节点，节点次序在环上未发生变化。
- 节点数组直接寻址　[Java](../algo-library/src/main/resources/lessons/list-rotate-index.algo) · [C++](../algo-library/src/main/resources/cpp/list-rotate-index.cpp) · [Python](../algo-library/src/main/resources/python/list-rotate-index.py)

**CT 129 · 47 次**　[补充题1 · 关联练习 148 · 排序奇升偶降链表](https://leetcode.cn/problems/sort-list/)　·　中等　·　[题目与示例](QUESTIONS.md#129-排序奇升偶降链表)

- **最优解**　分链反转后归并　[Java](../algo-library/src/main/resources/lessons/odd-even-sorted.algo) · [C++](../algo-library/src/main/resources/cpp/odd-even-sorted.cpp) · [Python](../algo-library/src/main/resources/python/odd-even-sorted.py)
  - 一次扫描中把奇数位接到第一条链的尾部，把偶数位插到第二条链的头部。最后用双指针合并。尾插保留奇数位的非递减次序，头插恰好反转偶数位的非递增次序。
- 按中点分治归并　[Java](../algo-library/src/main/resources/lessons/odd-even-divide.algo) · [C++](../algo-library/src/main/resources/cpp/odd-even-divide.cpp) · [Python](../algo-library/src/main/resources/python/odd-even-divide.py)

**CT 148 · 40 次**　[445 · 两数相加 II](https://leetcode.cn/problems/add-two-numbers-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#148-两数相加-ii)

- **最优解**　对齐数位与回补进位　[Java](../algo-library/src/main/resources/lessons/sum-forward-carry.algo) · [C++](../algo-library/src/main/resources/cpp/sum-forward-carry.cpp) · [Python](../algo-library/src/main/resources/python/sum-forward-carry.py)
  - 先求长度差，高位对齐后逐位生成输出。记录最后一个不等于 9 的输出节点，发生进位时将它加一，把它后面的连续 9 全部改为 0。最近一个非 9 节点之后只能是连续的 9。
- 双栈倒序取位　[Java](../algo-library/src/main/resources/lessons/sum-forward-stacks.algo) · [C++](../algo-library/src/main/resources/cpp/sum-forward-stacks.cpp) · [Python](../algo-library/src/main/resources/python/sum-forward-stacks.py)
- 原链翻转后恢复　[Java](../algo-library/src/main/resources/lessons/sum-forward-reverse.algo) · [C++](../algo-library/src/main/resources/cpp/sum-forward-reverse.cpp) · [Python](../algo-library/src/main/resources/python/sum-forward-reverse.py)

**CT 163 · 35 次**　[328 · 奇偶链表](https://leetcode.cn/problems/odd-even-linked-list/)　·　中等　·　[题目与示例](QUESTIONS.md#163-奇偶链表)

- **最优解**　两条尾指针交替跳接　[Java](../algo-library/src/main/resources/lessons/list-odd-even.algo) · [C++](../algo-library/src/main/resources/cpp/list-odd-even.cpp) · [Python](../algo-library/src/main/resources/python/list-odd-even.py)
  - 先记下偶数链表头，用奇数尾和偶数尾交替跨过一个相邻节点。拆分完成后把偶数链头接到奇数尾。每轮开始时，两条链已各自按原顺序串好处理过的部分。
- 先收集再分组串接　[Java](../algo-library/src/main/resources/lessons/list-odd-even-gather.algo) · [C++](../algo-library/src/main/resources/cpp/list-odd-even-gather.cpp) · [Python](../algo-library/src/main/resources/python/list-odd-even-gather.py)

**CT 207 · 24 次**　[面试题 02.05 · 链表求和](https://leetcode.cn/problems/sum-lists-lcci/)　·　中等　·　[题目与示例](QUESTIONS.md#207-链表求和)

- **最优解**　双链同步推进与进位　[Java](../algo-library/src/main/resources/lessons/ct207-add-lists.algo) · [C++](../algo-library/src/main/resources/cpp/ct207-add-lists.cpp) · [Python](../algo-library/src/main/resources/python/ct207-add-lists.py)
  - 链表求和与两数相加采用相同输入约定。输入已经按低位在前排列。两条链同步向前，只需保留进位和结果尾指针，不需要为每一位保留递归层。
- 递归传递进位　[Java](../algo-library/src/main/resources/lessons/ct207-add-lists-rec.algo) · [C++](../algo-library/src/main/resources/cpp/ct207-add-lists-rec.cpp) · [Python](../algo-library/src/main/resources/python/ct207-add-lists-rec.py)

**CT 217 · 22 次**　[86 · 分隔链表](https://leetcode.cn/problems/partition-list/)　·　中等　·　[题目与示例](QUESTIONS.md#217-分隔链表)

- **最优解**　两个哨兵与双尾指针　[Java](../algo-library/src/main/resources/lessons/partition-list-tails.algo) · [C++](../algo-library/src/main/resources/cpp/partition-list-tails.cpp) · [Python](../algo-library/src/main/resources/python/partition-list-tails.py)
  - 为小于 x 和大于等于 x 的节点各建一条临时链，按读取顺序追加到对应尾部。最后将较小链的末尾接到另一条链头。每个节点恰好进入一组，尾插保留原相对顺序。
- 原链内摘下小节点前插　[Java](../algo-library/src/main/resources/lessons/partition-list-splice.algo) · [C++](../algo-library/src/main/resources/cpp/partition-list-splice.cpp) · [Python](../algo-library/src/main/resources/python/partition-list-splice.py)

**CT 220 · 22 次**　[剑指 Offer 52 · LCR 171 · 两个链表的第一个公共节点](https://leetcode.cn/problems/liang-ge-lian-biao-de-di-yi-ge-gong-gong-jie-dian-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#220-两个链表的第一个公共节点)

- **最优解**　交换起点消除长度差　[Java](../algo-library/src/main/resources/lessons/ct220-intersection.algo) · [C++](../algo-library/src/main/resources/cpp/ct220-intersection.cpp) · [Python](../algo-library/src/main/resources/python/ct220-intersection.py)
  - 两个链表的第一个公共节点与相交链表采用相同输入约定。两个读头分别走完两条链，自动抵消到交点之前的长度差。无需保存访问集合，也无需提前统计两条链的长度。
- 记录首链节点集合　[Java](../algo-library/src/main/resources/lessons/ct220-intersection-set.algo) · [C++](../algo-library/src/main/resources/cpp/ct220-intersection-set.cpp) · [Python](../algo-library/src/main/resources/python/ct220-intersection-set.py)
- 按长度差对齐　[Java](../algo-library/src/main/resources/lessons/ct220-intersection-length.algo) · [C++](../algo-library/src/main/resources/cpp/ct220-intersection-length.cpp) · [Python](../algo-library/src/main/resources/python/ct220-intersection-length.py)

**CT 298 · 14 次**　[剑指 Offer 24 · LCR 141 · 反转链表](https://leetcode.cn/problems/fan-zhuan-lian-biao-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#298-反转链表)

- **最优解**　原地反转指针　[Java](../algo-library/src/main/resources/lessons/ct298-reverse.algo) · [C++](../algo-library/src/main/resources/cpp/ct298-reverse.cpp) · [Python](../algo-library/src/main/resources/python/ct298-reverse.py)
  - 反转链表与反转链表采用相同输入约定。每次只改一条 next 边。遍历一遍即可反转整条链，额外只需常数个指针。
- 递归反转　[Java](../algo-library/src/main/resources/lessons/ct298-reverse-rec.algo) · [C++](../algo-library/src/main/resources/cpp/ct298-reverse-rec.cpp) · [Python](../algo-library/src/main/resources/python/ct298-reverse-rec.py)
- 辅助栈倒序接链　[Java](../algo-library/src/main/resources/lessons/ct298-reverse-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct298-reverse-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct298-reverse-stack.py)

**CT 302 · 14 次**　[剑指 Offer 35 · LCR 154 · 复杂链表的复制](https://leetcode.cn/problems/fu-za-lian-biao-de-fu-zhi-lcof/)　·　中等　·　[题目与示例](QUESTIONS.md#302-复杂链表的复制)

- **最优解**　交织复制与拆分　[Java](../algo-library/src/main/resources/lessons/ct302-copy-interleaved.algo) · [C++](../algo-library/src/main/resources/cpp/ct302-copy-interleaved.cpp) · [Python](../algo-library/src/main/resources/python/ct302-copy-interleaved.py)
  - 复制节点时把新节点暂时插到原节点后面。原节点的随机指针如果指向 x，副本就能通过 x 的后继找到 x 的副本，最后拆开两条链即可省下额外映射。
- 哈希表映射旧节点到副本　[Java](../algo-library/src/main/resources/lessons/ct302-random-copy.algo) · [C++](../algo-library/src/main/resources/cpp/ct302-random-copy.cpp) · [Python](../algo-library/src/main/resources/python/ct302-random-copy.py)

**CT 413 · 7 次**　[237 · 删除链表中的节点](https://leetcode.cn/problems/delete-node-in-a-linked-list/)　·　简单　·　[题目与示例](QUESTIONS.md#413-删除链表中的节点)

- **最优解**　复制后继并跳过节点　[Java](../algo-library/src/main/resources/lessons/delete-linked-copy.algo) · [C++](../algo-library/src/main/resources/cpp/delete-linked-copy.cpp) · [Python](../algo-library/src/main/resources/python/delete-linked-copy.py)
  - 当前节点的前驱不在手中，因此保留当前节点的身份。用后继值覆盖当前值，再把当前节点的连接直接改为后继的下一节点。目标后面的第一项被复制到目标位置，原后继脱离链表，后续所有节点维持原顺序。
- 依次前移后缀值并断尾　[Java](../algo-library/src/main/resources/lessons/delete-linked-shift.algo) · [C++](../algo-library/src/main/resources/cpp/delete-linked-shift.cpp) · [Python](../algo-library/src/main/resources/python/delete-linked-shift.py)

**CT 426 · 7 次**　[剑指 Offer 25 · LCR 142 · 合并两个排序的链表](https://leetcode.cn/problems/he-bing-liang-ge-pai-xu-de-lian-biao-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#426-合并两个排序的链表)

- **最优解**　双链归并　[Java](../algo-library/src/main/resources/lessons/ct426-merge-lists.algo) · [C++](../algo-library/src/main/resources/cpp/ct426-merge-lists.cpp) · [Python](../algo-library/src/main/resources/python/ct426-merge-lists.py)
  - 合并两个排序的链表与合并两个有序链表采用相同输入约定。每次摘下较小的头节点，剩下一条链时直接接到末尾。只扫描一次，复用全部原节点。
- 递归归并　[Java](../algo-library/src/main/resources/lessons/ct426-merge-lists-rec.algo) · [C++](../algo-library/src/main/resources/cpp/ct426-merge-lists-rec.cpp) · [Python](../algo-library/src/main/resources/python/ct426-merge-lists-rec.py)

**CT 434 · 6 次**　[147 · 对链表进行插入排序](https://leetcode.cn/problems/insertion-sort-list/)　·　中等　·　[题目与示例](QUESTIONS.md#434-对链表进行插入排序)

- **最优解**　维护有序段尾与原地插入　[Java](../algo-library/src/main/resources/lessons/insertion-list-boundary.algo) · [C++](../algo-library/src/main/resources/cpp/insertion-list-boundary.cpp) · [Python](../algo-library/src/main/resources/python/insertion-list-boundary.py)
  - 维护已经排好的链表前缀及其尾节点。若下一项不小于当前尾值，直接扩展有序段。否则从哨兵向后寻找插入点，摘下这项再插入正确位置。每轮之前有序尾节点左侧都已排序。
- 逐个摘取节点插入有序链　[Java](../algo-library/src/main/resources/lessons/insertion-list-extract.algo) · [C++](../algo-library/src/main/resources/cpp/insertion-list-extract.cpp) · [Python](../algo-library/src/main/resources/python/insertion-list-extract.py)

**CT 466 · 5 次**　[369 · 给单链表加一](https://leetcode.cn/problems/plus-one-linked-list/)　·　中等　·　[题目与示例](QUESTIONS.md#466-给单链表加一)

- **最优解**　定位最后一个非九节点　[Java](../algo-library/src/main/resources/lessons/list-add-last-non-nine.algo) · [C++](../algo-library/src/main/resources/cpp/list-add-last-non-nine.cpp) · [Python](../algo-library/src/main/resources/python/list-add-last-non-nine.py)
  - 在头部增加零哨兵，从左向右记住最后一个值不是九的节点。给这个节点加一，然后把其右边所有节点置零。如果进位落在哨兵上，就直接把它作为新头。最后一个非九节点之后全是九。
- 递归回程传递进位　[Java](../algo-library/src/main/resources/lessons/list-add-carry-back.algo) · [C++](../algo-library/src/main/resources/cpp/list-add-carry-back.cpp) · [Python](../algo-library/src/main/resources/python/list-add-carry-back.py)

**CT 521 · 4 次**　[1669 · 合并两个链表](https://leetcode.cn/problems/merge-in-between-linked-lists/)　·　中等　·　[题目与示例](QUESTIONS.md#521-合并两个链表)

- **最优解**　定位前驱和后继再接链　[Java](../algo-library/src/main/resources/lessons/ct521-splice.algo) · [C++](../algo-library/src/main/resources/cpp/ct521-splice.cpp) · [Python](../algo-library/src/main/resources/python/ct521-splice.py)
  - 原链表只需改动两处连接。顺着第一条链找到待删除区间两侧，接入第二条链即可，不必另外保存所有节点。
- 节点表按下标拼接　[Java](../algo-library/src/main/resources/lessons/ct521-index.algo) · [C++](../algo-library/src/main/resources/cpp/ct521-index.cpp) · [Python](../algo-library/src/main/resources/python/ct521-index.py)

**CT 566 · 4 次**　[203 · 移除链表元素](https://leetcode.cn/problems/remove-linked-list-elements/)　·　简单　·　[题目与示例](QUESTIONS.md#566-移除链表元素)　·　[代码随想录](https://programmercarl.com/algo/linked-list/0203-remove-linked-list-elements.html)

- **最优解**　哨兵固定前驱　[Java](../algo-library/src/main/resources/lessons/ct566-skip.algo) · [C++](../algo-library/src/main/resources/cpp/ct566-skip.cpp) · [Python](../algo-library/src/main/resources/python/ct566-skip.py)
  - 用哨兵作为表头的前驱，遇到目标就让前驱跳过它。保持前驱不动即可处理连续命中，单次扫描只需常数空间。
- 递归接回处理后的后缀　[Java](../algo-library/src/main/resources/lessons/ct566-suffix.algo) · [C++](../algo-library/src/main/resources/cpp/ct566-suffix.cpp) · [Python](../algo-library/src/main/resources/python/ct566-suffix.py)

**CT 567 · 4 次**　[剑指 Offer 18 · LCR 136 · 删除链表的节点](https://leetcode.cn/problems/shan-chu-lian-biao-de-jie-dian-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#567-删除链表的节点)

- **最优解**　哨兵定位并提前结束　[Java](../algo-library/src/main/resources/lessons/ct567-skip.algo) · [C++](../algo-library/src/main/resources/cpp/ct567-skip.cpp) · [Python](../algo-library/src/main/resources/python/ct567-skip.py)
  - 节点值互异，找到目标后让前驱直接越过该节点即可停止。借助哨兵可以统一处理删除原头节点的情形。
- 递归接回处理后的后缀　[Java](../algo-library/src/main/resources/lessons/ct567-suffix.algo) · [C++](../algo-library/src/main/resources/cpp/ct567-suffix.cpp) · [Python](../algo-library/src/main/resources/python/ct567-suffix.py)

**CT 664 · 3 次**　[补充题18 · 关联练习 206 · 反转双向链表](https://leetcode.cn/problems/reverse-linked-list/)　·　中等　·　[题目与示例](QUESTIONS.md#664-反转双向链表)

- **最优解**　逐节点交换前驱后继　[Java](../algo-library/src/main/resources/lessons/ct664-swap.algo) · [C++](../algo-library/src/main/resources/cpp/ct664-swap.cpp) · [Python](../algo-library/src/main/resources/python/ct664-swap.py)
  - 反转后每个节点的前驱和后继恰好互换。先保存原后继再交换两个引用，沿原方向走完一遍即可，不需要额外数组。
- 反复摘下节点插到链首　[Java](../algo-library/src/main/resources/lessons/ct664-front.algo) · [C++](../algo-library/src/main/resources/cpp/ct664-front.cpp) · [Python](../algo-library/src/main/resources/python/ct664-front.py)

**CT 708 · 2 次**　[1290 · 二进制链表转整数](https://leetcode.cn/problems/convert-binary-number-in-a-linked-list-to-integer/)　·　简单　·　[题目与示例](QUESTIONS.md#708-二进制链表转整数)

- **最优解**　逐位扩展前缀　[Java](../algo-library/src/main/resources/lessons/ct708-fold.algo) · [C++](../algo-library/src/main/resources/cpp/ct708-fold.cpp) · [Python](../algo-library/src/main/resources/python/ct708-fold.py)
  - 每读入一个二进制位，已有前缀向左移动一位，数值等于乘二再加新位。一次从头遍历即可，无需预知链长。
- 确定最高位权后逐项相加　[Java](../algo-library/src/main/resources/lessons/ct708-weight.algo) · [C++](../algo-library/src/main/resources/cpp/ct708-weight.cpp) · [Python](../algo-library/src/main/resources/python/ct708-weight.py)

**CT 710 · 2 次**　[面试题 02.04 · 分割链表](https://leetcode.cn/problems/partition-list-lcci/)　·　中等　·　[题目与示例](QUESTIONS.md#710-分割链表)

- **最优解**　两个哨兵与双尾指针　[Java](../algo-library/src/main/resources/lessons/ct710-partition-list-tails.algo) · [C++](../algo-library/src/main/resources/cpp/ct710-partition-list-tails.cpp) · [Python](../algo-library/src/main/resources/python/ct710-partition-list-tails.py)
  - 分别用两条链收集小于 x 和不小于 x 的节点，每次只需在对应尾部接入，最后拼接。两组内部保序可以给出确定的合法结果。
- 原链内摘下小节点前插　[Java](../algo-library/src/main/resources/lessons/ct710-partition-list-splice.algo) · [C++](../algo-library/src/main/resources/cpp/ct710-partition-list-splice.cpp) · [Python](../algo-library/src/main/resources/python/ct710-partition-list-splice.py)

**CT 768 · 2 次**　[707 · 设计链表](https://leetcode.cn/problems/design-linked-list/)　·　中等　·　[题目与示例](QUESTIONS.md#768-设计链表)　·　[代码随想录](https://programmercarl.com/algo/linked-list/0707-design-linked-list.html)

- **最优解**　单链表哨兵定位前驱　[Java](../algo-library/src/main/resources/lessons/ct768-single.algo) · [C++](../algo-library/src/main/resources/cpp/ct768-single.cpp) · [Python](../algo-library/src/main/resources/python/ct768-single.py)
  - 固定哨兵让首位和中间位置的插删都能通过前驱完成，额外维护链长即可统一头插、尾插和按下标插入。
- 双哨兵就近定位　[Java](../algo-library/src/main/resources/lessons/ct768-double.algo) · [C++](../algo-library/src/main/resources/cpp/ct768-double.cpp) · [Python](../algo-library/src/main/resources/python/ct768-double.py)

**CT 1028 · 1 次**　[725 · 分隔链表](https://leetcode.cn/problems/split-linked-list-in-parts/)　·　中等　·　[题目与示例](QUESTIONS.md#1028-分隔链表)

- **最优解**　动态均分与顺序断链　[Java](../algo-library/src/main/resources/lessons/ct1028-ceil.algo) · [C++](../algo-library/src/main/resources/cpp/ct1028-ceil.cpp) · [Python](../algo-library/src/main/resources/python/ct1028-ceil.py)
  - 每次给当前段分配剩余节点数除以剩余段数的上取整，顺序走到段尾并断链。除返回的数组外只需常数空间。
- 节点索引与边界公式　[Java](../algo-library/src/main/resources/lessons/ct1028-index.algo) · [C++](../algo-library/src/main/resources/cpp/ct1028-index.cpp) · [Python](../algo-library/src/main/resources/python/ct1028-index.py)

**CT 1095 · 1 次**　[面试题 02.03 · 删除中间节点](https://leetcode.cn/problems/delete-middle-node-lcci/)　·　简单　·　[题目与示例](QUESTIONS.md#1095-删除中间节点)

- **最优解**　复制后继并跳过节点　[Java](../algo-library/src/main/resources/lessons/ct1095-delete-linked-copy.algo) · [C++](../algo-library/src/main/resources/cpp/ct1095-delete-linked-copy.cpp) · [Python](../algo-library/src/main/resources/python/ct1095-delete-linked-copy.py)
  - 只有待删除节点的引用，无法修改前驱。把后继值写到当前节点并越过后继即可删除目标值，后续节点无需整体移动。
- 依次前移后缀值并断尾　[Java](../algo-library/src/main/resources/lessons/ct1095-delete-linked-shift.algo) · [C++](../algo-library/src/main/resources/cpp/ct1095-delete-linked-shift.cpp) · [Python](../algo-library/src/main/resources/python/ct1095-delete-linked-shift.py)

## 滑动窗口

[返回分类索引](#分类索引)

**CT 1 · 1235 次**　[3 · 无重复字符的最长子串](https://leetcode.cn/problems/longest-substring-without-repeating-characters/)　·　中等　·　[题目与示例](QUESTIONS.md#001-无重复字符的最长子串)　·　[代码随想录](https://programmercarl.com/hot100/0003.longest-substring-without-repeating-characters.html)

- **最优解**　记录上次出现位置的滑动窗口　[Java](../algo-library/src/main/resources/lessons/unique.algo) · [C++](../algo-library/src/main/resources/cpp/unique.cpp) · [Python](../algo-library/src/main/resources/python/unique.py)
  - 右端每次只前进一步。记录字符上次出现的位置，重复时左端可以直接跳到冲突之后，无需逐个删除旧字符。
- 集合收缩窗口　[Java](../algo-library/src/main/resources/lessons/unique-set.algo) · [C++](../algo-library/src/main/resources/cpp/unique-set.cpp) · [Python](../algo-library/src/main/resources/python/unique-set.py)
- 固定起点逐个扩展　[Java](../algo-library/src/main/resources/lessons/unique-enum.algo) · [C++](../algo-library/src/main/resources/cpp/unique-enum.cpp) · [Python](../algo-library/src/main/resources/python/unique-enum.py)

**CT 53 · 136 次**　[76 · 最小覆盖子串](https://leetcode.cn/problems/minimum-window-substring/)　·　困难　·　[题目与示例](QUESTIONS.md#053-最小覆盖子串)　·　[代码随想录](https://programmercarl.com/hot100/0076.minimum-window-substring.html)

- **最优解**　计数与可收缩滑动窗口　[Java](../algo-library/src/main/resources/lessons/min-cover.algo) · [C++](../algo-library/src/main/resources/cpp/min-cover.cpp) · [Python](../algo-library/src/main/resources/python/min-cover.py)
  - 右端补齐缺口，满足需求后再收缩左端。两个指针都只前进，时间线性，直接扫描还可以省去相关下标表。
- 过滤无关字符后滑窗　[Java](../algo-library/src/main/resources/lessons/cover-filter.algo) · [C++](../algo-library/src/main/resources/cpp/cover-filter.cpp) · [Python](../algo-library/src/main/resources/python/cover-filter.py)
- 枚举左端并寻找首次覆盖　[Java](../algo-library/src/main/resources/lessons/cover-enum.algo) · [C++](../algo-library/src/main/resources/cpp/cover-enum.cpp) · [Python](../algo-library/src/main/resources/python/cover-enum.py)

**CT 90 · 74 次**　[209 · 长度最小的子数组](https://leetcode.cn/problems/minimum-size-subarray-sum/)　·　中等　·　[题目与示例](QUESTIONS.md#090-长度最小的子数组)　·　[代码随想录](https://programmercarl.com/algo/array/0209-minimum-size-subarray-sum.html)

- **最优解**　正数滑动窗口　[Java](../algo-library/src/main/resources/lessons/min-subarray.algo) · [C++](../algo-library/src/main/resources/cpp/min-subarray.cpp) · [Python](../algo-library/src/main/resources/python/min-subarray.py)
  - 所有元素为正，扩大窗口只会增加和，缩小只会减少和。左右指针分别至多走一遍，额外空间为常数。
- 前缀和与二分定位　[Java](../algo-library/src/main/resources/lessons/min-sub-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/min-sub-prefix.cpp) · [Python](../algo-library/src/main/resources/python/min-sub-prefix.py)
- 逐起点累加至达标　[Java](../algo-library/src/main/resources/lessons/min-sub-enum.algo) · [C++](../algo-library/src/main/resources/cpp/min-sub-enum.cpp) · [Python](../algo-library/src/main/resources/python/min-sub-enum.py)

**CT 181 · 29 次**　[1004 · 最大连续1的个数 III](https://leetcode.cn/problems/max-consecutive-ones-iii/)　·　中等　·　[题目与示例](QUESTIONS.md#181-最大连续1的个数-iii)

- **最优解**　维护至多 k 个零的窗口　[Java](../algo-library/src/main/resources/lessons/flip-ones-window.algo) · [C++](../algo-library/src/main/resources/cpp/flip-ones-window.cpp) · [Python](../algo-library/src/main/resources/python/flip-ones-window.py)
  - 右端向右扩张并统计零。超过修改预算就缩小左端，恢复可行后用当前窗口长度更新答案。某段能全部变成一，恰好等价于它含有不超过 k 个零。
- 零计数前缀和与二分　[Java](../algo-library/src/main/resources/lessons/flip-ones-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/flip-ones-prefix.cpp) · [Python](../algo-library/src/main/resources/python/flip-ones-prefix.py)

**CT 185 · 28 次**　[395 · 至少有K个重复字符的最长子串](https://leetcode.cn/problems/longest-substring-with-at-least-k-repeating-characters/)　·　中等　·　[题目与示例](QUESTIONS.md#185-至少有k个重复字符的最长子串)

- **最优解**　枚举不同字母数的滑动窗口　[Java](../algo-library/src/main/resources/lessons/repeat-atleast-window.algo) · [C++](../algo-library/src/main/resources/cpp/repeat-atleast-window.cpp) · [Python](../algo-library/src/main/resources/python/repeat-atleast-window.py)
  - 先固定允许出现的不同字母数。维持窗口内不同字母数不超过该目标，同时统计已经出现至少 k 次的种类数。任一合法最优窗口都有确定的字母种类数。
- 用低频字母分治切段　[Java](../algo-library/src/main/resources/lessons/repeat-atleast-split.algo) · [C++](../algo-library/src/main/resources/cpp/repeat-atleast-split.cpp) · [Python](../algo-library/src/main/resources/python/repeat-atleast-split.py)

**CT 241 · 20 次**　[567 · 字符串的排列](https://leetcode.cn/problems/permutation-in-string/)　·　中等　·　[题目与示例](QUESTIONS.md#241-字符串的排列)

- **最优解**　固定窗口维护缺失总数　[Java](../algo-library/src/main/resources/lessons/permutation-missing.algo) · [C++](../algo-library/src/main/resources/cpp/permutation-missing.cpp) · [Python](../algo-library/src/main/resources/python/permutation-missing.py)
  - 用差额数组记录还需要多少个各类字母，用 missing 记录尚缺的总个数。窗口只保留与模式等长的最近字符。加入一个尚缺的字母会使总缺口减一，移走必要字母时缺口加一。
- 遇到超额字符收缩窗口　[Java](../algo-library/src/main/resources/lessons/permutation-shrink.algo) · [C++](../algo-library/src/main/resources/cpp/permutation-shrink.cpp) · [Python](../algo-library/src/main/resources/python/permutation-shrink.py)

**CT 251 · 18 次**　[剑指 Offer 48 · LCR 167 · 最长不含重复字符的子字符串](https://leetcode.cn/problems/zui-chang-bu-han-zhong-fu-zi-fu-de-zi-zi-fu-chuan-lcof/)　·　中等　·　[题目与示例](QUESTIONS.md#251-最长不含重复字符的子字符串)

- **最优解**　记录上次出现位置的滑动窗口　[Java](../algo-library/src/main/resources/lessons/ct251-unique.algo) · [C++](../algo-library/src/main/resources/cpp/ct251-unique.cpp) · [Python](../algo-library/src/main/resources/python/ct251-unique.py)
  - 最长不含重复字符的子字符串与无重复字符的最长子串采用相同输入约定。右端每次只前进一步。记录字符上次出现的位置，重复时左端可以直接跳到冲突之后，无需逐个删除旧字符。
- 集合收缩窗口　[Java](../algo-library/src/main/resources/lessons/ct251-unique-set.algo) · [C++](../algo-library/src/main/resources/cpp/ct251-unique-set.cpp) · [Python](../algo-library/src/main/resources/python/ct251-unique-set.py)
- 固定起点逐个扩展　[Java](../algo-library/src/main/resources/lessons/ct251-unique-enum.algo) · [C++](../algo-library/src/main/resources/cpp/ct251-unique-enum.cpp) · [Python](../algo-library/src/main/resources/python/ct251-unique-enum.py)

**CT 266 · 16 次**　[438 · 找到字符串中所有字母异位词](https://leetcode.cn/problems/find-all-anagrams-in-a-string/)　·　中等　·　[题目与示例](QUESTIONS.md#266-找到字符串中所有字母异位词)　·　[代码随想录](https://programmercarl.com/hot100/0438.find-all-anagrams-in-a-string.html)

- **最优解**　差值表维护定长窗口　[Java](../algo-library/src/main/resources/lessons/anagrams.algo) · [C++](../algo-library/src/main/resources/cpp/anagrams.cpp) · [Python](../algo-library/src/main/resources/python/anagrams.py)
  - 字符进入和离开时只需改一个计数，移除归零键后，表为空就表示两边的字符频次完全相同。
- 计数不足时收缩可行窗口　[Java](../algo-library/src/main/resources/lessons/anagrams-variable.algo) · [C++](../algo-library/src/main/resources/cpp/anagrams-variable.cpp) · [Python](../algo-library/src/main/resources/python/anagrams-variable.py)

**CT 294 · 14 次**　[340 · 至多包含 K 个不同字符的最长子串](https://leetcode.cn/problems/longest-substring-with-at-most-k-distinct-characters/)　·　困难　·　[题目与示例](QUESTIONS.md#294-至多包含-k-个不同字符的最长子串)

- **最优解**　计数表维护合法窗口　[Java](../algo-library/src/main/resources/lessons/distinct-window-count.algo) · [C++](../algo-library/src/main/resources/cpp/distinct-window-count.cpp) · [Python](../algo-library/src/main/resources/python/distinct-window-count.py)
  - 用哈希表记录窗口内每个字符的次数。右端加入新字符后，如果不同字符太多就不断移出左端，直到种类数重新不超过 k。固定右端下，第一次恢复合法时左端最早，窗口也就最长。
- 逐起点维护不同字符集合　[Java](../algo-library/src/main/resources/lessons/distinct-window-starts.algo) · [C++](../algo-library/src/main/resources/cpp/distinct-window-starts.cpp) · [Python](../algo-library/src/main/resources/python/distinct-window-starts.py)

**CT 356 · 10 次**　[30 · 串联所有单词的子串](https://leetcode.cn/problems/substring-with-concatenation-of-all-words/)　·　困难　·　[题目与示例](QUESTIONS.md#356-串联所有单词的子串)

- **最优解**　按词长对齐的计数窗口　[Java](../algo-library/src/main/resources/lessons/concat-word-shifts.algo) · [C++](../algo-library/src/main/resources/cpp/concat-word-shifts.cpp) · [Python](../algo-library/src/main/resources/python/concat-word-shifts.py)
  - 把起点按除以词长的余数分组。每组中以整词移动窗口，遇到无效词清空，某个词超量就连续从左移出，直到所有频次合规。每次加入前窗口内都没有超额单词，因此加入后只需修复新词的数量。
- 逐起点校验词频　[Java](../algo-library/src/main/resources/lessons/concat-word-trial.algo) · [C++](../algo-library/src/main/resources/cpp/concat-word-trial.cpp) · [Python](../algo-library/src/main/resources/python/concat-word-trial.py)

**CT 387 · 9 次**　[159 · 至多包含两个不同字符的最长子串](https://leetcode.cn/problems/longest-substring-with-at-most-two-distinct-characters/)　·　中等　·　[题目与示例](QUESTIONS.md#387-至多包含两个不同字符的最长子串)

- **最优解**　维护末尾同字符段　[Java](../algo-library/src/main/resources/lessons/two-symbol-runs.algo) · [C++](../algo-library/src/main/resources/cpp/two-symbol-runs.cpp) · [Python](../algo-library/src/main/resources/python/two-symbol-runs.py)
  - 记录合法后缀长度以及它末尾连续相同字符的长度。读到第三种字符时，只保留之前的末尾同字符段，再接上这个新字符。若出现第三种字符，保留末段以外的任意一个更早字符就会同时包含三种。
- 计数窗口移出第三种字符　[Java](../algo-library/src/main/resources/lessons/two-symbol-count.algo) · [C++](../algo-library/src/main/resources/cpp/two-symbol-count.cpp) · [Python](../algo-library/src/main/resources/python/two-symbol-count.py)

**CT 390 · 8 次**　[424 · 替换后的最长重复字符](https://leetcode.cn/problems/longest-repeating-character-replacement/)　·　中等　·　[题目与示例](QUESTIONS.md#390-替换后的最长重复字符)

- **最优解**　历史最大频次与不回缩窗口　[Java](../algo-library/src/main/resources/lessons/replace-window-history.algo) · [C++](../algo-library/src/main/resources/cpp/replace-window-history.cpp) · [Python](../algo-library/src/main/resources/python/replace-window-history.py)
  - 保存窗口曾经见过的最高单字母频次。每轮加一个字符，若长度超过历史最高频次加 k，就把左端也右移一格。窗口长度只会保持或增加。只有历史最高频次真正增加或仍有替换预算时才能刷新长度。
- 枚举目标字母的精确窗口　[Java](../algo-library/src/main/resources/lessons/replace-window-letter.algo) · [C++](../algo-library/src/main/resources/cpp/replace-window-letter.cpp) · [Python](../algo-library/src/main/resources/python/replace-window-letter.py)

**CT 393 · 8 次**　[1658 · 将 x 减到 0 的最小操作数](https://leetcode.cn/problems/minimum-operations-to-reduce-x-to-zero/)　·　中等　·　[题目与示例](QUESTIONS.md#393-将-x-减到-0-的最小操作数)

- **最优解**　最长保留区间　[Java](../algo-library/src/main/resources/lessons/reduce-ends-window.algo) · [C++](../algo-library/src/main/resources/cpp/reduce-ends-window.cpp) · [Python](../algo-library/src/main/resources/python/reduce-ends-window.py)
  - 把从两端删除改为保留一段中间子数组。其和需要等于原数组总和减 x。正数使窗口和随右端加入而增大、随左端移出而减小，用滑动窗口求最长可保留长度。任意两端移除方案都唯一确定一个保留区间，反过来也成立。
- 枚举前缀与后缀和配对　[Java](../algo-library/src/main/resources/lessons/reduce-ends-suffix.algo) · [C++](../algo-library/src/main/resources/cpp/reduce-ends-suffix.cpp) · [Python](../algo-library/src/main/resources/python/reduce-ends-suffix.py)

**CT 431 · 6 次**　[992 · K 个不同整数的子数组](https://leetcode.cn/problems/subarrays-with-k-different-integers/)　·　困难　·　[题目与示例](QUESTIONS.md#431-k-个不同整数的子数组)

- **最优解**　两次至多计数相减　[Java](../algo-library/src/main/resources/lessons/exact-k-minus.algo) · [C++](../algo-library/src/main/resources/cpp/exact-k-minus.cpp) · [Python](../algo-library/src/main/resources/python/exact-k-minus.py)
  - 恰好 k 种的区间数等于至多 k 种的区间数减去至多 k−1 种的区间数。对每个上界单独滑动窗口，固定右端后把合法起点的数量加到总数。若一个窗口符合至多若干种的条件，它的任意后缀也满足。
- 单窗口记录可去掉的前缀　[Java](../algo-library/src/main/resources/lessons/exact-k-redundant.algo) · [C++](../algo-library/src/main/resources/cpp/exact-k-redundant.cpp) · [Python](../algo-library/src/main/resources/python/exact-k-redundant.py)

**CT 436 · 6 次**　[1493 · 删掉一个元素以后全为 1 的最长子数组](https://leetcode.cn/problems/longest-subarray-of-1s-after-deleting-one-element/)　·　中等　·　[题目与示例](QUESTIONS.md#436-删掉一个元素以后全为-1-的最长子数组)

- **最优解**　窗口内至多一个零　[Java](../algo-library/src/main/resources/lessons/delete-one-window.algo) · [C++](../algo-library/src/main/resources/cpp/delete-one-window.cpp) · [Python](../algo-library/src/main/resources/python/delete-one-window.py)
  - 寻找含至多一个零的最长连续窗口。窗口出现第二个零时从左收缩，恢复合法后把窗口长度减一作为本轮候选答案。若窗口中有一个零，去掉它即可连接两边的一；没有零时必须删掉一个一。
- 合并相邻两段连续一　[Java](../algo-library/src/main/resources/lessons/delete-one-runs.algo) · [C++](../algo-library/src/main/resources/cpp/delete-one-runs.cpp) · [Python](../algo-library/src/main/resources/python/delete-one-runs.py)

**CT 453 · 5 次**　[1423 · 可获得的最大点数](https://leetcode.cn/problems/maximum-points-you-can-obtain-from-cards/)　·　中等　·　[题目与示例](QUESTIONS.md#453-可获得的最大点数)

- **最优解**　从全取左侧到逐张换右侧　[Java](../algo-library/src/main/resources/lessons/card-ends-replace.algo) · [C++](../algo-library/src/main/resources/cpp/card-ends-replace.cpp) · [Python](../algo-library/src/main/resources/python/card-ends-replace.py)
  - 先取左边 k 张，再逐轮退回所取左边部分的最后一张，换成右侧还没选过的下一张牌。每次只改动两项，保留最大得分。任何合法方案都可唯一描述成取左端 i 张、右端 k−i 张，具体交替顺序不影响总分。
- 寻找中间最小定长窗口　[Java](../algo-library/src/main/resources/lessons/card-ends-complement.algo) · [C++](../algo-library/src/main/resources/cpp/card-ends-complement.cpp) · [Python](../algo-library/src/main/resources/python/card-ends-complement.py)

**CT 495 · 5 次**　[1031 · 两个非重叠子数组的最大和](https://leetcode.cn/problems/maximum-sum-of-two-non-overlapping-subarrays/)　·　中等　·　[题目与示例](QUESTIONS.md#495-两个非重叠子数组的最大和)

- **最优解**　双窗口滚动维护前段最优　[Java](../algo-library/src/main/resources/lessons/two-windows-rolling.algo) · [C++](../algo-library/src/main/resources/cpp/two-windows-rolling.cpp) · [Python](../algo-library/src/main/resources/python/two-windows-rolling.py)
  - 先固定第一段在左、第二段在右。右窗口向右滑一格时，左侧多出一个合法的前窗口，把它加入历史最大值，再与当前右窗口求和。最后交换长度重算。对任意固定的后窗口起点，历史最大值恰好覆盖所有在它之前结束的指定长度窗口。
- 前缀和与分割点两侧最优　[Java](../algo-library/src/main/resources/lessons/two-windows-split.algo) · [C++](../algo-library/src/main/resources/cpp/two-windows-split.cpp) · [Python](../algo-library/src/main/resources/python/two-windows-split.py)

**CT 508 · 4 次**　[713 · 乘积小于K的子数组](https://leetcode.cn/problems/subarray-product-less-than-k/)　·　中等　·　[题目与示例](QUESTIONS.md#508-乘积小于k的子数组)

- **最优解**　维护乘积的滑动窗口　[Java](../algo-library/src/main/resources/lessons/ct508-window.algo) · [C++](../algo-library/src/main/resources/cpp/ct508-window.cpp) · [Python](../algo-library/src/main/resources/python/ct508-window.py)
  - 数组只含正整数，向右扩展后，最早合法起点不会左移。维护乘积和两个边界可以一次统计多个区间，线性完成计数，无需保存所有子数组。
- 枚举起点并提前截断　[Java](../algo-library/src/main/resources/lessons/ct508-enumerate.algo) · [C++](../algo-library/src/main/resources/cpp/ct508-enumerate.cpp) · [Python](../algo-library/src/main/resources/python/ct508-enumerate.py)

**CT 511 · 4 次**　[1151 · 最少交换次数来组合所有的 1](https://leetcode.cn/problems/minimum-swaps-to-group-all-1s-together/)　·　中等　·　[题目与示例](QUESTIONS.md#511-最少交换次数来组合所有的-1)

- **最优解**　固定窗口统计缺口　[Java](../algo-library/src/main/resources/lessons/ct511-window.algo) · [C++](../algo-library/src/main/resources/cpp/ct511-window.cpp) · [Python](../algo-library/src/main/resources/python/ct511-window.py)
  - 所有 1 集中后恰好占据一段长度等于 1 的总数的区间。每个窗内的 0 都能和一个窗外的 1 交换，滚动统计最少缺口只需线性时间和常数额外空间。
- 按位置跨度保留最多的 1　[Java](../algo-library/src/main/resources/lessons/ct511-positions.algo) · [C++](../algo-library/src/main/resources/cpp/ct511-positions.cpp) · [Python](../algo-library/src/main/resources/python/ct511-positions.py)

**CT 553 · 4 次**　[1156 · 单字符重复子串的最大长度](https://leetcode.cn/problems/swap-for-longest-repeated-character-substring/)　·　中等　·　[题目与示例](QUESTIONS.md#553-单字符重复子串的最大长度)

- **最优解**　按目标字母限制一个异字符　[Java](../algo-library/src/main/resources/lessons/ct553-window.algo) · [C++](../algo-library/src/main/resources/cpp/ct553-window.cpp) · [Python](../algo-library/src/main/resources/python/ct553-window.py)
  - 对每个目标字母保留至多一个异字符的最长窗口。窗口长度还要受该字母在整串中的出现次数限制。字母表大小固定，因此总扫描量与串长成正比。
- 合并间隔一位的同字母段　[Java](../algo-library/src/main/resources/lessons/ct553-runs.algo) · [C++](../algo-library/src/main/resources/cpp/ct553-runs.cpp) · [Python](../algo-library/src/main/resources/python/ct553-runs.py)

**CT 611 · 3 次**　[904 · 水果成篮](https://leetcode.cn/problems/fruit-into-baskets/)　·　中等　·　[题目与示例](QUESTIONS.md#611-水果成篮)

- **最优解**　维护末尾同类水果段　[Java](../algo-library/src/main/resources/lessons/ct611-runs.algo) · [C++](../algo-library/src/main/resources/cpp/ct611-runs.cpp) · [Python](../algo-library/src/main/resources/python/ct611-runs.py)
  - 篮子只能装两种水果。记录最近一段相同水果的长度，遇到第三种时只保留该段再接新水果，单次扫描即可求出最长合法窗口。
- 计数窗口收缩左端　[Java](../algo-library/src/main/resources/lessons/ct611-count.algo) · [C++](../algo-library/src/main/resources/cpp/ct611-count.cpp) · [Python](../algo-library/src/main/resources/python/ct611-count.py)

**CT 697 · 2 次**　[1343 · 大小为 K 且平均值大于等于阈值的子数组数目](https://leetcode.cn/problems/number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold/)　·　中等　·　[题目与示例](QUESTIONS.md#697-大小为-k-且平均值大于等于阈值的子数组数目)

- **最优解**　固定长度滚动求和　[Java](../algo-library/src/main/resources/lessons/ct697-slide.algo) · [C++](../algo-library/src/main/resources/cpp/ct697-slide.cpp) · [Python](../algo-library/src/main/resources/python/ct697-slide.py)
  - 长度固定时，平均值达到阈值等价于总和至少为长度与阈值的乘积。每移动一格只需加一个数、减一个数，并用宽整数作精确比较。
- 相减两个前缀计算窗口和　[Java](../algo-library/src/main/resources/lessons/ct697-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct697-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct697-prefix.py)

**CT 744 · 2 次**　[面试题 17.18 · 最短超串](https://leetcode.cn/problems/shortest-supersequence-lcci/)　·　中等　·　[题目与示例](QUESTIONS.md#744-最短超串)

- **最优解**　维护覆盖种类并收缩窗口　[Java](../algo-library/src/main/resources/lessons/ct744-window.algo) · [C++](../algo-library/src/main/resources/cpp/ct744-window.cpp) · [Python](../algo-library/src/main/resources/python/ct744-window.py)
  - 用频数记录窗口内每个目标值出现的次数。窗口包含所有目标后就尽量收缩左端，每个位置至多入窗和移出各一次。只在长度严格变小时更新就能保留最早解。
- 按右端汇总各值最后位置　[Java](../algo-library/src/main/resources/lessons/ct744-latest.algo) · [C++](../algo-library/src/main/resources/cpp/ct744-latest.cpp) · [Python](../algo-library/src/main/resources/python/ct744-latest.py)

**CT 784 · 2 次**　[1208 · 尽可能使字符串相等](https://leetcode.cn/problems/get-equal-substrings-within-budget/)　·　中等　·　[题目与示例](QUESTIONS.md#784-尽可能使字符串相等)

- **最优解**　维护可行滑动窗口　[Java](../algo-library/src/main/resources/lessons/ct784-window.algo) · [C++](../algo-library/src/main/resources/cpp/ct784-window.cpp) · [Python](../algo-library/src/main/resources/python/ct784-window.py)
  - 每处修改代价都非负，右端扩展只会增加总开销，超出预算后必须移动左端。两端单向前进即可寻找最长连续区间。
- 前缀代价与二分起点　[Java](../algo-library/src/main/resources/lessons/ct784-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct784-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct784-prefix.py)

**CT 817 · 2 次**　[1100 · 长度为 K 的无重复字符子串](https://leetcode.cn/problems/find-k-length-substrings-with-no-repeated-characters/)　·　中等　·　[题目与示例](QUESTIONS.md#817-长度为-k-的无重复字符子串)

- **最优解**　最长无重复后缀　[Java](../algo-library/src/main/resources/lessons/ct817-last.algo) · [C++](../algo-library/src/main/resources/cpp/ct817-last.cpp) · [Python](../algo-library/src/main/resources/python/ct817-last.py)
  - 上一次相同字符出现的位置决定了无重复后缀最早能从哪里开始。每个右端只对应一个指定长度的候选，后缀足够长就能计数。
- 固定窗口频数　[Java](../algo-library/src/main/resources/lessons/ct817-fixed.algo) · [C++](../algo-library/src/main/resources/cpp/ct817-fixed.cpp) · [Python](../algo-library/src/main/resources/python/ct817-fixed.py)

**CT 842 · 2 次**　[362 · 敲击计数器](https://leetcode.cn/problems/design-hit-counter/)　·　中等　·　[题目与示例](QUESTIONS.md#842-敲击计数器)

- **最优解**　按秒合并与窗口淘汰　[Java](../algo-library/src/main/resources/lessons/ct842-window.algo) · [C++](../algo-library/src/main/resources/cpp/ct842-window.cpp) · [Python](../algo-library/src/main/resources/python/ct842-window.py)
  - 时间单调前进，过期记录必在队首。按秒合并后窗口最多存三百项，维护总次数便可直接回答，且每组记录只会过期一次。
- 有序日志二分定位　[Java](../algo-library/src/main/resources/lessons/ct842-history.algo) · [C++](../algo-library/src/main/resources/cpp/ct842-history.cpp) · [Python](../algo-library/src/main/resources/python/ct842-history.py)

**CT 844 · 2 次**　[220 · 存在重复元素 III](https://leetcode.cn/problems/contains-duplicate-iii/)　·　中等　·　[题目与示例](QUESTIONS.md#844-存在重复元素-iii)

- **最优解**　维护相邻值桶　[Java](../algo-library/src/main/resources/lessons/ct844-buckets.algo) · [C++](../algo-library/src/main/resources/cpp/ct844-buckets.cpp) · [Python](../algo-library/src/main/resources/python/ct844-buckets.py)
  - 按允许值差加一作为桶宽。合法数对只可能落在同一桶或相邻桶，再用滑动窗口保证下标距离，便能在期望线性时间内判断。
- 有界逐对检查　[Java](../algo-library/src/main/resources/lessons/ct844-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/ct844-pairs.cpp) · [Python](../algo-library/src/main/resources/python/ct844-pairs.py)

**CT 853 · 1 次**　[1477 · 找两个和为目标值且不重叠的子数组](https://leetcode.cn/problems/find-two-non-overlapping-sub-arrays-each-with-target-sum/)　·　中等　·　[题目与示例](QUESTIONS.md#853-找两个和为目标值且不重叠的子数组)

- **最优解**　滑动窗口与前缀最短长度　[Java](../algo-library/src/main/resources/lessons/ct853-window.algo) · [C++](../algo-library/src/main/resources/cpp/ct853-window.cpp) · [Python](../algo-library/src/main/resources/python/ct853-window.py)
  - 正整数保证每个右端点最多对应一个满足目标和的窗口。用滑动窗口找到它，再与起点之前的最短合法子数组合并，能在线性时间排除所有重叠。
- 前后缀哈希与切点枚举　[Java](../algo-library/src/main/resources/lessons/ct853-split.algo) · [C++](../algo-library/src/main/resources/cpp/ct853-split.cpp) · [Python](../algo-library/src/main/resources/python/ct853-split.py)

**CT 920 · 1 次**　[1234 · 替换子串得到平衡字符串](https://leetcode.cn/problems/replace-the-substring-for-balanced-string/)　·　中等　·　[题目与示例](QUESTIONS.md#920-替换子串得到平衡字符串)

- **最优解**　按窗口外频次收缩　[Java](../algo-library/src/main/resources/lessons/ct920-window.algo) · [C++](../algo-library/src/main/resources/cpp/ct920-window.cpp) · [Python](../algo-library/src/main/resources/python/ct920-window.py)
  - 一段子串可任意替换，窗口外的每种字符都不能超过四分之一配额。扩大窗口只会减少外部计数，满足条件后尽量缩短窗口，可在线性时间找到最短替换段。
- 前缀频数与二分替换长度　[Java](../algo-library/src/main/resources/lessons/ct920-binary.algo) · [C++](../algo-library/src/main/resources/cpp/ct920-binary.cpp) · [Python](../algo-library/src/main/resources/python/ct920-binary.py)

**CT 955 · 1 次**　[1052 · 爱生气的书店老板](https://leetcode.cn/problems/grumpy-bookstore-owner/)　·　中等　·　[题目与示例](QUESTIONS.md#955-爱生气的书店老板)

- **最优解**　固定满意数与滑动增益　[Java](../algo-library/src/main/resources/lessons/ct955-slide.algo) · [C++](../algo-library/src/main/resources/cpp/ct955-slide.cpp) · [Python](../algo-library/src/main/resources/python/ct955-slide.py)
  - 原本满意的顾客始终计入，使用技巧只增加窗口内原本不满意的顾客。定长窗口每次加入右端、移出左端即可维护新增人数。
- 双前缀表拼接三段　[Java](../algo-library/src/main/resources/lessons/ct955-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct955-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct955-prefix.py)

**CT 1104 · 1 次**　[1456 · 定长子串中元音的最大数目](https://leetcode.cn/problems/maximum-number-of-vowels-in-a-substring-of-given-length/)　·　中等　·　[题目与示例](QUESTIONS.md#1104-定长子串中元音的最大数目)

- **最优解**　滚动维护元音数　[Java](../algo-library/src/main/resources/lessons/ct1104-slide.algo) · [C++](../algo-library/src/main/resources/cpp/ct1104-slide.cpp) · [Python](../algo-library/src/main/resources/python/ct1104-slide.py)
  - 每次窗口右移一格只有一个字符进入、一个字符离开，按是否元音对计数加一或减一，就能在线性时间内比较全部等长子串。
- 用元音前缀和求差　[Java](../algo-library/src/main/resources/lessons/ct1104-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct1104-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct1104-prefix.py)

**CT 1136 · 1 次**　[643 · 子数组最大平均数 I](https://leetcode.cn/problems/maximum-average-subarray-i/)　·　简单　·　[题目与示例](QUESTIONS.md#1136-子数组最大平均数-i)

- **最优解**　定长滑动窗口　[Java](../algo-library/src/main/resources/lessons/fixed-window.algo) · [C++](../algo-library/src/main/resources/cpp/fixed-window.cpp) · [Python](../algo-library/src/main/resources/python/fixed-window.py)
  - 所有窗口长度相同，直接比较整数总和即可。固定窗口每移一格只更新进入与离开的两个值，扫描完再做一次浮点除法，节省空间且避免过早舍入。
- 前缀和枚举定长区间　[Java](../algo-library/src/main/resources/lessons/ct1136-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct1136-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct1136-prefix.py)

## 数组

[返回分类索引](#分类索引)

**CT 126 · 48 次**　[442 · 数组中重复的数据](https://leetcode.cn/problems/find-all-duplicates-in-an-array/)　·　中等　·　[题目与示例](QUESTIONS.md#126-数组中重复的数据)

- **最优解**　借用符号位标记　[Java](../algo-library/src/main/resources/lessons/duplicate-signs.algo) · [C++](../algo-library/src/main/resources/cpp/duplicate-signs.cpp) · [Python](../algo-library/src/main/resources/python/duplicate-signs.py)
  - 把数值 x 对应到下标 x−1。第一次访问时把那格改成负数，第二次访问时直接记入结果。原始数字全为正数，取绝对值总能恢复原数。
- 布尔表记录出现状态　[Java](../algo-library/src/main/resources/lessons/duplicate-presence.algo) · [C++](../algo-library/src/main/resources/cpp/duplicate-presence.cpp) · [Python](../algo-library/src/main/resources/python/duplicate-presence.py)

**CT 167 · 34 次**　[189 · 轮转数组](https://leetcode.cn/problems/rotate-array/)　·　中等　·　[题目与示例](QUESTIONS.md#167-轮转数组)　·　[代码随想录](https://programmercarl.com/algo/other/0189-rotate-array.html)

- **最优解**　三次反转　[Java](../algo-library/src/main/resources/lessons/rotate.algo) · [C++](../algo-library/src/main/resources/cpp/rotate.cpp) · [Python](../algo-library/src/main/resources/python/rotate.py)
  - 将右移量化到一个周期内，先整体反转再分别反转两段即可原地右移，额外空间为常数。
- 按新位置拷贝　[Java](../algo-library/src/main/resources/lessons/rotate-array-buffer.algo) · [C++](../algo-library/src/main/resources/cpp/rotate-array-buffer.cpp) · [Python](../algo-library/src/main/resources/python/rotate-array-buffer.py)

**CT 223 · 21 次**　[剑指 Offer 03 · LCR 120 · 数组中重复的数字](https://leetcode.cn/problems/shu-zu-zhong-zhong-fu-de-shu-zi-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#223-数组中重复的数字)

- **最优解**　原数组加 n 做标记　[Java](../algo-library/src/main/resources/lessons/first-dup-in-array.algo) · [C++](../algo-library/src/main/resources/cpp/first-dup-in-array.cpp) · [Python](../algo-library/src/main/resources/python/first-dup-in-array.py)
  - 把每个数字映射到同下标的格子。第一次见到该值就让对应格加 n，此后格值达到 n 表明曾见过它。读原数时对 n 取余。原值都严格小于 n，加 n 不会改变余数。
- 哈希集合记录已读值　[Java](../algo-library/src/main/resources/lessons/first-dup-set.algo) · [C++](../algo-library/src/main/resources/cpp/first-dup-set.cpp) · [Python](../algo-library/src/main/resources/python/first-dup-set.py)

**CT 262 · 17 次**　[674 · 最长连续递增序列](https://leetcode.cn/problems/longest-continuous-increasing-subsequence/)　·　简单　·　[题目与示例](QUESTIONS.md#262-最长连续递增序列)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/0674-longest-continuous-increasing-subsequence.html)

- **最优解**　单次扫描更新段首　[Java](../algo-library/src/main/resources/lessons/lcis-start.algo) · [C++](../algo-library/src/main/resources/cpp/lcis-start.cpp) · [Python](../algo-library/src/main/resources/python/lcis-start.py)
  - 用 start 表示当前递增段最早的可行起点。只要出现相等或下降，新的连续递增段就只能从当前项重新开始。若当前值更大，可直接接在此前最长递增后缀之后，否则任何包含前一个位置的连续段都不再严格递增。
- 按末尾位置动态规划　[Java](../algo-library/src/main/resources/lessons/lcis-ending.algo) · [C++](../algo-library/src/main/resources/cpp/lcis-ending.cpp) · [Python](../algo-library/src/main/resources/python/lcis-ending.py)

**CT 523 · 4 次**　[414 · 第三大的数](https://leetcode.cn/problems/third-maximum-number/)　·　简单　·　[题目与示例](QUESTIONS.md#523-第三大的数)

- **最优解**　维护三个不同的最大值　[Java](../algo-library/src/main/resources/lessons/ct523-podium.algo) · [C++](../algo-library/src/main/resources/cpp/ct523-podium.cpp) · [Python](../algo-library/src/main/resources/python/ct523-podium.py)
  - 只需保留三个不同的最大值，重复项跳过，新的候选按大小依次挤入。扫描一次后即可判断第三名是否存在，无需对整个数组排序。
- 排序后从大到小跳过重复值　[Java](../algo-library/src/main/resources/lessons/ct523-sort.algo) · [C++](../algo-library/src/main/resources/cpp/ct523-sort.cpp) · [Python](../algo-library/src/main/resources/python/ct523-sort.py)

**CT 647 · 3 次**　[66 · 加一](https://leetcode.cn/problems/plus-one/)　·　简单　·　[题目与示例](QUESTIONS.md#647-加一)

- **最优解**　从个位传播进位　[Java](../algo-library/src/main/resources/lessons/ct647-carry.algo) · [C++](../algo-library/src/main/resources/cpp/ct647-carry.cpp) · [Python](../algo-library/src/main/resources/python/ct647-carry.py)
  - 进位只会沿着末尾的一串九向左传播。遇到首个小于九的数字就可以直接返回，只有全九才需要更长的数组。
- 正向定位最后一个非九位　[Java](../algo-library/src/main/resources/lessons/ct647-pivot.algo) · [C++](../algo-library/src/main/resources/cpp/ct647-pivot.cpp) · [Python](../algo-library/src/main/resources/python/ct647-pivot.py)

**CT 690 · 2 次**　[1287 · 有序数组中出现次数超过25%的元素](https://leetcode.cn/problems/element-appearing-more-than-25-in-sorted-array/)　·　简单　·　[题目与示例](QUESTIONS.md#690-有序数组中出现次数超过25的元素)

- **最优解**　固定下标间距比较相等值　[Java](../algo-library/src/main/resources/lessons/ct690-gap.algo) · [C++](../algo-library/src/main/resources/cpp/ct690-gap.cpp) · [Python](../algo-library/src/main/resources/python/ct690-gap.py)
  - 有序数组里同一个值必定连续出现。相隔数组长度四分之一下取整的两个位置相等时，它们之间连同端点的出现次数就已经超过四分之一。
- 四分位候选与二分左界　[Java](../algo-library/src/main/resources/lessons/ct690-quartile.algo) · [C++](../algo-library/src/main/resources/cpp/ct690-quartile.cpp) · [Python](../algo-library/src/main/resources/python/ct690-quartile.py)

**CT 732 · 2 次**　[795 · 区间子数组个数](https://leetcode.cn/problems/number-of-subarrays-with-bounded-maximum/)　·　中等　·　[题目与示例](QUESTIONS.md#732-区间子数组个数)

- **最优解**　用两个最近位置限定起点　[Java](../algo-library/src/main/resources/lessons/ct732-last.algo) · [C++](../algo-library/src/main/resources/cpp/ct732-last.cpp) · [Python](../algo-library/src/main/resources/python/ct732-last.py)
  - 固定右端，起点必须越过最后一个超过上界的元素，又不能晚于最后一个达到下界的元素。只需两个下标即可一次计算该右端的全部贡献。
- 两个最大值上限计数相减　[Java](../algo-library/src/main/resources/lessons/ct732-subtract.algo) · [C++](../algo-library/src/main/resources/cpp/ct732-subtract.cpp) · [Python](../algo-library/src/main/resources/python/ct732-subtract.py)

**CT 742 · 2 次**　[1464 · 数组中两元素的最大乘积](https://leetcode.cn/problems/maximum-product-of-two-elements-in-an-array/)　·　简单　·　[题目与示例](QUESTIONS.md#742-数组中两元素的最大乘积)

- **最优解**　单次扫描保留两大值　[Java](../algo-library/src/main/resources/lessons/ct742-two.algo) · [C++](../algo-library/src/main/resources/cpp/ct742-two.cpp) · [Python](../algo-library/src/main/resources/python/ct742-two.py)
  - 所有数减一后均非负，增大任一因子都不会减小乘积。维护两个不同位置的最大值，最大值重复时也能分别选用。
- 枚举所有不同位置对　[Java](../algo-library/src/main/resources/lessons/ct742-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/ct742-pairs.cpp) · [Python](../algo-library/src/main/resources/python/ct742-pairs.py)

**CT 752 · 2 次**　[180 · 连续出现的数字](https://leetcode.cn/problems/consecutive-numbers/)　·　中等　·　[题目与示例](QUESTIONS.md#752-连续出现的数字)

- **最优解**　连续段计数　[Java](../algo-library/src/main/resources/lessons/ct752-run.algo) · [C++](../algo-library/src/main/resources/cpp/ct752-run.cpp) · [Python](../algo-library/src/main/resources/python/ct752-run.py) · [SQL](../algo-library/src/main/resources/sql/ct752-run.sql)
  - 日志已经按编号排序，只需维护当前相同数字的连续长度。首次达到三时登记该数字，再对结果去重排序，无需保留所有重复三元组。
- 三行窗口与排序去重　[Java](../algo-library/src/main/resources/lessons/ct752-windows.algo) · [C++](../algo-library/src/main/resources/cpp/ct752-windows.cpp) · [Python](../algo-library/src/main/resources/python/ct752-windows.py) · [SQL](../algo-library/src/main/resources/sql/ct752-windows.sql)

**CT 772 · 2 次**　[1375 · 灯泡开关 III](https://leetcode.cn/problems/number-of-times-binary-string-is-prefix-aligned/)　·　中等　·　[题目与示例](QUESTIONS.md#772-灯泡开关-iii)

- **最优解**　最右亮灯编号　[Java](../algo-library/src/main/resources/lessons/ct772-max.algo) · [C++](../algo-library/src/main/resources/cpp/ct772-max.cpp) · [Python](../algo-library/src/main/resources/python/ct772-max.py)
  - 每次开启的位置互不重复，因此只需维护最右亮灯编号。它恰好等于已亮灯数时，所有亮灯一定构成从一开始的完整前缀。
- 首个未亮位置　[Java](../algo-library/src/main/resources/lessons/ct772-gap.algo) · [C++](../algo-library/src/main/resources/cpp/ct772-gap.cpp) · [Python](../algo-library/src/main/resources/python/ct772-gap.py)

**CT 800 · 2 次**　[485 · 最大连续1的个数](https://leetcode.cn/problems/max-consecutive-ones/)　·　简单　·　[题目与示例](QUESTIONS.md#800-最大连续1的个数)

- **最优解**　维护以当前位置结尾的长度　[Java](../algo-library/src/main/resources/lessons/ct800-suffix.algo) · [C++](../algo-library/src/main/resources/cpp/ct800-suffix.cpp) · [Python](../algo-library/src/main/resources/python/ct800-suffix.py)
  - 连续一的长度只取决于上一位置的结尾长度和当前值，遇到零直接清空。每一步同步更新最大值即可，不需要额外数组。
- 测量相邻零之间的间隔　[Java](../algo-library/src/main/resources/lessons/ct800-gaps.algo) · [C++](../algo-library/src/main/resources/cpp/ct800-gaps.cpp) · [Python](../algo-library/src/main/resources/python/ct800-gaps.py)

**CT 837 · 2 次**　[1299 · 将每个元素替换为右侧最大元素](https://leetcode.cn/problems/replace-elements-with-greatest-element-on-right-side/)　·　简单　·　[题目与示例](QUESTIONS.md#837-将每个元素替换为右侧最大元素)

- **最优解**　逆向维护后缀最大值　[Java](../algo-library/src/main/resources/lessons/ct837-suffix.algo) · [C++](../algo-library/src/main/resources/cpp/ct837-suffix.cpp) · [Python](../algo-library/src/main/resources/python/ct837-suffix.py)
  - 从右向左访问时，更右侧的原始最大值已经算好。覆盖当前格前暂存旧值，就能在常数空间内更新下一步所需的最大值。
- 逐项扫描右侧　[Java](../algo-library/src/main/resources/lessons/ct837-scan.algo) · [C++](../algo-library/src/main/resources/cpp/ct837-scan.cpp) · [Python](../algo-library/src/main/resources/python/ct837-scan.py)

**CT 864 · 1 次**　[面试题 08.03 · 魔术索引](https://leetcode.cn/problems/magic-index-lcci/)　·　简单　·　[题目与示例](QUESTIONS.md#864-魔术索引)

- **最优解**　按当前值跳跃　[Java](../algo-library/src/main/resources/lessons/ct864-jump.algo) · [C++](../algo-library/src/main/resources/cpp/ct864-jump.cpp) · [Python](../algo-library/src/main/resources/python/ct864-jump.py)
  - 数组值不下降。若当前位置的值超过下标，下一个可能相等的位置至少是当前值，可一次跨过整段不可能的下标。
- 按下标逐项验证　[Java](../algo-library/src/main/resources/lessons/ct864-linear.algo) · [C++](../algo-library/src/main/resources/cpp/ct864-linear.cpp) · [Python](../algo-library/src/main/resources/python/ct864-linear.py)

**CT 911 · 1 次**　[1431 · 拥有最多糖果的孩子](https://leetcode.cn/problems/kids-with-the-greatest-number-of-candies/)　·　简单　·　[题目与示例](QUESTIONS.md#911-拥有最多糖果的孩子)

- **最优解**　共享最大值门槛　[Java](../algo-library/src/main/resources/lessons/ct911-max.algo) · [C++](../algo-library/src/main/resources/cpp/ct911-max.cpp) · [Python](../algo-library/src/main/resources/python/ct911-max.py)
  - 在每种假设中只有一个孩子得到额外糖果。所有人都能复用原来的最大值作为门槛，因而只需一次求最大值和一次逐人判断。
- 逐人排除反例　[Java](../algo-library/src/main/resources/lessons/ct911-compare.algo) · [C++](../algo-library/src/main/resources/cpp/ct911-compare.cpp) · [Python](../algo-library/src/main/resources/python/ct911-compare.py)

**CT 941 · 1 次**　[944 · 删列造序](https://leetcode.cn/problems/delete-columns-to-make-sorted/)　·　简单　·　[题目与示例](QUESTIONS.md#941-删列造序)

- **最优解**　逐列遇降即停　[Java](../algo-library/src/main/resources/lessons/ct941-vertical.algo) · [C++](../algo-library/src/main/resources/cpp/ct941-vertical.cpp) · [Python](../algo-library/src/main/resources/python/ct941-vertical.py)
  - 每列能否保留只由这一列决定。逐列比较相邻行，一旦发现下降，该列必删且只计一次，剩余行无需再检查。
- 按行标记失序列　[Java](../algo-library/src/main/resources/lessons/ct941-rows.algo) · [C++](../algo-library/src/main/resources/cpp/ct941-rows.cpp) · [Python](../algo-library/src/main/resources/python/ct941-rows.py)

**CT 974 · 1 次**　[163 · 缺失的区间](https://leetcode.cn/problems/missing-ranges/)　·　中等　·　[题目与示例](QUESTIONS.md#974-缺失的区间)

- **最优解**　追踪最小未处理值　[Java](../algo-library/src/main/resources/lessons/ct974-cursor.algo) · [C++](../algo-library/src/main/resources/cpp/ct974-cursor.cpp) · [Python](../algo-library/src/main/resources/python/ct974-cursor.py)
  - 有序数组中的每个已知数都能封闭前面的缺口。维护尚未处理的最小值即可逐个输出所有极大缺失区间，时间与实际数值跨度无关。
- 按已有中点分治　[Java](../algo-library/src/main/resources/lessons/ct974-split.algo) · [C++](../algo-library/src/main/resources/cpp/ct974-split.cpp) · [Python](../algo-library/src/main/resources/python/ct974-split.py)

**CT 1011 · 1 次**　[1566 · 重复至少 K 次且长度为 M 的模式](https://leetcode.cn/problems/detect-pattern-of-length-m-repeated-k-or-more-times/)　·　简单　·　[题目与示例](QUESTIONS.md#1011-重复至少-k-次且长度为-m-的模式)

- **最优解**　错位比较的连续长度　[Java](../algo-library/src/main/resources/lessons/ct1011-streak.algo) · [C++](../algo-library/src/main/resources/cpp/ct1011-streak.cpp) · [Python](../algo-library/src/main/resources/python/ct1011-streak.py)
  - 两个相邻模式块对应位置的距离刚好是 m。统计相距 m 的相等对的连续长度，便可同时处理所有可能的起点。
- 枚举起点对照首块　[Java](../algo-library/src/main/resources/lessons/ct1011-starts.algo) · [C++](../algo-library/src/main/resources/cpp/ct1011-starts.cpp) · [Python](../algo-library/src/main/resources/python/ct1011-starts.py)

**CT 1052 · 1 次**　[434 · 字符串中的单词数](https://leetcode.cn/problems/number-of-segments-in-a-string/)　·　简单　·　[题目与示例](QUESTIONS.md#1052-字符串中的单词数)

- **最优解**　检测单词起点　[Java](../algo-library/src/main/resources/lessons/ct1052-starts.algo) · [C++](../algo-library/src/main/resources/cpp/ct1052-starts.cpp) · [Python](../algo-library/src/main/resources/python/ct1052-starts.py)
  - 每段非空格字符都恰好有一个起点。比较当前位置与前一个字符即可计数，无需真的拆分或保存每个单词。
- 成段跳过空格与单词　[Java](../algo-library/src/main/resources/lessons/ct1052-skip.algo) · [C++](../algo-library/src/main/resources/cpp/ct1052-skip.cpp) · [Python](../algo-library/src/main/resources/python/ct1052-skip.py)

**CT 1068 · 1 次**　[228 · 汇总区间](https://leetcode.cn/problems/summary-ranges/)　·　中等　·　[题目与示例](QUESTIONS.md#1068-汇总区间)

- **最优解**　顺序扩展连续段　[Java](../algo-library/src/main/resources/lessons/ct1068-scan.algo) · [C++](../algo-library/src/main/resources/cpp/ct1068-scan.cpp) · [Python](../algo-library/src/main/resources/python/ct1068-scan.py)
  - 严格递增的整数数组里，两个相邻数之间有缺口就必须断开。顺序延伸每个连续区间，能够一次扫描得到全部最少区间。
- 二分定位首个缺口　[Java](../algo-library/src/main/resources/lessons/ct1068-binary.algo) · [C++](../algo-library/src/main/resources/cpp/ct1068-binary.cpp) · [Python](../algo-library/src/main/resources/python/ct1068-binary.py)

**CT 1075 · 1 次**　[849 · 到最近的人的最大距离](https://leetcode.cn/problems/maximize-distance-to-closest-person/)　·　简单　·　[题目与示例](QUESTIONS.md#1075-到最近的人的最大距离)

- **最优解**　两端与内部空段　[Java](../algo-library/src/main/resources/lessons/ct1075-gaps.algo) · [C++](../algo-library/src/main/resources/cpp/ct1075-gaps.cpp) · [Python](../algo-library/src/main/resources/python/ct1075-gaps.py)
  - 坐到两个有人座位之间时，距离受较近的一侧限制，最佳选择在中点。首尾空段只有单侧限制，分段扫描便可用常数空间求最大距离。
- 双向最近距离　[Java](../algo-library/src/main/resources/lessons/ct1075-passes.algo) · [C++](../algo-library/src/main/resources/cpp/ct1075-passes.cpp) · [Python](../algo-library/src/main/resources/python/ct1075-passes.py)

**CT 1125 · 1 次**　[927 · 三等分](https://leetcode.cn/problems/three-equal-parts/)　·　困难　·　[题目与示例](QUESTIONS.md#1125-三等分)

- **最优解**　按一的个数对齐有效位　[Java](../algo-library/src/main/resources/lessons/ct1125-ones.algo) · [C++](../algo-library/src/main/resources/cpp/ct1125-ones.cpp) · [Python](../algo-library/src/main/resources/python/ct1125-ones.py)
  - 非零情况下每段必须含相同数量的一。定位三段首个一后，最后一段的有效长度已固定，只需检查另外两段能否完整复制这段比特模式。
- 枚举边界比较去零位串　[Java](../algo-library/src/main/resources/lessons/ct1125-try.algo) · [C++](../algo-library/src/main/resources/cpp/ct1125-try.cpp) · [Python](../algo-library/src/main/resources/python/ct1125-try.py)

## 回溯

[返回分类索引](#分类索引)

**CT 35 · 188 次**　[93 · 复原 IP 地址](https://leetcode.cn/problems/restore-ip-addresses/)　·　中等　·　原新增　·　[题目与示例](QUESTIONS.md#035-复原-ip-地址)　·　[代码随想录](https://programmercarl.com/algo/backtracking/0093-restore-ip-addresses.html)

- **最优解**　剩余长度定界与分段回溯　[Java](../algo-library/src/main/resources/lessons/restore-ip.algo) · [C++](../algo-library/src/main/resources/cpp/restore-ip.cpp) · [Python](../algo-library/src/main/resources/python/restore-ip.py)
  - 四段长度和数值都有明确上限。每放下一段就检查剩余长度能否填满余下各段，尽早剪去不可能的分支。
- 枚举三个分隔点　[Java](../algo-library/src/main/resources/lessons/ip-cuts.algo) · [C++](../algo-library/src/main/resources/cpp/ip-cuts.cpp) · [Python](../algo-library/src/main/resources/python/ip-cuts.py)

**CT 42 · 154 次**　[22 · 括号生成](https://leetcode.cn/problems/generate-parentheses/)　·　中等　·　[题目与示例](QUESTIONS.md#042-括号生成)　·　[代码随想录](https://programmercarl.com/hot100/0022.generate-parentheses.html)

- **最优解**　合法前缀约束回溯　[Java](../algo-library/src/main/resources/lessons/parentheses.algo) · [C++](../algo-library/src/main/resources/cpp/parentheses.cpp) · [Python](../algo-library/src/main/resources/python/parentheses.py)
  - 只有仍可能完成合法括号串的前缀才继续递归。直接在路径缓冲中增删括号，避免保存所有较短长度的结果表。
- 按第一个配对括号分解　[Java](../algo-library/src/main/resources/lessons/parentheses-dp.algo) · [C++](../algo-library/src/main/resources/cpp/parentheses-dp.cpp) · [Python](../algo-library/src/main/resources/python/parentheses-dp.py)

**CT 58 · 108 次**　[78 · 子集](https://leetcode.cn/problems/subsets/)　·　中等　·　[题目与示例](QUESTIONS.md#058-子集)　·　[代码随想录](https://programmercarl.com/algo/backtracking/0078-subsets.html)

- **最优解**　递增下标回溯　[Java](../algo-library/src/main/resources/lessons/subsets.algo) · [C++](../algo-library/src/main/resources/cpp/subsets.cpp) · [Python](../algo-library/src/main/resources/python/subsets.py)
  - 结果本身就含有指数级的元素。按递增下标回溯可以在访问每个新前缀时直接收集子集，额外只保存当前路径和调用栈。
- 位掩码枚举　[Java](../algo-library/src/main/resources/lessons/subsets-bits.algo) · [C++](../algo-library/src/main/resources/cpp/subsets-bits.cpp) · [Python](../algo-library/src/main/resources/python/subsets-bits.py)
- 迭代复制扩展　[Java](../algo-library/src/main/resources/lessons/subsets-double.algo) · [C++](../algo-library/src/main/resources/cpp/subsets-double.cpp) · [Python](../algo-library/src/main/resources/python/subsets-double.py)

**CT 70 · 96 次**　[39 · 组合总和](https://leetcode.cn/problems/combination-sum/)　·　中等　·　[题目与示例](QUESTIONS.md#070-组合总和)　·　[代码随想录](https://programmercarl.com/algo/backtracking/0039-combination-sum.html)

- **最优解**　可重复选择的回溯　[Java](../algo-library/src/main/resources/lessons/combination-sum.algo) · [C++](../algo-library/src/main/resources/cpp/combination-sum.cpp) · [Python](../algo-library/src/main/resources/python/combination-sum.py)
  - 排序后沿非递减下标扩展，候选可以原位复用。超过剩余目标时停止这一层的后续尝试，省去无效组合与结果去重。
- 逐候选枚举使用次数　[Java](../algo-library/src/main/resources/lessons/combination-count.algo) · [C++](../algo-library/src/main/resources/cpp/combination-count.cpp) · [Python](../algo-library/src/main/resources/python/combination-count.py)

**CT 104 · 61 次**　[79 · 单词搜索](https://leetcode.cn/problems/word-search/)　·　中等　·　[题目与示例](QUESTIONS.md#104-单词搜索)　·　[代码随想录](https://programmercarl.com/hot100/0079.word-search.html)

- **最优解**　字母频次剪枝与原地回溯　[Java](../algo-library/src/main/resources/lessons/word-search.algo) · [C++](../algo-library/src/main/resources/cpp/word-search.cpp) · [Python](../algo-library/src/main/resources/python/word-search.py)
  - 字符总数不足时可以立即拒绝，原地标记能在搜索时避免复制整张网格，回溯后完整恢复。
- 位掩码记录已访问格　[Java](../algo-library/src/main/resources/lessons/word-search-mask.algo) · [C++](../algo-library/src/main/resources/cpp/word-search-mask.cpp) · [Python](../algo-library/src/main/resources/python/word-search-mask.py)

**CT 117 · 55 次**　[40 · 组合总和 II](https://leetcode.cn/problems/combination-sum-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#117-组合总和-ii)　·　[代码随想录](https://programmercarl.com/algo/backtracking/0040-combination-sum-ii.html)

- **最优解**　排序后同层跳重　[Java](../algo-library/src/main/resources/lessons/combo-once.algo) · [C++](../algo-library/src/main/resources/cpp/combo-once.cpp) · [Python](../algo-library/src/main/resources/python/combo-once.py)
  - 排序后从前往后选，在同一层只展开同值的第一个候选。选定后下层从下一下标开始。跳过同层的相同数字只去掉了相同前缀的重复选择。
- 按相等段枚举使用个数　[Java](../algo-library/src/main/resources/lessons/combo-groups.algo) · [C++](../algo-library/src/main/resources/cpp/combo-groups.cpp) · [Python](../algo-library/src/main/resources/python/combo-groups.py)

**CT 177 · 30 次**　[679 · 24 点游戏](https://leetcode.cn/problems/24-game/)　·　困难　·　[题目与示例](QUESTIONS.md#177-24-点游戏)

- **最优解**　按表达式分组复用两牌结果　[Java](../algo-library/src/main/resources/lessons/make24-groups.algo) · [C++](../algo-library/src/main/resources/cpp/make24-groups.cpp) · [Python](../algo-library/src/main/resources/python/make24-groups.py)
  - 预先列出任意两张牌能生成的值。最后一步只有两种划分，或者两张对两张，或者三张对一张。分别尝试这两类表达式。二元表达式根节点的两棵子树必然各含一张以上的牌。
- 任选两数合并递归　[Java](../algo-library/src/main/resources/lessons/make24-merge.algo) · [C++](../algo-library/src/main/resources/cpp/make24-merge.cpp) · [Python](../algo-library/src/main/resources/python/make24-merge.py)

**CT 184 · 28 次**　[17 · 电话号码的字母组合](https://leetcode.cn/problems/letter-combinations-of-a-phone-number/)　·　中等　·　[题目与示例](QUESTIONS.md#184-电话号码的字母组合)　·　[代码随想录](https://programmercarl.com/algo/backtracking/0017-letter-combinations-of-a-phone-number.html)

- **最优解**　按键逐层选择字母　[Java](../algo-library/src/main/resources/lessons/phone.algo) · [C++](../algo-library/src/main/resources/cpp/phone.cpp) · [Python](../algo-library/src/main/resources/python/phone.py)
  - 长度固定的路径每次只改一格，可以沿各按键直接枚举答案，除返回值之外仅保留当前选择。
- 按键逐层扩展　[Java](../algo-library/src/main/resources/lessons/phone-layer.algo) · [C++](../algo-library/src/main/resources/cpp/phone-layer.cpp) · [Python](../algo-library/src/main/resources/python/phone-layer.py)

**CT 190 · 27 次**　[51 · N皇后](https://leetcode.cn/problems/n-queens/)　·　困难　·　[题目与示例](QUESTIONS.md#190-n皇后)　·　[代码随想录](https://programmercarl.com/algo/backtracking/0051-n-queens.html)

- **最优解**　位掩码枚举合法列　[Java](../algo-library/src/main/resources/lessons/nqueens-bits.algo) · [C++](../algo-library/src/main/resources/cpp/nqueens-bits.cpp) · [Python](../algo-library/src/main/resources/python/nqueens-bits.py)
  - 把列和斜线的冲突压到三个位掩码里，逐次取出最低的可用位试放皇后。每深入一行，左右斜线的冲突各移动一列。
- 列和两条对角线去重　[Java](../algo-library/src/main/resources/lessons/n-queens.algo) · [C++](../algo-library/src/main/resources/cpp/n-queens.cpp) · [Python](../algo-library/src/main/resources/python/n-queens.py)

**CT 240 · 20 次**　[37 · 解数独](https://leetcode.cn/problems/sudoku-solver/)　·　困难　·　[题目与示例](QUESTIONS.md#240-解数独)　·　[代码随想录](https://programmercarl.com/algo/backtracking/0037-sudoku-solver.html)

- **最优解**　最少候选优先与位掩码　[Java](../algo-library/src/main/resources/lessons/sudoku-mrv.algo) · [C++](../algo-library/src/main/resources/cpp/sudoku-mrv.cpp) · [Python](../algo-library/src/main/resources/python/sudoku-mrv.py)
  - 将每行、每列、每宫的已用数字分别压缩成九位整数。每次挑选候选最少的空格，逐一取出最低置位尝试，失败后恢复现场。该格合法数字恰好是行、列、宫已用集合并集的补集。
- 候选表传播与单值优先　[Java](../algo-library/src/main/resources/lessons/sudoku-forward.algo) · [C++](../algo-library/src/main/resources/cpp/sudoku-forward.cpp) · [Python](../algo-library/src/main/resources/python/sudoku-forward.py)

**CT 252 · 18 次**　[301 · 删除无效的括号](https://leetcode.cn/problems/remove-invalid-parentheses/)　·　困难　·　[题目与示例](QUESTIONS.md#252-删除无效的括号)

- **最优解**　统计最少删除数后回溯　[Java](../algo-library/src/main/resources/lessons/remove-brackets-dfs.algo) · [C++](../algo-library/src/main/resources/cpp/remove-brackets-dfs.cpp) · [Python](../algo-library/src/main/resources/python/remove-brackets-dfs.py)
  - 先扫描得到必须删去的左右括号数量。搜索时仅在该方向仍有删除额度时分支，保留右括号之前还须有可匹配的左括号。前缀中无法配对的右括号一定要删，最后剩下的左括号也必须删。
- 按删除数逐层扩展　[Java](../algo-library/src/main/resources/lessons/remove-brackets-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/remove-brackets-bfs.cpp) · [Python](../algo-library/src/main/resources/python/remove-brackets-bfs.py)

**CT 271 · 16 次**　[77 · 组合](https://leetcode.cn/problems/combinations/)　·　中等　·　[题目与示例](QUESTIONS.md#271-组合)　·　[代码随想录](https://programmercarl.com/algo/backtracking/0077-combinations.html)

- **最优解**　按剩余位置剪枝　[Java](../algo-library/src/main/resources/lessons/combine.algo) · [C++](../algo-library/src/main/resources/cpp/combine.cpp) · [Python](../algo-library/src/main/resources/python/combine.py)
  - 枚举时保留足够的候选来填后续位置，跳过无法完成的前缀，直接输出字典序组合。
- 递增下标的字典序后继　[Java](../algo-library/src/main/resources/lessons/combine-next.algo) · [C++](../algo-library/src/main/resources/cpp/combine-next.cpp) · [Python](../algo-library/src/main/resources/python/combine-next.py)

**CT 274 · 15 次**　[306 · 累加数](https://leetcode.cn/problems/additive-number/)　·　中等　·　[题目与示例](QUESTIONS.md#274-累加数)

- **最优解**　枚举前两项与竖式加法　[Java](../algo-library/src/main/resources/lessons/additive-string.algo) · [C++](../algo-library/src/main/resources/cpp/additive-string.cpp) · [Python](../algo-library/src/main/resources/python/additive-string.py)
  - 只枚举最初的两个切分点。它们确定后，下一项是唯一的十进制和，用竖式加法得到文本，逐项核对剩余字符串。初始两项决定后续全部值，若下一段与计算出的和不相等就不可能继续。
- 逐位构造与和上界剪枝　[Java](../algo-library/src/main/resources/lessons/additive-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/additive-prefix.cpp) · [Python](../algo-library/src/main/resources/python/additive-prefix.py)

**CT 286 · 15 次**　[131 · 分割回文串](https://leetcode.cn/problems/palindrome-partitioning/)　·　中等　·　[题目与示例](QUESTIONS.md#286-分割回文串)　·　[代码随想录](https://programmercarl.com/algo/backtracking/0131-palindrome-partitioning.html)

- **最优解**　回文表与路径回溯　[Java](../algo-library/src/main/resources/lessons/palindrome-cut.algo) · [C++](../algo-library/src/main/resources/cpp/palindrome-cut.cpp) · [Python](../algo-library/src/main/resources/python/palindrome-cut.py)
  - 预处理使任意区间的回文判断只需一次查表。递归只扩展已经确定为回文的片段，避免在相同区间上反复扫描。
- 双指针按需判断回文　[Java](../algo-library/src/main/resources/lessons/palindrome-on-demand.algo) · [C++](../algo-library/src/main/resources/cpp/palindrome-on-demand.cpp) · [Python](../algo-library/src/main/resources/python/palindrome-on-demand.py)

**CT 339 · 12 次**　[面试题 08.12 · 八皇后](https://leetcode.cn/problems/eight-queens-lcci/)　·　困难　·　[题目与示例](QUESTIONS.md#339-八皇后)

- **最优解**　位掩码枚举合法列　[Java](../algo-library/src/main/resources/lessons/ct339-nqueens-bits.algo) · [C++](../algo-library/src/main/resources/cpp/ct339-nqueens-bits.cpp) · [Python](../algo-library/src/main/resources/python/ct339-nqueens-bits.py)
  - 八皇后每行只选择一个位置。利用三组位标记同时排除已经占用的列与两条对角线，只枚举剩余的合法列。每找到一组八行都合法的位置，就复制棋盘加入答案。
- 按列和两组斜线回溯　[Java](../algo-library/src/main/resources/lessons/ct339-n-queens.algo) · [C++](../algo-library/src/main/resources/cpp/ct339-n-queens.cpp) · [Python](../algo-library/src/main/resources/python/ct339-n-queens.py)

**CT 370 · 10 次**　[剑指 Offer 12 · LCR 129 · 矩阵中的路径](https://leetcode.cn/problems/ju-zhen-zhong-de-lu-jing-lcof/)　·　中等　·　[题目与示例](QUESTIONS.md#370-矩阵中的路径)

- **最优解**　字母频次剪枝与原地回溯　[Java](../algo-library/src/main/resources/lessons/ct370-word-search.algo) · [C++](../algo-library/src/main/resources/cpp/ct370-word-search.cpp) · [Python](../algo-library/src/main/resources/python/ct370-word-search.py)
  - 矩阵中的路径沿用「单词搜索」的输入约定。字符总数不足时可以立即拒绝，原地标记能在搜索时避免复制整张网格，回溯后完整恢复。
- 位掩码记录已访问格　[Java](../algo-library/src/main/resources/lessons/ct370-word-search-mask.algo) · [C++](../algo-library/src/main/resources/cpp/ct370-word-search-mask.cpp) · [Python](../algo-library/src/main/resources/python/ct370-word-search-mask.py)

**CT 463 · 5 次**　[90 · 子集 II](https://leetcode.cn/problems/subsets-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#463-子集-ii)　·　[代码随想录](https://programmercarl.com/algo/backtracking/0090-subsets-ii.html)

- **最优解**　按值分组枚举选取次数　[Java](../algo-library/src/main/resources/lessons/subsets-multi-group.algo) · [C++](../algo-library/src/main/resources/cpp/subsets-multi-group.cpp) · [Python](../algo-library/src/main/resources/python/subsets-multi-group.py)
  - 排序后，把相等的值看成一组。从最大值组向前，依次选择零份、一份直到取满，递归到下一组。到达末尾时复制路径并转成升序。一个子集唯一对应每种不同值各取几次。
- 只扩展上一轮新增的子集　[Java](../algo-library/src/main/resources/lessons/subsets-multi-delta.algo) · [C++](../algo-library/src/main/resources/cpp/subsets-multi-delta.cpp) · [Python](../algo-library/src/main/resources/python/subsets-multi-delta.py)

**CT 556 · 4 次**　[980 · 不同路径 III](https://leetcode.cn/problems/unique-paths-iii/)　·　困难　·　[题目与示例](QUESTIONS.md#556-不同路径-iii)

- **最优解**　显式栈回溯所有路线　[Java](../algo-library/src/main/resources/lessons/ct556-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct556-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct556-stack.py)
  - 教学网格较小，按路径回溯只需线性深度的栈。每次选择还未走过的相邻格，抵达终点即可核对覆盖范围，省去保存全部状态组合的代价。
- 按访问集合合并路径数　[Java](../algo-library/src/main/resources/lessons/ct556-states.algo) · [C++](../algo-library/src/main/resources/cpp/ct556-states.cpp) · [Python](../algo-library/src/main/resources/python/ct556-states.py)

**CT 753 · 2 次**　[1219 · 黄金矿工](https://leetcode.cn/problems/path-with-maximum-gold/)　·　中等　·　[题目与示例](QUESTIONS.md#753-黄金矿工)

- **最优解**　显式栈回溯　[Java](../algo-library/src/main/resources/lessons/ct753-path.algo) · [C++](../algo-library/src/main/resources/cpp/ct753-path.cpp) · [Python](../algo-library/src/main/resources/python/ct753-path.py)
  - 选择任意金矿为起点，沿未访问的相邻金矿继续深入。路径不能重复经过同一格，随退栈恢复占用标记即可在不同候选之间重用位置。
- 集合状态合并　[Java](../algo-library/src/main/resources/lessons/ct753-masks.algo) · [C++](../algo-library/src/main/resources/cpp/ct753-masks.cpp) · [Python](../algo-library/src/main/resources/python/ct753-masks.py)

**CT 997 · 1 次**　[267 · 回文排列 II](https://leetcode.cn/problems/palindrome-permutation-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#997-回文排列-ii)

- **最优解**　按剩余频次回溯半串　[Java](../algo-library/src/main/resources/lessons/ct997-choose.algo) · [C++](../algo-library/src/main/resources/cpp/ct997-choose.cpp) · [Python](../algo-library/src/main/resources/python/ct997-choose.py)
  - 回文由左半串和可能存在的中心字符唯一确定。只对成对字符的半份频次做选择，重复字母共用同一候选位置，从根源上避免产生相同排列。
- 逐份插入与集合去重　[Java](../algo-library/src/main/resources/lessons/ct997-insert.algo) · [C++](../algo-library/src/main/resources/cpp/ct997-insert.cpp) · [Python](../algo-library/src/main/resources/python/ct997-insert.py)

**CT 1009 · 1 次**　[988 · 从叶结点开始的最小字符串](https://leetcode.cn/problems/smallest-string-starting-from-leaf/)　·　中等　·　[题目与示例](QUESTIONS.md#1009-从叶结点开始的最小字符串)

- **最优解**　共享路径回溯　[Java](../algo-library/src/main/resources/lessons/ct1009-path.algo) · [C++](../algo-library/src/main/resources/cpp/ct1009-path.cpp) · [Python](../algo-library/src/main/resources/python/ct1009-path.py)
  - 维护一条从根到当前节点的路径。只有到叶子时才逆序读取完整候选并进行字典序比较，回溯后兄弟分支就能复用同一条路径。
- 父节点表逆向读取　[Java](../algo-library/src/main/resources/lessons/ct1009-parents.algo) · [C++](../algo-library/src/main/resources/cpp/ct1009-parents.cpp) · [Python](../algo-library/src/main/resources/python/ct1009-parents.py)

## 单调栈

[返回分类索引](#分类索引)

**CT 101 · 65 次**　[739 · 每日温度](https://leetcode.cn/problems/daily-temperatures/)　·　中等　·　[题目与示例](QUESTIONS.md#101-每日温度)　·　[代码随想录](https://programmercarl.com/algo/monotonic-stack/0739-daily-temperatures.html)

- **最优解**　递减栈等待更暖日　[Java](../algo-library/src/main/resources/lessons/daily.algo) · [C++](../algo-library/src/main/resources/cpp/daily.cpp) · [Python](../algo-library/src/main/resources/python/daily.py)
  - 索引入栈后只在首次升温时弹出，每天至多各入栈和出栈一次，逆序也只需线性时间。
- 沿等待天数向后跳　[Java](../algo-library/src/main/resources/lessons/daily-skip.algo) · [C++](../algo-library/src/main/resources/cpp/daily-skip.cpp) · [Python](../algo-library/src/main/resources/python/daily-skip.py)
- 逐日向右寻找　[Java](../algo-library/src/main/resources/lessons/daily-brute.algo) · [C++](../algo-library/src/main/resources/cpp/daily-brute.cpp) · [Python](../algo-library/src/main/resources/python/daily-brute.py)

**CT 115 · 55 次**　[402 · 移掉K位数字](https://leetcode.cn/problems/remove-k-digits/)　·　中等　·　[题目与示例](QUESTIONS.md#115-移掉k位数字)

- **最优解**　单调栈贪心删除　[Java](../algo-library/src/main/resources/lessons/digits-monostack.algo) · [C++](../algo-library/src/main/resources/cpp/digits-monostack.cpp) · [Python](../algo-library/src/main/resources/python/digits-monostack.py)
  - 当前数字比尾部小时，优先删掉前面更大的高位。若删完所有逆序处后仍有额度，直接从尾部删除。同样长度的数字串由第一个不同位决定大小。
- 逐位选择可达范围的最小值　[Java](../algo-library/src/main/resources/lessons/digits-greedy-range.algo) · [C++](../algo-library/src/main/resources/cpp/digits-greedy-range.cpp) · [Python](../algo-library/src/main/resources/python/digits-greedy-range.py)

**CT 175 · 31 次**　[85 · 最大矩形](https://leetcode.cn/problems/maximal-rectangle/)　·　困难　·　[题目与示例](QUESTIONS.md#175-最大矩形)

- **最优解**　逐行柱状图与单调栈　[Java](../algo-library/src/main/resources/lessons/max-rect-stack.algo) · [C++](../algo-library/src/main/resources/cpp/max-rect-stack.cpp) · [Python](../algo-library/src/main/resources/python/max-rect-stack.py)
  - 把当前行作为矩形底边，更新每列向上连续的 1 的高度。把高度看成柱状图，遇到更矮的柱子就结算弹出项的最大面积。每个全 1 矩形都有唯一底边。
- 动态维护左右可扩展界　[Java](../algo-library/src/main/resources/lessons/max-rect-bounds.algo) · [C++](../algo-library/src/main/resources/cpp/max-rect-bounds.cpp) · [Python](../algo-library/src/main/resources/python/max-rect-bounds.py)

**CT 183 · 28 次**　[316 · 去除重复字母](https://leetcode.cn/problems/remove-duplicate-letters/)　·　中等　·　[题目与示例](QUESTIONS.md#183-去除重复字母)

- **最优解**　剩余计数与单调栈　[Java](../algo-library/src/main/resources/lessons/dedup-letters-stack.algo) · [C++](../algo-library/src/main/resources/cpp/dedup-letters-stack.cpp) · [Python](../algo-library/src/main/resources/python/dedup-letters-stack.py)
  - 先统计每个字母还会出现多少次。新字母到来时，依次撤销栈顶中比它大且以后仍能补回的字母，已入栈的字母不重复加入。能补回的较大栈顶换到更小字母之后，可以严格减小字典序。
- 找最早截止点再选最小字母　[Java](../algo-library/src/main/resources/lessons/dedup-letters-front.algo) · [C++](../algo-library/src/main/resources/cpp/dedup-letters-front.cpp) · [Python](../algo-library/src/main/resources/python/dedup-letters-front.py)

**CT 193 · 26 次**　[84 · 柱状图中最大的矩形](https://leetcode.cn/problems/largest-rectangle-in-histogram/)　·　困难　·　[题目与示例](QUESTIONS.md#193-柱状图中最大的矩形)　·　[代码随想录](https://programmercarl.com/algo/monotonic-stack/0084-largest-rectangle-in-histogram.html)

- **最优解**　递增栈确定左右边界　[Java](../algo-library/src/main/resources/lessons/histogram.algo) · [C++](../algo-library/src/main/resources/cpp/histogram.cpp) · [Python](../algo-library/src/main/resources/python/histogram.py)
  - 栈中下标对应的高度递增，遇到更低的柱就能确定被弹出柱子的最大宽度，每根柱各进出一次。
- 固定左端维护最低柱　[Java](../algo-library/src/main/resources/lessons/histogram-expand.algo) · [C++](../algo-library/src/main/resources/cpp/histogram-expand.cpp) · [Python](../algo-library/src/main/resources/python/histogram-expand.py)

**CT 215 · 22 次**　[503 · 下一个更大元素 II](https://leetcode.cn/problems/next-greater-element-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#215-下一个更大元素-ii)　·　[代码随想录](https://programmercarl.com/algo/monotonic-stack/0503-next-greater-element-ii.html)

- **最优解**　两遍扫描待解决下标　[Java](../algo-library/src/main/resources/lessons/next-ring-stack.algo) · [C++](../algo-library/src/main/resources/cpp/next-ring-stack.cpp) · [Python](../algo-library/src/main/resources/python/next-ring-stack.py)
  - 把环视作重复两次的数组。第一遍把等待答案的下标入栈，两遍都用当前值解决所有更小的栈顶，第二遍只出栈。栈中保存的下标此前均未遇到更大的值。
- 从每个位置单独绕环　[Java](../algo-library/src/main/resources/lessons/next-ring-direct.algo) · [C++](../algo-library/src/main/resources/cpp/next-ring-direct.cpp) · [Python](../algo-library/src/main/resources/python/next-ring-direct.py)

**CT 260 · 17 次**　[剑指 Offer 33 · LCR 152 · 二叉搜索树的后序遍历序列](https://leetcode.cn/problems/er-cha-sou-suo-shu-de-hou-xu-bian-li-xu-lie-lcof/)　·　中等　·　[题目与示例](QUESTIONS.md#260-二叉搜索树的后序遍历序列)

- **最优解**　倒序单调栈与祖先上界　[Java](../algo-library/src/main/resources/lessons/postorder-check-stack.algo) · [C++](../algo-library/src/main/resources/cpp/postorder-check-stack.cpp) · [Python](../algo-library/src/main/resources/python/postorder-check-stack.py)
  - 逆序扫描就得到根、右、左的访问次序。用栈保存尚可能进入其左子树的祖先。新值小于栈顶时连续回退，最后弹出的值是新的上界。一旦进入某个祖先的左子树，后续属于这一部分的值必须比该祖先小。
- 递归按根划分左右段　[Java](../algo-library/src/main/resources/lessons/postorder-check-ranges.algo) · [C++](../algo-library/src/main/resources/cpp/postorder-check-ranges.cpp) · [Python](../algo-library/src/main/resources/python/postorder-check-ranges.py)

**CT 351 · 11 次**　[456 · 132模式](https://leetcode.cn/problems/132-pattern/)　·　中等　·　[题目与示例](QUESTIONS.md#351-132模式)

- **最优解**　逆序维护可用的中间值　[Java](../algo-library/src/main/resources/lessons/pattern-middle-stack.algo) · [C++](../algo-library/src/main/resources/cpp/pattern-middle-stack.cpp) · [Python](../algo-library/src/main/resources/python/pattern-middle-stack.py)
  - 从右到左维护一个递减栈。当前值比栈顶大时，它能当作中间位置的高峰，弹出的值就可以当作第三项。保留最大的第三项候选。每个被弹出的数右侧身份已经确定，且左边确有一个更大值。
- 固定峰顶并扫描后缀　[Java](../algo-library/src/main/resources/lessons/pattern-peak-enum.algo) · [C++](../algo-library/src/main/resources/cpp/pattern-peak-enum.cpp) · [Python](../algo-library/src/main/resources/python/pattern-peak-enum.py)

**CT 352 · 11 次**　[907 · 子数组的最小值之和](https://leetcode.cn/problems/sum-of-subarray-minimums/)　·　中等　·　[题目与示例](QUESTIONS.md#352-子数组的最小值之和)

- **最优解**　弹栈时结算左右端点选择数　[Java](../algo-library/src/main/resources/lessons/minima-contribution.algo) · [C++](../algo-library/src/main/resources/cpp/minima-contribution.cpp) · [Python](../algo-library/src/main/resources/python/minima-contribution.py)
  - 从左到右保持严格递增的下标栈。新值小于等于栈顶时得到右边界，弹出后的新栈顶确定左边界，左右可选数量相乘即贡献次数。一个下标代表左侧严格更小值之后、右侧首个小于等于当前值之前的相关片段。
- 按右端递推最小值贡献　[Java](../algo-library/src/main/resources/lessons/minima-ending.algo) · [C++](../algo-library/src/main/resources/cpp/minima-ending.cpp) · [Python](../algo-library/src/main/resources/python/minima-ending.py)

**CT 378 · 9 次**　[321 · 拼接最大数](https://leetcode.cn/problems/create-maximum-number/)　·　困难　·　[题目与示例](QUESTIONS.md#378-拼接最大数)

- **最优解**　枚举取数个数与单调栈　[Java](../algo-library/src/main/resources/lessons/max-digits-stack.algo) · [C++](../algo-library/src/main/resources/cpp/max-digits-stack.cpp) · [Python](../algo-library/src/main/resources/python/max-digits-stack.py)
  - 枚举第一列取几位。每列单独用单调栈删去不利的小数字，构造给定长度的最大子序列。合并时比较两个完整剩余后缀，总是取较大后缀的首位。固定两列取数个数后，把任一列替换成字典序更大的等长子序列不会使答案变小。
- 按剩余位数递推最优后缀　[Java](../algo-library/src/main/resources/lessons/max-digits-grid.algo) · [C++](../algo-library/src/main/resources/cpp/max-digits-grid.cpp) · [Python](../algo-library/src/main/resources/python/max-digits-grid.py)

**CT 424 · 7 次**　[补充题3 · 关联练习 1856 · 求区间最小数乘区间和的最大值](https://leetcode.cn/problems/maximum-subarray-min-product/)　·　困难　·　[题目与示例](QUESTIONS.md#424-求区间最小数乘区间和的最大值)

- **最优解**　单调栈确定边界与前缀和　[Java](../algo-library/src/main/resources/lessons/min-product-stack.algo) · [C++](../algo-library/src/main/resources/cpp/min-product-stack.cpp) · [Python](../algo-library/src/main/resources/python/min-product-stack.py)
  - 先求前缀和。维护值严格递增的下标栈，遇到不大于栈顶的数就弹出，让弹出的数作为区间最小值，利用新栈顶和当前右界得到区间和并更新得分。非负数保证在最小值不变时扩展区间不会降低得分。
- 从左端逐步扩张并更新最小值　[Java](../algo-library/src/main/resources/lessons/min-product-expand.algo) · [C++](../algo-library/src/main/resources/cpp/min-product-expand.cpp) · [Python](../algo-library/src/main/resources/python/min-product-expand.py)

**CT 568 · 3 次**　[1081 · 不同字符的最小子序列](https://leetcode.cn/problems/smallest-subsequence-of-distinct-characters/)　·　中等　·　[题目与示例](QUESTIONS.md#568-不同字符的最小子序列)

- **最优解**　剩余计数与单调栈　[Java](../algo-library/src/main/resources/lessons/ct568-dedup-letters-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct568-dedup-letters-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct568-dedup-letters-stack.py)
  - 若当前字母较小，且已选的较大末尾字母还会再次出现，就可撤销这个选择。每次压入至多对应一次弹出，单次扫描即可完成调整。
- 最早截止点内挑选首字母　[Java](../algo-library/src/main/resources/lessons/ct568-dedup-letters-front.algo) · [C++](../algo-library/src/main/resources/cpp/ct568-dedup-letters-front.cpp) · [Python](../algo-library/src/main/resources/python/ct568-dedup-letters-front.py)

**CT 591 · 3 次**　[1019 · 链表中的下一个更大节点](https://leetcode.cn/problems/next-greater-node-in-linked-list/)　·　中等　·　[题目与示例](QUESTIONS.md#591-链表中的下一个更大节点)

- **最优解**　正向单调栈回填　[Java](../algo-library/src/main/resources/lessons/ct591-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct591-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct591-stack.py)
  - 从头向后扫描，栈中只保留尚未遇到更大值的节点下标。当前值能一次确定多个位置的答案，每项入栈和出栈至多各一次。
- 从每个节点向后查找　[Java](../algo-library/src/main/resources/lessons/ct591-scan.algo) · [C++](../algo-library/src/main/resources/cpp/ct591-scan.cpp) · [Python](../algo-library/src/main/resources/python/ct591-scan.py)

**CT 593 · 3 次**　[496 · 下一个更大元素 I](https://leetcode.cn/problems/next-greater-element-i/)　·　简单　·　[题目与示例](QUESTIONS.md#593-下一个更大元素-i)　·　[代码随想录](https://programmercarl.com/algo/monotonic-stack/0496-next-greater-element-i.html)

- **最优解**　逆序单调栈与答案映射　[Java](../algo-library/src/main/resources/lessons/next-greater.algo) · [C++](../algo-library/src/main/resources/cpp/next-greater.cpp) · [Python](../algo-library/src/main/resources/python/next-greater.py)
  - 原数组的值互异，可以从右向左维护单调栈，把每项的首个更大值存入映射。一次预处理后每个查询平均只需常数时间。
- 逐项定位后向右扫描　[Java](../algo-library/src/main/resources/lessons/ct593-scan.algo) · [C++](../algo-library/src/main/resources/cpp/ct593-scan.cpp) · [Python](../algo-library/src/main/resources/python/ct593-scan.py)

**CT 645 · 3 次**　[654 · 最大二叉树](https://leetcode.cn/problems/maximum-binary-tree/)　·　中等　·　[题目与示例](QUESTIONS.md#645-最大二叉树)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/0654-maximum-binary-tree.html)

- **最优解**　递减栈维护右侧路径　[Java](../algo-library/src/main/resources/lessons/ct645-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct645-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct645-stack.py)
  - 递减栈只保存当前树最右侧的路径。新值弹出的最后一棵子树变成它的左孩子，每个节点只进出栈一次，避免反复寻找最大值。
- 按区间最大值分治　[Java](../algo-library/src/main/resources/lessons/ct645-split.algo) · [C++](../algo-library/src/main/resources/cpp/ct645-split.cpp) · [Python](../algo-library/src/main/resources/python/ct645-split.py)

**CT 673 · 2 次**　[1673 · 找出最具竞争力的子序列](https://leetcode.cn/problems/find-the-most-competitive-subsequence/)　·　中等　·　[题目与示例](QUESTIONS.md#673-找出最具竞争力的子序列)

- **最优解**　限制长度的单调栈　[Java](../algo-library/src/main/resources/lessons/ct673-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct673-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct673-stack.py)
  - 较小的新值能改善最靠前的不同位置。只要剩余项还足以凑满 k 个，就可以弹出较大的末项。每项至多进出一次。
- 逐位枚举可选区间　[Java](../algo-library/src/main/resources/lessons/ct673-window.algo) · [C++](../algo-library/src/main/resources/cpp/ct673-window.cpp) · [Python](../algo-library/src/main/resources/python/ct673-window.py)

**CT 696 · 2 次**　[255 · 验证前序遍历序列二叉搜索树](https://leetcode.cn/problems/verify-preorder-sequence-in-binary-search-tree/)　·　中等　·　[题目与示例](QUESTIONS.md#696-验证前序遍历序列二叉搜索树)

- **最优解**　祖先栈维护下界　[Java](../algo-library/src/main/resources/lessons/ct696-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct696-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct696-stack.py)
  - 前序离开左子树转入右侧后，后面的值就必须超过该祖先。递减栈保存尚未转向的祖先，每次弹栈都提高下界，每项进出一次。
- 递归验证左右分段　[Java](../algo-library/src/main/resources/lessons/ct696-split.algo) · [C++](../algo-library/src/main/resources/cpp/ct696-split.cpp) · [Python](../algo-library/src/main/resources/python/ct696-split.py)

**CT 736 · 2 次**　[901 · 股票价格跨度](https://leetcode.cn/problems/online-stock-span/)　·　中等　·　[题目与示例](QUESTIONS.md#736-股票价格跨度)

- **最优解**　递减栈找最近高价　[Java](../algo-library/src/main/resources/lessons/ct736-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct736-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct736-stack.py)
  - 今天不低于之前某天的股价时，那一天不再可能阻挡未来的跨度。维护价格严格递减的下标栈，栈顶就是最近的更高价格位置。
- 按历史跨度整段跳过　[Java](../algo-library/src/main/resources/lessons/ct736-jump.algo) · [C++](../algo-library/src/main/resources/cpp/ct736-jump.cpp) · [Python](../algo-library/src/main/resources/python/ct736-jump.py)

**CT 1007 · 1 次**　[962 · 最大宽度坡](https://leetcode.cn/problems/maximum-width-ramp/)　·　中等　·　[题目与示例](QUESTIONS.md#1007-最大宽度坡)

- **最优解**　前缀最小值栈逆向匹配　[Java](../algo-library/src/main/resources/lessons/ct1007-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct1007-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct1007-stack.py)
  - 只有严格小于此前所有数的下标才可能成为更优左端点。保存这些候选后，从右向左为每个候选找到第一次可配对的最远右端。
- 按值排序维护最早下标　[Java](../algo-library/src/main/resources/lessons/ct1007-order.algo) · [C++](../algo-library/src/main/resources/cpp/ct1007-order.cpp) · [Python](../algo-library/src/main/resources/python/ct1007-order.py)

**CT 1122 · 1 次**　[1475 · 商品折扣后的最终价格](https://leetcode.cn/problems/final-prices-with-a-special-discount-in-a-shop/)　·　简单　·　[题目与示例](QUESTIONS.md#1122-商品折扣后的最终价格)

- **最优解**　递增栈等待折扣　[Java](../algo-library/src/main/resources/lessons/ct1122-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct1122-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct1122-stack.py)
  - 按原价保存尚未获得折扣的商品下标。遇到不高于栈顶的价格就结算该项，所有下标只入栈和出栈各一次。
- 逐件寻找首个合格价　[Java](../algo-library/src/main/resources/lessons/ct1122-scan.algo) · [C++](../algo-library/src/main/resources/cpp/ct1122-scan.cpp) · [Python](../algo-library/src/main/resources/python/ct1122-scan.py)

## 二叉搜索树

[返回分类索引](#分类索引)

**CT 134 · 47 次**　[剑指 Offer 36 · LCR 155 · 二叉搜索树与双向链表](https://leetcode.cn/problems/er-cha-sou-suo-shu-yu-shuang-xiang-lian-biao-lcof/)　·　中等　·　[题目与示例](QUESTIONS.md#134-二叉搜索树与双向链表)

- **最优解**　Morris 中序与反向补链　[Java](../algo-library/src/main/resources/lessons/offer-ring-morris.algo) · [C++](../algo-library/src/main/resources/cpp/offer-ring-morris.cpp) · [Python](../algo-library/src/main/resources/python/offer-ring-morris.py)
  - 用 Morris 遍历取得中序顺序，先只写每个节点的前驱，避免改变尚需追踪的右边。遍历结束从最大节点倒走，补齐后继并封环。第二次遇到临时线索时，左子树已经处理完。
- 栈式中序串接　[Java](../algo-library/src/main/resources/lessons/offer-ring-stack.algo) · [C++](../algo-library/src/main/resources/cpp/offer-ring-stack.cpp) · [Python](../algo-library/src/main/resources/python/offer-ring-stack.py)

**CT 152 · 39 次**　[450 · 删除二叉搜索树中的节点](https://leetcode.cn/problems/delete-node-in-a-bst/)　·　中等　·　[题目与示例](QUESTIONS.md#152-删除二叉搜索树中的节点)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/0450-delete-node-in-a-bst.html)

- **最优解**　迭代定位与摘除后继　[Java](../algo-library/src/main/resources/lessons/bst-delete-iter.algo) · [C++](../algo-library/src/main/resources/cpp/bst-delete-iter.cpp) · [Python](../algo-library/src/main/resources/python/bst-delete-iter.py)
  - 先迭代找到待删节点及父节点。若它有两个孩子，复制右子树最小节点的键，再把删除目标转到这个至多有一个孩子的后继上。中序后继大于原左子树全部节点，且没有比它更小的右子树节点。
- 递归返回新子树根　[Java](../algo-library/src/main/resources/lessons/bst-delete-rec.algo) · [C++](../algo-library/src/main/resources/cpp/bst-delete-rec.cpp) · [Python](../algo-library/src/main/resources/python/bst-delete-rec.py)

**CT 153 · 39 次**　[剑指 Offer 54 · LCR 174 · 二叉搜索树的第k大节点](https://leetcode.cn/problems/er-cha-sou-suo-shu-de-di-kda-jie-dian-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#153-二叉搜索树的第k大节点)

- **最优解**　逆中序提前停止　[Java](../algo-library/src/main/resources/lessons/bst-kth-reverse.algo) · [C++](../algo-library/src/main/resources/cpp/bst-kth-reverse.cpp) · [Python](../algo-library/src/main/resources/python/bst-kth-reverse.py)
  - 按右子树、根、左子树的顺序迭代。每弹出一个节点，排名倒计数减一，到零立即返回。搜索树右边的所有键大于根，左边的都小于根，逆中序输出严格递减。
- 收集中序有序表　[Java](../algo-library/src/main/resources/lessons/bst-kth-ordered.algo) · [C++](../algo-library/src/main/resources/cpp/bst-kth-ordered.cpp) · [Python](../algo-library/src/main/resources/python/bst-kth-ordered.py)

**CT 171 · 33 次**　[230 · 二叉搜索树中第K小的元素](https://leetcode.cn/problems/kth-smallest-element-in-a-bst/)　·　中等　·　[题目与示例](QUESTIONS.md#171-二叉搜索树中第k小的元素)　·　[代码随想录](https://programmercarl.com/hot100/0230.kth-smallest-element-in-a-bst.html)

- **最优解**　中序遍历提前停止　[Java](../algo-library/src/main/resources/lessons/kth-bst.algo) · [C++](../algo-library/src/main/resources/cpp/kth-bst.cpp) · [Python](../algo-library/src/main/resources/python/kth-bst.py)
  - 严格搜索树的中序序列递增。用栈逐步展开左侧路径，数到第 k 个节点时就能停止。
- 递归收集中序序列　[Java](../algo-library/src/main/resources/lessons/kth-bst-values.algo) · [C++](../algo-library/src/main/resources/cpp/kth-bst-values.cpp) · [Python](../algo-library/src/main/resources/python/kth-bst-values.py)

**CT 253 · 18 次**　[426 · 将二叉搜索树转化为排序的双向链表](https://leetcode.cn/problems/convert-binary-search-tree-to-sorted-doubly-linked-list/)　·　中等　·　[题目与示例](QUESTIONS.md#253-将二叉搜索树转化为排序的双向链表)

- **最优解**　Morris 中序与反向补链　[Java](../algo-library/src/main/resources/lessons/bst-ring-morris.algo) · [C++](../algo-library/src/main/resources/cpp/bst-ring-morris.cpp) · [Python](../algo-library/src/main/resources/python/bst-ring-morris.py)
  - 输出要复用原节点，先用空闲右指针记录返回路径，可省去显式栈。中序遍历时记下前驱，恢复临时线索后再逆向连后继，最后把最大与最小节点相连。
- 栈式中序串接　[Java](../algo-library/src/main/resources/lessons/bst-ring-stack.algo) · [C++](../algo-library/src/main/resources/cpp/bst-ring-stack.cpp) · [Python](../algo-library/src/main/resources/python/bst-ring-stack.py)

**CT 269 · 16 次**　[235 · 二叉搜索树的最近公共祖先](https://leetcode.cn/problems/lowest-common-ancestor-of-a-binary-search-tree/)　·　简单　·　[题目与示例](QUESTIONS.md#269-二叉搜索树的最近公共祖先)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/0235-lowest-common-ancestor-of-a-binary-search-tree.html)

- **最优解**　沿有序路径寻找分叉　[Java](../algo-library/src/main/resources/lessons/bst-lca-split.algo) · [C++](../algo-library/src/main/resources/cpp/bst-lca-split.cpp) · [Python](../algo-library/src/main/resources/python/bst-lca-split.py)
  - 把两个目标值按大小记作上下界。当前键小于下界就去右边，大于上界就去左边，否则当前节点就是答案。两个目标同侧时，那一侧的孩子仍是共同祖先。
- 两条根路径取公共前缀　[Java](../algo-library/src/main/resources/lessons/bst-lca-paths.algo) · [C++](../algo-library/src/main/resources/cpp/bst-lca-paths.cpp) · [Python](../algo-library/src/main/resources/python/bst-lca-paths.py)

**CT 374 · 9 次**　[530 · 二叉搜索树的最小绝对差](https://leetcode.cn/problems/minimum-absolute-difference-in-bst/)　·　简单　·　[题目与示例](QUESTIONS.md#374-二叉搜索树的最小绝对差)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/0530-minimum-absolute-difference-in-bst.html)

- **最优解**　中序遍历比较前驱　[Java](../algo-library/src/main/resources/lessons/bst-difference-stack.algo) · [C++](../algo-library/src/main/resources/cpp/bst-difference-stack.cpp) · [Python](../algo-library/src/main/resources/python/bst-difference-stack.py)
  - 沿左链入栈，再依次出栈访问根和右子树，按从小到大的顺序获得节点值。仅与上一次访问的节点比较，并维护最小差。有序序列中，不相邻的两个数之差是若干相邻正差之和，不会小于最小相邻差。
- 递归传递祖先上下界　[Java](../algo-library/src/main/resources/lessons/bst-difference-bounds.algo) · [C++](../algo-library/src/main/resources/cpp/bst-difference-bounds.cpp) · [Python](../algo-library/src/main/resources/python/bst-difference-bounds.py)

**CT 389 · 9 次**　[701 · 二叉搜索树中的插入操作](https://leetcode.cn/problems/insert-into-a-binary-search-tree/)　·　中等　·　[题目与示例](QUESTIONS.md#389-二叉搜索树中的插入操作)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/0701-insert-into-a-binary-search-tree.html)

- **最优解**　沿搜索路径定位空位　[Java](../algo-library/src/main/resources/lessons/bst-insert-iterative.algo) · [C++](../algo-library/src/main/resources/cpp/bst-insert-iterative.cpp) · [Python](../algo-library/src/main/resources/python/bst-insert-iterative.py)
  - 从根出发，把新值与当前节点比较。较小就去左边，较大就去右边。遇到目标方向尚为空时，在该处连接新节点并返回原来的根。每次转向都会保留所有祖先要求的取值范围。
- 递归返回更新后的子树　[Java](../algo-library/src/main/resources/lessons/bst-insert-recursive.algo) · [C++](../algo-library/src/main/resources/cpp/bst-insert-recursive.cpp) · [Python](../algo-library/src/main/resources/python/bst-insert-recursive.py)

**CT 404 · 8 次**　[173 · 二叉搜索树迭代器](https://leetcode.cn/problems/binary-search-tree-iterator/)　·　中等　·　[题目与示例](QUESTIONS.md#404-二叉搜索树迭代器)

- **最优解**　显式栈按需展开左链　[Java](../algo-library/src/main/resources/lessons/bst-iterator-lazy.algo) · [C++](../algo-library/src/main/resources/cpp/bst-iterator-lazy.cpp) · [Python](../algo-library/src/main/resources/python/bst-iterator-lazy.py)
  - 初始化时把根到最左节点的路径压栈。调用 next 时取出栈顶，把它的右子树沿左边界压栈。hasNext 只需判断栈是否为空。栈顶始终是中序遍历中还未输出的最小节点。
- 预先中序展开再用游标读取　[Java](../algo-library/src/main/resources/lessons/bst-iterator-list.algo) · [C++](../algo-library/src/main/resources/cpp/bst-iterator-list.cpp) · [Python](../algo-library/src/main/resources/python/bst-iterator-list.py)

**CT 501 · 5 次**　[449 · 序列化和反序列化二叉搜索树](https://leetcode.cn/problems/serialize-and-deserialize-bst/)　·　中等　·　[题目与示例](QUESTIONS.md#501-序列化和反序列化二叉搜索树)

- **最优解**　先序编码与开区间递归　[Java](../algo-library/src/main/resources/lessons/ct501-bounds.algo) · [C++](../algo-library/src/main/resources/cpp/ct501-bounds.cpp) · [Python](../algo-library/src/main/resources/python/ct501-bounds.py)
  - 严格大小关系可以替代空节点标记。先序写键，递归时用祖先传下的开区间决定何时停止，线性时间即可重建。树很深时可改用显式祖先栈。
- 先序编码与单调祖先栈　[Java](../algo-library/src/main/resources/lessons/ct501-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct501-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct501-stack.py)

**CT 547 · 4 次**　[538 · 把二叉搜索树转换为累加树](https://leetcode.cn/problems/convert-bst-to-greater-tree/)　·　简单　·　[题目与示例](QUESTIONS.md#547-把二叉搜索树转换为累加树)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/0538-convert-bst-to-greater-tree.html)

- **最优解**　反向中序累计　[Java](../algo-library/src/main/resources/lessons/ct547-reverse.algo) · [C++](../algo-library/src/main/resources/cpp/ct547-reverse.cpp) · [Python](../algo-library/src/main/resources/python/ct547-reverse.py)
  - 严格搜索树的反向中序依次给出由大到小的原始键。维护一个累加值即可就地更新，额外空间仅为遍历栈。
- 收集中序节点后扣除前缀　[Java](../algo-library/src/main/resources/lessons/ct547-ordered.algo) · [C++](../algo-library/src/main/resources/cpp/ct547-ordered.cpp) · [Python](../algo-library/src/main/resources/python/ct547-ordered.py)

**CT 564 · 4 次**　[700 · 二叉搜索树中的搜索](https://leetcode.cn/problems/search-in-a-binary-search-tree/)　·　简单　·　[题目与示例](QUESTIONS.md#564-二叉搜索树中的搜索)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/0700-search-in-a-binary-search-tree.html)

- **最优解**　按键比较单路下降　[Java](../algo-library/src/main/resources/lessons/ct564-branch.algo) · [C++](../algo-library/src/main/resources/cpp/ct564-branch.cpp) · [Python](../algo-library/src/main/resources/python/ct564-branch.py)
  - 搜索树每次比较都能排除一整侧子树。迭代沿唯一可能的方向下降，最多检查树高个节点，只保存当前指针。
- 中序扫描提前终止　[Java](../algo-library/src/main/resources/lessons/ct564-inorder.algo) · [C++](../algo-library/src/main/resources/cpp/ct564-inorder.cpp) · [Python](../algo-library/src/main/resources/python/ct564-inorder.py)

**CT 575 · 3 次**　[783 · 二叉搜索树节点最小距离](https://leetcode.cn/problems/minimum-distance-between-bst-nodes/)　·　简单　·　[题目与示例](QUESTIONS.md#575-二叉搜索树节点最小距离)

- **最优解**　中序遍历比较前驱　[Java](../algo-library/src/main/resources/lessons/ct575-bst-difference-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct575-bst-difference-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct575-bst-difference-stack.py)
  - 按中序访问严格搜索树，每次只需与前一个键比较。非相邻差是若干个相邻正差之和，因此扫描一次就能求出最小距离。
- 递归传递祖先上下界　[Java](../algo-library/src/main/resources/lessons/ct575-bst-difference-bounds.algo) · [C++](../algo-library/src/main/resources/cpp/ct575-bst-difference-bounds.cpp) · [Python](../algo-library/src/main/resources/python/ct575-bst-difference-bounds.py)

**CT 666 · 3 次**　[1038 · 从二叉搜索树到更大和树](https://leetcode.cn/problems/binary-search-tree-to-greater-sum-tree/)　·　中等　·　[题目与示例](QUESTIONS.md#666-从二叉搜索树到更大和树)

- **最优解**　反向中序累计　[Java](../algo-library/src/main/resources/lessons/ct666-reverse.algo) · [C++](../algo-library/src/main/resources/cpp/ct666-reverse.cpp) · [Python](../algo-library/src/main/resources/python/ct666-reverse.py)
  - 搜索树反向中序从大到小访问。到达当前节点时，累计值只含原来严格更大的键。把当前原值加进去再写回即可。
- 收集中序节点后扣除前缀　[Java](../algo-library/src/main/resources/lessons/ct666-ordered.algo) · [C++](../algo-library/src/main/resources/cpp/ct666-ordered.cpp) · [Python](../algo-library/src/main/resources/python/ct666-ordered.py)

**CT 725 · 2 次**　[1008 · 先序遍历构造二叉树](https://leetcode.cn/problems/construct-binary-search-tree-from-preorder-traversal/)　·　中等　·　[题目与示例](QUESTIONS.md#725-先序遍历构造二叉树)

- **最优解**　递归携带子树上界　[Java](../algo-library/src/main/resources/lessons/ct725-bound.algo) · [C++](../algo-library/src/main/resources/cpp/ct725-bound.cpp) · [Python](../algo-library/src/main/resources/python/ct725-bound.py)
  - 先序遍历在根之后紧跟完整左树再接右树。递归把每棵子树允许的上界传下去，遇到越界项留给祖先，单个下标只向前移动。
- 递减栈定位父节点　[Java](../algo-library/src/main/resources/lessons/ct725-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct725-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct725-stack.py)

**CT 788 · 2 次**　[501 · 二叉搜索树中的众数](https://leetcode.cn/problems/find-mode-in-binary-search-tree/)　·　简单　·　[题目与示例](QUESTIONS.md#788-二叉搜索树中的众数)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/0501-find-mode-in-binary-search-tree.html)

- **最优解**　中序遍历连续计数　[Java](../algo-library/src/main/resources/lessons/ct788-runs.algo) · [C++](../algo-library/src/main/resources/cpp/ct788-runs.cpp) · [Python](../algo-library/src/main/resources/python/ct788-runs.py)
  - 搜索树中序遍历的键非递减，重复值自然相邻。维护当前段长度和历史最长段，超过时替换答案，追平时追加即可。
- 全树计频后排序筛选　[Java](../algo-library/src/main/resources/lessons/ct788-counts.algo) · [C++](../algo-library/src/main/resources/cpp/ct788-counts.cpp) · [Python](../algo-library/src/main/resources/python/ct788-counts.py)

**CT 801 · 2 次**　[剑指 Offer 68 - I · LCR 193 · 二叉搜索树的最近公共祖先](https://leetcode.cn/problems/er-cha-sou-suo-shu-de-zui-jin-gong-gong-zu-xian-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#801-二叉搜索树的最近公共祖先)

- **最优解**　沿有序路径寻找分叉　[Java](../algo-library/src/main/resources/lessons/ct801-bst-lca-split.algo) · [C++](../algo-library/src/main/resources/cpp/ct801-bst-lca-split.cpp) · [Python](../algo-library/src/main/resources/python/ct801-bst-lca-split.py)
  - 搜索树的键值可决定目标所在侧。两个目标在同侧时沿那一侧走，第一次分开或命中目标的节点就是最近公共祖先。
- 两条根路径取公共前缀　[Java](../algo-library/src/main/resources/lessons/ct801-bst-lca-paths.algo) · [C++](../algo-library/src/main/resources/cpp/ct801-bst-lca-paths.cpp) · [Python](../algo-library/src/main/resources/python/ct801-bst-lca-paths.py)

**CT 809 · 2 次**　[669 · 修剪二叉搜索树](https://leetcode.cn/problems/trim-a-binary-search-tree/)　·　简单　·　[题目与示例](QUESTIONS.md#809-修剪二叉搜索树)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/0669-trim-a-binary-search-tree.html)

- **最优解**　递归返回合法子树根　[Java](../algo-library/src/main/resources/lessons/ct809-recursive.algo) · [C++](../algo-library/src/main/resources/cpp/ct809-recursive.cpp) · [Python](../algo-library/src/main/resources/python/ct809-recursive.py)
  - 根值过小时左子树不可能保留，过大时右子树不可能保留。递归只处理可能含合法键的分支，并把新的根接回原位。
- 迭代收紧左右边界　[Java](../algo-library/src/main/resources/lessons/ct809-edges.algo) · [C++](../algo-library/src/main/resources/cpp/ct809-edges.cpp) · [Python](../algo-library/src/main/resources/python/ct809-edges.py)

**CT 1062 · 1 次**　[938 · 二叉搜索树的范围和](https://leetcode.cn/problems/range-sum-of-bst/)　·　简单　·　[题目与示例](QUESTIONS.md#1062-二叉搜索树的范围和)

- **最优解**　按键值剪枝求和　[Java](../algo-library/src/main/resources/lessons/ct1062-prune.algo) · [C++](../algo-library/src/main/resources/cpp/ct1062-prune.cpp) · [Python](../algo-library/src/main/resources/python/ct1062-prune.py)
  - 由根值可知某一侧是否完全落在目标范围外。遇到小于下界或大于上界的节点就跳过整棵无关子树，避免遍历所有键。
- 从下界开始中序迭代　[Java](../algo-library/src/main/resources/lessons/ct1062-inorder.algo) · [C++](../algo-library/src/main/resources/cpp/ct1062-inorder.cpp) · [Python](../algo-library/src/main/resources/python/ct1062-inorder.py)

**CT 1096 · 1 次**　[面试题 04.06 · 后继者](https://leetcode.cn/problems/successor-lcci/)　·　中等　·　[题目与示例](QUESTIONS.md#1096-后继者)

- **最优解**　追踪严格上界　[Java](../algo-library/src/main/resources/lessons/ct1096-bound.algo) · [C++](../algo-library/src/main/resources/cpp/ct1096-bound.cpp) · [Python](../algo-library/src/main/resources/python/ct1096-bound.py)
  - 目标后继是严格大于它的最小键。从根沿一条路径搜索，遇到更大的键先保存再向左找更小的候选，仅用一个额外引用。
- 中序遍历跟踪前项　[Java](../algo-library/src/main/resources/lessons/ct1096-order.algo) · [C++](../algo-library/src/main/resources/cpp/ct1096-order.cpp) · [Python](../algo-library/src/main/resources/python/ct1096-order.py)

## 前缀和

[返回分类索引](#分类索引)

**CT 246 · 18 次**　[525 · 连续数组](https://leetcode.cn/problems/contiguous-array/)　·　中等　·　[题目与示例](QUESTIONS.md#246-连续数组)

- **最优解**　相同前缀差的最早位置　[Java](../algo-library/src/main/resources/lessons/balanced-prefix-first.algo) · [C++](../algo-library/src/main/resources/cpp/balanced-prefix-first.cpp) · [Python](../algo-library/src/main/resources/python/balanced-prefix-first.py)
  - 把 1 计为加一，0 计为减一。记录每种前缀差最早出现的下标，再次遇到同一差值时计算两者之间的距离。两个前缀的差值相同意味着中间这一段的净变化为零，即零和一数量相等。
- 枚举起点累加计数差　[Java](../algo-library/src/main/resources/lessons/balanced-range.algo) · [C++](../algo-library/src/main/resources/cpp/balanced-range.cpp) · [Python](../algo-library/src/main/resources/python/balanced-range.py)

**CT 279 · 15 次**　[523 · 连续的子数组和](https://leetcode.cn/problems/continuous-subarray-sum/)　·　中等　·　[题目与示例](QUESTIONS.md#279-连续的子数组和)

- **最优解**　同余前缀保留最早下标　[Java](../algo-library/src/main/resources/lessons/multiple-prefix-first.algo) · [C++](../algo-library/src/main/resources/cpp/multiple-prefix-first.cpp) · [Python](../algo-library/src/main/resources/python/multiple-prefix-first.py)
  - 记录每个前缀和对 k 取余后第一次出现的位置。若某个余数再次出现，且两位置至少相隔二，就找到了符合条件的连续段。两个前缀和同余等价于它们的差是 k 的倍数。
- 延迟加入可用的余数　[Java](../algo-library/src/main/resources/lessons/multiple-prefix-delayed.algo) · [C++](../algo-library/src/main/resources/cpp/multiple-prefix-delayed.cpp) · [Python](../algo-library/src/main/resources/python/multiple-prefix-delayed.py)

**CT 291 · 14 次**　[974 · 和可被 K 整除的子数组](https://leetcode.cn/problems/subarray-sums-divisible-by-k/)　·　中等　·　[题目与示例](QUESTIONS.md#291-和可被-k-整除的子数组)

- **最优解**　前缀同余频次统计　[Java](../algo-library/src/main/resources/lessons/divisible-prefix-count.algo) · [C++](../algo-library/src/main/resources/cpp/divisible-prefix-count.cpp) · [Python](../algo-library/src/main/resources/python/divisible-prefix-count.py)
  - 从零前缀开始，维护每个余数此前出现的次数。当前前缀的同余前缀数就是以当前位置结尾的新增合法区间数。连续区间和等于两个前缀之差。
- 排序后按余数组合计数　[Java](../algo-library/src/main/resources/lessons/divisible-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/divisible-pairs.cpp) · [Python](../algo-library/src/main/resources/python/divisible-pairs.py)

**CT 358 · 10 次**　[1074 · 元素和为目标值的子矩阵数量](https://leetcode.cn/problems/number-of-submatrices-that-sum-to-target/)　·　困难　·　[题目与示例](QUESTIONS.md#358-元素和为目标值的子矩阵数量)

- **最优解**　短边压缩与前缀和计数　[Java](../algo-library/src/main/resources/lessons/submat-count-bands.algo) · [C++](../algo-library/src/main/resources/cpp/submat-count-bands.cpp) · [Python](../algo-library/src/main/resources/python/submat-count-bands.py)
  - 在较短的维度上固定两个边界，逐步把新行或新列加到一维数组。用前缀和的频率统计和为目标的连续段。固定边界后，矩形与压缩数组中的非空连续段一一对应。
- 二维前缀和枚举边界　[Java](../algo-library/src/main/resources/lessons/submat-count-corners.algo) · [C++](../algo-library/src/main/resources/cpp/submat-count-corners.cpp) · [Python](../algo-library/src/main/resources/python/submat-count-corners.py)

**CT 386 · 9 次**　[1171 · 从链表中删去总和值为零的连续节点](https://leetcode.cn/problems/remove-zero-sum-consecutive-nodes-from-linked-list/)　·　中等　·　[题目与示例](QUESTIONS.md#386-从链表中删去总和值为零的连续节点)

- **最优解**　前缀和定位最远节点　[Java](../algo-library/src/main/resources/lessons/list-zero-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/list-zero-prefix.cpp) · [Python](../algo-library/src/main/resources/python/list-zero-prefix.py)
  - 先在头部放一个零值哨兵，记录各前缀和最后一次出现的节点。第二次遍历时让当前节点直接指向同前缀和最后一次出现位置的后继。两个前缀和相等就说明它们中间的节点和为零。
- 逐起点扫描最远零和终点　[Java](../algo-library/src/main/resources/lessons/list-zero-scan.algo) · [C++](../algo-library/src/main/resources/cpp/list-zero-scan.cpp) · [Python](../algo-library/src/main/resources/python/list-zero-scan.py)

**CT 408 · 7 次**　[325 · 和等于 k 的最长子数组长度](https://leetcode.cn/problems/maximum-size-subarray-sum-equals-k/)　·　中等　·　[题目与示例](QUESTIONS.md#408-和等于-k-的最长子数组长度)

- **最优解**　记录每个前缀和的最早位置　[Java](../algo-library/src/main/resources/lessons/longest-sum-earliest.algo) · [C++](../algo-library/src/main/resources/cpp/longest-sum-earliest.cpp) · [Python](../algo-library/src/main/resources/python/longest-sum-earliest.py)
  - 使用前缀长度作为位置。若当前前缀和减去 k 曾出现过，当前长度减去它最早出现时的长度就是以当前位置结束的最长候选。每个和只在第一次出现时登记。两前缀相减正好得到它们之间的区间和。
- 逐起点累加与长度剪枝　[Java](../algo-library/src/main/resources/lessons/longest-sum-scan.algo) · [C++](../algo-library/src/main/resources/cpp/longest-sum-scan.cpp) · [Python](../algo-library/src/main/resources/python/longest-sum-scan.py)

**CT 490 · 5 次**　[303 · 区域和检索 - 数组不可变](https://leetcode.cn/problems/range-sum-query-immutable/)　·　简单　·　[题目与示例](QUESTIONS.md#490-区域和检索---数组不可变)

- **最优解**　一次预处理与常数时间查询　[Java](../algo-library/src/main/resources/lessons/sum-range-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/sum-range-prefix.cpp) · [Python](../algo-library/src/main/resources/python/sum-range-prefix.py)
  - 令前缀表的第 i 项等于原数组前 i 个元素的总和，开头多放一个零。查询闭区间时，用包含右端的前缀和减去左端之前的前缀和。右端之后的前缀分成左端之前的一段和请求区间。
- 按查询逐项累加　[Java](../algo-library/src/main/resources/lessons/sum-range-direct.algo) · [C++](../algo-library/src/main/resources/cpp/sum-range-direct.cpp) · [Python](../algo-library/src/main/resources/python/sum-range-direct.py)

**CT 624 · 3 次**　[724 · 寻找数组的中心索引](https://leetcode.cn/problems/find-pivot-index/)　·　简单　·　[题目与示例](QUESTIONS.md#624-寻找数组的中心索引)　·　[代码随想录](https://programmercarl.com/algo/other/0724-find-pivot-index.html)

- **最优解**　总和减去左侧与当前项　[Java](../algo-library/src/main/resources/lessons/ct624-sum.algo) · [C++](../algo-library/src/main/resources/cpp/ct624-sum.cpp) · [Python](../algo-library/src/main/resources/python/ct624-sum.py)
  - 预先求总和，在扫描时维护严格位于当前位置左侧的和。扣除左侧与当前位置就得到右侧，按下标顺序命中即可返回最左答案。
- 反向扫描左右差值　[Java](../algo-library/src/main/resources/lessons/ct624-balance.algo) · [C++](../algo-library/src/main/resources/cpp/ct624-balance.cpp) · [Python](../algo-library/src/main/resources/python/ct624-balance.py)

**CT 648 · 3 次**　[304 · 二维区域和检索 - 矩阵不可变](https://leetcode.cn/problems/range-sum-query-2d-immutable/)　·　中等　·　[题目与示例](QUESTIONS.md#648-二维区域和检索---矩阵不可变)

- **最优解**　二维前缀和与四角容斥　[Java](../algo-library/src/main/resources/lessons/ct648-area.algo) · [C++](../algo-library/src/main/resources/cpp/ct648-area.cpp) · [Python](../algo-library/src/main/resources/python/ct648-area.py)
  - 矩阵内容在多次查询之间保持不变。用一次预处理保存左上前缀矩形和，每次查询只需对四个前缀做容斥，与矩形的高度和宽度都无关。
- 逐行前缀和合并区间　[Java](../algo-library/src/main/resources/lessons/ct648-rows.algo) · [C++](../algo-library/src/main/resources/cpp/ct648-rows.cpp) · [Python](../algo-library/src/main/resources/python/ct648-rows.py)

**CT 652 · 3 次**　[848 · 字母移位](https://leetcode.cn/problems/shifting-letters/)　·　中等　·　[题目与示例](QUESTIONS.md#652-字母移位)

- **最优解**　倒序累加后缀位移　[Java](../algo-library/src/main/resources/lessons/ct652-suffix.algo) · [C++](../algo-library/src/main/resources/cpp/ct652-suffix.cpp) · [Python](../algo-library/src/main/resources/python/ct652-suffix.py)
  - 第 i 个字母会被所有右端点不小于 i 的操作影响。倒序累加并对二十六取余，一趟即可确定每个位置的总位移。
- 逐次模拟前缀移位　[Java](../algo-library/src/main/resources/lessons/ct652-simulate.algo) · [C++](../algo-library/src/main/resources/cpp/ct652-simulate.cpp) · [Python](../algo-library/src/main/resources/python/ct652-simulate.py)

**CT 734 · 2 次**　[1248 · 统计「优美子数组」](https://leetcode.cn/problems/count-number-of-nice-subarrays/)　·　中等　·　[题目与示例](QUESTIONS.md#734-统计优美子数组)

- **最优解**　前缀奇数个数的频率　[Java](../algo-library/src/main/resources/lessons/ct734-count.algo) · [C++](../algo-library/src/main/resources/cpp/ct734-count.cpp) · [Python](../algo-library/src/main/resources/python/ct734-count.py)
  - 只统计奇数出现次数的前缀和。对每个终点，较早前缀的奇数个数必须恰好少 k，用频数表一次取出所有可行起点。
- 相邻奇数间的起止选择　[Java](../algo-library/src/main/resources/lessons/ct734-slots.algo) · [C++](../algo-library/src/main/resources/cpp/ct734-slots.cpp) · [Python](../algo-library/src/main/resources/python/ct734-slots.py)

**CT 770 · 2 次**　[1124 · 表现良好的最长时间段](https://leetcode.cn/problems/longest-well-performing-interval/)　·　中等　·　[题目与示例](QUESTIONS.md#770-表现良好的最长时间段)

- **最优解**　最早前缀出现位置　[Java](../algo-library/src/main/resources/lessons/ct770-first.algo) · [C++](../algo-library/src/main/resources/cpp/ct770-first.cpp) · [Python](../algo-library/src/main/resources/python/ct770-first.py)
  - 把两类工作日分别记成正一和负一后，合格区间对应正和。利用相邻前缀只差一的性质，记录各前缀首次出现的位置即可在线性时间内给出最长长度。
- 递减前缀栈　[Java](../algo-library/src/main/resources/lessons/ct770-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct770-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct770-stack.py)

**CT 803 · 2 次**　[面试题 17.05 · 字母与数字](https://leetcode.cn/problems/find-longest-subarray-lcci/)　·　中等　·　[题目与示例](QUESTIONS.md#803-字母与数字)

- **最优解**　最早前缀差　[Java](../algo-library/src/main/resources/lessons/ct803-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct803-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct803-prefix.py)
  - 把字母项加一、数字项减一，两个相等的前缀差之间就拥有相同数量的两类元素。每个差值只保留最早位置，便能在一次扫描中找到最长区间。
- 按偶数长度滑窗　[Java](../algo-library/src/main/resources/lessons/ct803-length.algo) · [C++](../algo-library/src/main/resources/cpp/ct803-length.cpp) · [Python](../algo-library/src/main/resources/python/ct803-length.py)

**CT 860 · 1 次**　[517 · 超级洗衣机](https://leetcode.cn/problems/super-washing-machines/)　·　困难　·　[题目与示例](QUESTIONS.md#860-超级洗衣机)

- **最优解**　前缀流量下界　[Java](../algo-library/src/main/resources/lessons/ct860-flow.algo) · [C++](../algo-library/src/main/resources/cpp/ct860-flow.cpp) · [Python](../algo-library/src/main/resources/python/ct860-flow.py)
  - 每条相邻边必须净搬运的件数由一侧前缀的盈亏唯一确定。同时考虑单机的净多余量，就能找出最少并行轮数。
- 两侧缺口求和　[Java](../algo-library/src/main/resources/lessons/ct860-deficit.algo) · [C++](../algo-library/src/main/resources/cpp/ct860-deficit.cpp) · [Python](../algo-library/src/main/resources/python/ct860-deficit.py)

**CT 972 · 1 次**　[1204 · 最后一个能上公交车的人](https://leetcode.cn/problems/last-person-to-fit-in-the-bus/)　·　中等　·　[题目与示例](QUESTIONS.md#972-最后一个能上公交车的人)

榜单原名为“最后一个能进入电梯的人”。

- **最优解**　还原队列逐人累计　[Java](../algo-library/src/main/resources/lessons/ct972-window.algo) · [C++](../algo-library/src/main/resources/cpp/ct972-window.cpp) · [Python](../algo-library/src/main/resources/python/ct972-window.py) · [SQL](../algo-library/src/main/resources/sql/ct972-window.sql)
  - 上车顺序是从一开始的连续编号，用它直接还原队列。乘客重量都为正，因此第一次超过限重时，前面刚好是允许上车的最长前缀。
- 比较各人前缀总重　[Java](../algo-library/src/main/resources/lessons/ct972-sum.algo) · [C++](../algo-library/src/main/resources/cpp/ct972-sum.cpp) · [Python](../algo-library/src/main/resources/python/ct972-sum.py) · [SQL](../algo-library/src/main/resources/sql/ct972-sum.sql)

**CT 973 · 1 次**　[1292 · 元素和小于等于阈值的正方形的最大边长](https://leetcode.cn/problems/maximum-side-length-of-a-square-with-sum-less-than-or-equal-to-threshold/)　·　中等　·　[题目与示例](QUESTIONS.md#973-元素和小于等于阈值的正方形的最大边长)

- **最优解**　二维前缀和逐格扩边　[Java](../algo-library/src/main/resources/lessons/ct973-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct973-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct973-prefix.py)
  - 元素非负使得大正方形合格时其中的任意小正方形也合格。以每个格子为右下角，只用前缀和检查比当前纪录多一格的边长。
- 二分边长与列和滑窗　[Java](../algo-library/src/main/resources/lessons/ct973-window.algo) · [C++](../algo-library/src/main/resources/cpp/ct973-window.cpp) · [Python](../algo-library/src/main/resources/python/ct973-window.py)

**CT 1076 · 1 次**　[677 · 键值映射](https://leetcode.cn/problems/map-sum-pairs/)　·　中等　·　[题目与示例](QUESTIONS.md#1076-键值映射)

- **最优解**　按值差维护所有前缀　[Java](../algo-library/src/main/resources/lessons/ct1076-delta.algo) · [C++](../algo-library/src/main/resources/cpp/ct1076-delta.cpp) · [Python](../algo-library/src/main/resources/python/ct1076-delta.py)
  - 覆盖相同键时仅把新旧值之差加到它的所有前缀上，查询时可以直接取出对应前缀总和，避免每次扫描整个键集合。
- 查询时扫描完整键　[Java](../algo-library/src/main/resources/lessons/ct1076-scan.algo) · [C++](../algo-library/src/main/resources/cpp/ct1076-scan.cpp) · [Python](../algo-library/src/main/resources/python/ct1076-scan.py)

**CT 1153 · 1 次**　[1314 · 矩阵区域和](https://leetcode.cn/problems/matrix-block-sum/)　·　中等　·　[题目与示例](QUESTIONS.md#1153-矩阵区域和)

- **最优解**　二维前缀和裁剪查询　[Java](../algo-library/src/main/resources/lessons/ct1153-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct1153-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct1153-prefix.py)
  - 每个输出位置都对应一个裁剪到矩阵边界的矩形。一次建立二维前缀和后，每个区域只用四次查表就能得到总和，运行时间与半径无关。
- 横纵两遍滑动求和　[Java](../algo-library/src/main/resources/lessons/ct1153-slide.algo) · [C++](../algo-library/src/main/resources/cpp/ct1153-slide.cpp) · [Python](../algo-library/src/main/resources/python/ct1153-slide.py)

## 排序

[返回分类索引](#分类索引)

**CT 9 · 361 次**　[补充题4 · 关联练习 912 · 手撕快速排序](https://leetcode.cn/problems/sort-an-array/)　·　中等　·　[题目与示例](QUESTIONS.md#009-手撕快速排序)

- **最优解**　三路快速排序　[Java](../algo-library/src/main/resources/lessons/quick.algo) · [C++](../algo-library/src/main/resources/cpp/quick.cpp) · [Python](../algo-library/src/main/resources/python/quick.py)
  - 题目要求手写快排。三路分区能一次排定所有等于基准的元素，重复值密集时尤其有利。遇到极不均衡的划分仍可能退化。
- 挖坑填数分区　[Java](../algo-library/src/main/resources/lessons/quick-hole.algo) · [C++](../algo-library/src/main/resources/cpp/quick-hole.cpp) · [Python](../algo-library/src/main/resources/python/quick-hole.py)
- 双向扫描分区　[Java](../algo-library/src/main/resources/lessons/quick-hoare.algo) · [C++](../algo-library/src/main/resources/cpp/quick-hoare.cpp) · [Python](../algo-library/src/main/resources/python/quick-hoare.py)

**CT 27 · 251 次**　[56 · 合并区间](https://leetcode.cn/problems/merge-intervals/)　·　中等　·　[题目与示例](QUESTIONS.md#027-合并区间)　·　[代码随想录](https://programmercarl.com/algo/greedy/0056-merge-intervals.html)

- **最优解**　排序后扫描合并　[Java](../algo-library/src/main/resources/lessons/merge-intervals.algo) · [C++](../algo-library/src/main/resources/cpp/merge-intervals.cpp) · [Python](../algo-library/src/main/resources/python/merge-intervals.py)
  - 按起点排序后，已合并区间只需与下一项比较。排序占主要开销，扫描时无需将区间拆成额外的事件表。
- 端点事件扫描　[Java](../algo-library/src/main/resources/lessons/intervals-events.algo) · [C++](../algo-library/src/main/resources/cpp/intervals-events.cpp) · [Python](../algo-library/src/main/resources/python/intervals-events.py)

**CT 186 · 28 次**　[253 · 会议室 II](https://leetcode.cn/problems/meeting-rooms-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#186-会议室-ii)

- **最优解**　开始与结束事件双指针扫描　[Java](../algo-library/src/main/resources/lessons/meeting-scan.algo) · [C++](../algo-library/src/main/resources/cpp/meeting-scan.cpp) · [Python](../algo-library/src/main/resources/python/meeting-scan.py)
  - 将开始和结束时刻分别排序。按开始时间逐一处理，先归还所有已结束房间，再为新会议分配一个，记录占用峰值。同时举行的会议不能共用一间房，这是房间数的下界。
- 最小堆追踪房间结束时间　[Java](../algo-library/src/main/resources/lessons/meeting-end-heap.algo) · [C++](../algo-library/src/main/resources/cpp/meeting-end-heap.cpp) · [Python](../algo-library/src/main/resources/python/meeting-end-heap.py)

**CT 361 · 10 次**　[252 · 会议室](https://leetcode.cn/problems/meeting-rooms/)　·　简单　·　[题目与示例](QUESTIONS.md#361-会议室)

- **最优解**　起点排序与相邻检查　[Java](../algo-library/src/main/resources/lessons/meetings-adjacent.algo) · [C++](../algo-library/src/main/resources/cpp/meetings-adjacent.cpp) · [Python](../algo-library/src/main/resources/python/meetings-adjacent.py)
  - 先把会议按起点从早到晚排序。只要某场的开始早于上一场的结束，立即判定冲突，否则检查下一场。如果每两场相邻会议都首尾分离，那么任意更早的会议也会在当前会议开始前结束。
- 逐对检查公共时间　[Java](../algo-library/src/main/resources/lessons/meetings-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/meetings-pairs.cpp) · [Python](../algo-library/src/main/resources/python/meetings-pairs.py)

**CT 411 · 7 次**　[1288 · 删除被覆盖区间](https://leetcode.cn/problems/remove-covered-intervals/)　·　中等　·　[题目与示例](QUESTIONS.md#411-删除被覆盖区间)

- **最优解**　起点升序与最远右端　[Java](../algo-library/src/main/resources/lessons/uncovered-farthest.algo) · [C++](../algo-library/src/main/resources/cpp/uncovered-farthest.cpp) · [Python](../algo-library/src/main/resources/python/uncovered-farthest.py)
  - 按左端升序，左端相同时按右端降序排列。维护已出现的最远右端。只有当前区间把最远右端严格推进时才保留它。较早出现的区间起点都不晚于当前区间。
- 逐段查找覆盖者　[Java](../algo-library/src/main/resources/lessons/uncovered-direct.algo) · [C++](../algo-library/src/main/resources/cpp/uncovered-direct.cpp) · [Python](../algo-library/src/main/resources/python/uncovered-direct.py)

**CT 562 · 4 次**　[280 · 摆动排序](https://leetcode.cn/problems/wiggle-sort/)　·　中等　·　[题目与示例](QUESTIONS.md#562-摆动排序)

- **最优解**　升序后成对交换　[Java](../algo-library/src/main/resources/lessons/ct562-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/ct562-pairs.cpp) · [Python](../algo-library/src/main/resources/python/ct562-pairs.py)
  - 将升序数组中下标 1 和 2、3 和 4 等相邻项互换。每个波峰都不小于两侧，且可确定重复值的展示顺序。
- 最小堆依次填入谷峰　[Java](../algo-library/src/main/resources/lessons/ct562-heap.algo) · [C++](../algo-library/src/main/resources/cpp/ct562-heap.cpp) · [Python](../algo-library/src/main/resources/python/ct562-heap.py)

**CT 565 · 4 次**　[324 · 摆动排序 II](https://leetcode.cn/problems/wiggle-sort-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#565-摆动排序-ii)

- **最优解**　倒序交织高低两半　[Java](../algo-library/src/main/resources/lessons/ct565-halves.algo) · [C++](../algo-library/src/main/resources/cpp/ct565-halves.cpp) · [Python](../algo-library/src/main/resources/python/ct565-halves.py)
  - 将升序数组拆成较小和较大两半，两个部分分别倒序填到谷位和峰位。相同元素尽量隔开，可直接验证严格不等式，排序之后只需一次写回。
- 按值和下标计算名次再散布　[Java](../algo-library/src/main/resources/lessons/ct565-rank.algo) · [C++](../algo-library/src/main/resources/cpp/ct565-rank.cpp) · [Python](../algo-library/src/main/resources/python/ct565-rank.py)

**CT 762 · 2 次**　[969 · 煎饼排序](https://leetcode.cn/problems/pancake-sorting/)　·　中等　·　[题目与示例](QUESTIONS.md#762-煎饼排序)

- **最优解**　双指针原地翻转　[Java](../algo-library/src/main/resources/lessons/ct762-flip.algo) · [C++](../algo-library/src/main/resources/cpp/ct762-flip.cpp) · [Python](../algo-library/src/main/resources/python/ct762-flip.py)
  - 每轮把尚未归位的最大元素先翻到最前面，再翻到它的最终位置。直接在数组上执行翻转，可以同步看到待排前缀如何逐步缩短。
- 历史翻转映射　[Java](../algo-library/src/main/resources/lessons/ct762-index.algo) · [C++](../algo-library/src/main/resources/cpp/ct762-index.cpp) · [Python](../algo-library/src/main/resources/python/ct762-index.py)

**CT 835 · 2 次**　[1356 · 根据数字二进制下 1 的数目排序](https://leetcode.cn/problems/sort-integers-by-the-number-of-1-bits/)　·　简单　·　[题目与示例](QUESTIONS.md#835-根据数字二进制下-1-的数目排序)　·　[代码随想录](https://programmercarl.com/algo/other/1356-sort-integers-by-the-number-of-1-bits.html)

- **最优解**　复合排序键与位计数　[Java](../algo-library/src/main/resources/lessons/ct835-key.algo) · [C++](../algo-library/src/main/resources/cpp/ct835-key.cpp) · [Python](../algo-library/src/main/resources/python/ct835-key.py)
  - 把二进制一的个数放在高位，原数放在低位，编码后的自然升序正好实现两级排序。内置位计数结合一次排序即可保留重复元素并得到规范顺序。
- 清除置位与分桶插入　[Java](../algo-library/src/main/resources/lessons/ct835-bucket.algo) · [C++](../algo-library/src/main/resources/cpp/ct835-bucket.cpp) · [Python](../algo-library/src/main/resources/python/ct835-bucket.py)

**CT 847 · 1 次**　[1509 · 三次操作后最大值与最小值的最小差](https://leetcode.cn/problems/minimum-difference-between-largest-and-smallest-value-in-three-moves/)　·　中等　·　[题目与示例](QUESTIONS.md#847-三次操作后最大值与最小值的最小差)

- **最优解**　排序后比较四个窗口　[Java](../algo-library/src/main/resources/lessons/ct847-sort.algo) · [C++](../algo-library/src/main/resources/cpp/ct847-sort.cpp) · [Python](../algo-library/src/main/resources/python/ct847-sort.py)
  - 至少有 n 减三项保持不变。排序后只需找覆盖这些原值的最窄区间，一共四个等长窗口，对应三次操作在左右两端的四种分配。
- 单次扫描维护两端四项　[Java](../algo-library/src/main/resources/lessons/ct847-keep.algo) · [C++](../algo-library/src/main/resources/cpp/ct847-keep.cpp) · [Python](../algo-library/src/main/resources/python/ct847-keep.py)

**CT 913 · 1 次**　[1636 · 按照频率将数组升序排序](https://leetcode.cn/problems/sort-array-by-increasing-frequency/)　·　简单　·　[题目与示例](QUESTIONS.md#913-按照频率将数组升序排序)

- **最优解**　双关键字排序　[Java](../algo-library/src/main/resources/lessons/ct913-key.algo) · [C++](../algo-library/src/main/resources/cpp/ct913-key.cpp) · [Python](../algo-library/src/main/resources/python/ct913-key.py)
  - 先统计每个值的频次，再按频次升序、数值降序排列。比较规则只需读两项频次和原值，恰好对应题目要求的两级顺序。
- 按出现次数分桶　[Java](../algo-library/src/main/resources/lessons/ct913-bucket.algo) · [C++](../algo-library/src/main/resources/cpp/ct913-bucket.cpp) · [Python](../algo-library/src/main/resources/python/ct913-bucket.py)

**CT 917 · 1 次**　[1200 · 最小绝对差](https://leetcode.cn/problems/minimum-absolute-difference/)　·　简单　·　[题目与示例](QUESTIONS.md#917-最小绝对差)

- **最优解**　排序检查相邻差　[Java](../algo-library/src/main/resources/lessons/ct917-adjacent.algo) · [C++](../algo-library/src/main/resources/cpp/ct917-adjacent.cpp) · [Python](../algo-library/src/main/resources/python/ct917-adjacent.py)
  - 排序后，任意不相邻的两个不同数字之间都能插入一个更接近的数。只需检查相邻差就能找到全部最优数对。
- 枚举所有无序对　[Java](../algo-library/src/main/resources/lessons/ct917-all.algo) · [C++](../algo-library/src/main/resources/cpp/ct917-all.cpp) · [Python](../algo-library/src/main/resources/python/ct917-all.py)

**CT 971 · 1 次**　[937 · 重新排列日志文件](https://leetcode.cn/problems/reorder-data-in-log-files/)　·　简单　·　[题目与示例](QUESTIONS.md#971-重新排列日志文件)

- **最优解**　稳定排序与组合键　[Java](../algo-library/src/main/resources/lessons/ct971-stable.algo) · [C++](../algo-library/src/main/resources/cpp/ct971-stable.cpp) · [Python](../algo-library/src/main/resources/python/ct971-stable.py)
  - 字母日志用正文和标识符组成两级排序键，数字日志共用一个靠后的键。稳定排序即可同时满足字母日志排序与数字日志保序两种规则。
- 分类后按正文插入　[Java](../algo-library/src/main/resources/lessons/ct971-insert.algo) · [C++](../algo-library/src/main/resources/cpp/ct971-insert.cpp) · [Python](../algo-library/src/main/resources/python/ct971-insert.py)

**CT 1055 · 1 次**　[178 · 分数排名](https://leetcode.cn/problems/rank-scores/)　·　中等　·　[题目与示例](QUESTIONS.md#1055-分数排名)

- **最优解**　降序相邻分档　[Java](../algo-library/src/main/resources/lessons/ct1055-dense.algo) · [C++](../algo-library/src/main/resources/cpp/ct1055-dense.cpp) · [Python](../algo-library/src/main/resources/python/ct1055-dense.py) · [SQL](../algo-library/src/main/resources/sql/ct1055-dense.sql)
  - 把所有分数从高到低排列后，同分的记录必然相邻。仅在遇到新分数时前进一个名次，就能保留并列记录并避免跳号。
- 统计更高的不同分数　[Java](../algo-library/src/main/resources/lessons/ct1055-count.algo) · [C++](../algo-library/src/main/resources/cpp/ct1055-count.cpp) · [Python](../algo-library/src/main/resources/python/ct1055-count.py) · [SQL](../algo-library/src/main/resources/sql/ct1055-count.sql)

**CT 1056 · 1 次**　[177 · 第N高的薪水](https://leetcode.cn/problems/nth-highest-salary/)　·　中等　·　[题目与示例](QUESTIONS.md#1056-第n高的薪水)

- **最优解**　排序跳过重复档　[Java](../algo-library/src/main/resources/lessons/ct1056-offset.algo) · [C++](../algo-library/src/main/resources/cpp/ct1056-offset.cpp) · [Python](../algo-library/src/main/resources/python/ct1056-offset.py) · [SQL](../algo-library/src/main/resources/sql/ct1056-offset.sql)
  - 把所有薪水按数值排序后，相同薪水相邻。按降序只在遇到新薪水时计数，到达指定档就能直接返回该数值。
- 有序集合保留前若干档　[Java](../algo-library/src/main/resources/lessons/ct1056-rank.algo) · [C++](../algo-library/src/main/resources/cpp/ct1056-rank.cpp) · [Python](../algo-library/src/main/resources/python/ct1056-rank.py) · [SQL](../algo-library/src/main/resources/sql/ct1056-rank.sql)

**CT 1073 · 1 次**　[1451 · 重新排列句子中的单词](https://leetcode.cn/problems/rearrange-words-in-a-sentence/)　·　中等　·　[题目与示例](QUESTIONS.md#1073-重新排列句子中的单词)

- **最优解**　按词长稳定排序　[Java](../algo-library/src/main/resources/lessons/ct1073-stable.algo) · [C++](../algo-library/src/main/resources/cpp/ct1073-stable.cpp) · [Python](../algo-library/src/main/resources/python/ct1073-stable.py)
  - 只有单词长度决定位置，同长度的相对次序必须保持不变。先统一字母大小写，再按长度稳定排序，最后只恢复新句首的大写。
- 长度计数与顺序填位　[Java](../algo-library/src/main/resources/lessons/ct1073-count.algo) · [C++](../algo-library/src/main/resources/cpp/ct1073-count.cpp) · [Python](../algo-library/src/main/resources/python/ct1073-count.py)

**CT 1150 · 1 次**　[569 · 员工薪水中位数](https://leetcode.cn/problems/median-employee-salary/)　·　困难　·　[题目与示例](QUESTIONS.md#1150-员工薪水中位数)

- **最优解**　分组定位中间下标　[Java](../algo-library/src/main/resources/lessons/ct1150-window.algo) · [C++](../algo-library/src/main/resources/cpp/ct1150-window.cpp) · [Python](../algo-library/src/main/resources/python/ct1150-window.py) · [SQL](../algo-library/src/main/resources/sql/ct1150-window.sql)
  - 按公司、工资、员工编号联合排序，每家公司在数组里恰好占据一个连续段。区间长度确定后，用两个下标公式就能同时覆盖奇偶人数。
- 同公司前后人数平衡　[Java](../algo-library/src/main/resources/lessons/ct1150-count.algo) · [C++](../algo-library/src/main/resources/cpp/ct1150-count.cpp) · [Python](../algo-library/src/main/resources/python/ct1150-count.py) · [SQL](../algo-library/src/main/resources/sql/ct1150-count.sql)

## 堆

[返回分类索引](#分类索引)

**CT 154 · 38 次**　[295 · 数据流的中位数](https://leetcode.cn/problems/find-median-from-data-stream/)　·　困难　·　[题目与示例](QUESTIONS.md#154-数据流的中位数)　·　[代码随想录](https://programmercarl.com/hot100/0295.find-median-from-data-stream.html)

- **最优解**　大小堆平衡　[Java](../algo-library/src/main/resources/lessons/stream-median.algo) · [C++](../algo-library/src/main/resources/cpp/stream-median.cpp) · [Python](../algo-library/src/main/resources/python/stream-median.py)
  - 用两个堆维护较小和较大两半，单次插入只需对数次调整，读取中位数只看堆顶。
- 有序表二分插入　[Java](../algo-library/src/main/resources/lessons/median-sorted.algo) · [C++](../algo-library/src/main/resources/cpp/median-sorted.cpp) · [Python](../algo-library/src/main/resources/python/median-sorted.py)

**CT 192 · 26 次**　[692 · 前K个高频单词](https://leetcode.cn/problems/top-k-frequent-words/)　·　中等　·　[题目与示例](QUESTIONS.md#192-前k个高频单词)

- **最优解**　限长堆淘汰末位单词　[Java](../algo-library/src/main/resources/lessons/words-top-heap.algo) · [C++](../algo-library/src/main/resources/cpp/words-top-heap.cpp) · [Python](../algo-library/src/main/resources/python/words-top-heap.py)
  - 先统计词频。让堆顶始终是候选中最差的词，也就是频次最低或同频时字典序最大的词。保留前 k 个，逆序取出。处理完任一前缀后，堆中包含前缀内最好的至多 k 个候选。
- 词频分桶与桶内字典序　[Java](../algo-library/src/main/resources/lessons/words-top-buckets.algo) · [C++](../algo-library/src/main/resources/cpp/words-top-buckets.cpp) · [Python](../algo-library/src/main/resources/python/words-top-buckets.py)

**CT 335 · 12 次**　[407 · 接雨水 II](https://leetcode.cn/problems/trapping-rain-water-ii/)　·　困难　·　[题目与示例](QUESTIONS.md#335-接雨水-ii)

- **最优解**　最小堆维护最低外边界　[Java](../algo-library/src/main/resources/lessons/rain-grid-heap.algo) · [C++](../algo-library/src/main/resources/cpp/rain-grid-heap.cpp) · [Python](../algo-library/src/main/resources/python/rain-grid-heap.py)
  - 让所有边界格先进入最小堆，每次取最低的已知出口，向内检查尚未访问的邻格。低于出口的部分可以蓄水，再以填满后的高度把邻格放入堆。当前堆顶是尚未封闭区域的最低已知出口。
- 从上界反复降低水面　[Java](../algo-library/src/main/resources/lessons/rain-grid-relax.algo) · [C++](../algo-library/src/main/resources/cpp/rain-grid-relax.cpp) · [Python](../algo-library/src/main/resources/python/rain-grid-relax.py)

**CT 391 · 8 次**　[373 · 查找和最小的K对数字](https://leetcode.cn/problems/find-k-pairs-with-smallest-sums/)　·　中等　·　[题目与示例](QUESTIONS.md#391-查找和最小的k对数字)

- **最优解**　短边建堆与多路归并　[Java](../algo-library/src/main/resources/lessons/pairs-k-merge.algo) · [C++](../algo-library/src/main/resources/cpp/pairs-k-merge.cpp) · [Python](../algo-library/src/main/resources/python/pairs-k-merge.py)
  - 固定较短数组中的一个下标，沿另一个数组依次配对，就形成一条有序序列。用最小堆维护各条序列的当前项，每弹出一对，仅补入该序列的下一项。每条序列内部有序，因此所有未取元素的最小值必在堆中。
- 二分第 k 小的和再筛选　[Java](../algo-library/src/main/resources/lessons/pairs-k-threshold.algo) · [C++](../algo-library/src/main/resources/cpp/pairs-k-threshold.cpp) · [Python](../algo-library/src/main/resources/python/pairs-k-threshold.py)

**CT 395 · 8 次**　[480 · 滑动窗口中位数](https://leetcode.cn/problems/sliding-window-median/)　·　困难　·　[题目与示例](QUESTIONS.md#395-滑动窗口中位数)

- **最优解**　双堆延迟删除与定期重建　[Java](../algo-library/src/main/resources/lessons/median-window-lazy.algo) · [C++](../algo-library/src/main/resources/cpp/median-window-lazy.cpp) · [Python](../algo-library/src/main/resources/python/median-window-lazy.py)
  - 用最大堆放较小一半，最小堆放较大一半，前者有效元素相等或多一个。移出时先按所在堆登记待删次数，等它到堆顶再移除。积压超过一个窗口时过滤重建。两个有效集合始终有序分隔。
- 二分定位与有序表维护　[Java](../algo-library/src/main/resources/lessons/median-window-ordered.algo) · [C++](../algo-library/src/main/resources/cpp/median-window-ordered.cpp) · [Python](../algo-library/src/main/resources/python/median-window-ordered.py)

**CT 397 · 8 次**　[716 · 最大栈](https://leetcode.cn/problems/max-stack/)　·　简单　·　[题目与示例](QUESTIONS.md#397-最大栈)

- **最优解**　双向链表与按值索引的堆　[Java](../algo-library/src/main/resources/lessons/max-stack-linked-heap.algo) · [C++](../algo-library/src/main/resources/cpp/max-stack-linked-heap.cpp) · [Python](../algo-library/src/main/resources/python/max-stack-linked-heap.py)
  - 用两个下标数组把仍有效的入栈事件连成双向链表，栈顶指向最后一项。堆按值从大到小、相同时按时间从晚到早排列。普通出栈只断开链接，访问最大值时跳过已删除事件。链表依时间顺序保留所有未删节点，所以尾部就是栈顶。
- 栈顶向下寻找最大值　[Java](../algo-library/src/main/resources/lessons/max-stack-scan.algo) · [C++](../algo-library/src/main/resources/cpp/max-stack-scan.cpp) · [Python](../algo-library/src/main/resources/python/max-stack-scan.py)

**CT 425 · 7 次**　[703 · 数据流中的第K大元素](https://leetcode.cn/problems/kth-largest-element-in-a-stream/)　·　简单　·　[题目与示例](QUESTIONS.md#425-数据流中的第k大元素)

- **最优解**　大小为 k 的最小堆　[Java](../algo-library/src/main/resources/lessons/kth-stream-minheap.algo) · [C++](../algo-library/src/main/resources/cpp/kth-stream-minheap.cpp) · [Python](../algo-library/src/main/resources/python/kth-stream-minheap.py)
  - 把初始项和新到达的项都送入同一个最小堆。每加入一个新值，若堆中已有超过 k 个元素就移除最小者。新数据处理完后堆顶就是当前第 k 大。每轮最多只新增一项。
- 前 k 位降序插入　[Java](../algo-library/src/main/resources/lessons/kth-stream-order.algo) · [C++](../algo-library/src/main/resources/cpp/kth-stream-order.cpp) · [Python](../algo-library/src/main/resources/python/kth-stream-order.py)

**CT 428 · 7 次**　[剑指 Offer 41 · LCR 160 · 数据流中的中位数](https://leetcode.cn/problems/shu-ju-liu-zhong-de-zhong-wei-shu-lcof/)　·　困难　·　[题目与示例](QUESTIONS.md#428-数据流中的中位数)

- **最优解**　大小堆平衡　[Java](../algo-library/src/main/resources/lessons/ct428-stream-median.algo) · [C++](../algo-library/src/main/resources/cpp/ct428-stream-median.cpp) · [Python](../algo-library/src/main/resources/python/ct428-stream-median.py)
  - 数据流中的中位数沿用「数据流的中位数」的输入约定。用两个堆维护较小和较大两半，单次插入只需对数次调整，读取中位数只看堆顶。
- 有序表二分插入　[Java](../algo-library/src/main/resources/lessons/ct428-median-sorted.algo) · [C++](../algo-library/src/main/resources/cpp/ct428-median-sorted.cpp) · [Python](../algo-library/src/main/resources/python/ct428-median-sorted.py)

**CT 470 · 5 次**　[632 · 最小区间](https://leetcode.cn/problems/smallest-range-covering-elements-from-k-lists/)　·　困难　·　[题目与示例](QUESTIONS.md#470-最小区间)

- **最优解**　最小堆推进最小端点　[Java](../algo-library/src/main/resources/lessons/range-cover-heap.algo) · [C++](../algo-library/src/main/resources/cpp/range-cover-heap.cpp) · [Python](../algo-library/src/main/resources/python/range-cover-heap.py)
  - 每列先取一个数进入最小堆，同时维护堆中最大值。当前最小和最大值可以覆盖全部列表。每轮仅从最小值所在列表取下一项替换它，直到某列用尽。要让当前覆盖区间变短，必须提高最小值，单独移动其他列只能维持或增大右端。
- 统一排序与覆盖窗口　[Java](../algo-library/src/main/resources/lessons/range-cover-sorted.algo) · [C++](../algo-library/src/main/resources/cpp/range-cover-sorted.cpp) · [Python](../algo-library/src/main/resources/python/range-cover-sorted.py)

**CT 654 · 3 次**　[973 · 最接近原点的 K 个点](https://leetcode.cn/problems/k-closest-points-to-origin/)　·　中等　·　[题目与示例](QUESTIONS.md#654-最接近原点的-k-个点)

- **最优解**　定长最大堆　[Java](../algo-library/src/main/resources/lessons/ct654-heap.algo) · [C++](../algo-library/src/main/resources/cpp/ct654-heap.cpp) · [Python](../algo-library/src/main/resources/python/ct654-heap.py)
  - 让最大堆只保留距离最近的 K 个点。新点到来时直接淘汰当前最远的点，最后按出堆倒序填写，适合点很多而 K 较小的情况。
- 距离排序　[Java](../algo-library/src/main/resources/lessons/ct654-sort.algo) · [C++](../algo-library/src/main/resources/cpp/ct654-sort.cpp) · [Python](../algo-library/src/main/resources/python/ct654-sort.py)

**CT 767 · 2 次**　[1172 · 餐盘栈](https://leetcode.cn/problems/dinner-plate-stacks/)　·　困难　·　[题目与示例](QUESTIONS.md#767-餐盘栈)

- **最优解**　最小堆与非空右界　[Java](../algo-library/src/main/resources/lessons/ct767-heap.algo) · [C++](../algo-library/src/main/resources/cpp/ct767-heap.cpp) · [Python](../algo-library/src/main/resources/python/ct767-heap.py)
  - 用最小堆维护候选空位栈号，再记录最靠右的非空栈。左侧出现空位时把编号送回堆中，后续入栈仍然优先填最左位置。
- 双向逐栈查找　[Java](../algo-library/src/main/resources/lessons/ct767-scan.algo) · [C++](../algo-library/src/main/resources/cpp/ct767-scan.cpp) · [Python](../algo-library/src/main/resources/python/ct767-scan.py)

**CT 959 · 1 次**　[1046 · 最后一块石头的重量](https://leetcode.cn/problems/last-stone-weight/)　·　简单　·　[题目与示例](QUESTIONS.md#959-最后一块石头的重量)

- **最优解**　最大堆逐轮碰撞　[Java](../algo-library/src/main/resources/lessons/ct959-heap.algo) · [C++](../algo-library/src/main/resources/cpp/ct959-heap.cpp) · [Python](../algo-library/src/main/resources/python/ct959-heap.py)
  - 每轮都要取出最重的两块石头，新产生的石头又可能改变排序。最大堆能直接维护这一动态顺序，免去每轮完整排序。
- 按重量清点碰撞　[Java](../algo-library/src/main/resources/lessons/ct959-frequency.algo) · [C++](../algo-library/src/main/resources/cpp/ct959-frequency.cpp) · [Python](../algo-library/src/main/resources/python/ct959-frequency.py)

**CT 969 · 1 次**　[502 · IPO 项目选择](https://leetcode.cn/problems/ipo/)　·　困难　·　[题目与示例](QUESTIONS.md#969-ipo-项目选择)

榜单原名为“IPO”。

- **最优解**　门槛排序与利润堆　[Java](../algo-library/src/main/resources/lessons/ct969-heap.algo) · [C++](../algo-library/src/main/resources/cpp/ct969-heap.cpp) · [Python](../algo-library/src/main/resources/python/ct969-heap.py)
  - 完成项目只增加资本，不会降低后续可行性。按门槛排序后把当前能做的项目放进最大堆，每次优先选择利润最高者，为下一次选择保留最多资本。
- 可行项目子集　[Java](../algo-library/src/main/resources/lessons/ct969-subsets.algo) · [C++](../algo-library/src/main/resources/cpp/ct969-subsets.cpp) · [Python](../algo-library/src/main/resources/python/ct969-subsets.py)

**CT 1117 · 1 次**　[1675 · 数组的最小偏移量](https://leetcode.cn/problems/minimize-deviation-in-array/)　·　困难　·　[题目与示例](QUESTIONS.md#1117-数组的最小偏移量)

- **最优解**　最大值优先减半　[Java](../algo-library/src/main/resources/lessons/ct1117-heap.algo) · [C++](../algo-library/src/main/resources/cpp/ct1117-heap.cpp) · [Python](../algo-library/src/main/resources/python/ct1117-heap.py)
  - 先把所有奇数翻倍，得到每项能达到的最大值。此后若想缩小当前范围，就必须降低最大值。用最大堆逐次将偶数最大值减半，并同步维护最小值。
- 可达值排序与覆盖窗口　[Java](../algo-library/src/main/resources/lessons/ct1117-cover.algo) · [C++](../algo-library/src/main/resources/cpp/ct1117-cover.cpp) · [Python](../algo-library/src/main/resources/python/ct1117-cover.py)

**CT 1121 · 1 次**　[355 · 设计推特](https://leetcode.cn/problems/design-twitter/)　·　中等　·　[题目与示例](QUESTIONS.md#1121-设计推特)

- **最优解**　作者链与最大堆归并　[Java](../algo-library/src/main/resources/lessons/ct1121-merge.algo) · [C++](../algo-library/src/main/resources/cpp/ct1121-merge.cpp) · [Python](../algo-library/src/main/resources/python/ct1121-merge.py)
  - 每位作者的帖子天然按时间排列。堆中只放每个可见作者最近一条未读帖，每次取出最新记录后顺着同一作者向前补位，避免遍历无关历史。
- 全局时间表逆序过滤　[Java](../algo-library/src/main/resources/lessons/ct1121-scan.algo) · [C++](../algo-library/src/main/resources/cpp/ct1121-scan.cpp) · [Python](../algo-library/src/main/resources/python/ct1121-scan.py)

## 矩阵模拟

[返回分类索引](#分类索引)

**CT 24 · 263 次**　[54 · 螺旋矩阵](https://leetcode.cn/problems/spiral-matrix/)　·　中等　·　[题目与示例](QUESTIONS.md#024-螺旋矩阵)　·　[代码随想录](https://programmercarl.com/algo/other/0054-spiral-matrix.html)

- **最优解**　四边界收缩　[Java](../algo-library/src/main/resources/lessons/spiral-matrix.algo) · [C++](../algo-library/src/main/resources/cpp/spiral-matrix.cpp) · [Python](../algo-library/src/main/resources/python/spiral-matrix.py)
  - 维护上下左右四条边界可以保证每个元素恰好输出一次。无需额外访问表，最后只剩一行或一列时也能正确收束。
- 访问标记与转向模拟　[Java](../algo-library/src/main/resources/lessons/spiral-turn.algo) · [C++](../algo-library/src/main/resources/cpp/spiral-turn.cpp) · [Python](../algo-library/src/main/resources/python/spiral-turn.py)

**CT 80 · 85 次**　[48 · 旋转图像](https://leetcode.cn/problems/rotate-image/)　·　中等　·　[题目与示例](QUESTIONS.md#080-旋转图像)　·　[代码随想录](https://programmercarl.com/hot100/0048.rotate-image.html)

- **最优解**　转置与逐行翻转　[Java](../algo-library/src/main/resources/lessons/rotate-image.algo) · [C++](../algo-library/src/main/resources/cpp/rotate-image.cpp) · [Python](../algo-library/src/main/resources/python/rotate-image.py)
  - 对角线转置后再逐行翻转即可完成坐标映射。与四点轮换同为平方时间、常数额外空间，这种写法更方便检查方向。
- 逐圈四点轮换　[Java](../algo-library/src/main/resources/lessons/rotate-layer.algo) · [C++](../algo-library/src/main/resources/cpp/rotate-layer.cpp) · [Python](../algo-library/src/main/resources/python/rotate-layer.py)
- 结果矩阵映射　[Java](../algo-library/src/main/resources/lessons/rotate-buffer.algo) · [C++](../algo-library/src/main/resources/cpp/rotate-buffer.cpp) · [Python](../algo-library/src/main/resources/python/rotate-buffer.py)

**CT 128 · 48 次**　[498 · 对角线遍历](https://leetcode.cn/problems/diagonal-traverse/)　·　中等　·　[题目与示例](QUESTIONS.md#128-对角线遍历)

- **最优解**　按行列和枚举斜线　[Java](../algo-library/src/main/resources/lessons/diagonal-sums.algo) · [C++](../algo-library/src/main/resources/cpp/diagonal-sums.cpp) · [Python](../algo-library/src/main/resources/python/diagonal-sums.py)
  - 同一条斜线的行列下标和不变。枚举行列和，再根据奇偶确定从较大行号还是较小行号开始。行号不越界且列号在合法区间，恰好给出一段连续的行号范围。
- 碰到边界换向　[Java](../algo-library/src/main/resources/lessons/diagonal-walk.algo) · [C++](../algo-library/src/main/resources/cpp/diagonal-walk.cpp) · [Python](../algo-library/src/main/resources/python/diagonal-walk.py)

**CT 145 · 42 次**　[59 · 螺旋矩阵 II](https://leetcode.cn/problems/spiral-matrix-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#145-螺旋矩阵-ii)　·　[代码随想录](https://programmercarl.com/algo/array/0059-spiral-matrix-ii.html)

- **最优解**　四条边向内收缩　[Java](../algo-library/src/main/resources/lessons/spiral-generate.algo) · [C++](../algo-library/src/main/resources/cpp/spiral-generate.cpp) · [Python](../algo-library/src/main/resources/python/spiral-generate.py)
  - 以外圈左上和右下的下标为边界，四条边各自包含起点、排除终点。写完一圈就同时向内缩进。四个半开区间互不重叠，恰好覆盖这一圈。
- 方向向量模拟转弯　[Java](../algo-library/src/main/resources/lessons/spiral-fill-turn.algo) · [C++](../algo-library/src/main/resources/cpp/spiral-fill-turn.cpp) · [Python](../algo-library/src/main/resources/python/spiral-fill-turn.py)

**CT 198 · 25 次**　[剑指 Offer 29 · LCR 146 · 顺时针打印矩阵](https://leetcode.cn/problems/shun-shi-zhen-da-yin-ju-zhen-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#198-顺时针打印矩阵)

- **最优解**　四边界收缩　[Java](../algo-library/src/main/resources/lessons/ct198-spiral-matrix.algo) · [C++](../algo-library/src/main/resources/cpp/ct198-spiral-matrix.cpp) · [Python](../algo-library/src/main/resources/python/ct198-spiral-matrix.py)
  - 顺时针打印矩阵与螺旋矩阵采用相同输入约定。维护上下左右四条边界可以保证每个元素恰好输出一次。无需额外访问表，最后只剩一行或一列时也能正确收束。
- 访问标记与转向模拟　[Java](../algo-library/src/main/resources/lessons/ct198-spiral-turn.algo) · [C++](../algo-library/src/main/resources/cpp/ct198-spiral-turn.cpp) · [Python](../algo-library/src/main/resources/python/ct198-spiral-turn.py)

**CT 341 · 11 次**　[面试题 01.07 · 旋转矩阵](https://leetcode.cn/problems/rotate-matrix-lcci/)　·　中等　·　[题目与示例](QUESTIONS.md#341-旋转矩阵)

- **最优解**　转置与逐行翻转　[Java](../algo-library/src/main/resources/lessons/ct341-rotate-image.algo) · [C++](../algo-library/src/main/resources/cpp/ct341-rotate-image.cpp) · [Python](../algo-library/src/main/resources/python/ct341-rotate-image.py)
  - 顺时针旋转把 (i,j) 送到 (j,n−1−i)。先沿主对角线转置，再反转每一行，就能在原矩阵完成两步映射，每个位置只需常数次访问。
- 逐圈四点轮换　[Java](../algo-library/src/main/resources/lessons/ct341-rotate-layer.algo) · [C++](../algo-library/src/main/resources/cpp/ct341-rotate-layer.cpp) · [Python](../algo-library/src/main/resources/python/ct341-rotate-layer.py)
- 结果矩阵映射　[Java](../algo-library/src/main/resources/lessons/ct341-rotate-buffer.algo) · [C++](../algo-library/src/main/resources/cpp/ct341-rotate-buffer.cpp) · [Python](../algo-library/src/main/resources/python/ct341-rotate-buffer.py)

**CT 350 · 11 次**　[73 · 矩阵置零](https://leetcode.cn/problems/set-matrix-zeroes/)　·　中等　·　[题目与示例](QUESTIONS.md#350-矩阵置零)　·　[代码随想录](https://programmercarl.com/hot100/0073.set-matrix-zeroes.html)

- **最优解**　首行首列复用标记　[Java](../algo-library/src/main/resources/lessons/matrix-zeroes.algo) · [C++](../algo-library/src/main/resources/cpp/matrix-zeroes.cpp) · [Python](../algo-library/src/main/resources/python/matrix-zeroes.py)
  - 在更新任何内部格之前，将行列是否含零编码到原有边界。额外只需区分首行和首列自身的状态。
- 两组布尔数组记录原零点　[Java](../algo-library/src/main/resources/lessons/matrix-zeroes-flags.algo) · [C++](../algo-library/src/main/resources/cpp/matrix-zeroes-flags.cpp) · [Python](../algo-library/src/main/resources/python/matrix-zeroes-flags.py)

**CT 468 · 5 次**　[463 · 岛屿的周长](https://leetcode.cn/problems/island-perimeter/)　·　简单　·　[题目与示例](QUESTIONS.md#468-岛屿的周长)　·　[代码随想录](https://programmercarl.com/algo/other/0463-island-perimeter.html)

- **最优解**　逐格减去两次公共边　[Java](../algo-library/src/main/resources/lessons/perimeter-shared-edges.algo) · [C++](../algo-library/src/main/resources/cpp/perimeter-shared-edges.cpp) · [Python](../algo-library/src/main/resources/python/perimeter-shared-edges.py)
  - 每遇到陆地就加四条边。若上方或左方也是陆地，就分别扣除两条边，避免把同一条内部边当成两个格子的外边。每条相邻的陆地边恰好在右侧或下方格子被处理时发现一次。
- 直接统计四向暴露边　[Java](../algo-library/src/main/resources/lessons/perimeter-water-edges.algo) · [C++](../algo-library/src/main/resources/cpp/perimeter-water-edges.cpp) · [Python](../algo-library/src/main/resources/python/perimeter-water-edges.py)

**CT 482 · 5 次**　[311 · 稀疏矩阵的乘法](https://leetcode.cn/problems/sparse-matrix-multiplication/)　·　中等　·　[题目与示例](QUESTIONS.md#482-稀疏矩阵的乘法)

- **最优解**　索引右矩阵各行的非零列　[Java](../algo-library/src/main/resources/lessons/sparse-index.algo) · [C++](../algo-library/src/main/resources/cpp/sparse-index.cpp) · [Python](../algo-library/src/main/resources/python/sparse-index.py)
  - 先为右矩阵的每一行记录非零元素的列号。遍历左矩阵的非零位置，按公共维度查到对应列表，只对实际产生贡献的列做乘加。乘积的每一项都对应唯一的行号、公共下标和列号。
- 按非零因子叠加整行　[Java](../algo-library/src/main/resources/lessons/sparse-rows.algo) · [C++](../algo-library/src/main/resources/cpp/sparse-rows.cpp) · [Python](../algo-library/src/main/resources/python/sparse-rows.py)

**CT 831 · 2 次**　[867 · 转置矩阵](https://leetcode.cn/problems/transpose-matrix/)　·　简单　·　[题目与示例](QUESTIONS.md#831-转置矩阵)

- **最优解**　交换坐标复制　[Java](../algo-library/src/main/resources/lessons/ct831-copy.algo) · [C++](../algo-library/src/main/resources/cpp/ct831-copy.cpp) · [Python](../algo-library/src/main/resources/python/ct831-copy.py)
  - 转置只交换行号和列号。先按原列数、原行数分配新矩阵，再将每个元素放进交换坐标后的唯一位置，长方形和正方形都可以统一处理。
- 展平后的置换环　[Java](../algo-library/src/main/resources/lessons/ct831-cycles.algo) · [C++](../algo-library/src/main/resources/cpp/ct831-cycles.cpp) · [Python](../algo-library/src/main/resources/python/ct831-cycles.py)

**CT 986 · 1 次**　[419 · 甲板上的战舰](https://leetcode.cn/problems/battleships-in-a-board/)　·　中等　·　[题目与示例](QUESTIONS.md#986-甲板上的战舰)

- **最优解**　只统计船头　[Java](../algo-library/src/main/resources/lessons/ct986-heads.algo) · [C++](../algo-library/src/main/resources/cpp/ct986-heads.cpp) · [Python](../algo-library/src/main/resources/python/ct986-heads.py)
  - 每艘船都是一条水平或竖直直线，且不同船之间不共边。只有最上方或最左侧的船头既无上邻船格又无左邻船格。
- 搜索相连船格　[Java](../algo-library/src/main/resources/lessons/ct986-flood.algo) · [C++](../algo-library/src/main/resources/cpp/ct986-flood.cpp) · [Python](../algo-library/src/main/resources/python/ct986-flood.py)

**CT 994 · 1 次**　[289 · 生命游戏](https://leetcode.cn/problems/game-of-life/)　·　中等　·　[题目与示例](QUESTIONS.md#994-生命游戏)

- **最优解**　双位并存　[Java](../algo-library/src/main/resources/lessons/ct994-bits.algo) · [C++](../algo-library/src/main/resources/cpp/ct994-bits.cpp) · [Python](../algo-library/src/main/resources/python/ct994-bits.py)
  - 所有格子都要读取同一代状态。旧状态只占最低位，新状态写入第二位，最后统一右移便能原地完成同步更新。
- 新旧棋盘分离　[Java](../algo-library/src/main/resources/lessons/ct994-buffer.algo) · [C++](../algo-library/src/main/resources/cpp/ct994-buffer.cpp) · [Python](../algo-library/src/main/resources/python/ct994-buffer.py)

**CT 1093 · 1 次**　[566 · 重塑矩阵](https://leetcode.cn/problems/reshape-the-matrix/)　·　简单　·　[题目与示例](QUESTIONS.md#1093-重塑矩阵)

- **最优解**　线性下标换算　[Java](../algo-library/src/main/resources/lessons/ct1093-index.algo) · [C++](../algo-library/src/main/resources/cpp/ct1093-index.cpp) · [Python](../algo-library/src/main/resources/python/ct1093-index.py)
  - 重塑前后行优先次序不变。用同一个线性下标分别除以新旧列数，就能直接定位对应位置，不需要中间序列。
- 队列暂存行优先序　[Java](../algo-library/src/main/resources/lessons/ct1093-queue.algo) · [C++](../algo-library/src/main/resources/cpp/ct1093-queue.cpp) · [Python](../algo-library/src/main/resources/python/ct1093-queue.py)

**CT 1146 · 1 次**　[361 · 轰炸敌人](https://leetcode.cn/problems/bomb-enemy/)　·　中等　·　[题目与示例](QUESTIONS.md#1146-轰炸敌人)

- **最优解**　无墙区段共享计数　[Java](../algo-library/src/main/resources/lessons/ct1146-segments.algo) · [C++](../algo-library/src/main/resources/cpp/ct1146-segments.cpp) · [Python](../algo-library/src/main/resources/python/ct1146-segments.py)
  - 同一行相邻两堵墙之间的所有空格能击中相同的横向敌人，纵向也一样。每段只统计一次，后续位置复用，避免反复扫到墙边。
- 每个空位向四周扫描　[Java](../algo-library/src/main/resources/lessons/ct1146-directions.algo) · [C++](../algo-library/src/main/resources/cpp/ct1146-directions.cpp) · [Python](../algo-library/src/main/resources/python/ct1146-directions.py)

## 计数

[返回分类索引](#分类索引)

**CT 600 · 3 次**　[997 · 找到小镇的法官](https://leetcode.cn/problems/find-the-town-judge/)　·　简单　·　[题目与示例](QUESTIONS.md#600-找到小镇的法官)

- **最优解**　入度减出度计分　[Java](../algo-library/src/main/resources/lessons/ct600-score.algo) · [C++](../algo-library/src/main/resources/cpp/ct600-score.cpp) · [Python](../algo-library/src/main/resources/python/ct600-score.py)
  - 同一人对另一人的信任关系不重复，且禁止自环。因此入度减出度达到 n−1 就同时满足两个条件。只需扫描一次关系表，再检查一张计分表。
- 筛选唯一候选再验票　[Java](../algo-library/src/main/resources/lessons/ct600-verify.algo) · [C++](../algo-library/src/main/resources/cpp/ct600-verify.cpp) · [Python](../algo-library/src/main/resources/python/ct600-verify.py)

**CT 650 · 3 次**　[1497 · 检查数组对是否可以被 k 整除](https://leetcode.cn/problems/check-if-array-pairs-are-divisible-by-k/)　·　中等　·　[题目与示例](QUESTIONS.md#650-检查数组对是否可以被-k-整除)

- **最优解**　分组检查互补数量　[Java](../algo-library/src/main/resources/lessons/ct650-groups.algo) · [C++](../algo-library/src/main/resources/cpp/ct650-groups.cpp) · [Python](../algo-library/src/main/resources/python/ct650-groups.py)
  - 能否配对仅取决于模 k 的余数。统计归一化余数，互补组要求数量相同，自补组要求数量为偶数，可以一次判断。
- 在线抵消待配元素　[Java](../algo-library/src/main/resources/lessons/ct650-match.algo) · [C++](../algo-library/src/main/resources/cpp/ct650-match.cpp) · [Python](../algo-library/src/main/resources/python/ct650-match.py)

**CT 672 · 2 次**　[1170 · 比较字符串最小字母出现频次](https://leetcode.cn/problems/compare-strings-by-frequency-of-the-smallest-character/)　·　简单　·　[题目与示例](QUESTIONS.md#672-比较字符串最小字母出现频次)

- **最优解**　频次分桶后缀累加　[Java](../algo-library/src/main/resources/lessons/ct672-buckets.algo) · [C++](../algo-library/src/main/resources/cpp/ct672-buckets.cpp) · [Python](../algo-library/src/main/resources/python/ct672-buckets.py)
  - 单词长度不超过十，最小字母的频次也只有十种可能。按频次分桶并从右向左累加，每次查询直接读取下一档的累计数量。
- 排序后查找严格上界　[Java](../algo-library/src/main/resources/lessons/ct672-binary.algo) · [C++](../algo-library/src/main/resources/cpp/ct672-binary.cpp) · [Python](../algo-library/src/main/resources/python/ct672-binary.py)

**CT 684 · 2 次**　[750 · 角矩形的数量](https://leetcode.cn/problems/number-of-corner-rectangles/)　·　中等　·　[题目与示例](QUESTIONS.md#684-角矩形的数量)

- **最优解**　行对组合计数　[Java](../algo-library/src/main/resources/lessons/ct684-rows.algo) · [C++](../algo-library/src/main/resources/cpp/ct684-rows.cpp) · [Python](../algo-library/src/main/resources/python/ct684-rows.py)
  - 固定上下两行后，只需统计两行同时为一的列数。每两列形成一个唯一矩形，用组合数取代再次枚举两列。
- 列对历史计数　[Java](../algo-library/src/main/resources/lessons/ct684-columns.algo) · [C++](../algo-library/src/main/resources/cpp/ct684-columns.cpp) · [Python](../algo-library/src/main/resources/python/ct684-columns.py)

**CT 756 · 2 次**　[1267 · 统计参与通信的服务器](https://leetcode.cn/problems/count-servers-that-communicate/)　·　中等　·　[题目与示例](QUESTIONS.md#756-统计参与通信的服务器)

- **最优解**　行列计数　[Java](../algo-library/src/main/resources/lessons/ct756-counts.algo) · [C++](../algo-library/src/main/resources/cpp/ct756-counts.cpp) · [Python](../algo-library/src/main/resources/python/ct756-counts.py)
  - 服务器只需要检查自己所在行和列是否还有同伴。提前计算每行每列的数量，再次遍历时就可以常数时间判定每台设备。
- 逐台查找伙伴　[Java](../algo-library/src/main/resources/lessons/ct756-search.algo) · [C++](../algo-library/src/main/resources/cpp/ct756-search.cpp) · [Python](../algo-library/src/main/resources/python/ct756-search.py)

**CT 766 · 2 次**　[1614 · 括号的最大嵌套深度](https://leetcode.cn/problems/maximum-nesting-depth-of-the-parentheses/)　·　简单　·　[题目与示例](QUESTIONS.md#766-括号的最大嵌套深度)

- **最优解**　扫描未闭合括号数　[Java](../algo-library/src/main/resources/lessons/ct766-count.algo) · [C++](../algo-library/src/main/resources/cpp/ct766-count.cpp) · [Python](../algo-library/src/main/resources/python/ct766-count.py)
  - 只需记录尚未匹配的左括号数量。每读到一个左括号，当前嵌套层数增加一，记录最大值即可，无需保存括号下标。
- 逐轮消去最内层括号　[Java](../algo-library/src/main/resources/lessons/ct766-peel.algo) · [C++](../algo-library/src/main/resources/cpp/ct766-peel.cpp) · [Python](../algo-library/src/main/resources/python/ct766-peel.py)

**CT 802 · 2 次**　[383 · 赎金信](https://leetcode.cn/problems/ransom-note/)　·　简单　·　[题目与示例](QUESTIONS.md#802-赎金信)　·　[代码随想录](https://programmercarl.com/algo/hash-table/0383-ransom-note.html)

- **最优解**　逐字扣减库存　[Java](../algo-library/src/main/resources/lessons/ct802-counts.algo) · [C++](../algo-library/src/main/resources/cpp/ct802-counts.cpp) · [Python](../algo-library/src/main/resources/python/ct802-counts.py)
  - 每张字母纸片只能用一次。先统计杂志的可用字母，再按信件顺序扣减就能直接找出第一个供不应求的字母。
- 排序后顺序匹配　[Java](../algo-library/src/main/resources/lessons/ct802-sorted.algo) · [C++](../algo-library/src/main/resources/cpp/ct802-sorted.cpp) · [Python](../algo-library/src/main/resources/python/ct802-sorted.py)

**CT 869 · 1 次**　[1512 · 好数对的数目](https://leetcode.cn/problems/number-of-good-pairs/)　·　简单　·　[题目与示例](QUESTIONS.md#869-好数对的数目)

- **最优解**　按右端点累计频次　[Java](../algo-library/src/main/resources/lessons/ct869-freq.algo) · [C++](../algo-library/src/main/resources/cpp/ct869-freq.cpp) · [Python](../algo-library/src/main/resources/python/ct869-freq.py)
  - 固定较大的下标，之前出现过多少个相同值就新增多少对。值域只有一百，可以直接用频次数组记录，避免重复枚举。
- 枚举不同下标对　[Java](../algo-library/src/main/resources/lessons/ct869-enumerate.algo) · [C++](../algo-library/src/main/resources/cpp/ct869-enumerate.cpp) · [Python](../algo-library/src/main/resources/python/ct869-enumerate.py)

**CT 879 · 1 次**　[1093 · 大样本统计](https://leetcode.cn/problems/statistics-from-a-large-sample/)　·　中等　·　[题目与示例](QUESTIONS.md#879-大样本统计)

- **最优解**　累计频数定位中位数　[Java](../algo-library/src/main/resources/lessons/ct879-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct879-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct879-prefix.py)
  - 大样本已经按数值分组，可以直接在频数上求和、比较最大频数，并从累计频数定位中位数的两个秩，不需要展开成原始数据。
- 二分样本秩　[Java](../algo-library/src/main/resources/lessons/ct879-search.algo) · [C++](../algo-library/src/main/resources/cpp/ct879-search.cpp) · [Python](../algo-library/src/main/resources/python/ct879-search.py)

**CT 905 · 1 次**　[447 · 回旋镖的数量](https://leetcode.cn/problems/number-of-boomerangs/)　·　简单　·　[题目与示例](QUESTIONS.md#905-回旋镖的数量)

- **最优解**　在线统计同距点　[Java](../algo-library/src/main/resources/lessons/ct905-hash.algo) · [C++](../algo-library/src/main/resources/cpp/ct905-hash.cpp) · [Python](../algo-library/src/main/resources/python/ct905-hash.py)
  - 固定中心后只需比较距离平方。同一距离上每多一个点，它都能与此前每个等距点搭配出两种顺序。哈希表让每个中心只需扫描一次。
- 距离排序后分组　[Java](../algo-library/src/main/resources/lessons/ct905-groups.algo) · [C++](../algo-library/src/main/resources/cpp/ct905-groups.cpp) · [Python](../algo-library/src/main/resources/python/ct905-groups.py)

**CT 931 · 1 次**　[1010 · 总持续时间可被 60 整除的歌曲](https://leetcode.cn/problems/pairs-of-songs-with-total-durations-divisible-by-60/)　·　简单　·　[题目与示例](QUESTIONS.md#931-总持续时间可被-60-整除的歌曲)

- **最优解**　在线互补余数　[Java](../algo-library/src/main/resources/lessons/ct931-stream.algo) · [C++](../algo-library/src/main/resources/cpp/ct931-stream.cpp) · [Python](../algo-library/src/main/resources/python/ct931-stream.py)
  - 处理一首新歌时，只需知道之前有几首歌的时长余数能与它互补。先统计再登记，恰好令每个位置对只被计算一次。
- 余数组合计数　[Java](../algo-library/src/main/resources/lessons/ct931-groups.algo) · [C++](../algo-library/src/main/resources/cpp/ct931-groups.cpp) · [Python](../algo-library/src/main/resources/python/ct931-groups.py)

**CT 968 · 1 次**　[645 · 错误的集合](https://leetcode.cn/problems/set-mismatch/)　·　简单　·　[题目与示例](QUESTIONS.md#968-错误的集合)

- **最优解**　逐值清点次数　[Java](../algo-library/src/main/resources/lessons/ct968-count.algo) · [C++](../algo-library/src/main/resources/cpp/ct968-count.cpp) · [Python](../algo-library/src/main/resources/python/ct968-count.py)
  - 合法取值刚好覆盖一到数组长度，每个数都能用作计数表下标。出现两次和从未出现的两个位置分别就是重复数和缺失数。
- 异或分组还原　[Java](../algo-library/src/main/resources/lessons/ct968-xor.algo) · [C++](../algo-library/src/main/resources/cpp/ct968-xor.cpp) · [Python](../algo-library/src/main/resources/python/ct968-xor.py)

**CT 1080 · 1 次**　[835 · 图像重叠](https://leetcode.cn/problems/image-overlap/)　·　中等　·　[题目与示例](QUESTIONS.md#1080-图像重叠)

- **最优解**　亮点对位移计数　[Java](../algo-library/src/main/resources/lessons/ct1080-offset.algo) · [C++](../algo-library/src/main/resources/cpp/ct1080-offset.cpp) · [Python](../algo-library/src/main/resources/python/ct1080-offset.py)
  - 任取两张图中的两个亮点，它们只有在一个确定的位移下才会重合。统计各个位移收到的亮点对数量，最大值就是最佳重叠数。
- 整行位移与按位求交　[Java](../algo-library/src/main/resources/lessons/ct1080-mask.algo) · [C++](../algo-library/src/main/resources/cpp/ct1080-mask.cpp) · [Python](../algo-library/src/main/resources/python/ct1080-mask.py)

**CT 1135 · 1 次**　[1615 · 最大网络秩](https://leetcode.cn/problems/maximal-network-rank/)　·　中等　·　[题目与示例](QUESTIONS.md#1135-最大网络秩)

- **最优解**　度数相加扣除直连边　[Java](../algo-library/src/main/resources/lessons/ct1135-degree.algo) · [C++](../algo-library/src/main/resources/cpp/ct1135-degree.cpp) · [Python](../algo-library/src/main/resources/python/ct1135-degree.py)
  - 两座城市相连的道路并集大小等于两座城市的度数和减去重复计入的直连道路。预处理邻接关系即可快速核对每个城市对。
- 道路编号位集合并　[Java](../algo-library/src/main/resources/lessons/ct1135-bits.algo) · [C++](../algo-library/src/main/resources/cpp/ct1135-bits.cpp) · [Python](../algo-library/src/main/resources/python/ct1135-bits.py)

## 模拟

[返回分类索引](#分类索引)

**CT 369 · 10 次**　[67 · 二进制求和](https://leetcode.cn/problems/add-binary/)　·　简单　·　[题目与示例](QUESTIONS.md#369-二进制求和)

- **最优解**　从最低位逐列进位　[Java](../algo-library/src/main/resources/lessons/binary-add-carry.algo) · [C++](../algo-library/src/main/resources/cpp/binary-add-carry.cpp) · [Python](../algo-library/src/main/resources/python/binary-add-carry.py)
  - 用两根指针从末尾取位，把可用的两位与进位相加，写出除以二的余数，把商作为新进位。低位先写入，最后反转。每个位置的列和必然等于当前输出位加两倍的下一进位。
- 从高位记录进位落点　[Java](../algo-library/src/main/resources/lessons/binary-add-propagate.algo) · [C++](../algo-library/src/main/resources/cpp/binary-add-propagate.cpp) · [Python](../algo-library/src/main/resources/python/binary-add-propagate.py)

**CT 381 · 9 次**　[722 · 删除注释](https://leetcode.cn/problems/remove-comments/)　·　中等　·　[题目与示例](QUESTIONS.md#381-删除注释)

- **最优解**　按行扫描与块注释状态　[Java](../algo-library/src/main/resources/lessons/comments-lines.algo) · [C++](../algo-library/src/main/resources/cpp/comments-lines.cpp) · [Python](../algo-library/src/main/resources/python/comments-lines.py)
  - 维护是否在块注释中，并复用当前输出行的缓冲区。遇到行注释跳过本行剩余部分，块注释中仅查找结束标志。行末若仍在块内就继续保留已有字符。缓冲区始终是最近一个有效换行之后所有已经确定保留的字符。
- 整段文本跳过注释区间　[Java](../algo-library/src/main/resources/lessons/comments-flat.algo) · [C++](../algo-library/src/main/resources/cpp/comments-flat.cpp) · [Python](../algo-library/src/main/resources/python/comments-flat.py)

**CT 416 · 7 次**　[剑指 Offer 17 · LCR 135 · 打印从1到最大的n位数](https://leetcode.cn/problems/da-yin-cong-1dao-zui-da-de-nwei-shu-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#416-打印从1到最大的n位数)

- **最优解**　计算上界后顺序枚举　[Java](../algo-library/src/main/resources/lessons/print-number-range.algo) · [C++](../algo-library/src/main/resources/cpp/print-number-range.cpp) · [Python](../algo-library/src/main/resources/python/print-number-range.py)
  - 从一开始反复乘十求出第一个超过 n 位的数，再从一递增枚举到该边界之前。使用整数运算直接得到上界。十进制恰好 n 位的最大数为十的 n 次幂减一。
- 十进制位数组模拟递增　[Java](../algo-library/src/main/resources/lessons/print-number-counter.algo) · [C++](../algo-library/src/main/resources/cpp/print-number-counter.cpp) · [Python](../algo-library/src/main/resources/python/print-number-counter.py)

**CT 694 · 2 次**　[874 · 模拟行走机器人](https://leetcode.cn/problems/walking-robot-simulation/)　·　简单　·　[题目与示例](QUESTIONS.md#694-模拟行走机器人)

- **最优解**　逐格避障　[Java](../algo-library/src/main/resources/lessons/ct694-steps.algo) · [C++](../algo-library/src/main/resources/cpp/ct694-steps.cpp) · [Python](../algo-library/src/main/resources/python/ct694-steps.py)
  - 每次前进指令最多九步，逐格尝试移动就能直接检查被阻挡的第一格。将障碍放入哈希集合，平均常数时间判断能否前进。
- 障碍投影截断　[Java](../algo-library/src/main/resources/lessons/ct694-project.algo) · [C++](../algo-library/src/main/resources/cpp/ct694-project.cpp) · [Python](../algo-library/src/main/resources/python/ct694-project.py)

**CT 745 · 2 次**　[1041 · 困于环中的机器人](https://leetcode.cn/problems/robot-bounded-in-circle/)　·　中等　·　[题目与示例](QUESTIONS.md#745-困于环中的机器人)

- **最优解**　一轮位移判定　[Java](../algo-library/src/main/resources/lessons/ct745-once.algo) · [C++](../algo-library/src/main/resources/cpp/ct745-once.cpp) · [Python](../algo-library/src/main/resources/python/ct745-once.py)
  - 一轮动作可以看成固定的平移和转向。如果一轮后没有回到原点且仍朝北，之后会持续平移，其他情况最多四轮就能闭合。
- 四轮闭合验证　[Java](../algo-library/src/main/resources/lessons/ct745-cycle.algo) · [C++](../algo-library/src/main/resources/cpp/ct745-cycle.cpp) · [Python](../algo-library/src/main/resources/python/ct745-cycle.py)

**CT 769 · 2 次**　[353 · 贪吃蛇](https://leetcode.cn/problems/design-snake-game/)　·　中等　·　[题目与示例](QUESTIONS.md#769-贪吃蛇)

- **最优解**　双端队列与占用集合　[Java](../algo-library/src/main/resources/lessons/ct769-queue.algo) · [C++](../algo-library/src/main/resources/cpp/ct769-queue.cpp) · [Python](../algo-library/src/main/resources/python/ct769-queue.py)
  - 蛇头增加一格，未进食时蛇尾同时离开。双端队列维护身体次序，占用集合快速判断碰撞，先移走将离开的尾格就能正确处理回到尾部的情况。
- 历史轨迹后缀　[Java](../algo-library/src/main/resources/lessons/ct769-history.algo) · [C++](../algo-library/src/main/resources/cpp/ct769-history.cpp) · [Python](../algo-library/src/main/resources/python/ct769-history.py)

**CT 815 · 2 次**　[989 · 数组形式的整数加法](https://leetcode.cn/problems/add-to-array-form-of-integer/)　·　简单　·　[题目与示例](QUESTIONS.md#815-数组形式的整数加法)

- **最优解**　合并剩余加数与进位　[Java](../algo-library/src/main/resources/lessons/ct815-carry.algo) · [C++](../algo-library/src/main/resources/cpp/ct815-carry.cpp) · [Python](../algo-library/src/main/resources/python/ct815-carry.py)
  - 逐位处理十进制位时可让 k 同时保存尚未参与运算的高位与来自低位的进位。这样无需将长数组转换成机器整数。
- 对齐各列后统一进位　[Java](../algo-library/src/main/resources/lessons/ct815-columns.algo) · [C++](../algo-library/src/main/resources/cpp/ct815-columns.cpp) · [Python](../algo-library/src/main/resources/python/ct815-columns.py)

**CT 868 · 1 次**　[面试题 16.22 · 兰顿蚂蚁](https://leetcode.cn/problems/langtons-ant-lcci/)　·　中等　·　[题目与示例](QUESTIONS.md#868-兰顿蚂蚁)

- **最优解**　黑格集合与动态边界　[Java](../algo-library/src/main/resources/lessons/ct868-sparse.algo) · [C++](../algo-library/src/main/resources/cpp/ct868-sparse.cpp) · [Python](../algo-library/src/main/resources/python/ct868-sparse.py)
  - 棋盘虽然没有边界，每一步却只会改变一格。用集合保存黑格并同步更新走过的位置范围，无需为从未访问的远处位置预留棋盘。
- 定长网格与轨迹裁剪　[Java](../algo-library/src/main/resources/lessons/ct868-dense.algo) · [C++](../algo-library/src/main/resources/cpp/ct868-dense.cpp) · [Python](../algo-library/src/main/resources/python/ct868-dense.py)

**CT 900 · 1 次**　[157 · 用 Read4 读取 N 个字符](https://leetcode.cn/problems/read-n-characters-given-read4/)　·　简单　·　[题目与示例](QUESTIONS.md#900-用-read4-读取-n-个字符)

- **最优解**　逐块限长复制　[Java](../algo-library/src/main/resources/lessons/ct900-block.algo) · [C++](../algo-library/src/main/resources/cpp/ct900-block.cpp) · [Python](../algo-library/src/main/resources/python/ct900-block.py)
  - 每次调用 read4 获得至多四个新字符，取本块实际长度与目标剩余容量的较小值进行复制。单次读取场景允许丢弃最后一块多出的部分。
- 按需补充字符缓冲区　[Java](../algo-library/src/main/resources/lessons/ct900-cursor.algo) · [C++](../algo-library/src/main/resources/cpp/ct900-cursor.cpp) · [Python](../algo-library/src/main/resources/python/ct900-cursor.py)

**CT 901 · 1 次**　[833 · 字符串中的查找与替换](https://leetcode.cn/problems/find-and-replace-in-string/)　·　中等　·　[题目与示例](QUESTIONS.md#901-字符串中的查找与替换)

- **最优解**　标记后顺序生成　[Java](../algo-library/src/main/resources/lessons/ct901-mark.algo) · [C++](../algo-library/src/main/resources/cpp/ct901-mark.cpp) · [Python](../algo-library/src/main/resources/python/ct901-mark.py)
  - 替换必须同时生效。先在原串上确定每个匹配操作，再按原位置从左到右生成新串，前面的长度变化不会影响后续匹配。
- 按起点逆序改写　[Java](../algo-library/src/main/resources/lessons/ct901-descending.algo) · [C++](../algo-library/src/main/resources/cpp/ct901-descending.cpp) · [Python](../algo-library/src/main/resources/python/ct901-descending.py)

**CT 933 · 1 次**　[1103 · 分糖果 II](https://leetcode.cn/problems/distribute-candies-to-people/)　·　简单　·　[题目与示例](QUESTIONS.md#933-分糖果-ii)

- **最优解**　循环按次发放　[Java](../algo-library/src/main/resources/lessons/ct933-round.algo) · [C++](../algo-library/src/main/resources/cpp/ct933-round.cpp) · [Python](../algo-library/src/main/resources/python/ct933-round.py)
  - 赠送次数只与糖果总数的平方根同阶。用轮次取余确定收糖人，实际数量用计划数与剩余数的较小者，不必专门处理最后一轮。
- 二分完整份数与等差求和　[Java](../algo-library/src/main/resources/lessons/ct933-series.algo) · [C++](../algo-library/src/main/resources/cpp/ct933-series.cpp) · [Python](../algo-library/src/main/resources/python/ct933-series.py)

**CT 1014 · 1 次**　[957 · N 天后的牢房](https://leetcode.cn/problems/prison-cells-after-n-days/)　·　中等　·　[题目与示例](QUESTIONS.md#1014-n-天后的牢房)

- **最优解**　首次出现日期判环　[Java](../algo-library/src/main/resources/lessons/ct1014-cycle.algo) · [C++](../algo-library/src/main/resources/cpp/ct1014-cycle.cpp) · [Python](../algo-library/src/main/resources/python/ct1014-cycle.py)
  - 牢房只有八间，所有可能的占用状态很少。把每天的状态与日期配对，遇到重复状态时就能安全跳过若干完整周期，无需预先知道周期长度。
- 位运算与十四天周期　[Java](../algo-library/src/main/resources/lessons/ct1014-bits.algo) · [C++](../algo-library/src/main/resources/cpp/ct1014-bits.cpp) · [Python](../algo-library/src/main/resources/python/ct1014-bits.py)

**CT 1143 · 1 次**　[717 · 1比特与2比特字符](https://leetcode.cn/problems/1-bit-and-2-bit-characters/)　·　简单　·　[题目与示例](QUESTIONS.md#1143-1比特与2比特字符)

- **最优解**　从头跳到字符边界　[Java](../algo-library/src/main/resources/lessons/ct1143-decode.algo) · [C++](../algo-library/src/main/resources/cpp/ct1143-decode.cpp) · [Python](../algo-library/src/main/resources/python/ct1143-decode.py)
  - 字符从零起始必占一位，从一起始必占两位。每轮根据首位确定下一字符边界，无需保存完整拆分结果。
- 倒数连续一的奇偶性　[Java](../algo-library/src/main/resources/lessons/ct1143-parity.algo) · [C++](../algo-library/src/main/resources/cpp/ct1143-parity.cpp) · [Python](../algo-library/src/main/resources/python/ct1143-parity.py)

## 并查集

[返回分类索引](#分类索引)

**CT 472 · 5 次**　[399 · 除法求值](https://leetcode.cn/problems/evaluate-division/)　·　中等　·　[题目与示例](QUESTIONS.md#472-除法求值)

- **最优解**　按大小合并的带权并查集　[Java](../algo-library/src/main/resources/lessons/equations-weighted-union.algo) · [C++](../algo-library/src/main/resources/cpp/equations-weighted-union.cpp) · [Python](../algo-library/src/main/resources/python/equations-weighted-union.py)
  - 每个变量保存自己除以父节点的值。寻找根时沿路径累乘并压缩。合并两个根时，用已知等式和两侧相对根的比值确定新边权。查询同根的两个变量时让相对根的值相除。若 a/A 和 b/B 已知，且 a/b 为 v，那么 A/B 就等于 v 乘 b/B 再除以 a/A。
- 双向带权图逐次广搜　[Java](../algo-library/src/main/resources/lessons/equations-graph-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/equations-graph-bfs.cpp) · [Python](../algo-library/src/main/resources/python/equations-graph-bfs.py)

**CT 660 · 3 次**　[305 · 岛屿数量 II](https://leetcode.cn/problems/number-of-islands-ii/)　·　困难　·　[题目与示例](QUESTIONS.md#660-岛屿数量-ii)

- **最优解**　增量并查集　[Java](../algo-library/src/main/resources/lessons/ct660-union.algo) · [C++](../algo-library/src/main/resources/cpp/ct660-union.cpp) · [Python](../algo-library/src/main/resources/python/ct660-union.py)
  - 每次填海只会产生一个新陆格，并使它相邻的岛合并。用并查集记录连通关系，只在两个不同根合并时减少岛数，能避免重复扫描整张地图。
- 每步广搜重计　[Java](../algo-library/src/main/resources/lessons/ct660-recount.algo) · [C++](../algo-library/src/main/resources/cpp/ct660-recount.cpp) · [Python](../algo-library/src/main/resources/python/ct660-recount.py)

**CT 787 · 2 次**　[面试题 17.07 · 婴儿名字](https://leetcode.cn/problems/baby-names-lcci/)　·　中等　·　[题目与示例](QUESTIONS.md#787-婴儿名字)

- **最优解**　最小代表并查集　[Java](../algo-library/src/main/resources/lessons/ct787-union.algo) · [C++](../algo-library/src/main/resources/cpp/ct787-union.cpp) · [Python](../algo-library/src/main/resources/python/ct787-union.py)
  - 每组同义名字形成一个连通块。把字典序较大的代表并入较小的代表，既能传递同义关系，也能在汇总人数时直接读到标准名字。
- 沿边传播名字　[Java](../algo-library/src/main/resources/lessons/ct787-labels.algo) · [C++](../algo-library/src/main/resources/cpp/ct787-labels.cpp) · [Python](../algo-library/src/main/resources/python/ct787-labels.py)

**CT 827 · 2 次**　[990 · 等式方程的可满足性](https://leetcode.cn/problems/satisfiability-of-equality-equations/)　·　中等　·　[题目与示例](QUESTIONS.md#827-等式方程的可满足性)

- **最优解**　等价类合并　[Java](../algo-library/src/main/resources/lessons/ct827-union.algo) · [C++](../algo-library/src/main/resources/cpp/ct827-union.cpp) · [Python](../algo-library/src/main/resources/python/ct827-union.py)
  - 等式把所有变量划分成若干必须同值的组。先合并等式两端，再检查每条不等式是否落在同一组内，就能判定有无矛盾。
- 逐条寻找等式链　[Java](../algo-library/src/main/resources/lessons/ct827-reach.algo) · [C++](../algo-library/src/main/resources/cpp/ct827-reach.cpp) · [Python](../algo-library/src/main/resources/python/ct827-reach.py)

**CT 942 · 1 次**　[803 · 打砖块](https://leetcode.cn/problems/bricks-falling-when-hit/)　·　困难　·　[题目与示例](QUESTIONS.md#942-打砖块)

- **最优解**　逆序恢复与增量搜索　[Java](../algo-library/src/main/resources/lessons/ct942-reverse.algo) · [C++](../algo-library/src/main/resources/cpp/ct942-reverse.cpp) · [Python](../algo-library/src/main/resources/python/ct942-reverse.py)
  - 删除砖块会把一个连通区域切成几部分。将所有敲击倒过来恢复，砖块只会从悬空变成稳定，每次扩展与顶边相连的区域就能统计新增稳定砖数。
- 逐次重算稳定区域　[Java](../algo-library/src/main/resources/lessons/ct942-forward.algo) · [C++](../algo-library/src/main/resources/cpp/ct942-forward.cpp) · [Python](../algo-library/src/main/resources/python/ct942-forward.py)

**CT 943 · 1 次**　[1202 · 交换字符串中的元素](https://leetcode.cn/problems/smallest-string-with-swaps/)　·　中等　·　[题目与示例](QUESTIONS.md#943-交换字符串中的元素)

- **最优解**　并查集与字母频次　[Java](../algo-library/src/main/resources/lessons/ct943-dsu.algo) · [C++](../algo-library/src/main/resources/cpp/ct943-dsu.cpp) · [Python](../algo-library/src/main/resources/python/ct943-dsu.py)
  - 允许的交换边连成一个分量后，分量内任意两点都能通过沿路径交换实现互换。先用并查集确定分组，再按下标递增填入组内剩余最小字符。
- 遍历分量后分别排序　[Java](../algo-library/src/main/resources/lessons/ct943-graph.algo) · [C++](../algo-library/src/main/resources/cpp/ct943-graph.cpp) · [Python](../algo-library/src/main/resources/python/ct943-graph.py)

**CT 945 · 1 次**　[1319 · 连通网络的操作次数](https://leetcode.cn/problems/number-of-operations-to-make-network-connected/)　·　中等　·　[题目与示例](QUESTIONS.md#945-连通网络的操作次数)

- **最优解**　并查集合并网络　[Java](../algo-library/src/main/resources/lessons/ct945-union.algo) · [C++](../algo-library/src/main/resources/cpp/ct945-union.cpp) · [Python](../algo-library/src/main/resources/python/ct945-union.py)
  - 每个连通块都能保留一棵生成树，把额外网线拿来连接不同块。先检查线数是否足够，再用并查集统计还要合并几个块。
- 广搜统计独立网络　[Java](../algo-library/src/main/resources/lessons/ct945-search.algo) · [C++](../algo-library/src/main/resources/cpp/ct945-search.cpp) · [Python](../algo-library/src/main/resources/python/ct945-search.py)

**CT 980 · 1 次**　[684 · 冗余连接](https://leetcode.cn/problems/redundant-connection/)　·　中等　·　[题目与示例](QUESTIONS.md#980-冗余连接)　·　[代码随想录](https://programmercarl.com/algo/other/0684-redundant-connection.html)

- **最优解**　顺序合并端点　[Java](../algo-library/src/main/resources/lessons/ct980-union.algo) · [C++](../algo-library/src/main/resources/cpp/ct980-union.cpp) · [Python](../algo-library/src/main/resources/python/ct980-union.py)
  - 在一棵树上多加一条边只会产生一个环。按原顺序合并端点，第一条连接已连通点的边必然是环中输入顺序最晚的边。
- 剥离树枝定位环　[Java](../algo-library/src/main/resources/lessons/ct980-prune.algo) · [C++](../algo-library/src/main/resources/cpp/ct980-prune.cpp) · [Python](../algo-library/src/main/resources/python/ct980-prune.py)

**CT 981 · 1 次**　[839 · 相似字符串组](https://leetcode.cn/problems/similar-string-groups/)　·　困难　·　[题目与示例](QUESTIONS.md#981-相似字符串组)

- **最优解**　比较差异并合并集合　[Java](../algo-library/src/main/resources/lessons/ct981-union.algo) · [C++](../algo-library/src/main/resources/cpp/ct981-union.cpp) · [Python](../algo-library/src/main/resources/python/ct981-union.py)
  - 直接相似关系可以看成无向边，同一组内的词只需能通过一串相似关系连通。逐对比较并查集合并不同的根，可以边扫描边统计剩余组数。
- 交换生成邻居广搜　[Java](../algo-library/src/main/resources/lessons/ct981-neighbors.algo) · [C++](../algo-library/src/main/resources/cpp/ct981-neighbors.cpp) · [Python](../algo-library/src/main/resources/python/ct981-neighbors.py)

**CT 1005 · 1 次**　[1061 · 按字典序排列最小的等效字符串](https://leetcode.cn/problems/lexicographically-smallest-equivalent-string/)　·　中等　·　[题目与示例](QUESTIONS.md#1005-按字典序排列最小的等效字符串)

- **最优解**　最小根并查集　[Java](../algo-library/src/main/resources/lessons/ct1005-union.algo) · [C++](../algo-library/src/main/resources/cpp/ct1005-union.cpp) · [Python](../algo-library/src/main/resources/python/ct1005-union.py)
  - 等价关系允许链式传递。合并字母集合时始终让较小的根成为代表，查询每个字符的根就得到这一位能选择的最小字符。
- 整组标签替换　[Java](../algo-library/src/main/resources/lessons/ct1005-labels.algo) · [C++](../algo-library/src/main/resources/cpp/ct1005-labels.cpp) · [Python](../algo-library/src/main/resources/python/ct1005-labels.py)

**CT 1100 · 1 次**　[323 · 无向图中连通分量的数目](https://leetcode.cn/problems/number-of-connected-components-in-an-undirected-graph/)　·　中等　·　[题目与示例](QUESTIONS.md#1100-无向图中连通分量的数目)

- **最优解**　按大小合并的并查集　[Java](../algo-library/src/main/resources/lessons/union-find.algo) · [C++](../algo-library/src/main/resources/cpp/union-find.cpp) · [Python](../algo-library/src/main/resources/python/union-find.py)
  - 题目只要求最终分量数量。把每条无向边连接的两个集合合并，只有连接不同集合时才将分量数减一，无需显式建图。
- 逐分量广度优先搜索　[Java](../algo-library/src/main/resources/lessons/ct1100-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/ct1100-bfs.cpp) · [Python](../algo-library/src/main/resources/python/ct1100-bfs.py)

## 二分答案

[返回分类索引](#分类索引)

**CT 179 · 30 次**　[887 · 鸡蛋掉落](https://leetcode.cn/problems/super-egg-drop/)　·　困难　·　[题目与示例](QUESTIONS.md#179-鸡蛋掉落)

- **最优解**　二分次数与组合数覆盖　[Java](../algo-library/src/main/resources/lessons/egg-binomial.algo) · [C++](../algo-library/src/main/resources/cpp/egg-binomial.cpp) · [Python](../algo-library/src/main/resources/python/egg-binomial.py)
  - 固定可用次数时，最多能区分的楼层数是前 k 个非零阶组合数之和。这个上限随次数单调增加，因此可以二分第一个足够的次数。若有 m 次尝试和 k 枚蛋，覆盖量等于下方碎蛋分支、当前一层以及上方未碎分支三者之和。
- 按次数递推可覆盖楼层　[Java](../algo-library/src/main/resources/lessons/egg-coverage.algo) · [C++](../algo-library/src/main/resources/cpp/egg-coverage.cpp) · [Python](../algo-library/src/main/resources/python/egg-coverage.py)

**CT 189 · 27 次**　[378 · 有序矩阵中第K小的元素](https://leetcode.cn/problems/kth-smallest-element-in-a-sorted-matrix/)　·　中等　·　[题目与示例](QUESTIONS.md#189-有序矩阵中第k小的元素)

- **最优解**　值域二分与阶梯计数　[Java](../algo-library/src/main/resources/lessons/matrix-kth-value.algo) · [C++](../algo-library/src/main/resources/cpp/matrix-kth-value.cpp) · [Python](../algo-library/src/main/resources/python/matrix-kth-value.py)
  - 二分候选值，统计不超过该值的格子数。从左下角开始，若当前值足够小则整列上方都可计入，否则向上移动。候选值越大，满足条件的格子数不会减少。
- 每行一项的多路归并　[Java](../algo-library/src/main/resources/lessons/matrix-kth-heap.algo) · [C++](../algo-library/src/main/resources/cpp/matrix-kth-heap.cpp) · [Python](../algo-library/src/main/resources/python/matrix-kth-heap.py)

**CT 245 · 19 次**　[410 · 分割数组的最大值](https://leetcode.cn/problems/split-array-largest-sum/)　·　困难　·　[题目与示例](QUESTIONS.md#245-分割数组的最大值)

- **最优解**　二分上限与贪心验段　[Java](../algo-library/src/main/resources/lessons/split-max-binary.algo) · [C++](../algo-library/src/main/resources/cpp/split-max-binary.cpp) · [Python](../algo-library/src/main/resources/python/split-max-binary.py)
  - 在最大单项到全数组总和之间二分一个上限。按顺序尽可能装满当前段，装不下下一项才开新段，检查所需段数是否不超过 k。非负数使贪心的每段末端都不早于任何其他可行切法，因而所需段数最少。
- 枚举最后一段起点　[Java](../algo-library/src/main/resources/lessons/split-max-dp.algo) · [C++](../algo-library/src/main/resources/cpp/split-max-dp.cpp) · [Python](../algo-library/src/main/resources/python/split-max-dp.py)

**CT 362 · 10 次**　[875 · 爱吃香蕉的珂珂](https://leetcode.cn/problems/koko-eating-bananas/)　·　中等　·　[题目与示例](QUESTIONS.md#362-爱吃香蕉的珂珂)

- **最优解**　二分第一个可行速度　[Java](../algo-library/src/main/resources/lessons/banana-speed-search.algo) · [C++](../algo-library/src/main/resources/cpp/banana-speed-search.cpp) · [Python](../algo-library/src/main/resources/python/banana-speed-search.py)
  - 速度越大所需的时间越少或不变。在 1 到最大堆大小之间二分，对每堆分别向上取整，再把总用时与 h 比较。初始右端保证每堆一小时。
- 按位构造最大不可行速度　[Java](../algo-library/src/main/resources/lessons/banana-speed-bits.algo) · [C++](../algo-library/src/main/resources/cpp/banana-speed-bits.cpp) · [Python](../algo-library/src/main/resources/python/banana-speed-bits.py)

**CT 409 · 7 次**　[1011 · 在 D 天内送达包裹的能力](https://leetcode.cn/problems/capacity-to-ship-packages-within-d-days/)　·　中等　·　[题目与示例](QUESTIONS.md#409-在-d-天内送达包裹的能力)

- **最优解**　二分运力与按序贪心　[Java](../algo-library/src/main/resources/lessons/ship-days-binary.algo) · [C++](../algo-library/src/main/resources/cpp/ship-days-binary.cpp) · [Python](../algo-library/src/main/resources/python/ship-days-binary.py)
  - 最低运力至少等于最重包裹，最高不超过所有重量之和。二分试探运力，每天装入能装下的最长连续前缀，统计所需天数。固定运力下，贪心在每天结束时都不会比其他装法完成得少，因此给出最少天数。
- 按天数枚举最后一批　[Java](../algo-library/src/main/resources/lessons/ship-days-dp.algo) · [C++](../algo-library/src/main/resources/cpp/ship-days-dp.cpp) · [Python](../algo-library/src/main/resources/python/ship-days-dp.py)

**CT 418 · 7 次**　[补充题7 · 关联练习 2226 · 木头切割问题](https://leetcode.cn/problems/maximum-candies-allocated-to-k-children/)　·　中等　·　[题目与示例](QUESTIONS.md#418-木头切割问题)

- **最优解**　二分最后一个可行段长　[Java](../algo-library/src/main/resources/lessons/wood-cut-binary.algo) · [C++](../algo-library/src/main/resources/cpp/wood-cut-binary.cpp) · [Python](../algo-library/src/main/resources/python/wood-cut-binary.py)
  - 段长越长，每根木头能提供的段数只会越少。在 [1, 最长木头长度+1) 内二分第一个无法得到 k 段的长度。它的前一个长度就是答案，连 1 都不可行时答案为 0。固定长度后每根木头最多能切出的数量就是整除商，各根互不影响。
- 堆归并各根木头的整除商　[Java](../algo-library/src/main/resources/lessons/wood-cut-quotients.algo) · [C++](../algo-library/src/main/resources/cpp/wood-cut-quotients.cpp) · [Python](../algo-library/src/main/resources/python/wood-cut-quotients.py)

**CT 451 · 6 次**　[786 · 第 K 个最小的素数分数](https://leetcode.cn/problems/k-th-smallest-prime-fraction/)　·　困难　·　[题目与示例](QUESTIONS.md#451-第-k-个最小的素数分数)

- **最优解**　定点二分与双指针计数　[Java](../algo-library/src/main/resources/lessons/kth-fraction-count.algo) · [C++](../algo-library/src/main/resources/cpp/kth-fraction-count.cpp) · [Python](../algo-library/src/main/resources/python/kth-fraction-count.py)
  - 把零到一划分为十亿个等宽小格。二分包含至少 k 个分数的最小上界，用交叉相乘作比较，并沿分母从小到大单向推进允许的最大分子。最终找出不超过该上界的最大分数。不同分数交叉相乘的差至少为一，分母乘积最多九亿，故不同分数的差大于十亿分之一。
- 固定分母的有序序列归并　[Java](../algo-library/src/main/resources/lessons/kth-fraction-streams.algo) · [C++](../algo-library/src/main/resources/cpp/kth-fraction-streams.cpp) · [Python](../algo-library/src/main/resources/python/kth-fraction-streams.py)

**CT 1029 · 1 次**　[878 · 第 N 个神奇数字](https://leetcode.cn/problems/nth-magical-number/)　·　困难　·　[题目与示例](QUESTIONS.md#1029-第-n-个神奇数字)

- **最优解**　容斥计数与二分　[Java](../algo-library/src/main/resources/lessons/ct1029-count.algo) · [C++](../algo-library/src/main/resources/cpp/ct1029-count.cpp) · [Python](../algo-library/src/main/resources/python/ct1029-count.py)
  - 不超过某上界的神奇数数量单调不减。用容斥去掉重复倍数，再找第一个满足目标数量的上界，能避免枚举大量候选。
- 周期分块与双路归并　[Java](../algo-library/src/main/resources/lessons/ct1029-period.algo) · [C++](../algo-library/src/main/resources/cpp/ct1029-period.cpp) · [Python](../algo-library/src/main/resources/python/ct1029-period.py)

**CT 1042 · 1 次**　[774 · 最小化去加油站的最大距离](https://leetcode.cn/problems/minimize-max-distance-to-gas-station/)　·　困难　·　[题目与示例](QUESTIONS.md#1042-最小化去加油站的最大距离)

- **最优解**　整数刻度二分　[Java](../algo-library/src/main/resources/lessons/ct1042-scale.algo) · [C++](../algo-library/src/main/resources/cpp/ct1042-scale.cpp) · [Python](../algo-library/src/main/resources/python/ct1042-scale.py)
  - 最大间距的上限越宽松，需要的新站越少。在固定精度整数刻度上用整除判断可行性，既避免恰好整除时多算一站，也能给出明确的误差界。
- 最长区间优先细分　[Java](../algo-library/src/main/resources/lessons/ct1042-split.algo) · [C++](../algo-library/src/main/resources/cpp/ct1042-split.cpp) · [Python](../algo-library/src/main/resources/python/ct1042-split.py)

**CT 1085 · 1 次**　[1552 · 两球之间的磁力](https://leetcode.cn/problems/magnetic-force-between-two-balls/)　·　中等　·　[题目与示例](QUESTIONS.md#1085-两球之间的磁力)

- **最优解**　间距二分与贪心判定　[Java](../algo-library/src/main/resources/lessons/ct1085-binary.algo) · [C++](../algo-library/src/main/resources/cpp/ct1085-binary.cpp) · [Python](../algo-library/src/main/resources/python/ct1085-binary.py)
  - 间距下限越大，能够放下的球越少。每次在最靠左的可行位置放球就能判断给定间距是否可行，适合按间距做二分。
- 枚举最后一个篮子　[Java](../algo-library/src/main/resources/lessons/ct1085-ending.algo) · [C++](../algo-library/src/main/resources/cpp/ct1085-ending.cpp) · [Python](../algo-library/src/main/resources/python/ct1085-ending.py)

## 树形动态规划

[返回分类索引](#分类索引)

**CT 236 · 20 次**　[337 · 打家劫舍 III](https://leetcode.cn/problems/house-robber-iii/)　·　中等　·　[题目与示例](QUESTIONS.md#236-打家劫舍-iii)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/0337-house-robber-iii.html)

- **最优解**　后序返回选与不选两种状态　[Java](../algo-library/src/main/resources/lessons/rob-tree-pair.algo) · [C++](../algo-library/src/main/resources/cpp/rob-tree-pair.cpp) · [Python](../algo-library/src/main/resources/python/rob-tree-pair.py)
  - 让每个节点返回两个数，分别表示不选它与选择它时整棵子树的最大收益。选择当前节点就只能取孩子的不选状态。固定当前节点的选择之后，左右子树互不影响。
- 跨到孙节点的记忆化搜索　[Java](../algo-library/src/main/resources/lessons/rob-tree-memo.algo) · [C++](../algo-library/src/main/resources/cpp/rob-tree-memo.cpp) · [Python](../algo-library/src/main/resources/python/rob-tree-memo.py)

**CT 439 · 6 次**　[1339 · 分裂二叉树的最大乘积](https://leetcode.cn/problems/maximum-product-of-splitted-binary-tree/)　·　中等　·　[题目与示例](QUESTIONS.md#439-分裂二叉树的最大乘积)

- **最优解**　两次后序遍历求断边乘积　[Java](../algo-library/src/main/resources/lessons/split-tree-two-passes.algo) · [C++](../algo-library/src/main/resources/cpp/split-tree-two-passes.cpp) · [Python](../algo-library/src/main/resources/python/split-tree-two-passes.py)
  - 先递归求整棵树的总和，再后序计算每个节点的子树和。切断它与父节点的边，另一侧就是总和减该子树和，用两侧乘积更新最大值。每一条可切的边都唯一对应一个非根节点，且切开后恰好分出其整棵子树。
- 收集子树和后寻找最均衡切分　[Java](../algo-library/src/main/resources/lessons/split-tree-near-half.algo) · [C++](../algo-library/src/main/resources/cpp/split-tree-near-half.cpp) · [Python](../algo-library/src/main/resources/python/split-tree-near-half.py)

**CT 455 · 5 次**　[1120 · 子树的最大平均值](https://leetcode.cn/problems/maximum-average-subtree/)　·　中等　·　[题目与示例](QUESTIONS.md#455-子树的最大平均值)

- **最优解**　后序合并总和与节点数　[Java](../algo-library/src/main/resources/lessons/avg-subtree-aggregate.algo) · [C++](../algo-library/src/main/resources/cpp/avg-subtree-aggregate.cpp) · [Python](../algo-library/src/main/resources/python/avg-subtree-aggregate.py)
  - 每次递归同时返回当前子树的值之和与节点数。把左右两份信息加上根节点的贡献，计算当前子树平均值并更新全局记录。一棵非空子树恰好划分为根、左子树、右子树三个互不重叠的部分。
- 枚举子树并逐层统计　[Java](../algo-library/src/main/resources/lessons/avg-subtree-count.algo) · [C++](../algo-library/src/main/resources/cpp/avg-subtree-count.cpp) · [Python](../algo-library/src/main/resources/python/avg-subtree-count.py)

**CT 469 · 5 次**　[687 · 最长同值路径](https://leetcode.cn/problems/longest-univalue-path/)　·　中等　·　[题目与示例](QUESTIONS.md#469-最长同值路径)

- **最优解**　后序合并同值分支　[Java](../algo-library/src/main/resources/lessons/same-path-arms.algo) · [C++](../algo-library/src/main/resources/cpp/same-path-arms.cpp) · [Python](../algo-library/src/main/resources/python/same-path-arms.py)
  - 对每个节点分别算向左、向右还能连续经过多少条同值边。两边之和尝试刷新整条路径的最长值，向父节点返回两边中较长的一边。任意路径都有唯一的最高节点。
- 逆序节点表合并分支　[Java](../algo-library/src/main/resources/lessons/same-path-reverse.algo) · [C++](../algo-library/src/main/resources/cpp/same-path-reverse.cpp) · [Python](../algo-library/src/main/resources/python/same-path-reverse.py)

**CT 471 · 5 次**　[814 · 二叉树剪枝](https://leetcode.cn/problems/binary-tree-pruning/)　·　中等　·　[题目与示例](QUESTIONS.md#471-二叉树剪枝)

- **最优解**　剪枝后的子树根向上传递　[Java](../algo-library/src/main/resources/lessons/prune-zero-return.algo) · [C++](../algo-library/src/main/resources/cpp/prune-zero-return.cpp) · [Python](../algo-library/src/main/resources/python/prune-zero-return.py)
  - 先递归剪去左右子树中不含一的部分，再检查当前节点。如果它的值为零且两个孩子都已经为空，就向父节点返回空指针，否则返回自身。左右孩子处理完后，每棵留下的子树都至少含有一个一。
- 逆向处理已收集的节点　[Java](../algo-library/src/main/resources/lessons/prune-zero-reverse.algo) · [C++](../algo-library/src/main/resources/cpp/prune-zero-reverse.cpp) · [Python](../algo-library/src/main/resources/python/prune-zero-reverse.py)

**CT 687 · 2 次**　[666 · 路径和 IV](https://leetcode.cn/problems/path-sum-iv/)　·　中等　·　[题目与示例](QUESTIONS.md#687-路径和-iv)

- **最优解**　自底向上累计叶子贡献　[Java](../algo-library/src/main/resources/lessons/ct687-leaves.algo) · [C++](../algo-library/src/main/resources/cpp/ct687-leaves.cpp) · [Python](../algo-library/src/main/resources/python/ct687-leaves.py)
  - 节点按层有序。倒序扫描时，子节点的叶子数量已经确定，每个节点值乘以其下方的叶子数量就是它对所有路径的贡献。
- 逐层求前缀和再筛选叶子　[Java](../algo-library/src/main/resources/lessons/ct687-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct687-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct687-prefix.py)

**CT 738 · 2 次**　[1373 · 二叉搜索子树的最大键值和](https://leetcode.cn/problems/maximum-sum-bst-in-binary-tree/)　·　困难　·　[题目与示例](QUESTIONS.md#738-二叉搜索子树的最大键值和)

- **最优解**　后序合并极值与总和　[Java](../algo-library/src/main/resources/lessons/ct738-post.algo) · [C++](../algo-library/src/main/resources/cpp/ct738-post.cpp) · [Python](../algo-library/src/main/resources/python/ct738-post.py)
  - 父节点需要知道左右子树是否有效、极值和键值和。一次后序把这些信息全部交给父层，每个节点只需常数次比较。
- 逐根检查中序序列　[Java](../algo-library/src/main/resources/lessons/ct738-inorder.algo) · [C++](../algo-library/src/main/resources/cpp/ct738-inorder.cpp) · [Python](../algo-library/src/main/resources/python/ct738-inorder.py)

**CT 826 · 2 次**　[333 · 最大 BST 子树](https://leetcode.cn/problems/largest-bst-subtree/)　·　中等　·　[题目与示例](QUESTIONS.md#826-最大-bst-子树)

- **最优解**　后序合并极值与节点数　[Java](../algo-library/src/main/resources/lessons/ct826-post.algo) · [C++](../algo-library/src/main/resources/cpp/ct826-post.cpp) · [Python](../algo-library/src/main/resources/python/ct826-post.py)
  - 判断是否能将左右子树拼成更大的搜索树，要同时知道两侧的合法性、极值与规模。后序遍历一次就可以把这些信息传给父层。
- 逐根检查中序序列　[Java](../algo-library/src/main/resources/lessons/ct826-inorder.algo) · [C++](../algo-library/src/main/resources/cpp/ct826-inorder.cpp) · [Python](../algo-library/src/main/resources/python/ct826-inorder.py)

**CT 889 · 1 次**　[1372 · 二叉树中的最长交错路径](https://leetcode.cn/problems/longest-zigzag-path-in-a-binary-tree/)　·　中等　·　[题目与示例](QUESTIONS.md#889-二叉树中的最长交错路径)

- **最优解**　后序计算两种起步方向　[Java](../algo-library/src/main/resources/lessons/ct889-post.algo) · [C++](../algo-library/src/main/resources/cpp/ct889-post.cpp) · [Python](../algo-library/src/main/resources/python/ct889-post.py)
  - 向左一步后只能接右起步的交错段，反之亦然。后序为每个节点计算两种起步方向的长度，同时保留所有起点中的最大值。
- 自顶向下维护交替后缀　[Java](../algo-library/src/main/resources/lessons/ct889-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct889-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct889-prefix.py)

**CT 1147 · 1 次**　[549 · 二叉树中最长的连续序列](https://leetcode.cn/problems/binary-tree-longest-consecutive-sequence-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#1147-二叉树中最长的连续序列)

- **最优解**　后序合并两种方向　[Java](../algo-library/src/main/resources/lessons/ct1147-post.algo) · [C++](../algo-library/src/main/resources/cpp/ct1147-post.cpp) · [Python](../algo-library/src/main/resources/python/ct1147-post.py)
  - 每个节点同时汇报向下递增和递减的两条最长链。把较小侧反向后与较大侧在当前节点接合，即可一次后序遍历覆盖跨子树路径。
- 枚举最高点并定向延伸　[Java](../algo-library/src/main/resources/lessons/ct1147-center.algo) · [C++](../algo-library/src/main/resources/cpp/ct1147-center.cpp) · [Python](../algo-library/src/main/resources/python/ct1147-center.py)

## 分组统计

[返回分类索引](#分类索引)

**CT 739 · 2 次**　[184 · 部门工资最高的员工](https://leetcode.cn/problems/department-highest-salary/)　·　中等　·　[题目与示例](QUESTIONS.md#739-部门工资最高的员工)

- **最优解**　分组维护并列名单　[Java](../algo-library/src/main/resources/lessons/ct739-group.algo) · [C++](../algo-library/src/main/resources/cpp/ct739-group.cpp) · [Python](../algo-library/src/main/resources/python/ct739-group.py) · [SQL](../algo-library/src/main/resources/sql/ct739-group.sql)
  - 按部门保存最高工资及所有并列员工。每次遇到更高工资就替换当前名单，相同时追加，最后只需按部门编号输出各自名单。
- 逐人排除更高工资　[Java](../algo-library/src/main/resources/lessons/ct739-exclude.algo) · [C++](../algo-library/src/main/resources/cpp/ct739-exclude.cpp) · [Python](../algo-library/src/main/resources/python/ct739-exclude.py) · [SQL](../algo-library/src/main/resources/sql/ct739-exclude.sql)

**CT 863 · 1 次**　[1661 · 每台机器的进程平均运行时间](https://leetcode.cn/problems/average-time-of-process-per-machine/)　·　简单　·　[题目与示例](QUESTIONS.md#863-每台机器的进程平均运行时间)

榜单原名为“Average Time of Process per Machine”。

- **最优解**　带符号时刻求和　[Java](../algo-library/src/main/resources/lessons/ct863-sum.algo) · [C++](../algo-library/src/main/resources/cpp/ct863-sum.cpp) · [Python](../algo-library/src/main/resources/python/ct863-sum.py) · [SQL](../algo-library/src/main/resources/sql/ct863-sum.sql)
  - 对每台机器的结束时刻求和，再减去所有开始时刻，恰好得到运行总时长。每个进程只计一次，用整数毫秒计算平均值就能准确处理半毫秒的舍入。
- 逐条匹配起止记录　[Java](../algo-library/src/main/resources/lessons/ct863-pair.algo) · [C++](../algo-library/src/main/resources/cpp/ct863-pair.cpp) · [Python](../algo-library/src/main/resources/python/ct863-pair.py) · [SQL](../algo-library/src/main/resources/sql/ct863-pair.sql)

**CT 885 · 1 次**　[185 · 部门工资前三高的所有员工](https://leetcode.cn/problems/department-top-three-salaries/)　·　困难　·　[题目与示例](QUESTIONS.md#885-部门工资前三高的所有员工)

- **最优解**　维护前三种工资　[Java](../algo-library/src/main/resources/lessons/ct885-rank.algo) · [C++](../algo-library/src/main/resources/cpp/ct885-rank.cpp) · [Python](../algo-library/src/main/resources/python/ct885-rank.py) · [SQL](../algo-library/src/main/resources/sql/ct885-rank.sql)
  - 每个部门只需保留前三种不同工资。逐个插入新工资并排除重复，最后重扫员工记录就可以按原顺序收回所有同薪员工。
- 统计更高工资种类　[Java](../algo-library/src/main/resources/lessons/ct885-count.algo) · [C++](../algo-library/src/main/resources/cpp/ct885-count.cpp) · [Python](../algo-library/src/main/resources/python/ct885-count.py) · [SQL](../algo-library/src/main/resources/sql/ct885-count.sql)

**CT 907 · 1 次**　[1126 · 查询活跃业务](https://leetcode.cn/problems/active-businesses/)　·　中等　·　[题目与示例](QUESTIONS.md#907-查询活跃业务)

- **最优解**　分类汇总与业务计数　[Java](../algo-library/src/main/resources/lessons/ct907-group.algo) · [C++](../algo-library/src/main/resources/cpp/ct907-group.cpp) · [Python](../algo-library/src/main/resources/python/ct907-group.py) · [SQL](../algo-library/src/main/resources/sql/ct907-group.sql)
  - 先按事件类型统计出现次数的总和与记录数，再按业务号统计严格超过该均值的类型数量。把比较改写成整数乘法可避免均值取整。
- 逐行核对同类记录　[Java](../algo-library/src/main/resources/lessons/ct907-window.algo) · [C++](../algo-library/src/main/resources/cpp/ct907-window.cpp) · [Python](../algo-library/src/main/resources/python/ct907-window.py) · [SQL](../algo-library/src/main/resources/sql/ct907-window.sql)

**CT 908 · 1 次**　[榜单 1485 · 力扣 1484 · 按日期分组销售产品](https://leetcode.cn/problems/group-sold-products-by-the-date/)　·　简单　·　[题目与示例](QUESTIONS.md#908-按日期分组销售产品)

- **最优解**　每日有序集合　[Java](../algo-library/src/main/resources/lessons/ct908-group.algo) · [C++](../algo-library/src/main/resources/cpp/ct908-group.cpp) · [Python](../algo-library/src/main/resources/python/ct908-group.py) · [SQL](../algo-library/src/main/resources/sql/ct908-group.sql)
  - 一天内同一产品可能售出多次。按日期分组后用集合去重，再按字典序连接名称，便能同时得到不同产品的数量和清单。
- 联合排序与分段去重　[Java](../algo-library/src/main/resources/lessons/ct908-window.algo) · [C++](../algo-library/src/main/resources/cpp/ct908-window.cpp) · [Python](../algo-library/src/main/resources/python/ct908-window.py) · [SQL](../algo-library/src/main/resources/sql/ct908-window.sql)

**CT 993 · 1 次**　[1212 · 查询球队积分](https://leetcode.cn/problems/team-scores-in-football-tournament/)　·　中等　·　[题目与示例](QUESTIONS.md#993-查询球队积分)

- **最优解**　逐场分发主客积分　[Java](../algo-library/src/main/resources/lessons/ct993-union.algo) · [C++](../algo-library/src/main/resources/cpp/ct993-union.cpp) · [Python](../algo-library/src/main/resources/python/ct993-union.py) · [SQL](../algo-library/src/main/resources/sql/ct993-union.sql)
  - 每场比赛恰好给主队和客队各产生一项积分。先把全部球队初始化为零，再按比赛逐场累加，既能保留未参赛球队也不会遗漏重赛。
- 逐队匹配比赛　[Java](../algo-library/src/main/resources/lessons/ct993-join.algo) · [C++](../algo-library/src/main/resources/cpp/ct993-join.cpp) · [Python](../algo-library/src/main/resources/python/ct993-join.py) · [SQL](../algo-library/src/main/resources/sql/ct993-join.sql)

**CT 1050 · 1 次**　[196 · 删除重复的电子邮箱](https://leetcode.cn/problems/delete-duplicate-emails/)　·　简单　·　[题目与示例](QUESTIONS.md#1050-删除重复的电子邮箱)

- **最优解**　分组保留最小编号　[Java](../algo-library/src/main/resources/lessons/ct1050-min.algo) · [C++](../algo-library/src/main/resources/cpp/ct1050-min.cpp) · [Python](../algo-library/src/main/resources/python/ct1050-min.py) · [SQL](../algo-library/src/main/resources/sql/ct1050-min.sql)
  - 每个邮箱只能留下最小编号。一次遍历维护各组最小值，随后按编号输出对应行，既不依赖输入顺序，也能直接识别应删除的记录。
- 排除存在更小同址行的记录　[Java](../algo-library/src/main/resources/lessons/ct1050-exists.algo) · [C++](../algo-library/src/main/resources/cpp/ct1050-exists.cpp) · [Python](../algo-library/src/main/resources/python/ct1050-exists.py) · [SQL](../algo-library/src/main/resources/sql/ct1050-exists.sql)

**CT 1120 · 1 次**　[570 · 至少有5名直接下属的经理](https://leetcode.cn/problems/managers-with-at-least-5-direct-reports/)　·　中等　·　[题目与示例](QUESTIONS.md#1120-至少有5名直接下属的经理)

- **最优解**　按上级编号分组　[Java](../algo-library/src/main/resources/lessons/ct1120-group.algo) · [C++](../algo-library/src/main/resources/cpp/ct1120-group.cpp) · [Python](../algo-library/src/main/resources/python/ct1120-group.py) · [SQL](../algo-library/src/main/resources/sql/ct1120-group.sql)
  - 每个员工至多向一名直接上级汇报。按上级编号汇总频数，再与员工表按编号匹配，就能避免同名混淆和间接下属误计。
- 逐个经理核对汇报人数　[Java](../algo-library/src/main/resources/lessons/ct1120-count.algo) · [C++](../algo-library/src/main/resources/cpp/ct1120-count.cpp) · [Python](../algo-library/src/main/resources/python/ct1120-count.py) · [SQL](../algo-library/src/main/resources/sql/ct1120-count.sql)

**CT 1132 · 1 次**　[1341 · 电影评分](https://leetcode.cn/problems/movie-rating/)　·　中等　·　[题目与示例](QUESTIONS.md#1132-电影评分)

- **最优解**　按编号分组累加　[Java](../algo-library/src/main/resources/lessons/ct1132-aggregate.algo) · [C++](../algo-library/src/main/resources/cpp/ct1132-aggregate.cpp) · [Python](../algo-library/src/main/resources/python/ct1132-aggregate.py) · [SQL](../algo-library/src/main/resources/sql/ct1132-aggregate.sql)
  - 只需扫描一次评分表，分别累计用户的全部评分数、电影在二月的总分和次数。比较均分时交叉相乘可以精确处理平局。
- 逐人逐片核算与定点比较　[Java](../algo-library/src/main/resources/lessons/ct1132-candidates.algo) · [C++](../algo-library/src/main/resources/cpp/ct1132-candidates.cpp) · [Python](../algo-library/src/main/resources/python/ct1132-candidates.py) · [SQL](../algo-library/src/main/resources/sql/ct1132-candidates.sql)

**CT 1141 · 1 次**　[1107 · 每日新用户统计](https://leetcode.cn/problems/new-users-daily-count/)　·　中等　·　[题目与示例](QUESTIONS.md#1141-每日新用户统计)

- **最优解**　每人取最早登录日期　[Java](../algo-library/src/main/resources/lessons/ct1141-min.algo) · [C++](../algo-library/src/main/resources/cpp/ct1141-min.cpp) · [Python](../algo-library/src/main/resources/python/ct1141-min.py) · [SQL](../algo-library/src/main/resources/sql/ct1141-min.sql)
  - 用户可能在统计窗口开始前就已经登录。先从全部活动历史找出每个人的首次登录日，再筛选日期和分组，能防止把回访用户误算成新用户。
- 排除更早的登录记录　[Java](../algo-library/src/main/resources/lessons/ct1141-exists.algo) · [C++](../algo-library/src/main/resources/cpp/ct1141-exists.cpp) · [Python](../algo-library/src/main/resources/python/ct1141-exists.py) · [SQL](../algo-library/src/main/resources/sql/ct1141-exists.sql)

## 快慢指针

[返回分类索引](#分类索引)

**CT 26 · 259 次**　[141 · 环形链表](https://leetcode.cn/problems/linked-list-cycle/)　·　简单　·　[题目与示例](QUESTIONS.md#026-环形链表)　·　[代码随想录](https://programmercarl.com/algo/other/0141-linked-list-cycle.html)

- **最优解**　快慢指针判环　[Java](../algo-library/src/main/resources/lessons/cycle.algo) · [C++](../algo-library/src/main/resources/cpp/cycle.cpp) · [Python](../algo-library/src/main/resources/python/cycle.py)
  - 快指针每轮多前进一格，有环时在环内必能追上慢指针。只用两个读头就能完成线性判定。
- 已访问节点集合　[Java](../algo-library/src/main/resources/lessons/cycle-set.algo) · [C++](../algo-library/src/main/resources/cpp/cycle-set.cpp) · [Python](../algo-library/src/main/resources/python/cycle-set.py)

**CT 33 · 191 次**　[19 · 删除链表倒数第 N 个节点](https://leetcode.cn/problems/remove-nth-node-from-end-of-list/)　·　中等　·　[题目与示例](QUESTIONS.md#033-删除链表倒数第-n-个节点)　·　[代码随想录](https://programmercarl.com/algo/linked-list/0019-remove-nth-node-from-end-of-list.html)

榜单原名为“删除链表的倒数第N个节点”。

- **最优解**　快慢指针与哨兵　[Java](../algo-library/src/main/resources/lessons/remove-nth.algo) · [C++](../algo-library/src/main/resources/cpp/remove-nth.cpp) · [Python](../algo-library/src/main/resources/python/remove-nth.py)
  - 快指针先拉开固定距离，结束时慢指针落在要删除节点的前驱。哨兵让删除头节点也能沿用同一条改边规则。
- 两遍计数定位　[Java](../algo-library/src/main/resources/lessons/remove-nth-length.algo) · [C++](../algo-library/src/main/resources/cpp/remove-nth-length.cpp) · [Python](../algo-library/src/main/resources/python/remove-nth-length.py)
- 栈回退到前驱　[Java](../algo-library/src/main/resources/lessons/remove-nth-stack.algo) · [C++](../algo-library/src/main/resources/cpp/remove-nth-stack.cpp) · [Python](../algo-library/src/main/resources/python/remove-nth-stack.py)

**CT 38 · 173 次**　[142 · 环形链表 II](https://leetcode.cn/problems/linked-list-cycle-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#038-环形链表-ii)　·　[代码随想录](https://programmercarl.com/algo/linked-list/0142-linked-list-cycle-ii.html)

- **最优解**　快慢指针与环入口定位　[Java](../algo-library/src/main/resources/lessons/cycle-entry.algo) · [C++](../algo-library/src/main/resources/cpp/cycle-entry.cpp) · [Python](../algo-library/src/main/resources/python/cycle-entry.py)
  - 第一次相遇确认环存在，再让一支从头出发等速移动，下一次相遇就是入口。整个过程中无需改动链表或记录访问历史。
- 已访问节点集合　[Java](../algo-library/src/main/resources/lessons/cycle-entry-set.algo) · [C++](../algo-library/src/main/resources/cpp/cycle-entry-set.cpp) · [Python](../algo-library/src/main/resources/python/cycle-entry-set.py)
- 测出环长再错位追赶　[Java](../algo-library/src/main/resources/lessons/cycle-entry-length.algo) · [C++](../algo-library/src/main/resources/cpp/cycle-entry-length.cpp) · [Python](../algo-library/src/main/resources/python/cycle-entry-length.py)

**CT 62 · 103 次**　[剑指 Offer 22 · LCR 140 · 链表中倒数第 k 个节点](https://leetcode.cn/problems/lian-biao-zhong-dao-shu-di-kge-jie-dian-lcof/)　·　简单　·　原新增　·　[题目与示例](QUESTIONS.md#062-链表中倒数第-k-个节点)

- **最优解**　快慢指针固定间距　[Java](../algo-library/src/main/resources/lessons/kth-from-end.algo) · [C++](../algo-library/src/main/resources/cpp/kth-from-end.cpp) · [Python](../algo-library/src/main/resources/python/kth-from-end.py)
  - 快指针先走 k 步，之后两支同步移动。快指针到末尾时，慢指针恰好离末端 k 步。只需一遍和常数额外空间。
- 先数长度再定位　[Java](../algo-library/src/main/resources/lessons/kth-length.algo) · [C++](../algo-library/src/main/resources/cpp/kth-length.cpp) · [Python](../algo-library/src/main/resources/python/kth-length.py)
- 栈逆向计数　[Java](../algo-library/src/main/resources/lessons/kth-stack.algo) · [C++](../algo-library/src/main/resources/cpp/kth-stack.cpp) · [Python](../algo-library/src/main/resources/python/kth-stack.py)

**CT 151 · 39 次**　[287 · 寻找重复数](https://leetcode.cn/problems/find-the-duplicate-number/)　·　中等　·　[题目与示例](QUESTIONS.md#151-寻找重复数)　·　[代码随想录](https://programmercarl.com/hot100/0287.find-the-duplicate-number.html)

- **最优解**　把下标映射看成带环路径　[Java](../algo-library/src/main/resources/lessons/find-duplicate.algo) · [C++](../algo-library/src/main/resources/cpp/find-duplicate.cpp) · [Python](../algo-library/src/main/resources/python/find-duplicate.py)
  - 每个值都能作为下一次访问的下标，重复的值就是从零出发所遇环的入口。两次相遇只要常数个指针。
- 值域计数二分　[Java](../algo-library/src/main/resources/lessons/duplicate-count.algo) · [C++](../algo-library/src/main/resources/cpp/duplicate-count.cpp) · [Python](../algo-library/src/main/resources/python/duplicate-count.py)

**CT 288 · 15 次**　[876 · 链表的中间结点](https://leetcode.cn/problems/middle-of-the-linked-list/)　·　简单　·　[题目与示例](QUESTIONS.md#288-链表的中间结点)

- **最优解**　快慢指针同步前进　[Java](../algo-library/src/main/resources/lessons/middle-fast-slow.algo) · [C++](../algo-library/src/main/resources/cpp/middle-fast-slow.cpp) · [Python](../algo-library/src/main/resources/python/middle-fast-slow.py)
  - 两个指针同时从头开始，快指针每轮走两步，慢指针走一步。快指针不能再前进两步时，慢指针正好走过一半节点。完成 k 轮后两者分别走过 k 与 2k 条边。
- 先求长度再走一半　[Java](../algo-library/src/main/resources/lessons/middle-two-passes.algo) · [C++](../algo-library/src/main/resources/cpp/middle-two-passes.cpp) · [Python](../algo-library/src/main/resources/python/middle-two-passes.py)

**CT 332 · 12 次**　[202 · 快乐数](https://leetcode.cn/problems/happy-number/)　·　简单　·　[题目与示例](QUESTIONS.md#332-快乐数)　·　[代码随想录](https://programmercarl.com/algo/hash-table/0202-happy-number.html)

- **最优解**　平方和序列快慢相遇　[Java](../algo-library/src/main/resources/lessons/happy-floyd.algo) · [C++](../algo-library/src/main/resources/cpp/happy-floyd.cpp) · [Python](../algo-library/src/main/resources/python/happy-floyd.py)
  - 将各位平方和当作当前数的唯一后继。慢指针每次走一步，快指针走两步，直到在循环内相遇。十位以内的整数第一次转换后不超过 810，之后状态有限。
- 集合保留来过的数字　[Java](../algo-library/src/main/resources/lessons/happy-visited.algo) · [C++](../algo-library/src/main/resources/cpp/happy-visited.cpp) · [Python](../algo-library/src/main/resources/python/happy-visited.py)

**CT 420 · 7 次**　[面试题 02.02 · 返回倒数第 k 个节点](https://leetcode.cn/problems/kth-node-from-end-of-list-lcci/)　·　简单　·　[题目与示例](QUESTIONS.md#420-返回倒数第-k-个节点)

- **最优解**　固定间距的快慢指针　[Java](../algo-library/src/main/resources/lessons/kth-end-value-gap.algo) · [C++](../algo-library/src/main/resources/cpp/kth-end-value-gap.cpp) · [Python](../algo-library/src/main/resources/python/kth-end-value-gap.py)
  - 让快指针先走 k 步，再让快慢指针一同向前，直到快指针越过尾部。此时慢指针所指位置对应倒数第 k 项，读取它的值。快慢之间的距离始终为 k。
- 两趟扫描换算正向位置　[Java](../algo-library/src/main/resources/lessons/kth-end-value-length.algo) · [C++](../algo-library/src/main/resources/cpp/kth-end-value-length.cpp) · [Python](../algo-library/src/main/resources/python/kth-end-value-length.py)

**CT 727 · 2 次**　[面试题 02.08 · 环路检测](https://leetcode.cn/problems/linked-list-cycle-lcci/)　·　中等　·　[题目与示例](QUESTIONS.md#727-环路检测)

- **最优解**　快慢指针与环入口定位　[Java](../algo-library/src/main/resources/lessons/ct727-cycle-entry.algo) · [C++](../algo-library/src/main/resources/cpp/ct727-cycle-entry.cpp) · [Python](../algo-library/src/main/resources/python/ct727-cycle-entry.py)
  - 快慢指针在环内相遇后，让其中一个回到头节点。两者同步前进，第一次再相遇的原节点就是环入口，不需要保存所有访问记录。
- 已访问节点集合　[Java](../algo-library/src/main/resources/lessons/ct727-cycle-entry-set.algo) · [C++](../algo-library/src/main/resources/cpp/ct727-cycle-entry-set.cpp) · [Python](../algo-library/src/main/resources/python/ct727-cycle-entry-set.py)
- 测出环长再错位追赶　[Java](../algo-library/src/main/resources/lessons/ct727-cycle-entry-length.algo) · [C++](../algo-library/src/main/resources/cpp/ct727-cycle-entry-length.cpp) · [Python](../algo-library/src/main/resources/python/ct727-cycle-entry-length.py)

## 计算几何

[返回分类索引](#分类索引)

**CT 561 · 4 次**　[补充题19 · 关联练习 812 · 判断一个点是否在三角形内](https://leetcode.cn/problems/largest-triangle-area/)　·　中等　·　[题目与示例](QUESTIONS.md#561-判断一个点是否在三角形内)

- **最优解**　有向边半平面判定　[Java](../algo-library/src/main/resources/lessons/ct561-sides.algo) · [C++](../algo-library/src/main/resources/cpp/ct561-sides.cpp) · [Python](../algo-library/src/main/resources/python/ct561-sides.py)
  - 整数坐标下直接比较三条有向边的叉积符号即可，避免除法和浮点误差。先排除退化三角形，符号判断还能直观展示点在哪条边的外侧。
- 子三角形面积求和　[Java](../algo-library/src/main/resources/lessons/ct561-area.algo) · [C++](../algo-library/src/main/resources/cpp/ct561-area.cpp) · [Python](../algo-library/src/main/resources/python/ct561-area.py)

**CT 613 · 3 次**　[391 · 完美矩形](https://leetcode.cn/problems/perfect-rectangle/)　·　困难　·　[题目与示例](QUESTIONS.md#613-完美矩形)

- **最优解**　角点奇偶与面积　[Java](../algo-library/src/main/resources/lessons/ct613-corners.algo) · [C++](../algo-library/src/main/resources/cpp/ct613-corners.cpp) · [Python](../algo-library/src/main/resources/python/ct613-corners.py)
  - 对每个角点切换奇偶状态，再用总面积校验覆盖次数。每个矩形只需处理四个角点，平均线性时间就能同时排除空洞和重叠。
- 矩形两两判交　[Java](../algo-library/src/main/resources/lessons/ct613-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/ct613-pairs.cpp) · [Python](../algo-library/src/main/resources/python/ct613-pairs.py)

**CT 681 · 2 次**　[1401 · 圆和矩形是否有重叠](https://leetcode.cn/problems/circle-and-rectangle-overlapping/)　·　中等　·　[题目与示例](QUESTIONS.md#681-圆和矩形是否有重叠)

- **最优解**　最近点投影　[Java](../algo-library/src/main/resources/lessons/ct681-clamp.algo) · [C++](../algo-library/src/main/resources/cpp/ct681-clamp.cpp) · [Python](../algo-library/src/main/resources/python/ct681-clamp.py)
  - 矩形内到圆心最近的点可以分别在横纵轴上求出。将圆心坐标限制到各自区间，再比较距离平方，不需要开方或枚举边界。
- 边带与角区　[Java](../algo-library/src/main/resources/lessons/ct681-regions.algo) · [C++](../algo-library/src/main/resources/cpp/ct681-regions.cpp) · [Python](../algo-library/src/main/resources/python/ct681-regions.py)

**CT 715 · 2 次**　[610 · 判断三角形](https://leetcode.cn/problems/triangle-judgement/)　·　简单　·　[题目与示例](QUESTIONS.md#715-判断三角形)

- **最优解**　最长边检查　[Java](../algo-library/src/main/resources/lessons/ct715-longest.algo) · [C++](../algo-library/src/main/resources/cpp/ct715-longest.cpp) · [Python](../algo-library/src/main/resources/python/ct715-longest.py) · [SQL](../algo-library/src/main/resources/sql/ct715-longest.sql)
  - 对正整数边长，只需检查两条较短边之和能否严格超过最长边。逐行确定最长边并用安全的整数宽度求和，保留原始记录顺序。
- 三组差值判断　[Java](../algo-library/src/main/resources/lessons/ct715-subtract.algo) · [C++](../algo-library/src/main/resources/cpp/ct715-subtract.cpp) · [Python](../algo-library/src/main/resources/python/ct715-subtract.py) · [SQL](../algo-library/src/main/resources/sql/ct715-subtract.sql)

**CT 843 · 2 次**　[面试题 16.03 · 交点](https://leetcode.cn/problems/intersection-lcci/)　·　困难　·　[题目与示例](QUESTIONS.md#843-交点)

- **最优解**　叉积解线段参数　[Java](../algo-library/src/main/resources/lessons/ct843-parameters.algo) · [C++](../algo-library/src/main/resources/cpp/ct843-parameters.cpp) · [Python](../algo-library/src/main/resources/python/ct843-parameters.py)
  - 把线段参数限制在零和一之间，能用整数叉积精确判定交点是否落在两条线段内。只有输出坐标时才需要做浮点除法。
- 直线方程与包围盒　[Java](../algo-library/src/main/resources/lessons/ct843-equations.algo) · [C++](../algo-library/src/main/resources/cpp/ct843-equations.cpp) · [Python](../algo-library/src/main/resources/python/ct843-equations.py)

**CT 893 · 1 次**　[335 · 路径交叉](https://leetcode.cn/problems/self-crossing/)　·　困难　·　[题目与示例](QUESTIONS.md#893-路径交叉)

- **最优解**　三类局部交叉　[Java](../algo-library/src/main/resources/lessons/ct893-local.algo) · [C++](../algo-library/src/main/resources/cpp/ct893-local.cpp) · [Python](../algo-library/src/main/resources/python/ct893-local.py)
  - 每一步都左转，路径在首次交叉前只会一路向外或已经开始向内收缩。只需检查最近几条边形成的三类接触，即可在线性时间内发现首次交叉。
- 逐段包围盒检查　[Java](../algo-library/src/main/resources/lessons/ct893-segments.algo) · [C++](../algo-library/src/main/resources/cpp/ct893-segments.cpp) · [Python](../algo-library/src/main/resources/python/ct893-segments.py)

**CT 998 · 1 次**　[1344 · 时钟指针的夹角](https://leetcode.cn/problems/angle-between-hands-of-a-clock/)　·　中等　·　[题目与示例](QUESTIONS.md#998-时钟指针的夹角)

- **最优解**　直接求两针绝对角度　[Java](../algo-library/src/main/resources/lessons/ct998-angles.algo) · [C++](../algo-library/src/main/resources/cpp/ct998-angles.cpp) · [Python](../algo-library/src/main/resources/python/ct998-angles.py)
  - 两根指针在每分钟内都匀速运动。直接把小时与分钟换成相对十二点方向的角度，取两角差和一周补角中较小的即可。
- 模拟每分钟相对追赶　[Java](../algo-library/src/main/resources/lessons/ct998-ticks.algo) · [C++](../algo-library/src/main/resources/cpp/ct998-ticks.cpp) · [Python](../algo-library/src/main/resources/python/ct998-ticks.py)

**CT 1086 · 1 次**　[612 · 平面上的最近距离](https://leetcode.cn/problems/shortest-distance-in-a-plane/)　·　中等　·　[题目与示例](QUESTIONS.md#1086-平面上的最近距离)

- **最优解**　无序点对平方距离　[Java](../algo-library/src/main/resources/lessons/ct1086-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/ct1086-pairs.cpp) · [Python](../algo-library/src/main/resources/python/ct1086-pairs.py) · [SQL](../algo-library/src/main/resources/sql/ct1086-pairs.sql)
  - 平方距离非负，开平方严格保持大小顺序。枚举无序点对只计算平方距离，取最小值后再开方和舍入。
- 横坐标排序与局部剪枝　[Java](../algo-library/src/main/resources/lessons/ct1086-local.algo) · [C++](../algo-library/src/main/resources/cpp/ct1086-local.cpp) · [Python](../algo-library/src/main/resources/python/ct1086-local.py) · [SQL](../algo-library/src/main/resources/sql/ct1086-local.sql)

**CT 1092 · 1 次**　[1232 · 缀点成线](https://leetcode.cn/problems/check-if-it-is-a-straight-line/)　·　简单　·　[题目与示例](QUESTIONS.md#1092-缀点成线)

- **最优解**　固定方向交叉相乘　[Java](../algo-library/src/main/resources/lessons/ct1092-cross.algo) · [C++](../algo-library/src/main/resources/cpp/ct1092-cross.cpp) · [Python](../algo-library/src/main/resources/python/ct1092-cross.py)
  - 取前两点之差作为方向。将其他点与首点的差向量同这个方向做交叉相乘，结果相等即为共线，竖直线也无需特殊除法。
- 规范化整数方向　[Java](../algo-library/src/main/resources/lessons/ct1092-gcd.algo) · [C++](../algo-library/src/main/resources/cpp/ct1092-gcd.cpp) · [Python](../algo-library/src/main/resources/python/ct1092-gcd.py)

## 分治

[返回分类索引](#分类索引)

**CT 23 · 266 次**　[23 · 合并 K 个升序链表](https://leetcode.cn/problems/merge-k-sorted-lists/)　·　困难　·　[题目与示例](QUESTIONS.md#023-合并-k-个升序链表)　·　[代码随想录](https://programmercarl.com/hot100/0023.merge-k-sorted-lists.html)

榜单原名为“合并K个排序链表”。

- **最优解**　自底向上两两归并　[Java](../algo-library/src/main/resources/lessons/merge-k-pair.algo) · [C++](../algo-library/src/main/resources/cpp/merge-k-pair.cpp) · [Python](../algo-library/src/main/resources/python/merge-k-pair.py)
  - 每轮把链数减半，共只需对数轮归并。允许改写链头数组时，复用原节点和数组就能完成，不额外分配堆。
- 小根堆多路归并　[Java](../algo-library/src/main/resources/lessons/merge-k-lists.algo) · [C++](../algo-library/src/main/resources/cpp/merge-k-lists.cpp) · [Python](../algo-library/src/main/resources/python/merge-k-lists.py)
- 逐条累加归并　[Java](../algo-library/src/main/resources/lessons/merge-k-linear.algo) · [C++](../algo-library/src/main/resources/cpp/merge-k-linear.cpp) · [Python](../algo-library/src/main/resources/python/merge-k-linear.py)

**CT 248 · 18 次**　[108 · 将有序数组转换为二叉搜索树](https://leetcode.cn/problems/convert-sorted-array-to-binary-search-tree/)　·　简单　·　[题目与示例](QUESTIONS.md#248-将有序数组转换为二叉搜索树)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/0108-convert-sorted-array-to-binary-search-tree.html)

- **最优解**　中点分治建树　[Java](../algo-library/src/main/resources/lessons/sorted-bst.algo) · [C++](../algo-library/src/main/resources/cpp/sorted-bst.cpp) · [Python](../algo-library/src/main/resources/python/sorted-bst.py)
  - 每次选取区间中点，两侧节点数之差至多一。每个数仅访问一次，递归深度对数级。
- 队列逐层分配中点　[Java](../algo-library/src/main/resources/lessons/bst-range-queue.algo) · [C++](../algo-library/src/main/resources/cpp/bst-range-queue.cpp) · [Python](../algo-library/src/main/resources/python/bst-range-queue.py)

**CT 296 · 14 次**　[109 · 有序链表转换二叉搜索树](https://leetcode.cn/problems/convert-sorted-list-to-binary-search-tree/)　·　中等　·　[题目与示例](QUESTIONS.md#296-有序链表转换二叉搜索树)

- **最优解**　按子树规模模拟中序　[Java](../algo-library/src/main/resources/lessons/list-to-bst-inorder.algo) · [C++](../algo-library/src/main/resources/cpp/list-to-bst-inorder.cpp) · [Python](../algo-library/src/main/resources/python/list-to-bst-inorder.py)
  - 先统计链表节点总数。递归构建指定大小的左子树，随后消费链表当前节点作为根，游标前进一位，再构建右子树。进入大小为 size 的子问题时，游标指向本区间的第一个值。
- 快慢指针逐段找中点　[Java](../algo-library/src/main/resources/lessons/list-to-bst-middle.algo) · [C++](../algo-library/src/main/resources/cpp/list-to-bst-middle.cpp) · [Python](../algo-library/src/main/resources/python/list-to-bst-middle.py)

**CT 546 · 4 次**　[805 · 数组的均值分割](https://leetcode.cn/problems/split-array-with-same-average/)　·　困难　·　[题目与示例](QUESTIONS.md#546-数组的均值分割)

- **最优解**　固定一项后折半搜索　[Java](../algo-library/src/main/resources/lessons/ct546-halves.algo) · [C++](../algo-library/src/main/resources/cpp/ct546-halves.cpp) · [Python](../algo-library/src/main/resources/python/ct546-halves.py)
  - 对每个数乘数组长度再减总和，均值条件就变成子集和为零。固定最后一个元素留给另一组，再折半枚举，在哈希集合中查找互补和，避免枚举全部子集。
- 按元素个数记录可达和　[Java](../algo-library/src/main/resources/lessons/ct546-counts.algo) · [C++](../algo-library/src/main/resources/cpp/ct546-counts.cpp) · [Python](../algo-library/src/main/resources/python/ct546-counts.py)

**CT 873 · 1 次**　[1382 · 将二叉搜索树变平衡](https://leetcode.cn/problems/balance-a-binary-search-tree/)　·　中等　·　[题目与示例](QUESTIONS.md#873-将二叉搜索树变平衡)　·　[代码随想录](https://programmercarl.com/algo/other/1382-balance-a-binary-search-tree.html)

- **最优解**　中序数组与中点分治　[Java](../algo-library/src/main/resources/lessons/ct873-middle.algo) · [C++](../algo-library/src/main/resources/cpp/ct873-middle.cpp) · [Python](../algo-library/src/main/resources/python/ct873-middle.py)
  - 搜索树中序读取即可得到有序键，无需额外排序。每次用区间中点作根，左右规模最多相差一，可在线性时间内得到高度平衡的搜索树。
- 右旋拉直后按中序重接　[Java](../algo-library/src/main/resources/lessons/ct873-vine.algo) · [C++](../algo-library/src/main/resources/cpp/ct873-vine.cpp) · [Python](../algo-library/src/main/resources/python/ct873-vine.py)

**CT 936 · 1 次**　[655 · 输出二叉树](https://leetcode.cn/problems/print-binary-tree/)　·　中等　·　[题目与示例](QUESTIONS.md#936-输出二叉树)

- **最优解**　按子树区间递归居中　[Java](../algo-library/src/main/resources/lessons/ct936-interval.algo) · [C++](../algo-library/src/main/resources/cpp/ct936-interval.cpp) · [Python](../algo-library/src/main/resources/python/ct936-interval.py)
  - 根占据当前区间的正中间，左右孩子各自在左右半区居中。高度固定后每一层的区间都能等分，递归传递区间边界即可确定坐标。
- 按层缩小水平偏移　[Java](../algo-library/src/main/resources/lessons/ct936-queue.algo) · [C++](../algo-library/src/main/resources/cpp/ct936-queue.cpp) · [Python](../algo-library/src/main/resources/python/ct936-queue.py)

**CT 1032 · 1 次**　[面试题 04.02 · 最小高度树](https://leetcode.cn/problems/minimum-height-tree-lcci/)　·　简单　·　[题目与示例](QUESTIONS.md#1032-最小高度树)

- **最优解**　中点分治建树　[Java](../algo-library/src/main/resources/lessons/ct1032-sorted-bst.algo) · [C++](../algo-library/src/main/resources/cpp/ct1032-sorted-bst.cpp) · [Python](../algo-library/src/main/resources/python/ct1032-sorted-bst.py)
  - 选中位数为根让下一层最大的子问题至多为当前规模的一半。递归构造达到容纳全部键所需的最低层数，每个键只处理一次。
- 队列逐层分配中点　[Java](../algo-library/src/main/resources/lessons/ct1032-bst-range-queue.algo) · [C++](../algo-library/src/main/resources/cpp/ct1032-bst-range-queue.cpp) · [Python](../algo-library/src/main/resources/python/ct1032-bst-range-queue.py)

**CT 1101 · 1 次**　[932 · 漂亮数组](https://leetcode.cn/problems/beautiful-array/)　·　中等　·　[题目与示例](QUESTIONS.md#1101-漂亮数组)

- **最优解**　奇偶仿射映射扩张　[Java](../algo-library/src/main/resources/lessons/ct1101-parity.algo) · [C++](../algo-library/src/main/resources/cpp/ct1101-parity.cpp) · [Python](../algo-library/src/main/resources/python/ct1101-parity.py)
  - 把较小的漂亮数组分别映射到奇数和偶数并按此顺序拼接。跨组两端的和是奇数，组内的等差关系又与映射前等价，因此能不断扩张到目标范围。
- 下标低位优先排序　[Java](../algo-library/src/main/resources/lessons/ct1101-bits.algo) · [C++](../algo-library/src/main/resources/cpp/ct1101-bits.cpp) · [Python](../algo-library/src/main/resources/python/ct1101-bits.py)

## 区间动态规划

[返回分类索引](#分类索引)

**CT 158 · 37 次**　[516 · 最长回文子序列](https://leetcode.cn/problems/longest-palindromic-subsequence/)　·　中等　·　[题目与示例](QUESTIONS.md#158-最长回文子序列)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/0516-longest-palindromic-subsequence.html)

- **最优解**　滚动压缩区间状态　[Java](../algo-library/src/main/resources/lessons/pal-subsequence-row.algo) · [C++](../algo-library/src/main/resources/cpp/pal-subsequence-row.cpp) · [Python](../algo-library/src/main/resources/python/pal-subsequence-row.py)
  - 左端点从右往左移动，右端点从左往右展开。两端相同就把内部答案加二，否则从去掉任一端的两种结果中选较大者。两端相同可同时作为最外层，最优解若只使用一端可将对应字符替换为另一端。
- 与反串求最长公共子序列　[Java](../algo-library/src/main/resources/lessons/pal-subsequence-lcs.algo) · [C++](../algo-library/src/main/resources/cpp/pal-subsequence-lcs.cpp) · [Python](../algo-library/src/main/resources/python/pal-subsequence-lcs.py)

**CT 311 · 13 次**　[312 · 戳气球](https://leetcode.cn/problems/burst-balloons/)　·　困难　·　[题目与示例](QUESTIONS.md#311-戳气球)

- **最优解**　按跨度枚举最后一颗　[Java](../algo-library/src/main/resources/lessons/burst-interval.algo) · [C++](../algo-library/src/main/resources/cpp/burst-interval.cpp) · [Python](../algo-library/src/main/resources/python/burst-interval.py)
  - 给两端补一。固定开区间最后被戳破的位置，左右子区间就能分别求解。按跨度从小到大填写整张表。最后一颗被戳时，两端都还在场，乘积可以直接确定。
- 递归拆分并缓存开区间　[Java](../algo-library/src/main/resources/lessons/burst-memo.algo) · [C++](../algo-library/src/main/resources/cpp/burst-memo.cpp) · [Python](../algo-library/src/main/resources/python/burst-memo.py)

**CT 330 · 12 次**　[486 · 预测赢家](https://leetcode.cn/problems/predict-the-winner/)　·　中等　·　[题目与示例](QUESTIONS.md#330-预测赢家)

- **最优解**　净胜分区间滚动　[Java](../algo-library/src/main/resources/lessons/winner-rolling.algo) · [C++](../algo-library/src/main/resources/cpp/winner-rolling.cpp) · [Python](../algo-library/src/main/resources/python/winner-rolling.py)
  - 把状态定义为当前玩家相对对手能确保的净胜分。取完左端或右端，角色互换，所以减去子区间的净胜分。用一维表保留两种转移所需的数据。在从右向左枚举左边界时，更新前 dp[j] 属于去掉左端的区间，而本轮 dp[j−1] 刚刚得到去掉右端的区间。
- 记忆化极大极小搜索　[Java](../algo-library/src/main/resources/lessons/winner-memo.algo) · [C++](../algo-library/src/main/resources/cpp/winner-memo.cpp) · [Python](../algo-library/src/main/resources/python/winner-memo.py)

**CT 334 · 12 次**　[1312 · 让字符串成为回文串的最少插入次数](https://leetcode.cn/problems/minimum-insertion-steps-to-make-a-string-palindrome/)　·　困难　·　[题目与示例](QUESTIONS.md#334-让字符串成为回文串的最少插入次数)

- **最优解**　区间转移压缩为一行　[Java](../algo-library/src/main/resources/lessons/insert-palindrome-rolling.algo) · [C++](../algo-library/src/main/resources/cpp/insert-palindrome-rolling.cpp) · [Python](../algo-library/src/main/resources/python/insert-palindrome-rolling.py)
  - 两端相等就直接配对，继承内部区间。若不同，插入一个与左端或右端相同的字符，再解决余下较短区间。首尾不同的原字符不可能直接互配。
- 原串与反串的最长公共子序列　[Java](../algo-library/src/main/resources/lessons/insert-palindrome-lcs.algo) · [C++](../algo-library/src/main/resources/cpp/insert-palindrome-lcs.cpp) · [Python](../algo-library/src/main/resources/python/insert-palindrome-lcs.py)

**CT 441 · 6 次**　[241 · 为运算表达式设计优先级](https://leetcode.cn/problems/different-ways-to-add-parentheses/)　·　中等　·　[题目与示例](QUESTIONS.md#441-为运算表达式设计优先级)

- **最优解**　按最后一步运算合并子区间　[Java](../algo-library/src/main/resources/lessons/parentheses-table.algo) · [C++](../algo-library/src/main/resources/cpp/parentheses-table.cpp) · [Python](../algo-library/src/main/resources/python/parentheses-table.py)
  - 把数字与运算符拆开，先为每个单数字区间写入自身。按区间长度逐步增长，枚举最后执行的运算符，把左右区间的所有结果逐一配对。每种括号结构都能唯一分解为最后一个运算符以及左右两棵子表达式。
- 递归枚举最外层运算符　[Java](../algo-library/src/main/resources/lessons/parentheses-recursive.algo) · [C++](../algo-library/src/main/resources/cpp/parentheses-recursive.cpp) · [Python](../algo-library/src/main/resources/python/parentheses-recursive.py)

**CT 582 · 3 次**　[1000 · 合并石头的最低成本](https://leetcode.cn/problems/minimum-cost-to-merge-stones/)　·　困难　·　[题目与示例](QUESTIONS.md#582-合并石头的最低成本)

- **最优解**　按剩余堆数压缩区间状态　[Java](../algo-library/src/main/resources/lessons/ct582-interval.algo) · [C++](../algo-library/src/main/resources/cpp/ct582-interval.cpp) · [Python](../algo-library/src/main/resources/python/ct582-interval.py)
  - 区间每次合并固定减少 k−1 堆。用区间长度即可推算能合到的最小堆数，分割时让左侧先合成一堆，只有整个区间能合为一堆时才加上区间总和。
- 枚举保留的堆间边界　[Java](../algo-library/src/main/resources/lessons/ct582-cuts.algo) · [C++](../algo-library/src/main/resources/cpp/ct582-cuts.cpp) · [Python](../algo-library/src/main/resources/python/ct582-cuts.py)

**CT 683 · 2 次**　[87 · 扰乱字符串](https://leetcode.cn/problems/scramble-string/)　·　困难　·　[题目与示例](QUESTIONS.md#683-扰乱字符串)

- **最优解**　双串等长区间配对　[Java](../algo-library/src/main/resources/lessons/ct683-parts.algo) · [C++](../algo-library/src/main/resources/cpp/ct683-parts.cpp) · [Python](../algo-library/src/main/resources/python/ct683-parts.py)
  - 把两个等长区间能否对应的结果记录起来。枚举第一次切分的位置，分别检查两段保持次序和交换次序的情况，即可复用更短区间的判断。
- 生成每段可达的字符串集合　[Java](../algo-library/src/main/resources/lessons/ct683-language.algo) · [C++](../algo-library/src/main/resources/cpp/ct683-language.cpp) · [Python](../algo-library/src/main/resources/python/ct683-language.py)

**CT 1144 · 1 次**　[1563 · 石子游戏 V](https://leetcode.cn/problems/stone-game-v/)　·　困难　·　[题目与示例](QUESTIONS.md#1144-石子游戏-v)

- **最优解**　移动平衡点与前后缀最优　[Java](../algo-library/src/main/resources/lessons/ct1144-pivot.algo) · [C++](../algo-library/src/main/resources/cpp/ct1144-pivot.cpp) · [Python](../algo-library/src/main/resources/python/ct1144-pivot.py)
  - 用区间总和判断每次切分后哪一侧能留下。固定左端、递增右端时，左右和的平衡位置只向右移动，配合前后缀最优表可以省去逐段扫描所有切点。
- 逐区间尝试全部切点　[Java](../algo-library/src/main/resources/lessons/ct1144-split.algo) · [C++](../algo-library/src/main/resources/cpp/ct1144-split.cpp) · [Python](../algo-library/src/main/resources/python/ct1144-split.py)

## 最短路

[返回分类索引](#分类索引)

**CT 563 · 4 次**　[743 · 网络延迟时间](https://leetcode.cn/problems/network-delay-time/)　·　中等　·　[题目与示例](QUESTIONS.md#563-网络延迟时间)　·　[代码随想录](https://programmercarl.com/algo/other/0743-network-delay-time.html)

- **最优解**　矩阵选点的 Dijkstra 算法　[Java](../algo-library/src/main/resources/lessons/ct563-nearest.algo) · [C++](../algo-library/src/main/resources/cpp/ct563-nearest.cpp) · [Python](../algo-library/src/main/resources/python/ct563-nearest.py)
  - 边权非负，选取当前到达时刻最早的未确定节点即可固定它的最短距离。采用邻接矩阵便于逐格观察松弛过程，在稠密图中只需平方时间。
- Bellman-Ford 逐轮松弛　[Java](../algo-library/src/main/resources/lessons/ct563-edges.algo) · [C++](../algo-library/src/main/resources/cpp/ct563-edges.cpp) · [Python](../algo-library/src/main/resources/python/ct563-edges.py)

**CT 616 · 3 次**　[505 · 迷宫 II](https://leetcode.cn/problems/the-maze-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#616-迷宫-ii)

- **最优解**　逐点确定最短距离　[Java](../algo-library/src/main/resources/lessons/ct616-nearest.algo) · [C++](../algo-library/src/main/resources/cpp/ct616-nearest.cpp) · [Python](../algo-library/src/main/resources/python/ct616-nearest.py)
  - 每次滚动可能经过多格，边权不相同。每轮确定当前最近的未定停点能保证最短距离，确定目标后便可结束。
- 队列反复松弛　[Java](../algo-library/src/main/resources/lessons/ct616-relax.algo) · [C++](../algo-library/src/main/resources/cpp/ct616-relax.cpp) · [Python](../algo-library/src/main/resources/python/ct616-relax.py)

**CT 677 · 2 次**　[787 · K 站中转内最便宜的航班](https://leetcode.cn/problems/cheapest-flights-within-k-stops/)　·　中等　·　[题目与示例](QUESTIONS.md#677-k-站中转内最便宜的航班)　·　[代码随想录](https://programmercarl.com/algo/other/0787-cheapest-flights-within-k-stops.html)

- **最优解**　限轮松弛　[Java](../algo-library/src/main/resources/lessons/ct677-rounds.algo) · [C++](../algo-library/src/main/resources/cpp/ct677-rounds.cpp) · [Python](../algo-library/src/main/resources/python/ct677-rounds.py)
  - 一次中转允许多坐一段航班，因而只需从上一轮的费用表更新至多 K 加一轮。分开读写两轮数据，航班输入顺序就不会影响可用段数。
- 分层最小堆　[Java](../algo-library/src/main/resources/lessons/ct677-heap.algo) · [C++](../algo-library/src/main/resources/cpp/ct677-heap.cpp) · [Python](../algo-library/src/main/resources/python/ct677-heap.py)

**CT 686 · 2 次**　[1334 · 阈值距离内邻居最少的城市](https://leetcode.cn/problems/find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance/)　·　中等　·　[题目与示例](QUESTIONS.md#686-阈值距离内邻居最少的城市)　·　[代码随想录](https://programmercarl.com/algo/other/1334-find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance.html)

- **最优解**　逐点放开中转　[Java](../algo-library/src/main/resources/lessons/ct686-floyd.algo) · [C++](../algo-library/src/main/resources/cpp/ct686-floyd.cpp) · [Python](../algo-library/src/main/resources/python/ct686-floyd.py)
  - 每个城市都要统计可达邻居，适合一次算出所有点对的最短距离。逐步放开中间城市后，再逐行统计满足阈值的其他城市。
- 逐城最短路　[Java](../algo-library/src/main/resources/lessons/ct686-sources.algo) · [C++](../algo-library/src/main/resources/cpp/ct686-sources.cpp) · [Python](../algo-library/src/main/resources/python/ct686-sources.py)

**CT 718 · 2 次**　[1263 · 推箱子](https://leetcode.cn/problems/minimum-moves-to-move-a-box-to-their-target-location/)　·　困难　·　[题目与示例](QUESTIONS.md#718-推箱子)

- **最优解**　零一广搜　[Java](../algo-library/src/main/resources/lessons/ct718-zero.algo) · [C++](../algo-library/src/main/resources/cpp/ct718-zero.cpp) · [Python](../algo-library/src/main/resources/python/ct718-zero.py)
  - 把人的普通走动视为零代价，把推动箱子视为一代价。用双端队列在联合位置图上求最短路，能直接体现最少推箱次数与最少走路步数的差别。
- 推动分层与站位搜索　[Java](../algo-library/src/main/resources/lessons/ct718-push.algo) · [C++](../algo-library/src/main/resources/cpp/ct718-push.cpp) · [Python](../algo-library/src/main/resources/python/ct718-push.py)

**CT 862 · 1 次**　[499 · 迷宫 III](https://leetcode.cn/problems/the-maze-iii/)　·　困难　·　[题目与示例](QUESTIONS.md#862-迷宫-iii)

- **最优解**　选定最短距离与最小指令　[Java](../algo-library/src/main/resources/lessons/ct862-dijkstra.algo) · [C++](../algo-library/src/main/resources/cpp/ct862-dijkstra.cpp) · [Python](../algo-library/src/main/resources/python/ct862-dijkstra.py)
  - 滚球一次可能经过很多格，不能按指令条数计算代价。用实际移动距离作边权，距离相同时再按指令串的字典序选择，首次确定洞口时就能返回答案。
- 按轮松弛滚动路径　[Java](../algo-library/src/main/resources/lessons/ct862-rounds.algo) · [C++](../algo-library/src/main/resources/cpp/ct862-rounds.cpp) · [Python](../algo-library/src/main/resources/python/ct862-rounds.py)

**CT 946 · 1 次**　[778 · 水位上升的泳池中游泳](https://leetcode.cn/problems/swim-in-rising-water/)　·　困难　·　[题目与示例](QUESTIONS.md#946-水位上升的泳池中游泳)

- **最优解**　最小化路径最高点　[Java](../algo-library/src/main/resources/lessons/ct946-minimax.algo) · [C++](../algo-library/src/main/resources/cpp/ct946-minimax.cpp) · [Python](../algo-library/src/main/resources/python/ct946-minimax.py)
  - 走过一条路径所需等待的水位，等于路径上遇到的最大高度。把普通最短路的加法换成取较大值，就能按最低所需水位依次确定各格。
- 二分水位与连通性　[Java](../algo-library/src/main/resources/lessons/ct946-binary.algo) · [C++](../algo-library/src/main/resources/cpp/ct946-binary.cpp) · [Python](../algo-library/src/main/resources/python/ct946-binary.py)

**CT 1019 · 1 次**　[1368 · 使网格图至少有一条有效路径的最小代价](https://leetcode.cn/problems/minimum-cost-to-make-at-least-one-valid-path-in-a-grid/)　·　困难　·　[题目与示例](QUESTIONS.md#1019-使网格图至少有一条有效路径的最小代价)

- **最优解**　零一广度优先搜索　[Java](../algo-library/src/main/resources/lessons/ct1019-deque.algo) · [C++](../algo-library/src/main/resources/cpp/ct1019-deque.cpp) · [Python](../algo-library/src/main/resources/python/ct1019-deque.py)
  - 从一格走到邻格的代价只有零和一。双端队列把沿箭头的零代价移动放到队首，改向移动放到队尾，可以按累计代价从小到大处理。
- 逐轮松弛网格边　[Java](../algo-library/src/main/resources/lessons/ct1019-relax.algo) · [C++](../algo-library/src/main/resources/cpp/ct1019-relax.cpp) · [Python](../algo-library/src/main/resources/python/ct1019-relax.py)

## 拓扑排序

[返回分类索引](#分类索引)

**CT 94 · 71 次**　[207 · 课程表](https://leetcode.cn/problems/course-schedule/)　·　中等　·　[题目与示例](QUESTIONS.md#094-课程表)　·　[代码随想录](https://programmercarl.com/algo/other/0207-course-schedule.html)

- **最优解**　入度队列拓扑排序　[Java](../algo-library/src/main/resources/lessons/courses-kahn.algo) · [C++](../algo-library/src/main/resources/cpp/courses-kahn.cpp) · [Python](../algo-library/src/main/resources/python/courses-kahn.py)
  - 每门课入队至多一次，每条依赖只消除一次。与三色搜索同为线性时间，入度队列能直接展示哪些课已就绪，也避开递归深度。
- 三色深度优先判环　[Java](../algo-library/src/main/resources/lessons/courses.algo) · [C++](../algo-library/src/main/resources/cpp/courses.cpp) · [Python](../algo-library/src/main/resources/python/courses.py)

**CT 130 · 47 次**　[补充题23 · 关联练习 207 · 检测循环依赖](https://leetcode.cn/problems/course-schedule/)　·　中等　·　[题目与示例](QUESTIONS.md#130-检测循环依赖)

- **最优解**　入度归零拓扑排序　[Java](../algo-library/src/main/resources/lessons/dependency-kahn.algo) · [C++](../algo-library/src/main/resources/cpp/dependency-kahn.cpp) · [Python](../algo-library/src/main/resources/python/dependency-kahn.py)
  - 把入度为零的任务全部加入队列。完成一个任务就消去它发出的所有边，比较最后完成的任务数与总数。有向无环图的任一非空子图都存在入度为零的点。
- 三色深度优先搜索　[Java](../algo-library/src/main/resources/lessons/dependency-colors.algo) · [C++](../algo-library/src/main/resources/cpp/dependency-colors.cpp) · [Python](../algo-library/src/main/resources/python/dependency-colors.py)

**CT 161 · 35 次**　[210 · 课程表 II](https://leetcode.cn/problems/course-schedule-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#161-课程表-ii)　·　[代码随想录](https://programmercarl.com/algo/other/0210-course-schedule-ii.html)

- **最优解**　入度队列　[Java](../algo-library/src/main/resources/lessons/topological.algo) · [C++](../algo-library/src/main/resources/cpp/topological.cpp) · [Python](../algo-library/src/main/resources/python/topological.py)
  - 逐次删除入度为零的课程并释放后继，每个顶点入队一次、每条依赖边访问一次。
- 三色深搜与后序　[Java](../algo-library/src/main/resources/lessons/course-order-dfs.algo) · [C++](../algo-library/src/main/resources/cpp/course-order-dfs.cpp) · [Python](../algo-library/src/main/resources/python/course-order-dfs.py)

**CT 509 · 4 次**　[310 · 最小高度树](https://leetcode.cn/problems/minimum-height-trees/)　·　中等　·　[题目与示例](QUESTIONS.md#509-最小高度树)

- **最优解**　分层剥离所有叶子　[Java](../algo-library/src/main/resources/lessons/ct509-peel.algo) · [C++](../algo-library/src/main/resources/cpp/ct509-peel.cpp) · [Python](../algo-library/src/main/resources/python/ct509-peel.py)
  - 每轮一起删去全部叶子，剩下的节点到最远叶子的距离同时减少一。维护度数和队列即可在线性时间内找到所有中心，无须逐个尝试根节点。
- 两次广度优先搜索取直径中点　[Java](../algo-library/src/main/resources/lessons/ct509-diameter.algo) · [C++](../algo-library/src/main/resources/cpp/ct509-diameter.cpp) · [Python](../algo-library/src/main/resources/python/ct509-diameter.py)

**CT 540 · 4 次**　[269 · 火星词典](https://leetcode.cn/problems/alien-dictionary/)　·　困难　·　[题目与示例](QUESTIONS.md#540-火星词典)

- **最优解**　按字母序选择前驱齐全的节点　[Java](../algo-library/src/main/resources/lessons/ct540-order.algo) · [C++](../algo-library/src/main/resources/cpp/ct540-order.cpp) · [Python](../algo-library/src/main/resources/python/ct540-order.py)
  - 相邻单词的首个不同字符确定先后关系。每轮选择前置条件都满足的最小字母，在较小的字母表上逐一检查开销很低，无须枚举全部字母子集。
- 子集动态规划保留最小前缀　[Java](../algo-library/src/main/resources/lessons/ct540-subsets.algo) · [C++](../algo-library/src/main/resources/cpp/ct540-subsets.cpp) · [Python](../algo-library/src/main/resources/python/ct540-subsets.py)

**CT 805 · 2 次**　[1059 · 从始点到终点的所有路径](https://leetcode.cn/problems/all-paths-from-source-lead-to-destination/)　·　中等　·　[题目与示例](QUESTIONS.md#805-从始点到终点的所有路径)

- **最优解**　逆向消去安全出边　[Java](../algo-library/src/main/resources/lessons/ct805-reverse.algo) · [C++](../algo-library/src/main/resources/cpp/ct805-reverse.cpp) · [Python](../algo-library/src/main/resources/python/ct805-reverse.py)
  - 从没有后继的目标点出发反向确认安全点，只有全部出边都已安全的前驱才能加入。可达环和错误的终点都无法通过这一检查。
- 传递闭包排除坏路径　[Java](../algo-library/src/main/resources/lessons/ct805-closure.algo) · [C++](../algo-library/src/main/resources/cpp/ct805-closure.cpp) · [Python](../algo-library/src/main/resources/python/ct805-closure.py)

**CT 979 · 1 次**　[444 · 序列重建](https://leetcode.cn/problems/sequence-reconstruction/)　·　中等　·　[题目与示例](QUESTIONS.md#979-序列重建)

- **最优解**　验证相邻位置约束　[Java](../algo-library/src/main/resources/lessons/ct979-adjacent.algo) · [C++](../algo-library/src/main/resources/cpp/ct979-adjacent.cpp) · [Python](../algo-library/src/main/resources/python/ct979-adjacent.py)
  - 希望还原的顺序已经给定，先检查所有子序列与它相容，再核对目标中每一对相邻元素是否都有直接先后约束。这样可以直接证明顺序唯一。
- 唯一拓扑序检验　[Java](../algo-library/src/main/resources/lessons/ct979-topology.algo) · [C++](../algo-library/src/main/resources/cpp/ct979-topology.cpp) · [Python](../algo-library/src/main/resources/python/ct979-topology.py)

## 字典树

[返回分类索引](#分类索引)

**CT 140 · 43 次**　[208 · 实现 Trie (前缀树)](https://leetcode.cn/problems/implement-trie-prefix-tree/)　·　中等　·　[题目与示例](QUESTIONS.md#140-实现-trie-前缀树)　·　[代码随想录](https://programmercarl.com/hot100/0208.implement-trie-prefix-tree.html)

- **最优解**　共享前缀的字典树　[Java](../algo-library/src/main/resources/lessons/trie.algo) · [C++](../algo-library/src/main/resources/cpp/trie.cpp) · [Python](../algo-library/src/main/resources/python/trie.py)
  - 每个字符只访问一次对应边。相同前缀共享路径，完整词与前缀由词尾标记区分。
- 完整词与前缀双集合　[Java](../algo-library/src/main/resources/lessons/trie-prefix-set.algo) · [C++](../algo-library/src/main/resources/cpp/trie-prefix-set.cpp) · [Python](../algo-library/src/main/resources/python/trie-prefix-set.py)

**CT 144 · 42 次**　[440 · 字典序的第K小数字](https://leetcode.cn/problems/k-th-smallest-in-lexicographical-order/)　·　困难　·　[题目与示例](QUESTIONS.md#144-字典序的第k小数字)

- **最优解**　十进制前缀树分层计数　[Java](../algo-library/src/main/resources/lessons/lexicographic-level.algo) · [C++](../algo-library/src/main/resources/cpp/lexicographic-level.cpp) · [Python](../algo-library/src/main/resources/python/lexicographic-level.py)
  - 从最高位开始试下一个数字。同一前缀下，较短层全满，可以用等比数列求和。最深一层只需把前缀覆盖区间裁到 n。位权 scale 对应最深层的最大宽度。
- 逐层扩区间跳过子树　[Java](../algo-library/src/main/resources/lessons/lexicographic-skip.algo) · [C++](../algo-library/src/main/resources/cpp/lexicographic-skip.cpp) · [Python](../algo-library/src/main/resources/python/lexicographic-skip.py)

**CT 278 · 15 次**　[386 · 字典序排数](https://leetcode.cn/problems/lexicographical-numbers/)　·　中等　·　[题目与示例](QUESTIONS.md#278-字典序排数)

- **最优解**　隐式字典树的常量空间后继　[Java](../algo-library/src/main/resources/lessons/lexical-next.algo) · [C++](../algo-library/src/main/resources/cpp/lexical-next.cpp) · [Python](../algo-library/src/main/resources/python/lexical-next.py)
  - 从 1 开始，优先在末尾补零进入最小子节点。不能下行时，退回到还有下一个兄弟节点的前缀，再把末位加一。字典序对应十进制前缀树的先序。
- 递归先序生成前缀　[Java](../algo-library/src/main/resources/lessons/lexical-dfs.algo) · [C++](../algo-library/src/main/resources/cpp/lexical-dfs.cpp) · [Python](../algo-library/src/main/resources/python/lexical-dfs.py)

**CT 419 · 7 次**　[1233 · 删除子文件夹](https://leetcode.cn/problems/remove-sub-folders-from-the-filesystem/)　·　中等　·　[题目与示例](QUESTIONS.md#419-删除子文件夹)

- **最优解**　目录名分层字典树　[Java](../algo-library/src/main/resources/lessons/folder-trie-parts.algo) · [C++](../algo-library/src/main/resources/cpp/folder-trie-parts.cpp) · [Python](../algo-library/src/main/resources/python/folder-trie-parts.py)
  - 用完整的目录名作为树边，把所有路径加入字典树并记录终止节点。按原顺序再走每条路径，若到终点之前已有某个祖先被标记，就跳过该路径。不同目录层级对应不同树深，因此只有完整目录前缀才会经过同一节点。
- 字典序排序与边界前缀　[Java](../algo-library/src/main/resources/lessons/folder-prefix-sort.algo) · [C++](../algo-library/src/main/resources/cpp/folder-prefix-sort.cpp) · [Python](../algo-library/src/main/resources/python/folder-prefix-sort.py)

**CT 435 · 6 次**　[212 · 单词搜索 II](https://leetcode.cn/problems/word-search-ii/)　·　困难　·　[题目与示例](QUESTIONS.md#435-单词搜索-ii)

- **最优解**　字典树共享前缀与回溯剪枝　[Java](../algo-library/src/main/resources/lessons/board-dictionary-trie.algo) · [C++](../algo-library/src/main/resources/cpp/board-dictionary-trie.cpp) · [Python](../algo-library/src/main/resources/python/board-dictionary-trie.py)
  - 预先把词典放入字典树。网格上每走一个格子就沿树边前进，若不存在该前缀就停止。到达终点标记单词，子树中所有词都已命中时删除对应边。每条继续搜索的路径都是词典里某个单词的前缀。
- 每个单词独立深搜　[Java](../algo-library/src/main/resources/lessons/board-dictionary-trial.algo) · [C++](../algo-library/src/main/resources/cpp/board-dictionary-trial.cpp) · [Python](../algo-library/src/main/resources/python/board-dictionary-trial.py)

**CT 475 · 5 次**　[820 · 单词的压缩编码](https://leetcode.cn/problems/short-encoding-of-words/)　·　中等　·　[题目与示例](QUESTIONS.md#475-单词的压缩编码)

- **最优解**　反向字典树统计叶节点　[Java](../algo-library/src/main/resources/lessons/encoding-reverse-trie.algo) · [C++](../algo-library/src/main/resources/cpp/encoding-reverse-trie.cpp) · [Python](../algo-library/src/main/resources/python/encoding-reverse-trie.py)
  - 从每个单词的最后一个字母向前插入字典树，把词尾所在节点记录下来。只有不存在后续分支的词才需要独立编码，同一叶节点只统计一次。原串后缀关系在反向字典树里变成前缀关系。
- 集合消去所有真后缀　[Java](../algo-library/src/main/resources/lessons/encoding-drop-suffix.algo) · [C++](../algo-library/src/main/resources/cpp/encoding-drop-suffix.cpp) · [Python](../algo-library/src/main/resources/python/encoding-drop-suffix.py)

**CT 777 · 2 次**　[211 · 添加与搜索单词 - 数据结构设计](https://leetcode.cn/problems/design-add-and-search-words-data-structure/)　·　中等　·　[题目与示例](QUESTIONS.md#777-添加与搜索单词---数据结构设计)

- **最优解**　字典树按层展开候选　[Java](../algo-library/src/main/resources/lessons/ct777-trie.algo) · [C++](../algo-library/src/main/resources/cpp/ct777-trie.cpp) · [Python](../algo-library/src/main/resources/python/ct777-trie.py)
  - 多次查询共享已插入的前缀。普通字母只沿对应边走，点号则展开当前各个分支，匹配结束时只接受真正的词尾。
- 按长度分组逐位比较　[Java](../algo-library/src/main/resources/lessons/ct777-length.algo) · [C++](../algo-library/src/main/resources/cpp/ct777-length.cpp) · [Python](../algo-library/src/main/resources/python/ct777-length.py)

## 状态压缩

[返回分类索引](#分类索引)

**CT 303 · 13 次**　[698 · 划分为k个相等的子集](https://leetcode.cn/problems/partition-to-k-equal-sum-subsets/)　·　中等　·　[题目与示例](QUESTIONS.md#303-划分为k个相等的子集)

- **最优解**　子集掩码记忆化搜索　[Java](../algo-library/src/main/resources/lessons/equal-k-mask.algo) · [C++](../algo-library/src/main/resources/cpp/equal-k-mask.cpp) · [Python](../algo-library/src/main/resources/python/equal-k-mask.py)
  - 每次选取一个尚未使用的数填进当前组。凑满后从零开始下一组，用二进制掩码缓存已经试过且无解的状态。已用下标集合唯一确定已选数之和，除以组目标的余数就是当前还没凑满的一组之和。
- 大数优先的桶分配回溯　[Java](../algo-library/src/main/resources/lessons/equal-k-bins.algo) · [C++](../algo-library/src/main/resources/cpp/equal-k-bins.cpp) · [Python](../algo-library/src/main/resources/python/equal-k-bins.py)

**CT 483 · 5 次**　[473 · 火柴拼正方形](https://leetcode.cn/problems/matchsticks-to-square/)　·　中等　·　[题目与示例](QUESTIONS.md#483-火柴拼正方形)

- **最优解**　按已用集合记忆化搜索　[Java](../algo-library/src/main/resources/lessons/square-stick-mask.algo) · [C++](../algo-library/src/main/resources/cpp/square-stick-mask.cpp) · [Python](../algo-library/src/main/resources/python/square-stick-mask.py)
  - 从长到短尝试把未使用的火柴接到当前边。达到目标边长就从零开始拼下一条边。把已用火柴编码为位集合，记住无法完成的集合，避免不同摆放次序造成的重复搜索。已用集合决定已用总长度，对目标边长取余就是当前这条边的长度。
- 四条边对称剪枝　[Java](../algo-library/src/main/resources/lessons/square-stick-sides.algo) · [C++](../algo-library/src/main/resources/cpp/square-stick-sides.cpp) · [Python](../algo-library/src/main/resources/python/square-stick-sides.py)

**CT 678 · 2 次**　[LCP 13 · 寻宝](https://leetcode.cn/problems/xun-bao/)　·　困难　·　[题目与示例](QUESTIONS.md#678-寻宝)

- **最优解**　关键点距离与集合规划　[Java](../algo-library/src/main/resources/lessons/ct678-doors.algo) · [C++](../algo-library/src/main/resources/cpp/ct678-doors.cpp) · [Python](../algo-library/src/main/resources/python/ct678-doors.py)
  - 两次启动机关之间必须经过石堆。先算出各关键位置的最短距离，再用机关集合和最后启动的位置做动态规划，把在大地图上的移动与顺序选择分开。
- 携石状态广搜　[Java](../algo-library/src/main/resources/lessons/ct678-walk.algo) · [C++](../algo-library/src/main/resources/cpp/ct678-walk.cpp) · [Python](../algo-library/src/main/resources/python/ct678-walk.py)

**CT 782 · 2 次**　[351 · 安卓系统手势解锁](https://leetcode.cn/problems/android-unlock-patterns/)　·　中等　·　[题目与示例](QUESTIONS.md#782-安卓系统手势解锁)

- **最优解**　集合末点计数　[Java](../algo-library/src/main/resources/lessons/ct782-masks.algo) · [C++](../algo-library/src/main/resources/cpp/ct782-masks.cpp) · [Python](../algo-library/src/main/resources/python/ct782-masks.py)
  - 九个点的已选集合只有五百一十二种，配合最后一点就能确定全部合法后继。把相同状态的路径数量相加，不必反复枚举相同的后续选择。
- 对称起点与回溯　[Java](../algo-library/src/main/resources/lessons/ct782-symmetry.algo) · [C++](../algo-library/src/main/resources/cpp/ct782-symmetry.cpp) · [Python](../algo-library/src/main/resources/python/ct782-symmetry.py)

**CT 796 · 2 次**　[1494 · 并行课程 II](https://leetcode.cn/problems/parallel-courses-ii/)　·　困难　·　[题目与示例](QUESTIONS.md#796-并行课程-ii)

- **最优解**　枚举可选子集　[Java](../algo-library/src/main/resources/lessons/ct796-subsets.algo) · [C++](../algo-library/src/main/resources/cpp/ct796-subsets.cpp) · [Python](../algo-library/src/main/resources/python/ct796-subsets.py)
  - 已修课程集合决定下一学期能选的所有课程。按掩码从小到大更新最少学期数，每次只枚举符合先修关系和容量的子集。
- 满课优先广度搜索　[Java](../algo-library/src/main/resources/lessons/ct796-queue.algo) · [C++](../algo-library/src/main/resources/cpp/ct796-queue.cpp) · [Python](../algo-library/src/main/resources/python/ct796-queue.py)

**CT 819 · 2 次**　[847 · 访问所有节点的最短路径](https://leetcode.cn/problems/shortest-path-visiting-all-nodes/)　·　困难　·　[题目与示例](QUESTIONS.md#819-访问所有节点的最短路径)

- **最优解**　状态图多源广搜　[Java](../algo-library/src/main/resources/lessons/ct819-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/ct819-bfs.cpp) · [Python](../algo-library/src/main/resources/python/ct819-bfs.py)
  - 允许重访顶点时，当前位置与已访问集合共同决定未来的选择。对这些状态做多源广度搜索，首次覆盖全部顶点就得到最短路程。
- 最短距离与子集规划　[Java](../algo-library/src/main/resources/lessons/ct819-metric.algo) · [C++](../algo-library/src/main/resources/cpp/ct819-metric.cpp) · [Python](../algo-library/src/main/resources/python/ct819-metric.py)

**CT 926 · 1 次**　[1239 · 串联字符串的最大长度](https://leetcode.cn/problems/maximum-length-of-a-concatenated-string-with-unique-characters/)　·　中等　·　[题目与示例](QUESTIONS.md#926-串联字符串的最大长度)

- **最优解**　可行字符集合扩展　[Java](../algo-library/src/main/resources/lessons/ct926-mask.algo) · [C++](../algo-library/src/main/resources/cpp/ct926-mask.cpp) · [Python](../algo-library/src/main/resources/python/ct926-mask.py)
  - 小写字母只有二十六种。用整数表示已选字符集合，可以通过按位与快速排除冲突，再把不冲突的状态与新词合并。
- 逐词取舍与去重检查　[Java](../algo-library/src/main/resources/lessons/ct926-dfs.algo) · [C++](../algo-library/src/main/resources/cpp/ct926-dfs.cpp) · [Python](../algo-library/src/main/resources/python/ct926-dfs.py)

## 并发

[返回分类索引](#分类索引)

**CT 532 · 4 次**　[1195 · 交替打印字符串](https://leetcode.cn/problems/fizz-buzz-multithreaded/)　·　中等　·　[题目与示例](QUESTIONS.md#532-交替打印字符串)

- **最优解**　整除分类与信号量交接　[Java](../algo-library/src/main/resources/lessons/ct532-gates.algo) · [C++](../algo-library/src/main/resources/cpp/ct532-gates.cpp) · [Python](../algo-library/src/main/resources/python/ct532-gates.py)
  - 根据整除规则事先确定每个位置的负责线程，直接向下一位发放许可。固定四个线程可在线性时间内完成输出，无需唤醒所有等待者。
- 整除分类与条件变量　[Java](../algo-library/src/main/resources/lessons/ct532-turn.algo) · [C++](../algo-library/src/main/resources/cpp/ct532-turn.cpp) · [Python](../algo-library/src/main/resources/python/ct532-turn.py)

**CT 539 · 4 次**　[1115 · 交替打印FooBar](https://leetcode.cn/problems/print-foobar-alternately/)　·　中等　·　[题目与示例](QUESTIONS.md#539-交替打印foobar)

- **最优解**　奇偶交替与信号量交接　[Java](../algo-library/src/main/resources/lessons/ct539-gates.algo) · [C++](../algo-library/src/main/resources/cpp/ct539-gates.cpp) · [Python](../algo-library/src/main/resources/python/ct539-gates.py)
  - 两种输出严格轮换，两个信号量就能直接交接打印权。只有首个线程初始持有许可，每次打印后唤醒对方，无需检查全部等待者。
- 奇偶交替与条件变量　[Java](../algo-library/src/main/resources/lessons/ct539-turn.algo) · [C++](../algo-library/src/main/resources/cpp/ct539-turn.cpp) · [Python](../algo-library/src/main/resources/python/ct539-turn.py)

**CT 627 · 3 次**　[1114 · 按序打印](https://leetcode.cn/problems/print-in-order/)　·　简单　·　[题目与示例](QUESTIONS.md#627-按序打印)

- **最优解**　信号量逐次交接　[Java](../algo-library/src/main/resources/lessons/ct627-permit.algo) · [C++](../algo-library/src/main/resources/cpp/ct627-permit.cpp) · [Python](../algo-library/src/main/resources/python/ct627-permit.py)
  - 三个线程只需单向交接两次许可。信号量可以保留先到的许可，每个线程只等待自己的前驱，即使逆序启动也能按要求打印。
- 条件变量与轮次　[Java](../algo-library/src/main/resources/lessons/ct627-condition.algo) · [C++](../algo-library/src/main/resources/cpp/ct627-condition.cpp) · [Python](../algo-library/src/main/resources/python/ct627-condition.py)

**CT 722 · 2 次**　[1116 · 打印零与奇偶数](https://leetcode.cn/problems/print-zero-even-odd/)　·　中等　·　[题目与示例](QUESTIONS.md#722-打印零与奇偶数)

- **最优解**　信号量定向交接　[Java](../algo-library/src/main/resources/lessons/ct722-gates.algo) · [C++](../algo-library/src/main/resources/cpp/ct722-gates.cpp) · [Python](../algo-library/src/main/resources/python/ct722-gates.py)
  - 数字线程和零线程严格交替，三个信号量可以把执行许可准确交给下一位。每个输出只交接一次，不依赖三个工作线程的实际启动先后。
- 条件变量等待轮次　[Java](../algo-library/src/main/resources/lessons/ct722-round.algo) · [C++](../algo-library/src/main/resources/cpp/ct722-round.cpp) · [Python](../algo-library/src/main/resources/python/ct722-round.py)

**CT 741 · 2 次**　[1226 · 哲学家进餐](https://leetcode.cn/problems/the-dining-philosophers/)　·　中等　·　[题目与示例](QUESTIONS.md#741-哲学家进餐)

- **最优解**　按叉号加锁　[Java](../algo-library/src/main/resources/lessons/ct741-locks.algo) · [C++](../algo-library/src/main/resources/cpp/ct741-locks.cpp) · [Python](../algo-library/src/main/resources/python/ct741-locks.py)
  - 把五把叉子统一编号，每名哲学家都先锁较小编号再锁较大编号。固定加锁顺序排除了循环等待，同时允许互不相邻的人并行进餐。
- 条件变量成对分配　[Java](../algo-library/src/main/resources/lessons/ct741-monitor.algo) · [C++](../algo-library/src/main/resources/cpp/ct741-monitor.cpp) · [Python](../algo-library/src/main/resources/python/ct741-monitor.py)

**CT 903 · 1 次**　[1242 · 多线程网页爬虫](https://leetcode.cn/problems/web-crawler-multithreaded/)　·　中等　·　[题目与示例](QUESTIONS.md#903-多线程网页爬虫)

- **最优解**　按层并行扩展　[Java](../algo-library/src/main/resources/lessons/ct903-frontier.algo) · [C++](../algo-library/src/main/resources/cpp/ct903-frontier.cpp) · [Python](../algo-library/src/main/resources/python/ct903-frontier.py)
  - 每层开始时固定本轮页面，两个真实工作线程分别读取互不相交的来源集合。主线程等待所有结果后统一去重和推进，因而不依赖完成顺序。
- 首跳分组独立搜索　[Java](../algo-library/src/main/resources/lessons/ct903-branches.algo) · [C++](../algo-library/src/main/resources/cpp/ct903-branches.cpp) · [Python](../algo-library/src/main/resources/python/ct903-branches.py)

**CT 1012 · 1 次**　[1188 · 设计有限阻塞队列](https://leetcode.cn/problems/design-bounded-blocking-queue/)　·　中等　·　[题目与示例](QUESTIONS.md#1012-设计有限阻塞队列)

- **最优解**　条件变量与双端队列　[Java](../algo-library/src/main/resources/lessons/ct1012-condition.algo) · [C++](../algo-library/src/main/resources/cpp/ct1012-condition.cpp) · [Python](../algo-library/src/main/resources/python/ct1012-condition.py)
  - 队列是否可读写取决于锁保护下的当前长度。条件变量能在等待时释放互斥锁，被唤醒时重新检查条件，可直接解释空队列和满队列的阻塞。
- 双信号量与环形缓冲区　[Java](../algo-library/src/main/resources/lessons/ct1012-permits.algo) · [C++](../algo-library/src/main/resources/cpp/ct1012-permits.cpp) · [Python](../algo-library/src/main/resources/python/ct1012-permits.py)

## 数组与双指针

[返回分类索引](#分类索引)

**CT 1039 · 1 次**　[1685 · 有序数组中差绝对值之和](https://leetcode.cn/problems/sum-of-absolute-differences-in-a-sorted-array/)　·　中等　·　[题目与示例](QUESTIONS.md#1039-有序数组中差绝对值之和)

- **最优解**　左右两侧元素总和　[Java](../algo-library/src/main/resources/lessons/ct1039-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct1039-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct1039-prefix.py)
  - 数组已经有序，每个位置左侧的差可直接用当前值减去邻项，右侧相反。预先求总和再移动前缀，就能常数时间结算每个位置。
- 相邻取值差的增量　[Java](../algo-library/src/main/resources/lessons/ct1039-slope.algo) · [C++](../algo-library/src/main/resources/cpp/ct1039-slope.cpp) · [Python](../algo-library/src/main/resources/python/ct1039-slope.py)

**CT 1040 · 1 次**　[775 · 全局倒置与局部倒置](https://leetcode.cn/problems/global-and-local-inversions/)　·　中等　·　[题目与示例](QUESTIONS.md#1040-全局倒置与局部倒置)

- **最优解**　排查非相邻逆序　[Java](../algo-library/src/main/resources/lessons/ct1040-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct1040-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct1040-prefix.py)
  - 每个相邻逆序一定是全局逆序，两个计数相等恰好意味着不存在间隔至少二的逆序。扫描右端时保留所有足够远的左端最大值就能直接判断。
- 排列元素位移判定　[Java](../algo-library/src/main/resources/lessons/ct1040-place.algo) · [C++](../algo-library/src/main/resources/cpp/ct1040-place.cpp) · [Python](../algo-library/src/main/resources/python/ct1040-place.py)

**CT 1043 · 1 次**　[360 · 有序转化数组](https://leetcode.cn/problems/sort-transformed-array/)　·　中等　·　[题目与示例](QUESTIONS.md#1043-有序转化数组)

- **最优解**　比较端点定向填入　[Java](../algo-library/src/main/resources/lessons/ct1043-ends.algo) · [C++](../algo-library/src/main/resources/cpp/ct1043-ends.cpp) · [Python](../algo-library/src/main/resources/python/ct1043-ends.py)
  - 二次项系数非负时，区间最大函数值一定能在端点取得。系数为负时则是最小值。根据开口选择填入答案的方向即可线性完成排序。
- 逐项变换再排序　[Java](../algo-library/src/main/resources/lessons/ct1043-sort.algo) · [C++](../algo-library/src/main/resources/cpp/ct1043-sort.cpp) · [Python](../algo-library/src/main/resources/python/ct1043-sort.py)

**CT 1061 · 1 次**　[1480 · 一维数组的动态和](https://leetcode.cn/problems/running-sum-of-1d-array/)　·　简单　·　[题目与示例](QUESTIONS.md#1061-一维数组的动态和)

- **最优解**　顺序累加前缀　[Java](../algo-library/src/main/resources/lessons/ct1061-scan.algo) · [C++](../algo-library/src/main/resources/cpp/ct1061-scan.cpp) · [Python](../algo-library/src/main/resources/python/ct1061-scan.py)
  - 相邻前缀只相差一个元素，因此顺序读取时维护已经读过的总和，每加入一个元素就可以确定一项答案。
- 倍增合并相邻区间　[Java](../algo-library/src/main/resources/lessons/ct1061-doubling.algo) · [C++](../algo-library/src/main/resources/cpp/ct1061-doubling.cpp) · [Python](../algo-library/src/main/resources/python/ct1061-doubling.py)

**CT 1069 · 1 次**　[930 · 和相同的二元子数组](https://leetcode.cn/problems/binary-subarrays-with-sum/)　·　中等　·　[题目与示例](QUESTIONS.md#1069-和相同的二元子数组)

- **最优解**　前缀和出现次数　[Java](../algo-library/src/main/resources/lessons/ct1069-freq.algo) · [C++](../algo-library/src/main/resources/cpp/ct1069-freq.cpp) · [Python](../algo-library/src/main/resources/python/ct1069-freq.py)
  - 把区间和转成两个前缀和的差。读取每个新元素后查找比当前前缀少目标值的历史前缀出现次数，再把当前前缀登记进去。
- 两个上界窗口作差　[Java](../algo-library/src/main/resources/lessons/ct1069-window.algo) · [C++](../algo-library/src/main/resources/cpp/ct1069-window.cpp) · [Python](../algo-library/src/main/resources/python/ct1069-window.py)

**CT 1074 · 1 次**　[1524 · 和为奇数的子数组数目](https://leetcode.cn/problems/number-of-sub-arrays-with-odd-sum/)　·　中等　·　[题目与示例](QUESTIONS.md#1074-和为奇数的子数组数目)

- **最优解**　异奇偶前缀配对　[Java](../algo-library/src/main/resources/lessons/ct1074-parity.algo) · [C++](../algo-library/src/main/resources/cpp/ct1074-parity.cpp) · [Python](../algo-library/src/main/resources/python/ct1074-parity.py)
  - 子数组和为奇数等价于两端前缀和的奇偶性不同。把所有前缀连同空前缀按奇偶分成两组，两组数量相乘就是答案。
- 按结束位置递推奇偶个数　[Java](../algo-library/src/main/resources/lessons/ct1074-ends.algo) · [C++](../algo-library/src/main/resources/cpp/ct1074-ends.cpp) · [Python](../algo-library/src/main/resources/python/ct1074-ends.py)

**CT 1079 · 1 次**　[768 · 最多能完成排序的块 II](https://leetcode.cn/problems/max-chunks-to-make-sorted-ii/)　·　困难　·　[题目与示例](QUESTIONS.md#1079-最多能完成排序的块-ii)

- **最优解**　前缀最大值与后缀最小值　[Java](../algo-library/src/main/resources/lessons/ct1079-suffix.algo) · [C++](../algo-library/src/main/resources/cpp/ct1079-suffix.cpp) · [Python](../algo-library/src/main/resources/python/ct1079-suffix.py)
  - 任意切点能否保留只取决于左边最大值是否不大于右边最小值。预先建立后缀最小值，再扫描前缀，就能一次找出全部可同时使用的切点。
- 单调栈在线合并块　[Java](../algo-library/src/main/resources/lessons/ct1079-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct1079-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct1079-stack.py)

## 字典序

[返回分类索引](#分类索引)

**CT 16 · 307 次**　[46 · 全排列](https://leetcode.cn/problems/permutations/)　·　中等　·　[题目与示例](QUESTIONS.md#016-全排列)　·　[代码随想录](https://programmercarl.com/algo/backtracking/0046-permutations.html)

- **最优解**　字典序后继　[Java](../algo-library/src/main/resources/lessons/permute-next.algo) · [C++](../algo-library/src/main/resources/cpp/permute-next.cpp) · [Python](../algo-library/src/main/resources/python/permute-next.py)
  - 显式输出所有排列本来就要复制每个结果。初始排序后，原地求下一个排列不需要维护递归路径或访问表，且能依字典序查看。
- 原地交换与回溯　[Java](../algo-library/src/main/resources/lessons/permute.algo) · [C++](../algo-library/src/main/resources/cpp/permute.cpp) · [Python](../algo-library/src/main/resources/python/permute.py)
- 标记已选元素　[Java](../algo-library/src/main/resources/lessons/permute-used.algo) · [C++](../algo-library/src/main/resources/cpp/permute-used.cpp) · [Python](../algo-library/src/main/resources/python/permute-used.py)

**CT 49 · 137 次**　[31 · 下一个排列](https://leetcode.cn/problems/next-permutation/)　·　中等　·　[题目与示例](QUESTIONS.md#049-下一个排列)　·　[代码随想录](https://programmercarl.com/algo/other/0031-next-permutation.html)

- **最优解**　最右上升对、交换与反转　[Java](../algo-library/src/main/resources/lessons/next-permutation.algo) · [C++](../algo-library/src/main/resources/cpp/next-permutation.cpp) · [Python](../algo-library/src/main/resources/python/next-permutation.py)
  - 只改变最靠右且还能增大的位置，后缀原已非递增，反转即可变为最小顺序。整轮用线性时间和常数额外空间。
- 换入最小后继后排序后缀　[Java](../algo-library/src/main/resources/lessons/permutation-sort.algo) · [C++](../algo-library/src/main/resources/cpp/permutation-sort.cpp) · [Python](../algo-library/src/main/resources/python/permutation-sort.py)

**CT 110 · 58 次**　[47 · 全排列 II](https://leetcode.cn/problems/permutations-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#110-全排列-ii)　·　[代码随想录](https://programmercarl.com/algo/backtracking/0047-permutations-ii.html)

- **最优解**　排序后按层跳过重复数字　[Java](../algo-library/src/main/resources/lessons/permute-unique.algo) · [C++](../algo-library/src/main/resources/cpp/permute-unique.cpp) · [Python](../algo-library/src/main/resources/python/permute-unique.py)
  - 排序后从小到大枚举，使用相同副本时固定顺序，每个可行排列只生成一次。
- 反复求下一个排列　[Java](../algo-library/src/main/resources/lessons/permute-unique-next.algo) · [C++](../algo-library/src/main/resources/cpp/permute-unique-next.cpp) · [Python](../algo-library/src/main/resources/python/permute-unique-next.py)

**CT 242 · 20 次**　[556 · 下一个更大元素 III](https://leetcode.cn/problems/next-greater-element-iii/)　·　中等　·　[题目与示例](QUESTIONS.md#242-下一个更大元素-iii)

- **最优解**　定位转折点并反转后缀　[Java](../algo-library/src/main/resources/lessons/next-number-pivot.algo) · [C++](../algo-library/src/main/resources/cpp/next-number-pivot.cpp) · [Python](../algo-library/src/main/resources/python/next-number-pivot.py)
  - 从右向左找首个右邻位更大的位置。与右侧最靠后的更大数字交换，再把后缀反转成升序，得到刚好更大的排列。末尾最长的非递增段已经不能变大，所以必须修改其左边一位。
- 倒序频次表重建后缀　[Java](../algo-library/src/main/resources/lessons/next-number-freq.algo) · [C++](../algo-library/src/main/resources/cpp/next-number-freq.cpp) · [Python](../algo-library/src/main/resources/python/next-number-freq.py)

**CT 337 · 12 次**　[剑指 Offer 38 · LCR 157 · 字符串的排列](https://leetcode.cn/problems/zi-fu-chuan-de-pai-lie-lcof/)　·　中等　·　[题目与示例](QUESTIONS.md#337-字符串的排列)

- **最优解**　字典序后继依次生成　[Java](../algo-library/src/main/resources/lessons/letter-orders-next.algo) · [C++](../algo-library/src/main/resources/cpp/letter-orders-next.cpp) · [Python](../algo-library/src/main/resources/python/letter-orders-next.py)
  - 从升序排列出发。找到最后一个可增大的位置，与右侧最小的更大字符交换，再反转尾部得到最小后缀。每次都得到严格更大的最近排列，重复字母只影响大小比较，不会造成相同排列重复生成。
- 排序后同层去重回溯　[Java](../algo-library/src/main/resources/lessons/letter-orders-pruned.algo) · [C++](../algo-library/src/main/resources/cpp/letter-orders-pruned.cpp) · [Python](../algo-library/src/main/resources/python/letter-orders-pruned.py)

**CT 882 · 1 次**　[953 · 验证外星语词典](https://leetcode.cn/problems/verifying-an-alien-dictionary/)　·　简单　·　[题目与示例](QUESTIONS.md#882-验证外星语词典)

- **最优解**　对照排名比较相邻词　[Java](../algo-library/src/main/resources/lessons/ct882-rank.algo) · [C++](../algo-library/src/main/resources/cpp/ct882-rank.cpp) · [Python](../algo-library/src/main/resources/python/ct882-rank.py)
  - 用给定的外星字母顺序建立排名表，依次比较相邻单词的首个不同字符。每对相邻单词都不逆序，就可以确定整个列表有序。
- 重编码后排序核对　[Java](../algo-library/src/main/resources/lessons/ct882-translate.algo) · [C++](../algo-library/src/main/resources/cpp/ct882-translate.cpp) · [Python](../algo-library/src/main/resources/python/ct882-translate.py)

## Morris 遍历

[返回分类索引](#分类索引)

**CT 47 · 144 次**　[94 · 中序遍历](https://leetcode.cn/problems/binary-tree-inorder-traversal/)　·　简单　·　[题目与示例](QUESTIONS.md#047-中序遍历)　·　[代码随想录](https://programmercarl.com/hot100/0094.binary-tree-inorder-traversal.html)

榜单原名为“二叉树的中序遍历”。

- **最优解**　Morris 中序遍历　[Java](../algo-library/src/main/resources/lessons/inorder-morris.algo) · [C++](../algo-library/src/main/resources/cpp/inorder-morris.cpp) · [Python](../algo-library/src/main/resources/python/inorder-morris.py)
  - 暂时把中序前驱的空右指针连回祖先，第二次遇到时再恢复。线性访问且没有额外栈。只读树可选显式栈。
- 递归中序遍历　[Java](../algo-library/src/main/resources/lessons/inorder.algo) · [C++](../algo-library/src/main/resources/cpp/inorder.cpp) · [Python](../algo-library/src/main/resources/python/inorder.py)
- 显式栈中序　[Java](../algo-library/src/main/resources/lessons/inorder-stack.algo) · [C++](../algo-library/src/main/resources/cpp/inorder-stack.cpp) · [Python](../algo-library/src/main/resources/python/inorder-stack.py)

**CT 63 · 100 次**　[129 · 求根节点到叶节点数字之和](https://leetcode.cn/problems/sum-root-to-leaf-numbers/)　·　中等　·　原新增　·　[题目与示例](QUESTIONS.md#063-求根节点到叶节点数字之和)　·　[代码随想录](https://programmercarl.com/algo/other/0129-sum-root-to-leaf-numbers.html)

榜单原名为“求根到叶子节点数字之和”。

- **最优解**　Morris 遍历与十进制回退　[Java](../algo-library/src/main/resources/lessons/sum-root-numbers.algo) · [C++](../algo-library/src/main/resources/cpp/sum-root-numbers.cpp) · [Python](../algo-library/src/main/resources/python/sum-root-numbers.py)
  - 临时连接中序前驱，以回退的位数还原十进制前缀。允许暂借空指针并在结束时恢复时，可以线性访问且无需栈。
- 深搜传递十进制前缀　[Java](../algo-library/src/main/resources/lessons/roots-dfs.algo) · [C++](../algo-library/src/main/resources/cpp/roots-dfs.cpp) · [Python](../algo-library/src/main/resources/python/roots-dfs.py)
- 队列保存节点和前缀　[Java](../algo-library/src/main/resources/lessons/roots-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/roots-bfs.cpp) · [Python](../algo-library/src/main/resources/python/roots-bfs.py)

**CT 83 · 84 次**　[98 · 验证二叉搜索树](https://leetcode.cn/problems/validate-binary-search-tree/)　·　中等　·　[题目与示例](QUESTIONS.md#083-验证二叉搜索树)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/0098-validate-binary-search-tree.html)

- **最优解**　Morris 中序验证并复原　[Java](../algo-library/src/main/resources/lessons/bst-morris.algo) · [C++](../algo-library/src/main/resources/cpp/bst-morris.cpp) · [Python](../algo-library/src/main/resources/python/bst-morris.py)
  - 中序必须严格递增。允许临时连接前驱时，Morris 遍历只需常数额外空间。即使提前发现逆序也继续走完，以恢复所有指针。
- 传递严格上下界　[Java](../algo-library/src/main/resources/lessons/valid-bst.algo) · [C++](../algo-library/src/main/resources/cpp/valid-bst.cpp) · [Python](../algo-library/src/main/resources/python/valid-bst.py)
- 迭代中序判递增　[Java](../algo-library/src/main/resources/lessons/bst-stack.algo) · [C++](../algo-library/src/main/resources/cpp/bst-stack.cpp) · [Python](../algo-library/src/main/resources/python/bst-stack.py)

**CT 84 · 84 次**　[144 · 二叉树的前序遍历](https://leetcode.cn/problems/binary-tree-preorder-traversal/)　·　简单　·　[题目与示例](QUESTIONS.md#084-二叉树的前序遍历)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/iterative-binary-tree-traversal.html#%E5%89%8D%E5%BA%8F%E9%81%8D%E5%8E%86-%E8%BF%AD%E4%BB%A3%E6%B3%95)

- **最优解**　Morris 前序遍历　[Java](../algo-library/src/main/resources/lessons/preorder-morris.algo) · [C++](../algo-library/src/main/resources/cpp/preorder-morris.cpp) · [Python](../algo-library/src/main/resources/python/preorder-morris.py)
  - 第一次抵达节点就访问，用临时前驱连接替代返回栈。每条连接用完就恢复，时间线性、额外空间为常数。
- 递归前序遍历　[Java](../algo-library/src/main/resources/lessons/preorder.algo) · [C++](../algo-library/src/main/resources/cpp/preorder.cpp) · [Python](../algo-library/src/main/resources/python/preorder.py)
- 显式栈前序　[Java](../algo-library/src/main/resources/lessons/preorder-stack.algo) · [C++](../algo-library/src/main/resources/cpp/preorder-stack.cpp) · [Python](../algo-library/src/main/resources/python/preorder-stack.py)

**CT 325 · 12 次**　[99 · 恢复二叉搜索树](https://leetcode.cn/problems/recover-binary-search-tree/)　·　困难　·　[题目与示例](QUESTIONS.md#325-恢复二叉搜索树)

- **最优解**　临时线索寻找中序逆序点　[Java](../algo-library/src/main/resources/lessons/recover-bst-morris.algo) · [C++](../algo-library/src/main/resources/cpp/recover-bst-morris.cpp) · [Python](../algo-library/src/main/resources/python/recover-bst-morris.py)
  - 按中序访问节点，以临时线索代替调用栈。记下第一次下降的左端和最后一次下降的右端，所有线索恢复后交换这两个节点值。递增序列交换两项后，相邻交换只产生一次下降，非相邻交换产生两次下降。
- 显式栈中序找出错位节点　[Java](../algo-library/src/main/resources/lessons/recover-bst-stack.algo) · [C++](../algo-library/src/main/resources/cpp/recover-bst-stack.cpp) · [Python](../algo-library/src/main/resources/python/recover-bst-stack.py)

**CT 970 · 1 次**　[面试题 04.05 · 合法二叉搜索树](https://leetcode.cn/problems/legal-binary-search-tree-lcci/)　·　中等　·　[题目与示例](QUESTIONS.md#970-合法二叉搜索树)

- **最优解**　Morris 中序验证并复原　[Java](../algo-library/src/main/resources/lessons/ct970-bst-morris.algo) · [C++](../algo-library/src/main/resources/cpp/ct970-bst-morris.cpp) · [Python](../algo-library/src/main/resources/python/ct970-bst-morris.py)
  - 向每个子树传递它所允许的开区间，既检查当前根与孩子的大小，也检查祖先传下来的全部限制，单次遍历即可发现深层违规。
- 传递严格上下界　[Java](../algo-library/src/main/resources/lessons/ct970-valid-bst.algo) · [C++](../algo-library/src/main/resources/cpp/ct970-valid-bst.cpp) · [Python](../algo-library/src/main/resources/python/ct970-valid-bst.py)
- 迭代中序判递增　[Java](../algo-library/src/main/resources/lessons/ct970-bst-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct970-bst-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct970-bst-stack.py)

## 树状数组

[返回分类索引](#分类索引)

**CT 188 · 28 次**　[673 · 最长递增子序列的个数](https://leetcode.cn/problems/number-of-longest-increasing-subsequence/)　·　中等　·　[题目与示例](QUESTIONS.md#188-最长递增子序列的个数)　·　[代码随想录](https://programmercarl.com/algo/other/0673-number-of-longest-increasing-subsequence.html)

- **最优解**　离散化与双状态树状数组　[Java](../algo-library/src/main/resources/lessons/lis-count-bit.algo) · [C++](../algo-library/src/main/resources/cpp/lis-count-bit.cpp) · [Python](../algo-library/src/main/resources/python/lis-count-bit.py)
  - 对值离散化，按原顺序扫描。查询严格小于当前值的前缀，取其中的最大长度与对应方案数，再将延长后的状态更新到树状数组。每个节点存放值域内的最优长度与条数。
- 逐个结尾同时维护长度与条数　[Java](../algo-library/src/main/resources/lessons/lis-count-dp.algo) · [C++](../algo-library/src/main/resources/cpp/lis-count-dp.cpp) · [Python](../algo-library/src/main/resources/python/lis-count-dp.py)

**CT 310 · 13 次**　[60 · 第k个排列](https://leetcode.cn/problems/permutation-sequence/)　·　困难　·　[题目与示例](QUESTIONS.md#310-第k个排列)

- **最优解**　阶乘分块与树状数组选位　[Java](../algo-library/src/main/resources/lessons/permutation-rank-bit.algo) · [C++](../algo-library/src/main/resources/cpp/permutation-rank-bit.cpp) · [Python](../algo-library/src/main/resources/python/permutation-rank-bit.py)
  - 相同首位的排列构成连续等长区间。用零基序号除以区间大小求选第几个余下数字，再在树状数组里二进制提升找出该位并删除。树状数组维护每个未使用数字权重为一。
- 直接从有序候选表移除　[Java](../algo-library/src/main/resources/lessons/permutation-rank-list.algo) · [C++](../algo-library/src/main/resources/cpp/permutation-rank-list.cpp) · [Python](../algo-library/src/main/resources/python/permutation-rank-list.py)

**CT 333 · 12 次**　[315 · 计算右侧小于当前元素的个数](https://leetcode.cn/problems/count-of-smaller-numbers-after-self/)　·　困难　·　[题目与示例](QUESTIONS.md#333-计算右侧小于当前元素的个数)

- **最优解**　离散化与树状数组前缀计数　[Java](../algo-library/src/main/resources/lessons/smaller-bit.algo) · [C++](../algo-library/src/main/resources/cpp/smaller-bit.cpp) · [Python](../algo-library/src/main/resources/python/smaller-bit.py)
  - 将每个数映射到排序副本中的第一个位置。从右向左处理，查询比它小的所有位置的出现次数，再登记当前数。树状数组中只存已处理的右侧元素。
- 归并下标统计跨段逆序　[Java](../algo-library/src/main/resources/lessons/smaller-merge.algo) · [C++](../algo-library/src/main/resources/cpp/smaller-merge.cpp) · [Python](../algo-library/src/main/resources/python/smaller-merge.py)

**CT 700 · 2 次**　[327 · 区间和的个数](https://leetcode.cn/problems/count-of-range-sum/)　·　困难　·　[题目与示例](QUESTIONS.md#700-区间和的个数)

- **最优解**　离散前缀和与树状数组　[Java](../algo-library/src/main/resources/lessons/ct700-tree.algo) · [C++](../algo-library/src/main/resources/cpp/ct700-tree.cpp) · [Python](../algo-library/src/main/resources/python/ct700-tree.py)
  - 固定右端前缀后，符合条件的左端前缀正好落在一个闭区间内。将前缀和离散化，再用树状数组维护已出现的频次，可对每个右端进行两次前缀查询。
- 固定起点滚动累加区间和　[Java](../algo-library/src/main/resources/lessons/ct700-scan.algo) · [C++](../algo-library/src/main/resources/cpp/ct700-scan.cpp) · [Python](../algo-library/src/main/resources/python/ct700-scan.py)

**CT 785 · 2 次**　[1505 · 最多 K 次交换相邻数位后得到的最小整数](https://leetcode.cn/problems/minimum-possible-integer-after-at-most-k-adjacent-swaps-on-digits/)　·　困难　·　[题目与示例](QUESTIONS.md#785-最多-k-次交换相邻数位后得到的最小整数)

- **最优解**　数位队列与树状数组　[Java](../algo-library/src/main/resources/lessons/ct785-fenwick.algo) · [C++](../algo-library/src/main/resources/cpp/ct785-fenwick.cpp) · [Python](../algo-library/src/main/resources/python/ct785-fenwick.py)
  - 每一位都应先选择可移到前端的最小数字。用树状数组统计某个位置之前仍未取走的数位，就能快速计算它需要的相邻交换次数。
- 有限窗口冒泡　[Java](../algo-library/src/main/resources/lessons/ct785-bubble.algo) · [C++](../algo-library/src/main/resources/cpp/ct785-bubble.cpp) · [Python](../algo-library/src/main/resources/python/ct785-bubble.py)

**CT 1151 · 1 次**　[307 · 区域和检索 - 数组可修改](https://leetcode.cn/problems/range-sum-query-mutable/)　·　中等　·　[题目与示例](QUESTIONS.md#1151-区域和检索---数组可修改)

- **最优解**　树状数组前缀作差　[Java](../algo-library/src/main/resources/lessons/fenwick.algo) · [C++](../algo-library/src/main/resources/cpp/fenwick.cpp) · [Python](../algo-library/src/main/resources/python/fenwick.py)
  - 单点赋值可转化为相对旧值的增量，闭区间和可转为两次前缀之差。树状数组用线性空间同时支持两种对数时间操作，累计和采用宽整数。
- 线段树区间分治　[Java](../algo-library/src/main/resources/lessons/segment-tree.algo) · [C++](../algo-library/src/main/resources/cpp/segment-tree.cpp) · [Python](../algo-library/src/main/resources/python/segment-tree.py)

## 单调队列

[返回分类索引](#分类索引)

**CT 40 · 162 次**　[239 · 滑动窗口最大值](https://leetcode.cn/problems/sliding-window-maximum/)　·　困难　·　[题目与示例](QUESTIONS.md#040-滑动窗口最大值)　·　[代码随想录](https://programmercarl.com/algo/stack-queue/0239-sliding-window-maximum.html)

- **最优解**　单调双端队列　[Java](../algo-library/src/main/resources/lessons/window-max.algo) · [C++](../algo-library/src/main/resources/cpp/window-max.cpp) · [Python](../algo-library/src/main/resources/python/window-max.py)
  - 双端队列只保留仍有机会成为最大值的下标。每个下标入队一次、出队至多一次，时间线性，空间受窗口大小限制。
- 逐窗扫描　[Java](../algo-library/src/main/resources/lessons/window-slow.algo) · [C++](../algo-library/src/main/resources/cpp/window-slow.cpp) · [Python](../algo-library/src/main/resources/python/window-slow.py)
- 堆与惰性删除　[Java](../algo-library/src/main/resources/lessons/window-heap.algo) · [C++](../algo-library/src/main/resources/cpp/window-heap.cpp) · [Python](../algo-library/src/main/resources/python/window-heap.py)
- 分块前后缀最大值　[Java](../algo-library/src/main/resources/lessons/window-block.algo) · [C++](../algo-library/src/main/resources/cpp/window-block.cpp) · [Python](../algo-library/src/main/resources/python/window-block.py)

**CT 243 · 19 次**　[862 · 和至少为 K 的最短子数组](https://leetcode.cn/problems/shortest-subarray-with-sum-at-least-k/)　·　困难　·　[题目与示例](QUESTIONS.md#243-和至少为-k-的最短子数组)

- **最优解**　递增前缀和双端队列　[Java](../algo-library/src/main/resources/lessons/shortest-k-deque.algo) · [C++](../algo-library/src/main/resources/cpp/shortest-k-deque.cpp) · [Python](../algo-library/src/main/resources/python/shortest-k-deque.py)
  - 按右端点扫描。若与队首前缀的差达到目标，就结算长度并移除这个起点。若新前缀更小或相等，就淘汰队尾较差的旧起点。已经达标的队首再往右只会得到更长区间。
- 递增候选表与二分右边界　[Java](../algo-library/src/main/resources/lessons/shortest-k-prefix-search.algo) · [C++](../algo-library/src/main/resources/cpp/shortest-k-prefix-search.cpp) · [Python](../algo-library/src/main/resources/python/shortest-k-prefix-search.py)

**CT 406 · 8 次**　[剑指 Offer 59 - I · LCR 183 · 滑动窗口的最大值](https://leetcode.cn/problems/hua-dong-chuang-kou-de-zui-da-zhi-lcof/)　·　困难　·　[题目与示例](QUESTIONS.md#406-滑动窗口的最大值)

- **最优解**　单调双端队列　[Java](../algo-library/src/main/resources/lessons/ct406-window-max.algo) · [C++](../algo-library/src/main/resources/cpp/ct406-window-max.cpp) · [Python](../algo-library/src/main/resources/python/ct406-window-max.py)
  - 滑动窗口的最大值与滑动窗口最大值采用相同输入约定。双端队列只保留仍有机会成为最大值的下标。每个下标入队一次、出队至多一次，时间线性，空间受窗口大小限制。
- 逐窗扫描　[Java](../algo-library/src/main/resources/lessons/ct406-window-slow.algo) · [C++](../algo-library/src/main/resources/cpp/ct406-window-slow.cpp) · [Python](../algo-library/src/main/resources/python/ct406-window-slow.py)
- 堆与惰性删除　[Java](../algo-library/src/main/resources/lessons/ct406-window-heap.algo) · [C++](../algo-library/src/main/resources/cpp/ct406-window-heap.cpp) · [Python](../algo-library/src/main/resources/python/ct406-window-heap.py)
- 分块前后缀最大值　[Java](../algo-library/src/main/resources/lessons/ct406-window-block.algo) · [C++](../algo-library/src/main/resources/cpp/ct406-window-block.cpp) · [Python](../algo-library/src/main/resources/python/ct406-window-block.py)

**CT 429 · 7 次**　[1438 · 绝对差不超过限制的最长连续子数组](https://leetcode.cn/problems/longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit/)　·　中等　·　[题目与示例](QUESTIONS.md#429-绝对差不超过限制的最长连续子数组)

- **最优解**　双单调队列维护窗口极差　[Java](../algo-library/src/main/resources/lessons/limited-window-deques.algo) · [C++](../algo-library/src/main/resources/cpp/limited-window-deques.cpp) · [Python](../algo-library/src/main/resources/python/limited-window-deques.py)
  - 窗口中任意两数绝对差的最大值就是最大值减最小值。用一条递减队列和一条递增队列保存候选下标，不合法时不断移出左端，恢复合法后更新最大长度。较晚进入且更大的值可以替代较早的较小值成为最大值候选，最小值同理。
- 双堆与过期下标清理　[Java](../algo-library/src/main/resources/lessons/limited-window-heaps.algo) · [C++](../algo-library/src/main/resources/cpp/limited-window-heaps.cpp) · [Python](../algo-library/src/main/resources/python/limited-window-heaps.py)

**CT 497 · 5 次**　[剑指 Offer 59 - II · LCR 184 · 队列的最大值](https://leetcode.cn/problems/dui-lie-de-zui-da-zhi-lcof/)　·　中等　·　[题目与示例](QUESTIONS.md#497-队列的最大值)

- **最优解**　普通队列与递减候选队列　[Java](../algo-library/src/main/resources/lessons/queue-max-monotone.algo) · [C++](../algo-library/src/main/resources/cpp/queue-max-monotone.cpp) · [Python](../algo-library/src/main/resources/python/queue-max-monotone.py)
  - 普通队列保存入队顺序，另用双端队列保存可能成为最大值的候选。新值进来时去掉尾部比它小的所有候选。队首离开时，若它也是候选队首就同步移除。较晚入队且更大的数，比早先较小的数更晚离开，因此早先较小的数不可能再成为最大值。
- 两个附带最大值的栈　[Java](../algo-library/src/main/resources/lessons/queue-max-stacks.algo) · [C++](../algo-library/src/main/resources/cpp/queue-max-stacks.cpp) · [Python](../algo-library/src/main/resources/python/queue-max-stacks.py)

## 双向扫描

[返回分类索引](#分类索引)

**CT 44 · 151 次**　[32 · 最长有效括号](https://leetcode.cn/problems/longest-valid-parentheses/)　·　困难　·　[题目与示例](QUESTIONS.md#044-最长有效括号)　·　[代码随想录](https://programmercarl.com/hot100/0032.longest-valid-parentheses.html)

- **最优解**　双向计数扫描　[Java](../algo-library/src/main/resources/lessons/parens-scan.algo) · [C++](../algo-library/src/main/resources/cpp/parens-scan.cpp) · [Python](../algo-library/src/main/resources/python/parens-scan.py)
  - 从两个方向各做一次计数，可以分别处理右括号过多和左括号过多的情形。总时间线性，只用常数个计数器。
- 以右括号结尾的动态规划　[Java](../algo-library/src/main/resources/lessons/valid-parens-length.algo) · [C++](../algo-library/src/main/resources/cpp/valid-parens-length.cpp) · [Python](../algo-library/src/main/resources/python/valid-parens-length.py)
- 未匹配位置栈　[Java](../algo-library/src/main/resources/lessons/parens-stack.algo) · [C++](../algo-library/src/main/resources/cpp/parens-stack.cpp) · [Python](../algo-library/src/main/resources/python/parens-stack.py)

**CT 324 · 12 次**　[581 · 最短无序连续子数组](https://leetcode.cn/problems/shortest-unsorted-continuous-subarray/)　·　简单　·　[题目与示例](QUESTIONS.md#324-最短无序连续子数组)

- **最优解**　前缀最大值与后缀最小值　[Java](../algo-library/src/main/resources/lessons/unsorted-two-sweeps.algo) · [C++](../algo-library/src/main/resources/cpp/unsorted-two-sweeps.cpp) · [Python](../algo-library/src/main/resources/python/unsorted-two-sweeps.py)
  - 从左向右找最后一个小于此前最大值的位置作为右边界，再反向找最靠左且大于其后最小值的下标。每个逆序对的两个端点都必须落在重排区间内。
- 排序后比对差异区间　[Java](../algo-library/src/main/resources/lessons/unsorted-copy.algo) · [C++](../algo-library/src/main/resources/cpp/unsorted-copy.cpp) · [Python](../algo-library/src/main/resources/python/unsorted-copy.py)

**CT 327 · 12 次**　[845 · 数组中的最长山脉](https://leetcode.cn/problems/longest-mountain-in-array/)　·　中等　·　[题目与示例](QUESTIONS.md#327-数组中的最长山脉)

- **最优解**　滚动维护上坡下坡边数　[Java](../algo-library/src/main/resources/lessons/mountain-length-run.algo) · [C++](../algo-library/src/main/resources/cpp/mountain-length-run.cpp) · [Python](../algo-library/src/main/resources/python/mountain-length-run.py)
  - 保存当前连续上坡和随后下坡的边数。相等时重置，已经下坡又开始上升时从上一个谷底重新开始计数。每次下坡且此前存在上坡时，两侧边数加一就是以当前位置为末尾的最长山脉。
- 左右坡长表按峰顶合并　[Java](../algo-library/src/main/resources/lessons/mountain-length-sides.algo) · [C++](../algo-library/src/main/resources/cpp/mountain-length-sides.cpp) · [Python](../algo-library/src/main/resources/python/mountain-length-sides.py)

**CT 557 · 4 次**　[面试题 16.16 · 部分排序](https://leetcode.cn/problems/sub-sort-lcci/)　·　中等　·　[题目与示例](QUESTIONS.md#557-部分排序)

- **最优解**　两端扫描逆序对　[Java](../algo-library/src/main/resources/lessons/ct557-sweeps.algo) · [C++](../algo-library/src/main/resources/cpp/ct557-sweeps.cpp) · [Python](../algo-library/src/main/resources/python/ct557-sweeps.py)
  - 通过前缀最大值和后缀最小值定位所有逆序的最远端点，线性时间即可返回边界，无须创建排序副本。
- 排序副本定位差异　[Java](../algo-library/src/main/resources/lessons/ct557-copy.algo) · [C++](../algo-library/src/main/resources/cpp/ct557-copy.cpp) · [Python](../algo-library/src/main/resources/python/ct557-copy.py)

**CT 667 · 3 次**　[821 · 字符的最短距离](https://leetcode.cn/problems/shortest-distance-to-a-character/)　·　简单　·　[题目与示例](QUESTIONS.md#667-字符的最短距离)

- **最优解**　从两端分别传播距离　[Java](../algo-library/src/main/resources/lessons/ct667-scan.algo) · [C++](../algo-library/src/main/resources/cpp/ct667-scan.cpp) · [Python](../algo-library/src/main/resources/python/ct667-scan.py)
  - 位置到最近目标的距离只取决于左侧最近一次与右侧最近一次出现。用两个方向各扫描一次即可让每个位置比较这两个候选。
- 多源队列按距离扩展　[Java](../algo-library/src/main/resources/lessons/ct667-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/ct667-bfs.cpp) · [Python](../algo-library/src/main/resources/python/ct667-bfs.py)

## 归并排序

[返回分类索引](#分类索引)

**CT 46 · 149 次**　[148 · 排序链表](https://leetcode.cn/problems/sort-list/)　·　中等　·　[题目与示例](QUESTIONS.md#046-排序链表)　·　[代码随想录](https://programmercarl.com/hot100/0148.sort-list.html)

- **最优解**　自底向上链表归并　[Java](../algo-library/src/main/resources/lessons/sort-list.algo) · [C++](../algo-library/src/main/resources/cpp/sort-list.cpp) · [Python](../algo-library/src/main/resources/python/sort-list.py)
  - 自底向上归并让有序段每轮翻倍。整个过程只改动链表连接，可以同时实现 O(n log n) 时间和常数辅助空间。
- 快慢指针递归归并　[Java](../algo-library/src/main/resources/lessons/sort-list-rec.algo) · [C++](../algo-library/src/main/resources/cpp/sort-list-rec.cpp) · [Python](../algo-library/src/main/resources/python/sort-list-rec.py)
- 节点数组排序接回　[Java](../algo-library/src/main/resources/lessons/sort-list-array.algo) · [C++](../algo-library/src/main/resources/cpp/sort-list-array.cpp) · [Python](../algo-library/src/main/resources/python/sort-list-array.py)

**CT 118 · 54 次**　[剑指 Offer 51 · LCR 170 · 数组中的逆序对](https://leetcode.cn/problems/shu-zu-zhong-de-ni-xu-dui-lcof/)　·　困难　·　[题目与示例](QUESTIONS.md#118-数组中的逆序对)

- **最优解**　归并时批量统计　[Java](../algo-library/src/main/resources/lessons/inversions-merge.algo) · [C++](../algo-library/src/main/resources/cpp/inversions-merge.cpp) · [Python](../algo-library/src/main/resources/python/inversions-merge.py)
  - 先递归统计两个半区内部的逆序对，再在合并时统计跨区逆序对。右侧先出列时一次加上左侧所有未处理项。左右半段都已非递减。
- 离散化与树状数组　[Java](../algo-library/src/main/resources/lessons/inversions-bit.algo) · [C++](../algo-library/src/main/resources/cpp/inversions-bit.cpp) · [Python](../algo-library/src/main/resources/python/inversions-bit.py)

**CT 121 · 50 次**　[补充题5 · 关联练习 912 · 手撕归并排序](https://leetcode.cn/problems/sort-an-array/)　·　中等　·　[题目与示例](QUESTIONS.md#121-手撕归并排序)

- **最优解**　递归分治归并　[Java](../algo-library/src/main/resources/lessons/merge.algo) · [C++](../algo-library/src/main/resources/cpp/merge.cpp) · [Python](../algo-library/src/main/resources/python/merge.py)
  - 每层线性合并，只有对数层。相同元素先取左边可保持稳定，复用缓冲区只需线性辅助空间。
- 迭代倍增归并　[Java](../algo-library/src/main/resources/lessons/merge-bottom.algo) · [C++](../algo-library/src/main/resources/cpp/merge-bottom.cpp) · [Python](../algo-library/src/main/resources/python/merge-bottom.py)

**CT 373 · 10 次**　[补充题8 · 关联练习 315 · 计算数组的小和](https://leetcode.cn/problems/count-of-smaller-numbers-after-self/)　·　中等　·　[题目与示例](QUESTIONS.md#373-计算数组的小和)

- **最优解**　归并时批量统计跨段贡献　[Java](../algo-library/src/main/resources/lessons/small-sum-merge.algo) · [C++](../algo-library/src/main/resources/cpp/small-sum-merge.cpp) · [Python](../algo-library/src/main/resources/python/small-sum-merge.py)
  - 递归处理左右两半的小和。合并时一旦左边当前值严格更小，它就对右边所有还未取走的位置各贡献一次自身数值，乘以剩余数量后累加。每个符合条件的数对在第一次分到左右两边的那层被统计。
- 值域离散化与树状数组　[Java](../algo-library/src/main/resources/lessons/small-sum-fenwick.algo) · [C++](../algo-library/src/main/resources/cpp/small-sum-fenwick.cpp) · [Python](../algo-library/src/main/resources/python/small-sum-fenwick.py)
- 直接按定义枚举前驱　[Java](../algo-library/src/main/resources/lessons/small-sum-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/small-sum-pairs.cpp) · [Python](../algo-library/src/main/resources/python/small-sum-pairs.py)

**CT 1123 · 1 次**　[493 · 翻转对](https://leetcode.cn/problems/reverse-pairs/)　·　困难　·　[题目与示例](QUESTIONS.md#1123-翻转对)

- **最优解**　自底向上归并计数　[Java](../algo-library/src/main/resources/lessons/ct1123-merge.algo) · [C++](../algo-library/src/main/resources/cpp/ct1123-merge.cpp) · [Python](../algo-library/src/main/resources/python/ct1123-merge.py)
  - 利用归并过程的两侧已有序，固定左侧值时右侧满足两倍条件的数构成一个前缀。左值递增时前缀只会延长，所以每层只要线性扫描。
- 离散化与树状数组统计　[Java](../algo-library/src/main/resources/lessons/ct1123-tree.algo) · [C++](../algo-library/src/main/resources/cpp/ct1123-tree.cpp) · [Python](../algo-library/src/main/resources/python/ct1123-tree.py)

## 表达式求值

[返回分类索引](#分类索引)

**CT 96 · 70 次**　[227 · 基本计算器 II](https://leetcode.cn/problems/basic-calculator-ii/)　·　中等　·　原新增　·　[题目与示例](QUESTIONS.md#096-基本计算器-ii)

- **最优解**　单次扫描与延迟结算末项　[Java](../algo-library/src/main/resources/lessons/calculator-ii.algo) · [C++](../algo-library/src/main/resources/cpp/calculator-ii.cpp) · [Python](../algo-library/src/main/resources/python/calculator-ii.py)
  - 表达式只有两层优先级且不含括号。保留一个可继续乘除的活动项就足够，所有字符只向前读，额外空间为常数。
- 按优先级先算乘除　[Java](../algo-library/src/main/resources/lessons/calc-stack.algo) · [C++](../algo-library/src/main/resources/cpp/calc-stack.cpp) · [Python](../algo-library/src/main/resources/python/calc-stack.py)
- 递归下降解析　[Java](../algo-library/src/main/resources/lessons/calc-parser.algo) · [C++](../algo-library/src/main/resources/cpp/calc-parser.cpp) · [Python](../algo-library/src/main/resources/python/calc-parser.py)

**CT 328 · 12 次**　[772 · 基本计算器 III](https://leetcode.cn/problems/basic-calculator-iii/)　·　困难　·　[题目与示例](QUESTIONS.md#328-基本计算器-iii)

- **最优解**　双栈按优先级归约　[Java](../algo-library/src/main/resources/lessons/compound-expression-stack.algo) · [C++](../algo-library/src/main/resources/cpp/compound-expression-stack.cpp) · [Python](../algo-library/src/main/resources/python/compound-expression-stack.py)
  - 遇到整数就完整读入。新运算符到来前，先算完栈顶优先级不低于它的操作。括号把独立的计算范围隔开。低优先级的符号不影响已经确定的高优先级运算。
- 按括号层递归累计当前项　[Java](../algo-library/src/main/resources/lessons/compound-expression-recursive.algo) · [C++](../algo-library/src/main/resources/cpp/compound-expression-recursive.cpp) · [Python](../algo-library/src/main/resources/python/compound-expression-recursive.py)

**CT 538 · 4 次**　[面试题 16.26 · 计算器](https://leetcode.cn/problems/calculator-lcci/)　·　中等　·　[题目与示例](QUESTIONS.md#538-计算器)

- **最优解**　单次扫描与延迟结算末项　[Java](../algo-library/src/main/resources/lessons/ct538-calculator-ii.algo) · [C++](../algo-library/src/main/resources/cpp/ct538-calculator-ii.cpp) · [Python](../algo-library/src/main/resources/python/ct538-calculator-ii.py)
  - 本题没有括号，只需保留一个尚可继续乘除的带符号项。扫描一次即可同时满足运算优先级和向零截断，额外空间为常数。
- 按优先级先算乘除　[Java](../algo-library/src/main/resources/lessons/ct538-calc-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct538-calc-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct538-calc-stack.py)
- 递归下降解析　[Java](../algo-library/src/main/resources/lessons/ct538-calc-parser.algo) · [C++](../algo-library/src/main/resources/cpp/ct538-calc-parser.cpp) · [Python](../algo-library/src/main/resources/python/ct538-calc-parser.py)

**CT 597 · 3 次**　[1106 · 解析布尔表达式](https://leetcode.cn/problems/parsing-a-boolean-expression/)　·　困难　·　[题目与示例](QUESTIONS.md#597-解析布尔表达式)

- **最优解**　字符栈归约完整子式　[Java](../algo-library/src/main/resources/lessons/ct597-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct597-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct597-stack.py)
  - 遇到右括号时栈内已经存放该层所有子表达式的值，可以立即归约为一个布尔常量。一次扫描即可完成，也避开了深层嵌套的递归调用。
- 共享读取位置递归下降　[Java](../algo-library/src/main/resources/lessons/ct597-descent.algo) · [C++](../algo-library/src/main/resources/cpp/ct597-descent.cpp) · [Python](../algo-library/src/main/resources/python/ct597-descent.py)

**CT 713 · 2 次**　[736 · Lisp 语法解析](https://leetcode.cn/problems/parse-lisp-expression/)　·　困难　·　[题目与示例](QUESTIONS.md#713-lisp-语法解析)

- **最优解**　共享游标递归求值　[Java](../algo-library/src/main/resources/lessons/ct713-recursive.algo) · [C++](../algo-library/src/main/resources/cpp/ct713-recursive.cpp) · [Python](../algo-library/src/main/resources/python/ct713-recursive.py)
  - 前缀表达式先给出操作名，递归读取一个完整子式即可推进共享下标。进入 let 时复制可见变量，返回时外层环境自动恢复，顺序绑定和同名遮蔽都容易核对。
- 显式栈逐词归约　[Java](../algo-library/src/main/resources/lessons/ct713-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct713-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct713-stack.py)

## 递归

[返回分类索引](#分类索引)

**CT 299 · 14 次**　[面试题 08.06 · 汉诺塔问题](https://leetcode.cn/problems/hanota-lcci/)　·　简单　·　[题目与示例](QUESTIONS.md#299-汉诺塔问题)

- **最优解**　先移走上层再移动底盘　[Java](../algo-library/src/main/resources/lessons/hanoi-recursive.algo) · [C++](../algo-library/src/main/resources/cpp/hanoi-recursive.cpp) · [Python](../algo-library/src/main/resources/python/hanoi-recursive.py)
  - 把 n−1 个小盘通过目标柱暂移到辅助柱，露出最大盘。将最大盘移到目标柱，再把其余盘通过原柱移到目标柱。最大盘移动时，其上方所有盘都必须集中在剩下的一根柱上，之后还必须全部移到最大盘上。
- 轮流选柱对做唯一合法移动　[Java](../algo-library/src/main/resources/lessons/hanoi-iterative.algo) · [C++](../algo-library/src/main/resources/cpp/hanoi-iterative.cpp) · [Python](../algo-library/src/main/resources/python/hanoi-iterative.py)

**CT 492 · 5 次**　[面试题 08.05 · 递归乘法](https://leetcode.cn/problems/recursive-mulitply-lcci/)　·　中等　·　[题目与示例](QUESTIONS.md#492-递归乘法)

- **最优解**　递归折半复用部分积　[Java](../algo-library/src/main/resources/lessons/multiply-recursive-half.algo) · [C++](../algo-library/src/main/resources/cpp/multiply-recursive-half.cpp) · [Python](../algo-library/src/main/resources/python/multiply-recursive-half.py)
  - 将较小的数作为需要累加的份数。递归求一半份数的结果，只调用一次。返回时加倍，若原份数为奇数则再补一份被加数。把份数拆为两倍的整数半份再加最低位，利用分配律即可还原完整乘积。
- 递归累加置位贡献　[Java](../algo-library/src/main/resources/lessons/multiply-recursive-bits.algo) · [C++](../algo-library/src/main/resources/cpp/multiply-recursive-bits.cpp) · [Python](../algo-library/src/main/resources/python/multiply-recursive-bits.py)

**CT 698 · 2 次**　[95 · 不同的二叉搜索树 II](https://leetcode.cn/problems/unique-binary-search-trees-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#698-不同的二叉搜索树-ii)

- **最优解**　枚举根并组合子树　[Java](../algo-library/src/main/resources/lessons/ct698-split.algo) · [C++](../algo-library/src/main/resources/cpp/ct698-split.cpp) · [Python](../algo-library/src/main/resources/python/ct698-split.py)
  - 选定根后，比它小和大的键分别构成左右连续区间。递归求出两组候选再逐一组合，结构由根和两棵子树唯一确定，不会重复。
- 沿最右路径插入新最大键　[Java](../algo-library/src/main/resources/lessons/ct698-insert.algo) · [C++](../algo-library/src/main/resources/cpp/ct698-insert.cpp) · [Python](../algo-library/src/main/resources/python/ct698-insert.py)

**CT 983 · 1 次**　[536 · 从字符串生成二叉树](https://leetcode.cn/problems/construct-binary-tree-from-string/)　·　中等　·　[题目与示例](QUESTIONS.md#983-从字符串生成二叉树)

- **最优解**　共享游标递归解析　[Java](../algo-library/src/main/resources/lessons/ct983-recursive.algo) · [C++](../algo-library/src/main/resources/cpp/ct983-recursive.cpp) · [Python](../algo-library/src/main/resources/python/ct983-recursive.py)
  - 括号内仍是一棵完整子树，当前节点的第一个括号组对应左孩子，第二个对应右孩子。让各层共享解析位置，就能一次读完而无需反复寻找匹配括号。
- 栈记录父节点与孩子次序　[Java](../algo-library/src/main/resources/lessons/ct983-stack.algo) · [C++](../algo-library/src/main/resources/cpp/ct983-stack.cpp) · [Python](../algo-library/src/main/resources/python/ct983-stack.py)

**CT 1160 · 1 次**　[431 · 将 N 叉树编码为二叉树](https://leetcode.cn/problems/encode-n-ary-tree-to-binary-tree/)　·　困难　·　[题目与示例](QUESTIONS.md#1160-将-n-叉树编码为二叉树)

- **最优解**　递归构造左孩子右兄弟　[Java](../algo-library/src/main/resources/lessons/ct1160-recursive.algo) · [C++](../algo-library/src/main/resources/cpp/ct1160-recursive.cpp) · [Python](../algo-library/src/main/resources/python/ct1160-recursive.py)
  - 用二叉树左指针表示第一个孩子，右指针表示紧邻的下一个兄弟。递归对子树逐个编码并串接，解码沿右链恢复有序孩子列表，每个节点处理一次。
- 双队列逐层建立对应　[Java](../algo-library/src/main/resources/lessons/ct1160-levels.algo) · [C++](../algo-library/src/main/resources/cpp/ct1160-levels.cpp) · [Python](../algo-library/src/main/resources/python/ct1160-levels.py)

## 差分

[返回分类索引](#分类索引)

**CT 427 · 7 次**　[1109 · 航班预订统计](https://leetcode.cn/problems/corporate-flight-bookings/)　·　中等　·　[题目与示例](QUESTIONS.md#427-航班预订统计)

- **最优解**　差分记录区间增减　[Java](../algo-library/src/main/resources/lessons/flight-seat-diff.algo) · [C++](../algo-library/src/main/resources/cpp/flight-seat-diff.cpp) · [Python](../algo-library/src/main/resources/python/flight-seat-diff.py)
  - 将每段预订记为两个变化点。首个航班的零基位置增加座位数，最后一个航班之后的位置减去相同数量，再对变化量逐项累加。区间内部的前缀和包含起点的增加，却还没包含区间外的抵消量，因此恰好增加预订数。
- 逐订单逐航班累加　[Java](../algo-library/src/main/resources/lessons/flight-seat-loop.algo) · [C++](../algo-library/src/main/resources/cpp/flight-seat-loop.cpp) · [Python](../algo-library/src/main/resources/python/flight-seat-loop.py)

**CT 602 · 3 次**　[1094 · 拼车](https://leetcode.cn/problems/car-pooling/)　·　中等　·　[题目与示例](QUESTIONS.md#602-拼车)

- **最优解**　站点差分　[Java](../algo-library/src/main/resources/lessons/ct602-delta.algo) · [C++](../algo-library/src/main/resources/cpp/ct602-delta.cpp) · [Python](../algo-library/src/main/resources/python/ct602-delta.py)
  - 每趟车程在上下车位置分别记录人数增减，再沿线路求前缀和，恰好符合乘客可在同站交接的规则。
- 上车点核载　[Java](../algo-library/src/main/resources/lessons/ct602-boarding.algo) · [C++](../algo-library/src/main/resources/cpp/ct602-boarding.cpp) · [Python](../algo-library/src/main/resources/python/ct602-boarding.py)

**CT 859 · 1 次**　[1674 · 使数组互补的最少操作次数](https://leetcode.cn/problems/minimum-moves-to-make-array-complementary/)　·　中等　·　[题目与示例](QUESTIONS.md#859-使数组互补的最少操作次数)

- **最优解**　区间差分累加改动代价　[Java](../algo-library/src/main/resources/lessons/ct859-diff.algo) · [C++](../algo-library/src/main/resources/cpp/ct859-diff.cpp) · [Python](../algo-library/src/main/resources/python/ct859-diff.py)
  - 固定一对镜像元素，能靠改动至多一项达到的和构成连续区间，完全无需改动的和只有一个。利用差分叠加这些节省量，一次扫描即可求最少操作数。
- 枚举目标和与逐对定价　[Java](../algo-library/src/main/resources/lessons/ct859-enumerate.algo) · [C++](../algo-library/src/main/resources/cpp/ct859-enumerate.cpp) · [Python](../algo-library/src/main/resources/python/ct859-enumerate.py)

**CT 938 · 1 次**　[370 · 区间加法](https://leetcode.cn/problems/range-addition/)　·　中等　·　[题目与示例](QUESTIONS.md#938-区间加法)

- **最优解**　差分端点标记　[Java](../algo-library/src/main/resources/lessons/ct938-diff.algo) · [C++](../algo-library/src/main/resources/cpp/ct938-diff.cpp) · [Python](../algo-library/src/main/resources/python/ct938-diff.py)
  - 在闭区间的起点记录增量，在终点之后撤销增量，整个区间便只需要两个边界操作。最后一次前缀累加就能还原每个位置的值。
- 逐区间累加　[Java](../algo-library/src/main/resources/lessons/ct938-direct.algo) · [C++](../algo-library/src/main/resources/cpp/ct938-direct.cpp) · [Python](../algo-library/src/main/resources/python/ct938-direct.py)

**CT 1084 · 1 次**　[面试题 16.10 · 生存人数](https://leetcode.cn/problems/living-people-lcci/)　·　中等　·　[题目与示例](QUESTIONS.md#1084-生存人数)

- **最优解**　闭区间差分　[Java](../algo-library/src/main/resources/lessons/ct1084-delta.algo) · [C++](../algo-library/src/main/resources/cpp/ct1084-delta.cpp) · [Python](../algo-library/src/main/resources/python/ct1084-delta.py)
  - 每人对一个连续闭区间贡献一人，出生年加一，死亡后的第一年减一。年份范围固定，累加差分即可在线性时间锁定最早峰值。
- 排序后只检查出生年　[Java](../algo-library/src/main/resources/lessons/ct1084-events.algo) · [C++](../algo-library/src/main/resources/cpp/ct1084-events.cpp) · [Python](../algo-library/src/main/resources/python/ct1084-events.py)

## 哈希表与链表

[返回分类索引](#分类索引)

**CT 2 · 973 次**　[146 · LRU 缓存](https://leetcode.cn/problems/lru-cache/)　·　中等　·　[题目与示例](QUESTIONS.md#002-lru-缓存)　·　[代码随想录](https://programmercarl.com/hot100/0146.lru-cache.html)

榜单原名为“LRU缓存机制”。

- **最优解**　哈希索引与双向链表　[Java](../algo-library/src/main/resources/lessons/lru.algo) · [C++](../algo-library/src/main/resources/cpp/lru.cpp) · [Python](../algo-library/src/main/resources/python/lru.py)
  - 哈希表定位节点，双向链表把它移到最近使用端。两项操作的期望时间都为常数，淘汰时也无需扫描缓存。
- 时间戳扫描淘汰　[Java](../algo-library/src/main/resources/lessons/lru-time.algo) · [C++](../algo-library/src/main/resources/cpp/lru-time.cpp) · [Python](../algo-library/src/main/resources/python/lru-time.py)
- 有序访问记录　[Java](../algo-library/src/main/resources/lessons/lru-order.algo) · [C++](../algo-library/src/main/resources/cpp/lru-order.cpp) · [Python](../algo-library/src/main/resources/python/lru-order.py)

**CT 111 · 58 次**　[460 · LFU缓存](https://leetcode.cn/problems/lfu-cache/)　·　困难　·　[题目与示例](QUESTIONS.md#111-lfu缓存)

- **最优解**　频次桶与双向键链　[Java](../algo-library/src/main/resources/lessons/lfu-buckets.algo) · [C++](../algo-library/src/main/resources/cpp/lfu-buckets.cpp) · [Python](../algo-library/src/main/resources/python/lfu-buckets.py)
  - 用键标识链表节点，为每个频次登记首尾键。命中时拆下旧节点，接到下一频次的尾部。维护最低非空频次。每条链从头到尾按访问时间递增。
- 时间戳与逐项淘汰　[Java](../algo-library/src/main/resources/lessons/lfu-scan.algo) · [C++](../algo-library/src/main/resources/cpp/lfu-scan.cpp) · [Python](../algo-library/src/main/resources/python/lfu-scan.py)

**CT 322 · 12 次**　[面试题 16.25 · LRU缓存](https://leetcode.cn/problems/lru-cache-lcci/)　·　中等　·　[题目与示例](QUESTIONS.md#322-lru缓存)

- **最优解**　哈希索引与双向链表　[Java](../algo-library/src/main/resources/lessons/ct322-lru.algo) · [C++](../algo-library/src/main/resources/cpp/ct322-lru.cpp) · [Python](../algo-library/src/main/resources/python/ct322-lru.py)
  - 容量满时要在一次操作内同时找到最久未使用的键并删除。哈希表记键到节点的映射，双向链表从最近到最久排列，一次读取或更新只需要改动相邻链接。
- 时间戳扫描淘汰　[Java](../algo-library/src/main/resources/lessons/ct322-lru-time.algo) · [C++](../algo-library/src/main/resources/cpp/ct322-lru-time.cpp) · [Python](../algo-library/src/main/resources/python/ct322-lru-time.py)
- 有序访问记录　[Java](../algo-library/src/main/resources/lessons/ct322-lru-order.algo) · [C++](../algo-library/src/main/resources/cpp/ct322-lru-order.cpp) · [Python](../algo-library/src/main/resources/python/ct322-lru-order.py)

**CT 783 · 2 次**　[432 · 全 O(1) 的数据结构](https://leetcode.cn/problems/all-oone-data-structure/)　·　困难　·　[题目与示例](QUESTIONS.md#783-全-o1-的数据结构)

- **最优解**　频次链与桶内末项补位　[Java](../algo-library/src/main/resources/lessons/ct783-dense.algo) · [C++](../algo-library/src/main/resources/cpp/ct783-dense.cpp) · [Python](../algo-library/src/main/resources/python/ct783-dense.py)
  - 非空频次桶按大小连成双向链表，键只会移动到相邻频次。在桶内通过反向下标直接定位并用末项补位，查询时看链首尾即可。
- 双层链表直接摘接键　[Java](../algo-library/src/main/resources/lessons/ct783-linked.algo) · [C++](../algo-library/src/main/resources/cpp/ct783-linked.cpp) · [Python](../algo-library/src/main/resources/python/ct783-linked.py)

## 背包动态规划

[返回分类索引](#分类索引)

**CT 127 · 48 次**　[518 · 零钱兑换 II](https://leetcode.cn/problems/coin-change-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#127-零钱兑换-ii)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/0518-coin-change-ii.html)

- **最优解**　一维完全背包　[Java](../algo-library/src/main/resources/lessons/coin-count.algo) · [C++](../algo-library/src/main/resources/cpp/coin-count.cpp) · [Python](../algo-library/src/main/resources/python/coin-count.py)
  - 按面额为外层、金额为内层正序更新，允许重复取币且不会把同一组合按不同顺序计数，空间只需一行。
- 按面额分层计数　[Java](../algo-library/src/main/resources/lessons/coin-count-table.algo) · [C++](../algo-library/src/main/resources/cpp/coin-count-table.cpp) · [Python](../algo-library/src/main/resources/python/coin-count-table.py)

**CT 176 · 31 次**　[416 · 分割等和子集](https://leetcode.cn/problems/partition-equal-subset-sum/)　·　中等　·　[题目与示例](QUESTIONS.md#176-分割等和子集)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/0416-partition-equal-subset-sum.html)

- **最优解**　逆序一维可达表　[Java](../algo-library/src/main/resources/lessons/partition-equal.algo) · [C++](../algo-library/src/main/resources/cpp/partition-equal.cpp) · [Python](../algo-library/src/main/resources/python/partition-equal.py)
  - 把目标改写成选出总和的一半，容量从大到小更新可以保证每一项只用一次，空间仅与目标和有关。
- 逐项保留可达状态　[Java](../algo-library/src/main/resources/lessons/partition-equal-table.algo) · [C++](../algo-library/src/main/resources/cpp/partition-equal-table.cpp) · [Python](../algo-library/src/main/resources/python/partition-equal-table.py)

**CT 195 · 25 次**　[494 · 目标和](https://leetcode.cn/problems/target-sum/)　·　中等　·　[题目与示例](QUESTIONS.md#195-目标和)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/0494-target-sum.html)

- **最优解**　较小符号组的零一背包　[Java](../algo-library/src/main/resources/lessons/signed-sum-knapsack.algo) · [C++](../algo-library/src/main/resources/cpp/signed-sum-knapsack.cpp) · [Python](../algo-library/src/main/resources/python/signed-sum-knapsack.py)
  - 对称地把目标视作非负数。被标为负号的数总和应为 (总和−目标)/2，因此问题转成按下标选出指定和的子集计数。若正负两组和分别为 P、N，则 P+N 为总和，P−N 为目标。
- 按实际可达和做稀疏转移　[Java](../algo-library/src/main/resources/lessons/signed-sum-maps.algo) · [C++](../algo-library/src/main/resources/cpp/signed-sum-maps.cpp) · [Python](../algo-library/src/main/resources/python/signed-sum-maps.py)

**CT 410 · 7 次**　[1049 · 最后一块石头的重量 II](https://leetcode.cn/problems/last-stone-weight-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#410-最后一块石头的重量-ii)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/1049-last-stone-weight-ii.html)

- **最优解**　按位并行的零一背包　[Java](../algo-library/src/main/resources/lessons/stone-balance-bits.algo) · [C++](../algo-library/src/main/resources/cpp/stone-balance-bits.cpp) · [Python](../algo-library/src/main/resources/python/stone-balance-bits.py)
  - 把相撞理解为把石头分成总重尽量相近的两组。用一位表示某个子集重量是否能达到，每加入一块石头，把位集左移其重量并与原位集合并。分块存储可跨越单个整数的宽度。每次作差都等价于给原重量分配相反符号，最终重量不小于最小分组差。
- 一维容量倒序转移　[Java](../algo-library/src/main/resources/lessons/stone-balance-knapsack.algo) · [C++](../algo-library/src/main/resources/cpp/stone-balance-knapsack.cpp) · [Python](../algo-library/src/main/resources/python/stone-balance-knapsack.py)

## 二叉树

[返回分类索引](#分类索引)

**CT 132 · 47 次**　[114 · 二叉树展开为链表](https://leetcode.cn/problems/flatten-binary-tree-to-linked-list/)　·　中等　·　[题目与示例](QUESTIONS.md#132-二叉树展开为链表)　·　[代码随想录](https://programmercarl.com/hot100/0114.flatten-binary-tree-to-linked-list.html)

- **最优解**　寻找前驱并原地接链　[Java](../algo-library/src/main/resources/lessons/flatten.algo) · [C++](../algo-library/src/main/resources/cpp/flatten.cpp) · [Python](../algo-library/src/main/resources/python/flatten.py)
  - 把右子树移到左子树的右边界即可保持前序。每段右边界只扫描一次，额外空间为常数。
- 显式栈按前序串接　[Java](../algo-library/src/main/resources/lessons/flatten-preorder.algo) · [C++](../algo-library/src/main/resources/cpp/flatten-preorder.cpp) · [Python](../algo-library/src/main/resources/python/flatten-preorder.py)

**CT 168 · 34 次**　[106 · 从中序与后序遍历序列构造二叉树](https://leetcode.cn/problems/construct-binary-tree-from-inorder-and-postorder-traversal/)　·　中等　·　[题目与示例](QUESTIONS.md#168-从中序与后序遍历序列构造二叉树)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/0106-construct-binary-tree-from-inorder-and-postorder-traversal.html)

- **最优解**　倒序中序与显式栈　[Java](../algo-library/src/main/resources/lessons/tree-in-post-stack.algo) · [C++](../algo-library/src/main/resources/cpp/tree-in-post-stack.cpp) · [Python](../algo-library/src/main/resources/python/tree-in-post-stack.py)
  - 倒序后序的顺序是根、右、左。用栈保留尚未处理左边的节点，栈顶等于倒序中序的当前值时就回退到最近一个待接左孩子的位置。从右往左读取中序时，先经过右子树，再经过父节点。
- 中序索引分治建树　[Java](../algo-library/src/main/resources/lessons/tree-in-post-split.algo) · [C++](../algo-library/src/main/resources/cpp/tree-in-post-split.cpp) · [Python](../algo-library/src/main/resources/python/tree-in-post-split.py)

**CT 342 · 11 次**　[117 · 填充每个节点的下一个右侧节点指针 II](https://leetcode.cn/problems/populating-next-right-pointers-in-each-node-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#342-填充每个节点的下一个右侧节点指针-ii)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/0102-binary-tree-level-order-traversal.html#_117-%E5%A1%AB%E5%85%85%E6%AF%8F%E4%B8%AA%E8%8A%82%E7%82%B9%E7%9A%84%E4%B8%8B%E4%B8%80%E4%B8%AA%E5%8F%B3%E4%BE%A7%E8%8A%82%E7%82%B9%E6%8C%87%E9%92%88ii)

- **最优解**　沿已连接层构建下一层　[Java](../algo-library/src/main/resources/lessons/connect-level-tail.algo) · [C++](../algo-library/src/main/resources/cpp/connect-level-tail.cpp) · [Python](../algo-library/src/main/resources/python/connect-level-tail.py)
  - 沿本层已经建好的 next 链，从左到右读取每个父节点。遇到非空孩子，接到下一层的尾端。走完后改从下一层的首节点开始。本层按从左到右排列，依次访问每个节点的左孩子和右孩子就能得到下一层的正确顺序。
- 固定层宽的广度遍历　[Java](../algo-library/src/main/resources/lessons/connect-level-queue.algo) · [C++](../algo-library/src/main/resources/cpp/connect-level-queue.cpp) · [Python](../algo-library/src/main/resources/python/connect-level-queue.py)

**CT 544 · 4 次**　[116 · 填充每个节点的下一个右侧节点指针](https://leetcode.cn/problems/populating-next-right-pointers-in-each-node/)　·　中等　·　[题目与示例](QUESTIONS.md#544-填充每个节点的下一个右侧节点指针)　·　[代码随想录](https://programmercarl.com/algo/other/0116-populating-next-right-pointers-in-each-node.html)

- **最优解**　沿已连接层构建下一层　[Java](../algo-library/src/main/resources/lessons/ct544-connect-level-tail.algo) · [C++](../algo-library/src/main/resources/cpp/ct544-connect-level-tail.cpp) · [Python](../algo-library/src/main/resources/python/ct544-connect-level-tail.py)
  - 所有非叶节点都有两个孩子，沿本层现有连接把孩子依次串到下一层，跨过不同父节点也不需要额外队列。
- 固定层宽的广度遍历　[Java](../algo-library/src/main/resources/lessons/ct544-connect-level-queue.algo) · [C++](../algo-library/src/main/resources/cpp/ct544-connect-level-queue.cpp) · [Python](../algo-library/src/main/resources/python/ct544-connect-level-queue.py)

## 快速幂

[返回分类索引](#分类索引)

**CT 142 · 43 次**　[50 · Pow(x, n)](https://leetcode.cn/problems/powx-n/)　·　中等　·　[题目与示例](QUESTIONS.md#142-powx-n)

- **最优解**　迭代二进制快速幂　[Java](../algo-library/src/main/resources/lessons/pow-binary.algo) · [C++](../algo-library/src/main/resources/cpp/pow-binary.cpp) · [Python](../algo-library/src/main/resources/python/pow-binary.py)
  - 将指数拆成二进制。当前最低位是 1 时把对应的幂乘进答案，随后将底数平方并把指数折半。已累积的答案乘以当前底数的剩余次幂始终等于原目标。
- 递归折半后回乘　[Java](../algo-library/src/main/resources/lessons/pow-recursive.algo) · [C++](../algo-library/src/main/resources/cpp/pow-recursive.cpp) · [Python](../algo-library/src/main/resources/python/pow-recursive.py)

**CT 157 · 37 次**　[剑指 Offer 10- I · LCR 126 · 斐波那契数列](https://leetcode.cn/problems/fei-bo-na-qi-shu-lie-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#157-斐波那契数列)

- **最优解**　斐波那契快速倍增　[Java](../algo-library/src/main/resources/lessons/fib-mod-doubling.algo) · [C++](../algo-library/src/main/resources/cpp/fib-mod-doubling.cpp) · [Python](../algo-library/src/main/resources/python/fib-mod-doubling.py)
  - 第 n 项直接对应 F(n)。从高位到低位读取目标下标，用相邻两项直接算出下标翻倍后的相邻两项。若 a=F(k)、b=F(k+1)，由斐波那契加法公式可得 F(2k)=a(2b−a)，F(2k+1)=a²+b²。
- 相邻两项滚动递推　[Java](../algo-library/src/main/resources/lessons/fib-mod-rolling.algo) · [C++](../algo-library/src/main/resources/cpp/fib-mod-rolling.cpp) · [Python](../algo-library/src/main/resources/python/fib-mod-rolling.py)

**CT 159 · 37 次**　[剑指 Offer 10- II · LCR 127 · 青蛙跳台阶问题](https://leetcode.cn/problems/qing-wa-tiao-tai-jie-wen-ti-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#159-青蛙跳台阶问题)

- **最优解**　斐波那契快速倍增　[Java](../algo-library/src/main/resources/lessons/frog-mod-doubling.algo) · [C++](../algo-library/src/main/resources/cpp/frog-mod-doubling.cpp) · [Python](../algo-library/src/main/resources/python/frog-mod-doubling.py)
  - 按最后一步跳一级还是两级分类，方案数是 F(n+1)，其中不跳也算到达第零级的一种方案。从高位到低位读取目标下标，用相邻两项直接算出下标翻倍后的相邻两项。若 a=F(k)、b=F(k+1)，由斐波那契加法公式可得 F(2k)=a(2b−a)，F(2k+1)=a²+b²。
- 相邻两项滚动递推　[Java](../algo-library/src/main/resources/lessons/frog-mod-rolling.algo) · [C++](../algo-library/src/main/resources/cpp/frog-mod-rolling.cpp) · [Python](../algo-library/src/main/resources/python/frog-mod-rolling.py)

**CT 226 · 21 次**　[509 · 斐波那契数](https://leetcode.cn/problems/fibonacci-number/)　·　简单　·　[题目与示例](QUESTIONS.md#226-斐波那契数)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/0509-fibonacci-number.html)

- **最优解**　按下标二进制倍增　[Java](../algo-library/src/main/resources/lessons/fib-doubling.algo) · [C++](../algo-library/src/main/resources/cpp/fib-doubling.cpp) · [Python](../algo-library/src/main/resources/python/fib-doubling.py)
  - 若已知相邻两项 a 和 b，偶数下标项为 a(2b−a)，紧随其后的一项为 a²+b²。每读一位就将已有下标加倍并加上这一位。读完任意前缀时，a 与 b 始终代表该前缀对应的斐波那契数和它的后一项，初值对应下标零。
- 记忆化递归　[Java](../algo-library/src/main/resources/lessons/fibonacci.algo) · [C++](../algo-library/src/main/resources/cpp/fibonacci.cpp) · [Python](../algo-library/src/main/resources/python/fibonacci.py)
- 两个滚动变量　[Java](../algo-library/src/main/resources/lessons/fib-iter.algo) · [C++](../algo-library/src/main/resources/cpp/fib-iter.cpp) · [Python](../algo-library/src/main/resources/python/fib-iter.py)

## 计数排序

[返回分类索引](#分类索引)

**CT 456 · 5 次**　[274 · H 指数](https://leetcode.cn/problems/h-index/)　·　中等　·　[题目与示例](QUESTIONS.md#456-h-指数)

- **最优解**　桶计数与后缀累计　[Java](../algo-library/src/main/resources/lessons/h-index-counts.algo) · [C++](../algo-library/src/main/resources/cpp/h-index-counts.cpp) · [Python](../algo-library/src/main/resources/python/h-index-counts.py)
  - 将超过总篇数的引用次数都放入最后一个桶，然后从最大可能的 h 开始向下累计论文数量。第一次满足累计数不小于 h 时就返回 h。候选 h 不会大于论文数，所有较大引用次数对每个合法 h 都同样满足门槛。
- 排序后从高引用端扫描　[Java](../algo-library/src/main/resources/lessons/h-index-sorted.algo) · [C++](../algo-library/src/main/resources/cpp/h-index-sorted.cpp) · [Python](../algo-library/src/main/resources/python/h-index-sorted.py)

**CT 543 · 4 次**　[791 · 自定义字符串排序](https://leetcode.cn/problems/custom-sort-string/)　·　中等　·　[题目与示例](QUESTIONS.md#543-自定义字符串排序)

- **最优解**　按顺序依次清空频次桶　[Java](../algo-library/src/main/resources/lessons/ct543-buckets.algo) · [C++](../algo-library/src/main/resources/cpp/ct543-buckets.cpp) · [Python](../algo-library/src/main/resources/python/ct543-buckets.py)
  - 字母表固定为 26 个小写字母，可先统计每种字母的次数，再按给定顺序依次写出。只需线性时间和常数个频次槽，不必逐个比较字符。
- 优先级表与插入排序　[Java](../algo-library/src/main/resources/lessons/ct543-insert.algo) · [C++](../algo-library/src/main/resources/cpp/ct543-insert.cpp) · [Python](../algo-library/src/main/resources/python/ct543-insert.py)

**CT 733 · 2 次**　[1365 · 有多少小于当前数字的数字](https://leetcode.cn/problems/how-many-numbers-are-smaller-than-the-current-number/)　·　简单　·　[题目与示例](QUESTIONS.md#733-有多少小于当前数字的数字)　·　[代码随想录](https://programmercarl.com/algo/other/1365-how-many-numbers-are-smaller-than-the-current-number.html)

- **最优解**　累计较小数值的频数　[Java](../algo-library/src/main/resources/lessons/ct733-count.algo) · [C++](../algo-library/src/main/resources/cpp/ct733-count.cpp) · [Python](../algo-library/src/main/resources/python/ct733-count.py)
  - 数组值域只有零至一百，可以先按值统计频数，再把频数变为严格小于该值的累计数量。最后沿原序列查表，重复值自然得到相同答案。
- 排序副本定位第一次出现　[Java](../algo-library/src/main/resources/lessons/ct733-order.algo) · [C++](../algo-library/src/main/resources/cpp/ct733-order.cpp) · [Python](../algo-library/src/main/resources/python/ct733-order.py)

**CT 1000 · 1 次**　[1122 · 数组的相对排序](https://leetcode.cn/problems/relative-sort-array/)　·　简单　·　[题目与示例](QUESTIONS.md#1000-数组的相对排序)

- **最优解**　频次分组按序写回　[Java](../algo-library/src/main/resources/lessons/ct1000-count.algo) · [C++](../algo-library/src/main/resources/cpp/ct1000-count.cpp) · [Python](../algo-library/src/main/resources/python/ct1000-count.py)
  - 相同数值可以按频次成组写回。先根据第二行的指定次序输出并删除对应组，再按数值升序输出剩余组，不需要对每个副本重复比较。
- 建立自定义排序键　[Java](../algo-library/src/main/resources/lessons/ct1000-rank.algo) · [C++](../algo-library/src/main/resources/cpp/ct1000-rank.cpp) · [Python](../algo-library/src/main/resources/python/ct1000-rank.py)

## 最小生成树

[返回分类索引](#分类索引)

**CT 720 · 2 次**　[1135 · 最低成本联通所有城市](https://leetcode.cn/problems/connecting-cities-with-minimum-cost/)　·　中等　·　[题目与示例](QUESTIONS.md#720-最低成本联通所有城市)

- **最优解**　排序选边与并查集　[Java](../algo-library/src/main/resources/lessons/ct720-kruskal.algo) · [C++](../algo-library/src/main/resources/cpp/ct720-kruskal.cpp) · [Python](../algo-library/src/main/resources/python/ct720-kruskal.py)
  - 把道路按费用从低到高排列，借助并查集只选择连接不同连通块的边。每次合并都会减少一个连通块，可以从剩余块数判断能否全部连通。
- 最低费用逐城扩张　[Java](../algo-library/src/main/resources/lessons/ct720-prim.algo) · [C++](../algo-library/src/main/resources/cpp/ct720-prim.cpp) · [Python](../algo-library/src/main/resources/python/ct720-prim.py)

**CT 944 · 1 次**　[1489 · 找到最小生成树里的关键边和伪关键边](https://leetcode.cn/problems/find-critical-and-pseudo-critical-edges-in-minimum-spanning-tree/)　·　困难　·　[题目与示例](QUESTIONS.md#944-找到最小生成树里的关键边和伪关键边)

- **最优解**　禁用与强制选边　[Java](../algo-library/src/main/resources/lessons/ct944-kruskal.algo) · [C++](../algo-library/src/main/resources/cpp/ct944-kruskal.cpp) · [Python](../algo-library/src/main/resources/python/ct944-kruskal.py)
  - 先计算最小生成树的基准权重，再分别禁用和强制使用每条边。禁用导致变贵或不连通说明它必选，非必选边若能被强制加入而不增加权重，就属于伪关键边。
- 枚举最优树取交并集　[Java](../algo-library/src/main/resources/lessons/ct944-trees.algo) · [C++](../algo-library/src/main/resources/cpp/ct944-trees.cpp) · [Python](../algo-library/src/main/resources/python/ct944-trees.py)

**CT 1026 · 1 次**　[1584 · 连接所有点的最小费用](https://leetcode.cn/problems/min-cost-to-connect-all-points/)　·　中等　·　[题目与示例](QUESTIONS.md#1026-连接所有点的最小费用)

- **最优解**　稠密图普里姆算法　[Java](../algo-library/src/main/resources/lessons/ct1026-prim.algo) · [C++](../algo-library/src/main/resources/cpp/ct1026-prim.cpp) · [Python](../algo-library/src/main/resources/python/ct1026-prim.py)
  - 任意两点间都可以直接连线，显式记录全部边需要平方空间。只维护每个未选点到当前树的最低接入费用，就能按割的最轻边逐步扩大连通区域。
- 边排序与分量合并　[Java](../algo-library/src/main/resources/lessons/ct1026-kruskal.algo) · [C++](../algo-library/src/main/resources/cpp/ct1026-kruskal.cpp) · [Python](../algo-library/src/main/resources/python/ct1026-kruskal.py)

**CT 1131 · 1 次**　[1168 · 水资源分配优化](https://leetcode.cn/problems/optimize-water-distribution-in-a-village/)　·　困难　·　[题目与示例](QUESTIONS.md#1131-水资源分配优化)

- **最优解**　虚拟源边与并查集　[Java](../algo-library/src/main/resources/lessons/ct1131-kruskal.algo) · [C++](../algo-library/src/main/resources/cpp/ct1131-kruskal.cpp) · [Python](../algo-library/src/main/resources/python/ct1131-kruskal.py)
  - 把每户打井费用视为连接到同一个虚拟水源的边权。这样直接打井和接入管道可以一起排序，在同一张图上求最小生成树。
- 从打井费用逐户接入　[Java](../algo-library/src/main/resources/lessons/ct1131-prim.algo) · [C++](../algo-library/src/main/resources/cpp/ct1131-prim.cpp) · [Python](../algo-library/src/main/resources/python/ct1131-prim.py)

## 设计

[返回分类索引](#分类索引)

**CT 894 · 1 次**　[535 · TinyURL 的加密与解密](https://leetcode.cn/problems/encode-and-decode-tinyurl/)　·　中等　·　[题目与示例](QUESTIONS.md#894-tinyurl-的加密与解密)

- **最优解**　顺序编号与数组反查　[Java](../algo-library/src/main/resources/lessons/ct894-index.algo) · [C++](../algo-library/src/main/resources/cpp/ct894-index.cpp) · [Python](../algo-library/src/main/resources/python/ct894-index.py)
  - 用数组下标作为短码，再按下标反查原网址，能直观看到每条短链接为什么只对应一个原地址。短码只在同一份记录中有意义。
- 散列编号与线性探测　[Java](../algo-library/src/main/resources/lessons/ct894-probe.algo) · [C++](../algo-library/src/main/resources/cpp/ct894-probe.cpp) · [Python](../algo-library/src/main/resources/python/ct894-probe.py)

**CT 925 · 1 次**　[1472 · 设计浏览器历史记录](https://leetcode.cn/problems/design-browser-history/)　·　中等　·　[题目与示例](QUESTIONS.md#925-设计浏览器历史记录)

- **最优解**　有效长度与游标　[Java](../algo-library/src/main/resources/lessons/ct925-cursor.algo) · [C++](../algo-library/src/main/resources/cpp/ct925-cursor.cpp) · [Python](../algo-library/src/main/resources/python/ct925-cursor.py)
  - 用游标表示当前页面，用有效长度表示仍然能前进到的最远位置。后退后访问新页只需覆盖下一项并重设长度，前进与后退都能直接定位。
- 前后两栈　[Java](../algo-library/src/main/resources/lessons/ct925-stacks.algo) · [C++](../algo-library/src/main/resources/cpp/ct925-stacks.cpp) · [Python](../algo-library/src/main/resources/python/ct925-stacks.py)

**CT 928 · 1 次**　[1396 · 设计地铁系统](https://leetcode.cn/problems/design-underground-system/)　·　中等　·　[题目与示例](QUESTIONS.md#928-设计地铁系统)

- **最优解**　出站时按路线汇总　[Java](../algo-library/src/main/resources/lessons/ct928-totals.algo) · [C++](../algo-library/src/main/resources/cpp/ct928-totals.cpp) · [Python](../algo-library/src/main/resources/python/ct928-totals.py)
  - 进站只需记住每位旅客当前的起点和时刻，出站时就能把这一趟计入对应方向的总时间和次数。之后任何一次查询都能直接求平均。
- 保留行程按需查询　[Java](../algo-library/src/main/resources/lessons/ct928-history.algo) · [C++](../algo-library/src/main/resources/cpp/ct928-history.cpp) · [Python](../algo-library/src/main/resources/python/ct928-history.py)

**CT 1145 · 1 次**　[588 · 设计内存文件系统](https://leetcode.cn/problems/design-in-memory-file-system/)　·　困难　·　[题目与示例](QUESTIONS.md#1145-设计内存文件系统)

- **最优解**　维护每个目录的直属名称　[Java](../algo-library/src/main/resources/lessons/ct1145-index.algo) · [C++](../algo-library/src/main/resources/cpp/ct1145-index.cpp) · [Python](../algo-library/src/main/resources/python/ct1145-index.py)
  - 为每个目录单独保存直属名称，新增路径时同步更新父目录。列目录只查看该目录的孩子，避免扫描整份路径表。
- 完整路径表逐项筛选　[Java](../algo-library/src/main/resources/lessons/ct1145-flat.algo) · [C++](../algo-library/src/main/resources/cpp/ct1145-flat.cpp) · [Python](../algo-library/src/main/resources/python/ct1145-flat.py)

## 选择算法

[返回分类索引](#分类索引)

**CT 4 · 610 次**　[215 · 数组中的第 K 个最大元素](https://leetcode.cn/problems/kth-largest-element-in-an-array/)　·　中等　·　[题目与示例](QUESTIONS.md#004-数组中的第-k-个最大元素)　·　[代码随想录](https://programmercarl.com/hot100/0215.kth-largest-element-in-an-array.html)

- **最优解**　中位数的中位数（BFPRT）　[Java](../algo-library/src/main/resources/lessons/kth-largest-bfprt.algo) · [C++](../algo-library/src/main/resources/cpp/kth-largest-bfprt.cpp) · [Python](../algo-library/src/main/resources/python/kth-largest-bfprt.py)
  - 对最坏情况也要求线性时间时，用五个一组的中位数控制分区规模。随机快速选择通常更短，流式数据则适合容量为 k 的堆。
- 快速选择　[Java](../algo-library/src/main/resources/lessons/kth-largest.algo) · [C++](../algo-library/src/main/resources/cpp/kth-largest.cpp) · [Python](../algo-library/src/main/resources/python/kth-largest.py)
- 容量为 k 的小根堆　[Java](../algo-library/src/main/resources/lessons/kth-largest-heap.algo) · [C++](../algo-library/src/main/resources/cpp/kth-largest-heap.cpp) · [Python](../algo-library/src/main/resources/python/kth-largest-heap.py)
- 排序定位　[Java](../algo-library/src/main/resources/lessons/kth-largest-sort.algo) · [C++](../algo-library/src/main/resources/cpp/kth-largest-sort.cpp) · [Python](../algo-library/src/main/resources/python/kth-largest-sort.py)

**CT 150 · 40 次**　[剑指 Offer 40 · LCR 159 · 最小的k个数](https://leetcode.cn/problems/zui-xiao-de-kge-shu-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#150-最小的k个数)

- **最优解**　三路快速选择　[Java](../algo-library/src/main/resources/lessons/offer-least-partition.algo) · [C++](../algo-library/src/main/resources/cpp/offer-least-partition.cpp) · [Python](../algo-library/src/main/resources/python/offer-least-partition.py)
  - 围绕中间位置的值将数组划分成小于、等于、大于三段。只要前 k 项的切分点落在等值段边界以内即可结束。等值段左侧的所有值更小，右侧全部更大。
- 大小为 k 的最大堆　[Java](../algo-library/src/main/resources/lessons/offer-least-heap.algo) · [C++](../algo-library/src/main/resources/cpp/offer-least-heap.cpp) · [Python](../algo-library/src/main/resources/python/offer-least-heap.py)
- 全排序后截取　[Java](../algo-library/src/main/resources/lessons/offer-least-sort.algo) · [C++](../algo-library/src/main/resources/cpp/offer-least-sort.cpp) · [Python](../algo-library/src/main/resources/python/offer-least-sort.py)

**CT 216 · 22 次**　[面试题 17.14 · 最小K个数](https://leetcode.cn/problems/smallest-k-lcci/)　·　中等　·　[题目与示例](QUESTIONS.md#216-最小k个数)

- **最优解**　三路快速选择　[Java](../algo-library/src/main/resources/lessons/smallest-k-partition.algo) · [C++](../algo-library/src/main/resources/cpp/smallest-k-partition.cpp) · [Python](../algo-library/src/main/resources/python/smallest-k-partition.py)
  - 只要求最小的 k 项，不要求对整组数据排序。三路划分让和枢轴相同的值集中在一起，切分点落在这段时即可取前 k 项。其余情况只继续处理一侧。
- 大小为 k 的最大堆　[Java](../algo-library/src/main/resources/lessons/smallest-k-heap.algo) · [C++](../algo-library/src/main/resources/cpp/smallest-k-heap.cpp) · [Python](../algo-library/src/main/resources/python/smallest-k-heap.py)
- 全排序后截取　[Java](../algo-library/src/main/resources/lessons/smallest-k-sort.algo) · [C++](../algo-library/src/main/resources/cpp/smallest-k-sort.cpp) · [Python](../algo-library/src/main/resources/python/smallest-k-sort.py)

## 原地哈希

[返回分类索引](#分类索引)

**CT 57 · 116 次**　[41 · 缺失的第一个正数](https://leetcode.cn/problems/first-missing-positive/)　·　困难　·　[题目与示例](QUESTIONS.md#057-缺失的第一个正数)　·　[代码随想录](https://programmercarl.com/hot100/0041.first-missing-positive.html)

- **最优解**　原地按值归位　[Java](../algo-library/src/main/resources/lessons/first-missing.algo) · [C++](../algo-library/src/main/resources/cpp/first-missing.cpp) · [Python](../algo-library/src/main/resources/python/first-missing.py)
  - 缺失值必在 1 到 n+1 之间。把有效数字直接放到对应下标，每次成功交换至少归位一个数，线性时间且不另开集合。
- 下标符号标记　[Java](../algo-library/src/main/resources/lessons/first-missing-sign.algo) · [C++](../algo-library/src/main/resources/cpp/first-missing-sign.cpp) · [Python](../algo-library/src/main/resources/python/first-missing-sign.py)
- 正数哈希集合　[Java](../algo-library/src/main/resources/lessons/first-missing-set.algo) · [C++](../algo-library/src/main/resources/cpp/first-missing-set.cpp) · [Python](../algo-library/src/main/resources/python/first-missing-set.py)

**CT 661 · 3 次**　[448 · 找到所有数组中消失的数字](https://leetcode.cn/problems/find-all-numbers-disappeared-in-an-array/)　·　简单　·　[题目与示例](QUESTIONS.md#661-找到所有数组中消失的数字)

- **最优解**　原地负号标记　[Java](../algo-library/src/main/resources/lessons/ct661-sign.algo) · [C++](../algo-library/src/main/resources/cpp/ct661-sign.cpp) · [Python](../algo-library/src/main/resources/python/ct661-sign.py)
  - 所有元素都在一至数组长度之间，因此可以把原数组的符号位当作出现标记，两遍扫描得到升序答案，无需分配额外的计数表。
- 循环归位　[Java](../algo-library/src/main/resources/lessons/ct661-place.algo) · [C++](../algo-library/src/main/resources/cpp/ct661-place.cpp) · [Python](../algo-library/src/main/resources/python/ct661-place.py)

**CT 1094 · 1 次**　[补充题15 · 关联练习 912 · 自然数数组的排序](https://leetcode.cn/problems/sort-an-array/)　·　中等　·　[题目与示例](QUESTIONS.md#1094-自然数数组的排序)

- **最优解**　目标下标直接交换　[Java](../algo-library/src/main/resources/lessons/ct1094-swap.algo) · [C++](../algo-library/src/main/resources/cpp/ct1094-swap.cpp) · [Python](../algo-library/src/main/resources/python/ct1094-swap.py)
  - 数组是一到 n 的排列，每个值都有唯一的目标下标。不断把当前错位值送到它应在的位置，每次交换至少归位一个数，线性时间即可原地排好。
- 沿置换环携值写入　[Java](../algo-library/src/main/resources/lessons/ct1094-cycle.algo) · [C++](../algo-library/src/main/resources/cpp/ct1094-cycle.cpp) · [Python](../algo-library/src/main/resources/python/ct1094-cycle.py)

## 摩尔投票

[返回分类索引](#分类索引)

**CT 100 · 68 次**　[169 · 多数元素](https://leetcode.cn/problems/majority-element/)　·　简单　·　[题目与示例](QUESTIONS.md#100-多数元素)　·　[代码随想录](https://programmercarl.com/hot100/0169.majority-element.html)

- **最优解**　摩尔投票　[Java](../algo-library/src/main/resources/lessons/majority-element.algo) · [C++](../algo-library/src/main/resources/cpp/majority-element.cpp) · [Python](../algo-library/src/main/resources/python/majority-element.py)
  - 题设保证严格多数存在，成对抵消不同值后仍会留下多数元素。一次扫描只需一个候选和一个计数器。
- 哈希统计票数　[Java](../algo-library/src/main/resources/lessons/majority-map.algo) · [C++](../algo-library/src/main/resources/cpp/majority-map.cpp) · [Python](../algo-library/src/main/resources/python/majority-map.py)
- 排序后取中位数　[Java](../algo-library/src/main/resources/lessons/majority-sort.algo) · [C++](../algo-library/src/main/resources/cpp/majority-sort.cpp) · [Python](../algo-library/src/main/resources/python/majority-sort.py)
- 分治合并多数候选　[Java](../algo-library/src/main/resources/lessons/majority-divide.algo) · [C++](../algo-library/src/main/resources/cpp/majority-divide.cpp) · [Python](../algo-library/src/main/resources/python/majority-divide.py)

**CT 209 · 24 次**　[剑指 Offer 39 · LCR 158 · 数组中出现次数超过一半的数字](https://leetcode.cn/problems/shu-zu-zhong-chu-xian-ci-shu-chao-guo-yi-ban-de-shu-zi-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#209-数组中出现次数超过一半的数字)

- **最优解**　摩尔投票　[Java](../algo-library/src/main/resources/lessons/ct209-majority-element.algo) · [C++](../algo-library/src/main/resources/cpp/ct209-majority-element.cpp) · [Python](../algo-library/src/main/resources/python/ct209-majority-element.py)
  - 数组中出现次数超过一半的数字与多数元素采用相同输入约定。题设保证严格多数存在，成对抵消不同值后仍会留下多数元素。一次扫描只需一个候选和一个计数器。
- 哈希统计票数　[Java](../algo-library/src/main/resources/lessons/ct209-majority-map.algo) · [C++](../algo-library/src/main/resources/cpp/ct209-majority-map.cpp) · [Python](../algo-library/src/main/resources/python/ct209-majority-map.py)
- 排序后取中位数　[Java](../algo-library/src/main/resources/lessons/ct209-majority-sort.algo) · [C++](../algo-library/src/main/resources/cpp/ct209-majority-sort.cpp) · [Python](../algo-library/src/main/resources/python/ct209-majority-sort.py)
- 分治合并多数候选　[Java](../algo-library/src/main/resources/lessons/ct209-majority-divide.algo) · [C++](../algo-library/src/main/resources/cpp/ct209-majority-divide.cpp) · [Python](../algo-library/src/main/resources/python/ct209-majority-divide.py)

**CT 505 · 4 次**　[229 · 求众数 II](https://leetcode.cn/problems/majority-element-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#505-求众数-ii)

- **最优解**　双候选投票与复核　[Java](../algo-library/src/main/resources/lessons/ct505-vote.algo) · [C++](../algo-library/src/main/resources/cpp/ct505-vote.cpp) · [Python](../algo-library/src/main/resources/python/ct505-vote.py)
  - 三个不同的数字可以各抵消一票，出现次数超过三分之一的数字必定留在两个候选之中。再扫描一次检验真实次数，省去频次表的存储。
- 哈希计数首次越线　[Java](../algo-library/src/main/resources/lessons/ct505-count.algo) · [C++](../algo-library/src/main/resources/cpp/ct505-count.cpp) · [Python](../algo-library/src/main/resources/python/ct505-count.py)

## 概率与随机

[返回分类索引](#分类索引)

**CT 169 · 33 次**　[384 · 打乱数组](https://leetcode.cn/problems/shuffle-an-array/)　·　中等　·　[题目与示例](QUESTIONS.md#169-打乱数组)

- **最优解**　Fisher–Yates 逆向洗牌　[Java](../algo-library/src/main/resources/lessons/shuffle-fisher-yates.algo) · [C++](../algo-library/src/main/resources/cpp/shuffle-fisher-yates.cpp) · [Python](../algo-library/src/main/resources/python/shuffle-fisher-yates.py)
  - 在数组副本上从末尾往前确定各位置。处理 i 时从尚未使用的 0 到 i 中等概率选一个下标，与 i 交换。指定排列中每个位置按要求抽到元素的条件概率依次为 1/n、1/(n−1) 直到 1。
- 候选池不放回抽样　[Java](../algo-library/src/main/resources/lessons/shuffle-pool.algo) · [C++](../algo-library/src/main/resources/cpp/shuffle-pool.cpp) · [Python](../algo-library/src/main/resources/python/shuffle-pool.py)

**CT 644 · 3 次**　[478 · 在圆内随机生成点](https://leetcode.cn/problems/generate-random-point-in-a-circle/)　·　中等　·　[题目与示例](QUESTIONS.md#644-在圆内随机生成点)

- **最优解**　极坐标面积反演　[Java](../algo-library/src/main/resources/lessons/ct644-polar.algo) · [C++](../algo-library/src/main/resources/cpp/ct644-polar.cpp) · [Python](../algo-library/src/main/resources/python/ct644-polar.py)
  - 由面积比例的平方根得到半径，再用独立均匀的角度确定方向。一次只需两个随机数，无须等待拒绝采样成功，运行步数稳定。
- 外接正方形拒绝采样　[Java](../algo-library/src/main/resources/lessons/ct644-reject.algo) · [C++](../algo-library/src/main/resources/cpp/ct644-reject.cpp) · [Python](../algo-library/src/main/resources/python/ct644-reject.py)

**CT 1090 · 1 次**　[710 · 黑名单中的随机数](https://leetcode.cn/problems/random-pick-with-blacklist/)　·　困难　·　[题目与示例](QUESTIONS.md#1090-黑名单中的随机数)

- **最优解**　稀疏重映射　[Java](../algo-library/src/main/resources/lessons/ct1090-remap.algo) · [C++](../algo-library/src/main/resources/cpp/ct1090-remap.cpp) · [Python](../algo-library/src/main/resources/python/ct1090-remap.py)
  - 黑名单外的合法数个数已知。把同样大小的连续票号区间中的禁号一一映射到尾部合法数，抽一次整数票就能等概率选出一个合法值。
- 合法序号二分　[Java](../algo-library/src/main/resources/lessons/ct1090-rank.algo) · [C++](../algo-library/src/main/resources/cpp/ct1090-rank.cpp) · [Python](../algo-library/src/main/resources/python/ct1090-rank.py)

## 区间贪心

[返回分类索引](#分类索引)

**CT 293 · 14 次**　[435 · 无重叠区间](https://leetcode.cn/problems/non-overlapping-intervals/)　·　中等　·　[题目与示例](QUESTIONS.md#293-无重叠区间)　·　[代码随想录](https://programmercarl.com/algo/greedy/0435-non-overlapping-intervals.html)

- **最优解**　按最早结束时间选择　[Java](../algo-library/src/main/resources/lessons/non-overlap.algo) · [C++](../algo-library/src/main/resources/cpp/non-overlap.cpp) · [Python](../algo-library/src/main/resources/python/non-overlap.py)
  - 保留最早结束的区间，留给后面区间的空间最多。稳定排序后只需一次扫描，删除数等于总数减去保留数。
- 按起点排序并淘汰长尾　[Java](../algo-library/src/main/resources/lessons/intervals-start.algo) · [C++](../algo-library/src/main/resources/cpp/intervals-start.cpp) · [Python](../algo-library/src/main/resources/python/intervals-start.py)

**CT 321 · 12 次**　[452 · 用最少数量的箭引爆气球](https://leetcode.cn/problems/minimum-number-of-arrows-to-burst-balloons/)　·　中等　·　[题目与示例](QUESTIONS.md#321-用最少数量的箭引爆气球)　·　[代码随想录](https://programmercarl.com/algo/greedy/0452-minimum-number-of-arrows-to-burst-balloons.html)

- **最优解**　按右端点选择箭位　[Java](../algo-library/src/main/resources/lessons/balloons-right.algo) · [C++](../algo-library/src/main/resources/cpp/balloons-right.cpp) · [Python](../algo-library/src/main/resources/python/balloons-right.py)
  - 最先结束的未覆盖气球必须被击破。把箭放在它的右端点，跳过所有仍被该箭覆盖的区间。任何能射中最早结束区间的箭，都可以右移到其右端点。
- 按左端合并公共射击区间　[Java](../algo-library/src/main/resources/lessons/balloons-intersection.algo) · [C++](../algo-library/src/main/resources/cpp/balloons-intersection.cpp) · [Python](../algo-library/src/main/resources/python/balloons-intersection.py)

**CT 502 · 5 次**　[1353 · 最多可以参加的会议数目](https://leetcode.cn/problems/maximum-number-of-events-that-can-be-attended/)　·　中等　·　[题目与示例](QUESTIONS.md#502-最多可以参加的会议数目)

- **最优解**　按日扫描与截止日最小堆　[Java](../algo-library/src/main/resources/lessons/ct502-heap.algo) · [C++](../algo-library/src/main/resources/cpp/ct502-heap.cpp) · [Python](../algo-library/src/main/resources/python/ct502-heap.py)
  - 从当前可参加的会议中优先选最早结束的一场。堆能在对数时间内维护这一选择，空闲时直接跳到下一场开始日，避免扫描漫长空档。
- 按截止日分配首个空闲日　[Java](../algo-library/src/main/resources/lessons/ct502-days.algo) · [C++](../algo-library/src/main/resources/cpp/ct502-days.cpp) · [Python](../algo-library/src/main/resources/python/ct502-days.py)

## 桶排序

[返回分类索引](#分类索引)

**CT 309 · 13 次**　[164 · 最大间距](https://leetcode.cn/problems/maximum-gap/)　·　困难　·　[题目与示例](QUESTIONS.md#309-最大间距)

- **最优解**　桶内保留极值　[Java](../algo-library/src/main/resources/lessons/maximum-gap-bins.algo) · [C++](../algo-library/src/main/resources/cpp/maximum-gap-bins.cpp) · [Python](../algo-library/src/main/resources/python/maximum-gap-bins.py)
  - 按最大值与最小值的差推导平均间隔，向上取整作为桶宽。每桶只记最小和最大值，最后比较相邻非空桶。最大差至少是平均间隔的上取整。
- 排序后相邻扫描　[Java](../algo-library/src/main/resources/lessons/maximum-gap-sort.algo) · [C++](../algo-library/src/main/resources/cpp/maximum-gap-sort.cpp) · [Python](../algo-library/src/main/resources/python/maximum-gap-sort.py)

**CT 366 · 10 次**　[451 · 根据字符出现频率排序](https://leetcode.cn/problems/sort-characters-by-frequency/)　·　中等　·　[题目与示例](QUESTIONS.md#366-根据字符出现频率排序)

- **最优解**　按出现次数分桶　[Java](../algo-library/src/main/resources/lessons/frequency-bucket.algo) · [C++](../algo-library/src/main/resources/cpp/frequency-bucket.cpp) · [Python](../algo-library/src/main/resources/python/frequency-bucket.py)
  - 统计每个字符的出现次数，按编码升序把字符放入对应频次的桶。从最大频次向下取桶，每个字符输出对应次数。桶编号恰好等于字符频次，逆序遍历使高频组先写出。
- 频次与字符双关键字堆　[Java](../algo-library/src/main/resources/lessons/frequency-heap.algo) · [C++](../algo-library/src/main/resources/cpp/frequency-heap.cpp) · [Python](../algo-library/src/main/resources/python/frequency-heap.py)

**CT 481 · 5 次**　[539 · 最小时间差](https://leetcode.cn/problems/minimum-time-difference/)　·　中等　·　[题目与示例](QUESTIONS.md#481-最小时间差)

- **最优解**　半小时分桶和位图　[Java](../algo-library/src/main/resources/lessons/minute-bitmap.algo) · [C++](../algo-library/src/main/resources/cpp/minute-bitmap.cpp) · [Python](../algo-library/src/main/resources/python/minute-bitmap.py)
  - 将一天分成四十八个半小时桶，桶中用三十个二进制位标记具体分钟。同一位再次出现立刻返回零。按顺序读取已标记的分钟，最后补上跨午夜的间隔。最小圆周间隔的两端之间不可能再有其他记录，否则还会存在更短间隔。
- 排序比较圆周相邻差　[Java](../algo-library/src/main/resources/lessons/minute-sort.algo) · [C++](../algo-library/src/main/resources/cpp/minute-sort.cpp) · [Python](../algo-library/src/main/resources/python/minute-sort.py)

## 枚举

[返回分类索引](#分类索引)

**CT 528 · 4 次**　[949 · 给定数字能组成的最大时间](https://leetcode.cn/problems/largest-time-for-given-digits/)　·　简单　·　[题目与示例](QUESTIONS.md#528-给定数字能组成的最大时间)

- **最优解**　枚举数字下标排列　[Java](../algo-library/src/main/resources/lessons/ct528-perm.algo) · [C++](../algo-library/src/main/resources/cpp/ct528-perm.cpp) · [Python](../algo-library/src/main/resources/python/ct528-perm.py)
  - 只需为前三位各选一个不同下标，剩下的下标自动确定。枚举总共 24 种次序，用午夜后的分钟数比较即可同时处理前导零和不可行的输入。
- 从最晚时刻反查数字　[Java](../algo-library/src/main/resources/lessons/ct528-clock.algo) · [C++](../algo-library/src/main/resources/cpp/ct528-clock.cpp) · [Python](../algo-library/src/main/resources/python/ct528-clock.py)

**CT 605 · 3 次**　[216 · 组合总和 III](https://leetcode.cn/problems/combination-sum-iii/)　·　中等　·　[题目与示例](QUESTIONS.md#605-组合总和-iii)　·　[代码随想录](https://programmercarl.com/algo/backtracking/0216-combination-sum-iii.html)

- **最优解**　递增元组的字典序后继　[Java](../algo-library/src/main/resources/lessons/ct605-next.algo) · [C++](../algo-library/src/main/resources/cpp/ct605-next.cpp) · [Python](../algo-library/src/main/resources/python/ct605-next.py)
  - 直接维护一个严格递增的 k 元组。从最右侧能增加的位置进位，后面的数全部重置为最小可选值，就能依字典序访问每个合法组合。
- 按高位优先枚举数字集合　[Java](../algo-library/src/main/resources/lessons/ct605-bits.algo) · [C++](../algo-library/src/main/resources/cpp/ct605-bits.cpp) · [Python](../algo-library/src/main/resources/python/ct605-bits.py)

**CT 623 · 3 次**　[491 · 递增子序列](https://leetcode.cn/problems/non-decreasing-subsequences/)　·　中等　·　[题目与示例](QUESTIONS.md#623-递增子序列)　·　[代码随想录](https://programmercarl.com/algo/backtracking/0491-non-decreasing-subsequences.html)

- **最优解**　逐项扩展已有序列　[Java](../algo-library/src/main/resources/lessons/ct623-extend.algo) · [C++](../algo-library/src/main/resources/cpp/ct623-extend.cpp) · [Python](../algo-library/src/main/resources/python/ct623-extend.py)
  - 每来一个新数，只需扩展已经存在且末值不超过它的序列。先固定本轮可扩展的序列数，并对新产生的值序列去重，就不会重复使用同一个下标。
- 枚举下标集合并检验顺序　[Java](../algo-library/src/main/resources/lessons/ct623-subsets.algo) · [C++](../algo-library/src/main/resources/cpp/ct623-subsets.cpp) · [Python](../algo-library/src/main/resources/python/ct623-subsets.py)

## 扫描线

[返回分类索引](#分类索引)

**CT 731 · 2 次**　[850 · 矩形面积 II](https://leetcode.cn/problems/rectangle-area-ii/)　·　困难　·　[题目与示例](QUESTIONS.md#731-矩形面积-ii)

- **最优解**　竖向分条合并　[Java](../algo-library/src/main/resources/lessons/ct731-strips.algo) · [C++](../algo-library/src/main/resources/cpp/ct731-strips.cpp) · [Python](../algo-library/src/main/resources/python/ct731-strips.py)
  - 把所有竖边作为分界线，条带内部覆盖关系不变。每条带只需合并纵向区间，再乘宽度就得到该部分的真实覆盖面积，无需逐格枚举大坐标。
- 子集容斥　[Java](../algo-library/src/main/resources/lessons/ct731-subsets.algo) · [C++](../algo-library/src/main/resources/cpp/ct731-subsets.cpp) · [Python](../algo-library/src/main/resources/python/ct731-subsets.py)

**CT 912 · 1 次**　[732 · 我的日程安排表 III](https://leetcode.cn/problems/my-calendar-iii/)　·　困难　·　[题目与示例](QUESTIONS.md#912-我的日程安排表-iii)

- **最优解**　有序端点差分　[Java](../algo-library/src/main/resources/lessons/ct912-diff.algo) · [C++](../algo-library/src/main/resources/cpp/ct912-diff.cpp) · [Python](../algo-library/src/main/resources/python/ct912-diff.py)
  - 预约只在起止时间改变同时进行的数量。按端点记录增减，合并同一时间的变化后依次扫描即可取得峰值，所需空间与时间戳跨度无关。
- 增量维护起点覆盖数　[Java](../algo-library/src/main/resources/lessons/ct912-starts.algo) · [C++](../algo-library/src/main/resources/cpp/ct912-starts.cpp) · [Python](../algo-library/src/main/resources/python/ct912-starts.py)

**CT 1091 · 1 次**　[218 · 天际线问题](https://leetcode.cn/problems/the-skyline-problem/)　·　困难　·　[题目与示例](QUESTIONS.md#1091-天际线问题)

- **最优解**　端点扫描与堆顶清理　[Java](../algo-library/src/main/resources/lessons/ct1091-heap.algo) · [C++](../algo-library/src/main/resources/cpp/ct1091-heap.cpp) · [Python](../algo-library/src/main/resources/python/ct1091-heap.py)
  - 轮廓只有在建筑端点才可能改变。排序后扫描这些横坐标，用最大堆维护当前最高楼，过期楼只需在到达堆顶时移除。
- 离散坐标区间覆盖　[Java](../algo-library/src/main/resources/lessons/ct1091-paint.algo) · [C++](../algo-library/src/main/resources/cpp/ct1091-paint.cpp) · [Python](../algo-library/src/main/resources/python/ct1091-paint.py)

## 日期计算

[返回分类索引](#分类索引)

**CT 850 · 1 次**　[1185 · 一周中的第几天](https://leetcode.cn/problems/day-of-the-week/)　·　简单　·　[题目与示例](QUESTIONS.md#850-一周中的第几天)

- **最优解**　以一九七一年为起点　[Java](../algo-library/src/main/resources/lessons/ct850-offset.algo) · [C++](../algo-library/src/main/resources/cpp/ct850-offset.cpp) · [Python](../algo-library/src/main/resources/python/ct850-offset.py)
  - 用已知星期的日期作起点，按完整年份、完整月份和本月已过天数累加。每七天星期重复一次，最后取余即可。
- 三月起算同余公式　[Java](../algo-library/src/main/resources/lessons/ct850-march.algo) · [C++](../algo-library/src/main/resources/cpp/ct850-march.cpp) · [Python](../algo-library/src/main/resources/python/ct850-march.py)

**CT 896 · 1 次**　[1118 · 一月有多少天](https://leetcode.cn/problems/number-of-days-in-a-month/)　·　简单　·　[题目与示例](QUESTIONS.md#896-一月有多少天)

- **最优解**　平年月长表　[Java](../algo-library/src/main/resources/lessons/ct896-length.algo) · [C++](../algo-library/src/main/resources/cpp/ct896-length.cpp) · [Python](../algo-library/src/main/resources/python/ct896-length.py)
  - 绝大多数月份的天数是固定的，只需对闰年二月单独加一。查表能直接体现月份规律，并让整百年的例外清晰可见。
- 相邻月首日序差　[Java](../algo-library/src/main/resources/lessons/ct896-starts.algo) · [C++](../algo-library/src/main/resources/cpp/ct896-starts.cpp) · [Python](../algo-library/src/main/resources/python/ct896-starts.py)

**CT 1053 · 1 次**　[197 · 上升的温度](https://leetcode.cn/problems/rising-temperature/)　·　简单　·　[题目与示例](QUESTIONS.md#1053-上升的温度)

- **最优解**　日期索引查找昨天　[Java](../algo-library/src/main/resources/lessons/ct1053-join.algo) · [C++](../algo-library/src/main/resources/cpp/ct1053-join.cpp) · [Python](../algo-library/src/main/resources/python/ct1053-join.py) · [SQL](../algo-library/src/main/resources/sql/ct1053-join.sql)
  - 天气数据可能乱序或缺失某天。把公历日期转换为连续的天数后，用日期减一直接查找前一天，可以正确处理跨月、跨年和闰日。
- 日期排序与相邻核对　[Java](../algo-library/src/main/resources/lessons/ct1053-lag.algo) · [C++](../algo-library/src/main/resources/cpp/ct1053-lag.cpp) · [Python](../algo-library/src/main/resources/python/ct1053-lag.py) · [SQL](../algo-library/src/main/resources/sql/ct1053-lag.sql)

## 前缀异或

[返回分类索引](#分类索引)

**CT 921 · 1 次**　[1177 · 构建回文串检测](https://leetcode.cn/problems/can-make-palindrome-from-substring/)　·　中等　·　[题目与示例](QUESTIONS.md#921-构建回文串检测)

- **最优解**　前缀奇偶掩码　[Java](../algo-library/src/main/resources/lessons/ct921-mask.algo) · [C++](../algo-library/src/main/resources/cpp/ct921-mask.cpp) · [Python](../algo-library/src/main/resources/python/ct921-mask.py)
  - 能否重排成回文只取决于出现奇数次的字母数量。按位记录前缀奇偶性，两个前缀异或即可得到任意区间状态。
- 逐段消去同字母对　[Java](../algo-library/src/main/resources/lessons/ct921-pair.algo) · [C++](../algo-library/src/main/resources/cpp/ct921-pair.cpp) · [Python](../algo-library/src/main/resources/python/ct921-pair.py)

**CT 950 · 1 次**　[1310 · 子数组异或查询](https://leetcode.cn/problems/xor-queries-of-a-subarray/)　·　中等　·　[题目与示例](QUESTIONS.md#950-子数组异或查询)

- **最优解**　异或前缀抵消　[Java](../algo-library/src/main/resources/lessons/ct950-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct950-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct950-prefix.py)
  - 异或同一个数两次会抵消。提前保存每个前缀的异或值，用右端之后的前缀异或左端之前的前缀，即可在常数时间内回答每个查询。
- 逐段累积异或　[Java](../algo-library/src/main/resources/lessons/ct950-direct.algo) · [C++](../algo-library/src/main/resources/cpp/ct950-direct.cpp) · [Python](../algo-library/src/main/resources/python/ct950-direct.py)

**CT 951 · 1 次**　[1442 · 形成两个异或相等数组的三元组数目](https://leetcode.cn/problems/count-triplets-that-can-form-two-arrays-of-equal-xor/)　·　中等　·　[题目与示例](QUESTIONS.md#951-形成两个异或相等数组的三元组数目)

- **最优解**　同值前缀汇总　[Java](../algo-library/src/main/resources/lessons/ct951-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct951-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct951-prefix.py)
  - 相邻两段的异或值相等，等价于整段异或为零。按异或值汇总更早前缀出现次数与下标和，就能一次算出所有合法分段的贡献。
- 固定左端扩展零异或段　[Java](../algo-library/src/main/resources/lessons/ct951-expand.algo) · [C++](../algo-library/src/main/resources/cpp/ct951-expand.cpp) · [Python](../algo-library/src/main/resources/python/ct951-expand.py)

## 后序遍历

[返回分类索引](#分类索引)

**CT 1021 · 1 次**　[1080 · 根到叶路径上的不足节点](https://leetcode.cn/problems/insufficient-nodes-in-root-to-leaf-paths/)　·　中等　·　[题目与示例](QUESTIONS.md#1021-根到叶路径上的不足节点)

- **最优解**　递归扣减剩余阈值　[Java](../algo-library/src/main/resources/lessons/ct1021-remaining.algo) · [C++](../algo-library/src/main/resources/cpp/ct1021-remaining.cpp) · [Python](../algo-library/src/main/resources/python/ct1021-remaining.py)
  - 节点的去留取决于穿过它的原始根叶路径。向下传递剩余阈值，回程直接重接保留下来的子树，无需单独存储每个节点的路径和。
- 正向记录与逆序标记　[Java](../algo-library/src/main/resources/lessons/ct1021-mark.algo) · [C++](../algo-library/src/main/resources/cpp/ct1021-mark.cpp) · [Python](../algo-library/src/main/resources/python/ct1021-mark.py)

**CT 1023 · 1 次**　[1145 · 二叉树着色游戏](https://leetcode.cn/problems/binary-tree-coloring-game/)　·　中等　·　[题目与示例](QUESTIONS.md#1023-二叉树着色游戏)

- **最优解**　后序统计三个方向　[Java](../algo-library/src/main/resources/lessons/ct1023-sizes.algo) · [C++](../algo-library/src/main/resources/cpp/ct1023-sizes.cpp) · [Python](../algo-library/src/main/resources/python/ct1023-sizes.py)
  - 红方首选节点隔开了至多三个区域。蓝方只需占住最大区域的入口，后序遍历统计左右规模即可算出第三个区域。
- 跳过红点的并查集　[Java](../algo-library/src/main/resources/lessons/ct1023-union.algo) · [C++](../algo-library/src/main/resources/cpp/ct1023-union.cpp) · [Python](../algo-library/src/main/resources/python/ct1023-union.py)

**CT 1041 · 1 次**　[979 · 在二叉树中分配硬币](https://leetcode.cn/problems/distribute-coins-in-binary-tree/)　·　中等　·　[题目与示例](QUESTIONS.md#1041-在二叉树中分配硬币)

- **最优解**　后序返回净余量　[Java](../algo-library/src/main/resources/lessons/ct1041-balance.algo) · [C++](../algo-library/src/main/resources/cpp/ct1041-balance.cpp) · [Python](../algo-library/src/main/resources/python/ct1041-balance.py)
  - 每棵子树只有一条通向外界的边。回程时计算子树硬币盈亏，把其绝对值作为跨边移动次数，不必真的逐枚模拟。
- 按层编号后逆序汇总　[Java](../algo-library/src/main/resources/lessons/ct1041-ledger.algo) · [C++](../algo-library/src/main/resources/cpp/ct1041-ledger.cpp) · [Python](../algo-library/src/main/resources/python/ct1041-ledger.py)

## 贪心与二分

[返回分类索引](#分类索引)

**CT 19 · 278 次**　[300 · 最长递增子序列](https://leetcode.cn/problems/longest-increasing-subsequence/)　·　中等　·　[题目与示例](QUESTIONS.md#019-最长递增子序列)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/0300-longest-increasing-subsequence.html)

榜单原名为“最长上升子序列”。

- **最优解**　贪心维护最小末尾与二分　[Java](../algo-library/src/main/resources/lessons/lis.algo) · [C++](../algo-library/src/main/resources/cpp/lis.cpp) · [Python](../algo-library/src/main/resources/python/lis.py)
  - 相同长度下末尾越小越容易接续。用二分定位要替换的末尾，将逐项比较缩减到每步对数时间。
- 以每项结尾的动态规划　[Java](../algo-library/src/main/resources/lessons/lis-dp.algo) · [C++](../algo-library/src/main/resources/cpp/lis-dp.cpp) · [Python](../algo-library/src/main/resources/python/lis-dp.py)

**CT 275 · 15 次**　[354 · 俄罗斯套娃信封问题](https://leetcode.cn/problems/russian-doll-envelopes/)　·　困难　·　[题目与示例](QUESTIONS.md#275-俄罗斯套娃信封问题)

- **最优解**　同宽降高排序与最长递增子序列　[Java](../algo-library/src/main/resources/lessons/envelope-lis.algo) · [C++](../algo-library/src/main/resources/cpp/envelope-lis.cpp) · [Python](../algo-library/src/main/resources/python/envelope-lis.py)
  - 先按宽度升序排列，同宽时按高度降序。对高度求严格递增子序列，维护每个长度的最小末尾高度，用二分定位更新点。同一宽度内部高度不会递增，所以任一严格递增的高度序列同时也满足宽度严格递增。
- 双维比较动态规划　[Java](../algo-library/src/main/resources/lessons/envelope-dp.algo) · [C++](../algo-library/src/main/resources/cpp/envelope-dp.cpp) · [Python](../algo-library/src/main/resources/python/envelope-dp.py)

## 有限状态机

[返回分类索引](#分类索引)

**CT 54 · 135 次**　[8 · 字符串转换整数 (atoi)](https://leetcode.cn/problems/string-to-integer-atoi/)　·　中等　·　原新增　·　[题目与示例](QUESTIONS.md#054-字符串转换整数-atoi)

- **最优解**　有限状态机与饱和截断　[Java](../algo-library/src/main/resources/lessons/atoi-state.algo) · [C++](../algo-library/src/main/resources/cpp/atoi-state.cpp) · [Python](../algo-library/src/main/resources/python/atoi-state.py)
  - 逐字符转移只需要固定的状态和计数，线性时间、常数空间。普通分段扫描也同阶，这里选状态表以明确符号、空格和非法字符的边界。
- 单次扫描与乘加前溢出检查　[Java](../algo-library/src/main/resources/lessons/parse-int.algo) · [C++](../algo-library/src/main/resources/cpp/parse-int.cpp) · [Python](../algo-library/src/main/resources/python/parse-int.py)

**CT 103 · 62 次**　[468 · 验证IP地址](https://leetcode.cn/problems/validate-ip-address/)　·　中等　·　[题目与示例](QUESTIONS.md#103-验证ip地址)

- **最优解**　分隔符驱动的单次扫描　[Java](../algo-library/src/main/resources/lessons/ip-scan.algo) · [C++](../algo-library/src/main/resources/cpp/ip-scan.cpp) · [Python](../algo-library/src/main/resources/python/ip-scan.py)
  - 遇到点就按十进制处理，否则尝试十六进制。逐个字符更新当前段的位数与数值，段尾统一检查。每次越过分隔符时，左侧所有段均已合法且计数准确。
- 保留空段后逐段验证　[Java](../algo-library/src/main/resources/lessons/ip-parts.algo) · [C++](../algo-library/src/main/resources/cpp/ip-parts.cpp) · [Python](../algo-library/src/main/resources/python/ip-parts.py)

## 矩阵搜索

[返回分类索引](#分类索引)

**CT 81 · 85 次**　[240 · 搜索二维矩阵 II](https://leetcode.cn/problems/search-a-2d-matrix-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#081-搜索二维矩阵-ii)　·　[代码随想录](https://programmercarl.com/hot100/0240.search-a-2d-matrix-ii.html)

- **最优解**　从右上角排除行列　[Java](../algo-library/src/main/resources/lessons/search-matrix-ii.algo) · [C++](../algo-library/src/main/resources/cpp/search-matrix-ii.cpp) · [Python](../algo-library/src/main/resources/python/search-matrix-ii.py)
  - 在右上角比较一次就能排除一整行或一整列。两边各至多走完一次，时间为行数加列数，额外空间为常数。
- 逐行二分　[Java](../algo-library/src/main/resources/lessons/matrix-rows.algo) · [C++](../algo-library/src/main/resources/cpp/matrix-rows.cpp) · [Python](../algo-library/src/main/resources/python/matrix-rows.py)
- 按中列分治　[Java](../algo-library/src/main/resources/lessons/matrix-split.algo) · [C++](../algo-library/src/main/resources/cpp/matrix-split.cpp) · [Python](../algo-library/src/main/resources/python/matrix-split.py)

**CT 165 · 35 次**　[剑指 Offer 04 · LCR 121 · 二维数组中的查找](https://leetcode.cn/problems/er-wei-shu-zu-zhong-de-cha-zhao-lcof/)　·　简单　·　[题目与示例](QUESTIONS.md#165-二维数组中的查找)

- **最优解**　从右上角排除行列　[Java](../algo-library/src/main/resources/lessons/ct165-search-matrix-ii.algo) · [C++](../algo-library/src/main/resources/cpp/ct165-search-matrix-ii.cpp) · [Python](../algo-library/src/main/resources/python/ct165-search-matrix-ii.py)
  - 二维数组中的查找与搜索二维矩阵 II采用相同输入约定。在右上角比较一次就能排除一整行或一整列。两边各至多走完一次，时间为行数加列数，额外空间为常数。
- 逐行二分　[Java](../algo-library/src/main/resources/lessons/ct165-matrix-rows.algo) · [C++](../algo-library/src/main/resources/cpp/ct165-matrix-rows.cpp) · [Python](../algo-library/src/main/resources/python/ct165-matrix-rows.py)
- 按中列分治　[Java](../algo-library/src/main/resources/lessons/ct165-matrix-split.algo) · [C++](../algo-library/src/main/resources/cpp/ct165-matrix-split.cpp) · [Python](../algo-library/src/main/resources/python/ct165-matrix-split.py)

## 堆排序

[返回分类索引](#分类索引)

**CT 102 · 64 次**　[补充题6 · 关联练习 912 · 手撕堆排序](https://leetcode.cn/problems/sort-an-array/)　·　中等　·　[题目与示例](QUESTIONS.md#102-手撕堆排序)

- **最优解**　自底向上建大根堆　[Java](../algo-library/src/main/resources/lessons/heap-sort.algo) · [C++](../algo-library/src/main/resources/cpp/heap-sort.cpp) · [Python](../algo-library/src/main/resources/python/heap-sort.py)
  - 从最后一个非叶节点向根下沉，建堆只需线性时间。原地收缩堆区的额外空间为常数。
- 逐项上浮建堆　[Java](../algo-library/src/main/resources/lessons/heap-sort-insert.algo) · [C++](../algo-library/src/main/resources/cpp/heap-sort-insert.cpp) · [Python](../algo-library/src/main/resources/python/heap-sort-insert.py)

**CT 290 · 14 次**　[912 · 排序数组](https://leetcode.cn/problems/sort-an-array/)　·　中等　·　[题目与示例](QUESTIONS.md#290-排序数组)

- **最优解**　原地堆排序　[Java](../algo-library/src/main/resources/lessons/array-order-heap.algo) · [C++](../algo-library/src/main/resources/cpp/array-order-heap.cpp) · [Python](../algo-library/src/main/resources/python/array-order-heap.py)
  - 原地堆排序在比较排序模型下具有最坏 O(n log n) 时间保证，同时只需常量辅助空间。若需要稳定性可切换归并排序，固定宽度整数还可按位进行基数排序。
- 稳定归并排序　[Java](../algo-library/src/main/resources/lessons/array-order-merge.algo) · [C++](../algo-library/src/main/resources/cpp/array-order-merge.cpp) · [Python](../algo-library/src/main/resources/python/array-order-merge.py)
- 三路快速排序　[Java](../algo-library/src/main/resources/lessons/array-order-quick.algo) · [C++](../algo-library/src/main/resources/cpp/array-order-quick.cpp) · [Python](../algo-library/src/main/resources/python/array-order-quick.py)
- 按四位一组的稳定基数排序　[Java](../algo-library/src/main/resources/lessons/array-order-radix.algo) · [C++](../algo-library/src/main/resources/cpp/array-order-radix.cpp) · [Python](../algo-library/src/main/resources/python/array-order-radix.py)

## 进阶数据结构

[返回分类索引](#分类索引)

**CT 201 · 24 次**　[1044 · 最长重复子串](https://leetcode.cn/problems/longest-duplicate-substring/)　·　困难　·　[题目与示例](QUESTIONS.md#201-最长重复子串)

- **最优解**　后缀自动机与出现次数　[Java](../algo-library/src/main/resources/lessons/duplicate-suffix-automaton.algo) · [C++](../algo-library/src/main/resources/cpp/duplicate-suffix-automaton.cpp) · [Python](../algo-library/src/main/resources/python/duplicate-suffix-automaton.py)
  - 依次扩展所有前缀的后缀自动机。每个真实前缀终点先贡献一次出现，按状态长度降序沿后缀链接汇总，选出现至少两次的最长状态。同一状态代表拥有相同结束位置集合的一组子串。
- 错位对齐扫描相等段　[Java](../algo-library/src/main/resources/lessons/duplicate-shift.algo) · [C++](../algo-library/src/main/resources/cpp/duplicate-shift.cpp) · [Python](../algo-library/src/main/resources/python/duplicate-shift.py)
- 二分长度与滑窗哈希核对　[Java](../algo-library/src/main/resources/lessons/duplicate-window-search.algo) · [C++](../algo-library/src/main/resources/cpp/duplicate-window-search.cpp) · [Python](../algo-library/src/main/resources/python/duplicate-window-search.py)

**CT 343 · 11 次**　[1206 · 设计跳表](https://leetcode.cn/problems/design-skiplist/)　·　困难　·　[题目与示例](QUESTIONS.md#343-设计跳表)

- **最优解**　多层前驱定位与局部改链　[Java](../algo-library/src/main/resources/lessons/skiplist-layers.algo) · [C++](../algo-library/src/main/resources/cpp/skiplist-layers.cpp) · [Python](../algo-library/src/main/resources/python/skiplist-layers.py)
  - 从最高层向右找小于目标的最后节点，逐层下降并保存前驱。插入时把新节点接到指定的各层；删除时只绕开底层命中的同一个节点。每层都是下面一层的有序子序列。
- 有序表二分模拟同一接口　[Java](../algo-library/src/main/resources/lessons/skiplist-array.algo) · [C++](../algo-library/src/main/resources/cpp/skiplist-array.cpp) · [Python](../algo-library/src/main/resources/python/skiplist-array.py)

## 前缀积与后缀积

[返回分类索引](#分类索引)

**CT 282 · 15 次**　[238 · 除自身以外数组的乘积](https://leetcode.cn/problems/product-of-array-except-self/)　·　中等　·　[题目与示例](QUESTIONS.md#282-除自身以外数组的乘积)　·　[代码随想录](https://programmercarl.com/hot100/0238.product-of-array-except-self.html)

- **最优解**　输出前缀配合滚动后缀　[Java](../algo-library/src/main/resources/lessons/product-except.algo) · [C++](../algo-library/src/main/resources/cpp/product-except.cpp) · [Python](../algo-library/src/main/resources/python/product-except.py)
  - 先把左边乘积存入答案，反向扫描时只需再保留一个后缀乘积，避免除法并正确处理零。
- 分别保存左右乘积　[Java](../algo-library/src/main/resources/lessons/product-both.algo) · [C++](../algo-library/src/main/resources/cpp/product-both.cpp) · [Python](../algo-library/src/main/resources/python/product-both.py)

**CT 651 · 3 次**　[剑指 Offer 66 · LCR 191 · 构建乘积数组](https://leetcode.cn/problems/gou-jian-cheng-ji-shu-zu-lcof/)　·　中等　·　[题目与示例](QUESTIONS.md#651-构建乘积数组)

- **最优解**　复用输出数组叠加右积　[Java](../algo-library/src/main/resources/lessons/ct651-sides.algo) · [C++](../algo-library/src/main/resources/cpp/ct651-sides.cpp) · [Python](../algo-library/src/main/resources/python/ct651-sides.py)
  - 把每个位置以外的因子拆成左边和右边两段。先用结果数组暂存左积，再反向用一个变量维护右积，只需线性时间和常数个额外变量。
- 乘积树自顶向下分配区间外积　[Java](../algo-library/src/main/resources/lessons/ct651-tree.algo) · [C++](../algo-library/src/main/resources/cpp/ct651-tree.cpp) · [Python](../algo-library/src/main/resources/python/ct651-tree.py)

## KMP

[返回分类索引](#分类索引)

**CT 402 · 8 次**　[214 · 最短回文串](https://leetcode.cn/problems/shortest-palindrome/)　·　困难　·　[题目与示例](QUESTIONS.md#402-最短回文串)

- **最优解**　前缀函数求最长回文前缀　[Java](../algo-library/src/main/resources/lessons/palindrome-prepend-kmp.algo) · [C++](../algo-library/src/main/resources/cpp/palindrome-prepend-kmp.cpp) · [Python](../algo-library/src/main/resources/python/palindrome-prepend-kmp.py)
  - 将原串、一个不会出现在输入中的分隔符和反转串连起来，计算 KMP 前缀函数。最后一个值就是原串最长回文前缀的长度，反转未覆盖部分并补在前面。反转串的后缀恰好是原串同长度前缀的倒序。
- 由长到短检查回文前缀　[Java](../algo-library/src/main/resources/lessons/palindrome-prepend-check.algo) · [C++](../algo-library/src/main/resources/cpp/palindrome-prepend-check.cpp) · [Python](../algo-library/src/main/resources/python/palindrome-prepend-check.py)

**CT 484 · 5 次**　[796 · 旋转字符串](https://leetcode.cn/problems/rotate-string/)　·　简单　·　[题目与示例](QUESTIONS.md#484-旋转字符串)

- **最优解**　环形文本上做 KMP 匹配　[Java](../algo-library/src/main/resources/lessons/rotate-kmp.algo) · [C++](../algo-library/src/main/resources/cpp/rotate-kmp.cpp) · [Python](../algo-library/src/main/resources/python/rotate-kmp.py)
  - 先对目标串计算前缀函数。把原串视为首尾相接的环，从头连续检查最多两倍长度减一个字符，下标取余即可跨越末尾。匹配失败时利用前缀函数回退。长度相等时，每一种旋转都是从环上某一位置开始的连续 n 个字符。
- 枚举左旋量逐项核对　[Java](../algo-library/src/main/resources/lessons/rotate-offset.algo) · [C++](../algo-library/src/main/resources/cpp/rotate-offset.cpp) · [Python](../algo-library/src/main/resources/python/rotate-offset.py)

## 中序遍历

[返回分类索引](#分类索引)

**CT 430 · 7 次**　[补充题12 · 关联练习 面试题 04.06 · 二叉树的下一个节点](https://leetcode.cn/problems/successor-lcci/)　·　中等　·　[题目与示例](QUESTIONS.md#430-二叉树的下一个节点)

- **最优解**　沿父指针寻找中序后继　[Java](../algo-library/src/main/resources/lessons/tree-successor-up.algo) · [C++](../algo-library/src/main/resources/cpp/tree-successor-up.cpp) · [Python](../algo-library/src/main/resources/python/tree-successor-up.py)
  - 若有右子树，后继就是右子树最左侧的节点。若没有，则沿父指针一直向上，跳过刚从右孩子返回的祖先，第一次从左孩子返回的祖先就是后继。中序访问根后会进入右子树，所以有右子树时先访问其中的最左节点。
- 上溯根节点后顺序遍历　[Java](../algo-library/src/main/resources/lessons/tree-successor-inorder.algo) · [C++](../algo-library/src/main/resources/cpp/tree-successor-inorder.cpp) · [Python](../algo-library/src/main/resources/python/tree-successor-inorder.py)

**CT 810 · 2 次**　[510 · 二叉搜索树中的中序后继 II](https://leetcode.cn/problems/inorder-successor-in-bst-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#810-二叉搜索树中的中序后继-ii)

- **最优解**　沿父指针寻找中序后继　[Java](../algo-library/src/main/resources/lessons/ct810-tree-successor-up.algo) · [C++](../algo-library/src/main/resources/cpp/ct810-tree-successor-up.cpp) · [Python](../algo-library/src/main/resources/python/ct810-tree-successor-up.py)
  - 只给定有父指针的目标节点。有右子树就找右子树最小键，反之向上寻找首个把当前路径放在左侧的祖先。最多沿一条路径移动，无需恢复整树。
- 上溯根节点后顺序遍历　[Java](../algo-library/src/main/resources/lessons/ct810-tree-successor-inorder.algo) · [C++](../algo-library/src/main/resources/cpp/ct810-tree-successor-inorder.cpp) · [Python](../algo-library/src/main/resources/python/ct810-tree-successor-inorder.py)

## 树旋转

[返回分类索引](#分类索引)

**CT 1059 · 1 次**　[面试题 17.12 · BiNode](https://leetcode.cn/problems/binode-lcci/)　·　简单　·　[题目与示例](QUESTIONS.md#1059-binode)

- **最优解**　逐次右旋消除左子树　[Java](../algo-library/src/main/resources/lessons/ct1059-rotate.algo) · [C++](../algo-library/src/main/resources/cpp/ct1059-rotate.cpp) · [Python](../algo-library/src/main/resources/python/ct1059-rotate.py)
  - 右旋不改变中序次序。把未处理部分的左孩子逐步旋到前面，无左孩子时确定下一个链表节点，线性时间内只用常数额外空间。
- 逆中序传递后缀　[Java](../algo-library/src/main/resources/lessons/ct1059-suffix.algo) · [C++](../algo-library/src/main/resources/cpp/ct1059-suffix.cpp) · [Python](../algo-library/src/main/resources/python/ct1059-suffix.py)

**CT 1112 · 1 次**　[897 · 递增顺序查找树](https://leetcode.cn/problems/increasing-order-search-tree/)　·　简单　·　[题目与示例](QUESTIONS.md#1112-递增顺序查找树)

- **最优解**　逐次右旋消除左子树　[Java](../algo-library/src/main/resources/lessons/ct1112-rotate.algo) · [C++](../algo-library/src/main/resources/cpp/ct1112-rotate.cpp) · [Python](../algo-library/src/main/resources/python/ct1112-rotate.py)
  - 二叉搜索树的中序序列严格递增。每次右旋保留这个顺序，一旦当前根没有左孩子，它就是剩余节点中最小的，可以直接接到右链末端。这样无需另建节点或维护遍历栈。
- 逆中序传递后缀　[Java](../algo-library/src/main/resources/lessons/ct1112-suffix.algo) · [C++](../algo-library/src/main/resources/cpp/ct1112-suffix.cpp) · [Python](../algo-library/src/main/resources/python/ct1112-suffix.py)

## 方向扫描

[返回分类索引](#分类索引)

**CT 1088 · 1 次**　[1222 · 可以攻击国王的皇后](https://leetcode.cn/problems/queens-that-can-attack-the-king/)　·　中等　·　[题目与示例](QUESTIONS.md#1088-可以攻击国王的皇后)

- **最优解**　从国王沿八向观察　[Java](../algo-library/src/main/resources/lessons/ct1088-rays.algo) · [C++](../algo-library/src/main/resources/cpp/ct1088-rays.cpp) · [Python](../algo-library/src/main/resources/python/ct1088-rays.py)
  - 皇后只能沿横线、竖线或对角线攻击。以国王为起点沿八个方向观察，每条射线上最近的一枚皇后就是该方向唯一的威胁。
- 按方向保留最近皇后　[Java](../algo-library/src/main/resources/lessons/ct1088-nearest.algo) · [C++](../algo-library/src/main/resources/cpp/ct1088-nearest.cpp) · [Python](../algo-library/src/main/resources/python/ct1088-nearest.py)

**CT 1118 · 1 次**　[999 · 可以被一步捕获的棋子数](https://leetcode.cn/problems/available-captures-for-rook/)　·　简单　·　[题目与示例](QUESTIONS.md#1118-可以被一步捕获的棋子数)

- **最优解**　从车向四方搜索　[Java](../algo-library/src/main/resources/lessons/ct1118-rays.algo) · [C++](../algo-library/src/main/resources/cpp/ct1118-rays.cpp) · [Python](../algo-library/src/main/resources/python/ct1118-rays.py)
  - 车只能横竖移动，且不能跳过其他棋子。以车为起点沿四条射线分别找到第一个非空位置，就能判断每个方向是否可以吃到兵。
- 扫描相邻非空棋子　[Java](../algo-library/src/main/resources/lessons/ct1118-lines.algo) · [C++](../algo-library/src/main/resources/cpp/ct1118-lines.cpp) · [Python](../algo-library/src/main/resources/python/ct1118-lines.py)

## 拒绝采样

[返回分类索引](#分类索引)

**CT 68 · 97 次**　[470 · 用 Rand7() 实现 Rand10()](https://leetcode.cn/problems/implement-rand10-using-rand7/)　·　中等　·　原新增　·　[题目与示例](QUESTIONS.md#068-用-rand7-实现-rand10)

- **最优解**　余数回收的等概率拒绝采样　[Java](../algo-library/src/main/resources/lessons/rand10.algo) · [C++](../algo-library/src/main/resources/cpp/rand10.cpp) · [Python](../algo-library/src/main/resources/python/rand10.py)
  - 复用前一轮未被接受的均匀状态，再引入新的七进制数位。三种方案都均匀，这个版本平均只需约 2.1933 次 rand7 调用。
- 四十九取四十　[Java](../algo-library/src/main/resources/lessons/rand10-basic.algo) · [C++](../algo-library/src/main/resources/cpp/rand10-basic.cpp) · [Python](../algo-library/src/main/resources/python/rand10-basic.py)
- 独立生成奇偶组和组内位置　[Java](../algo-library/src/main/resources/lessons/rand10-bits.algo) · [C++](../algo-library/src/main/resources/cpp/rand10-bits.cpp) · [Python](../algo-library/src/main/resources/python/rand10-bits.py)

## 基数排序

[返回分类索引](#分类索引)

**CT 77 · 86 次**　[179 · 最大数](https://leetcode.cn/problems/largest-number/)　·　中等　·　原新增　·　[题目与示例](QUESTIONS.md#077-最大数)

- **最优解**　拼接顺序与循环数字稳定基数排序　[Java](../algo-library/src/main/resources/lessons/largest-number.algo) · [C++](../algo-library/src/main/resources/cpp/largest-number.cpp) · [Python](../algo-library/src/main/resources/python/largest-number.py)
  - 本题每个整数的十进制位数有小上界。按循环数字做稳定的分位排序，可把逐对拼接比较改为有限轮线性分桶，代价是额外缓冲。
- 按拼接优先级比较排序　[Java](../algo-library/src/main/resources/lessons/largest-sort.algo) · [C++](../algo-library/src/main/resources/cpp/largest-sort.cpp) · [Python](../algo-library/src/main/resources/python/largest-sort.py)

## 前缀和与哈希

[返回分类索引](#分类索引)

**CT 78 · 85 次**　[560 · 和为 K 的子数组](https://leetcode.cn/problems/subarray-sum-equals-k/)　·　中等　·　[题目与示例](QUESTIONS.md#078-和为-k-的子数组)　·　[代码随想录](https://programmercarl.com/hot100/0560.subarray-sum-equals-k.html)

- **最优解**　前缀和出现次数表　[Java](../algo-library/src/main/resources/lessons/subarray-k.algo) · [C++](../algo-library/src/main/resources/cpp/subarray-k.cpp) · [Python](../algo-library/src/main/resources/python/subarray-k.py)
  - 每次只查询比当前前缀少 k 的历史前缀有多少个。期望线性时间，重复前缀和负数都能直接处理。
- 枚举起点滚动求和　[Java](../algo-library/src/main/resources/lessons/subarray-enum.algo) · [C++](../algo-library/src/main/resources/cpp/subarray-enum.cpp) · [Python](../algo-library/src/main/resources/python/subarray-enum.py)

## 字典树与动态规划

[返回分类索引](#分类索引)

**CT 92 · 72 次**　[139 · 单词拆分](https://leetcode.cn/problems/word-break/)　·　中等　·　[题目与示例](QUESTIONS.md#092-单词拆分)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/0139-word-break.html)

- **最优解**　字典树匹配可达前缀　[Java](../algo-library/src/main/resources/lessons/word-break-trie.algo) · [C++](../algo-library/src/main/resources/cpp/word-break-trie.cpp) · [Python](../algo-library/src/main/resources/python/word-break-trie.py)
  - 字典共享前缀时，从每个可达位置只需沿一条树路径匹配，直到失配或遇到最长词边界。建树多占空间，但避免逐词重复比对。
- 有效前缀可达性　[Java](../algo-library/src/main/resources/lessons/word-break.algo) · [C++](../algo-library/src/main/resources/cpp/word-break.cpp) · [Python](../algo-library/src/main/resources/python/word-break.py)
- 可达位置广搜　[Java](../algo-library/src/main/resources/lessons/word-break-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/word-break-bfs.cpp) · [Python](../algo-library/src/main/resources/python/word-break-bfs.py)

## 后缀自动机

[返回分类索引](#分类索引)

**CT 95 · 71 次**　[718 · 最长重复子数组](https://leetcode.cn/problems/maximum-length-of-repeated-subarray/)　·　中等　·　原新增　·　[题目与示例](QUESTIONS.md#095-最长重复子数组)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/0718-maximum-length-of-repeated-subarray.html)

- **最优解**　短数组建后缀自动机，长数组线性匹配　[Java](../algo-library/src/main/resources/lessons/repeated-subarray.algo) · [C++](../algo-library/src/main/resources/cpp/repeated-subarray.cpp) · [Python](../algo-library/src/main/resources/python/repeated-subarray.py)
  - 值域固定为 0 到 100 时，在较短数组上建后缀自动机后，匹配另一数组的总时间为线性。转移表的常数开销较大，短输入也可用滚动表。
- 滚动最长公共后缀　[Java](../algo-library/src/main/resources/lessons/repeat-table.algo) · [C++](../algo-library/src/main/resources/cpp/repeat-table.cpp) · [Python](../algo-library/src/main/resources/python/repeat-table.py)
- 滑动对齐连续计数　[Java](../algo-library/src/main/resources/lessons/repeat-diagonal.algo) · [C++](../algo-library/src/main/resources/cpp/repeat-diagonal.cpp) · [Python](../algo-library/src/main/resources/python/repeat-diagonal.py)
- 二分长度与滚动哈希核验　[Java](../algo-library/src/main/resources/lessons/repeat-hash.algo) · [C++](../algo-library/src/main/resources/cpp/repeat-hash.cpp) · [Python](../algo-library/src/main/resources/python/repeat-hash.py)

## 记忆化搜索

[返回分类索引](#分类索引)

**CT 123 · 49 次**　[329 · 矩阵中的最长递增路径](https://leetcode.cn/problems/longest-increasing-path-in-a-matrix/)　·　困难　·　[题目与示例](QUESTIONS.md#123-矩阵中的最长递增路径)

- **最优解**　深度优先搜索与记忆化　[Java](../algo-library/src/main/resources/lessons/increasing-grid-path.algo) · [C++](../algo-library/src/main/resources/cpp/increasing-grid-path.cpp) · [Python](../algo-library/src/main/resources/python/increasing-grid-path.py)
  - 从每个起点试走向更大的相邻格。记下每一格出发的最长长度，后续遇到同一格直接复用。每条边都严格上升，不可能构成环。
- 按出度逐层剥离　[Java](../algo-library/src/main/resources/lessons/increasing-grid-layers.algo) · [C++](../algo-library/src/main/resources/cpp/increasing-grid-layers.cpp) · [Python](../algo-library/src/main/resources/python/increasing-grid-layers.py)

## 数位动态规划

[返回分类索引](#分类索引)

**CT 232 · 20 次**　[902 · 最大为 N 的数字组合](https://leetcode.cn/problems/numbers-at-most-n-given-digit-set/)　·　困难　·　[题目与示例](QUESTIONS.md#232-最大为-n-的数字组合)

- **最优解**　紧贴上界的数位递推　[Java](../algo-library/src/main/resources/lessons/at-most-digits.algo) · [C++](../algo-library/src/main/resources/cpp/at-most-digits.cpp) · [Python](../algo-library/src/main/resources/python/at-most-digits.py)
  - 逐位向后推进。维护两类数量，已经小于当前上界前缀的合法数，以及恰好等于这个前缀的可行性。较短的数字也通过本轮新开的一位数计入。已有的小前缀可以任选一位续写。
- 按长度与首个不同位计数　[Java](../algo-library/src/main/resources/lessons/at-most-power-blocks.algo) · [C++](../algo-library/src/main/resources/cpp/at-most-power-blocks.cpp) · [Python](../algo-library/src/main/resources/python/at-most-power-blocks.py)

## 牛顿迭代

[返回分类索引](#分类索引)

**CT 401 · 8 次**　[补充题20 · 关联练习 69 · 立方根](https://leetcode.cn/problems/sqrtx/)　·　中等　·　[题目与示例](QUESTIONS.md#401-立方根)

- **最优解**　牛顿迭代求实根　[Java](../algo-library/src/main/resources/lessons/cube-root-newton.algo) · [C++](../algo-library/src/main/resources/cpp/cube-root-newton.cpp) · [Python](../algo-library/src/main/resources/python/cube-root-newton.py)
  - 先取绝对值。对三次方减目标值的函数作切线，用切线与横轴的交点更新估计。初值取一和绝对值中较大者，收敛后恢复符号。在正数区间三次函数递增且凸。
- 利用单调性二分实数区间　[Java](../algo-library/src/main/resources/lessons/cube-root-bisect.algo) · [C++](../algo-library/src/main/resources/cpp/cube-root-bisect.cpp) · [Python](../algo-library/src/main/resources/python/cube-root-bisect.py)

## 组合数学

[返回分类索引](#分类索引)

**CT 423 · 7 次**　[119 · 杨辉三角 II](https://leetcode.cn/problems/pascals-triangle-ii/)　·　简单　·　[题目与示例](QUESTIONS.md#423-杨辉三角-ii)

- **最优解**　相邻组合数递推　[Java](../algo-library/src/main/resources/lessons/pascal-row-combinations.algo) · [C++](../algo-library/src/main/resources/cpp/pascal-row-combinations.cpp) · [Python](../algo-library/src/main/resources/python/pascal-row-combinations.py)
  - 第 n 行的第 k 个下标对应从 n 项选 k 项的组合数。从左端的一开始，根据相邻两项的比值，用上一项乘 n−k+1 再除以 k。相邻组合数展开阶乘后抵消公共因子，只剩比例 (n−k+1)/k。
- 单行从右向左更新　[Java](../algo-library/src/main/resources/lessons/pascal-row-reverse.algo) · [C++](../algo-library/src/main/resources/cpp/pascal-row-reverse.cpp) · [Python](../algo-library/src/main/resources/python/pascal-row-reverse.py)

## 槽位计数

[返回分类索引](#分类索引)

**CT 442 · 6 次**　[331 · 验证二叉树的前序序列化](https://leetcode.cn/problems/verify-preorder-serialization-of-a-binary-tree/)　·　中等　·　[题目与示例](QUESTIONS.md#442-验证二叉树的前序序列化)

- **最优解**　剩余孩子位置计数　[Java](../algo-library/src/main/resources/lessons/serialization-slots.algo) · [C++](../algo-library/src/main/resources/cpp/serialization-slots.cpp) · [Python](../algo-library/src/main/resources/python/serialization-slots.py)
  - 从根节点需要一个位置开始。每读入一个标记就消耗一个位置，非空节点还会提供两个新位置。若还有输入而可用位置为零，立即判错，最终必须正好归零。未处理的孩子位置恰好是后续可以合法接入的标记数量。
- 栈上归约完整子树　[Java](../algo-library/src/main/resources/lessons/serialization-collapse.algo) · [C++](../algo-library/src/main/resources/cpp/serialization-collapse.cpp) · [Python](../algo-library/src/main/resources/python/serialization-collapse.py)

## 蓄水池抽样

[返回分类索引](#分类索引)

**CT 444 · 6 次**　[382 · 链表随机节点](https://leetcode.cn/problems/linked-list-random-node/)　·　中等　·　[题目与示例](QUESTIONS.md#444-链表随机节点)

- **最优解**　单个蓄水池在线替换　[Java](../algo-library/src/main/resources/lessons/random-node-reservoir.algo) · [C++](../algo-library/src/main/resources/cpp/random-node-reservoir.cpp) · [Python](../algo-library/src/main/resources/python/random-node-reservoir.py)
  - 访问第 i 个节点时，用 1/i 的概率把答案改成当前值，其他情况保留旧值。随机输入把每次等概率选择记录成一个签号，零代表接受。处理完 i−1 个节点时，旧节点各以 1/(i−1) 的概率被选。
- 先存下标表再按签号定位　[Java](../algo-library/src/main/resources/lessons/random-node-index.algo) · [C++](../algo-library/src/main/resources/cpp/random-node-index.cpp) · [Python](../algo-library/src/main/resources/python/random-node-index.py)

## 欧拉路径

[返回分类索引](#分类索引)

**CT 630 · 3 次**　[332 · 重新安排行程](https://leetcode.cn/problems/reconstruct-itinerary/)　·　困难　·　[题目与示例](QUESTIONS.md#630-重新安排行程)　·　[代码随想录](https://programmercarl.com/algo/other/0332-reconstruct-itinerary.html)

- **最优解**　欧拉路径逆序拼接　[Java](../algo-library/src/main/resources/lessons/ct630-postorder.algo) · [C++](../algo-library/src/main/resources/cpp/ct630-postorder.cpp) · [Python](../algo-library/src/main/resources/python/ct630-postorder.py)
  - 在每个出发地按字典序取票，走到无票可用时逆序收集机场。利用欧拉路径性质把死路放到行程末尾，省去反复试错。
- 逐票试走与回退　[Java](../algo-library/src/main/resources/lessons/ct630-search.algo) · [C++](../algo-library/src/main/resources/cpp/ct630-search.cpp) · [Python](../algo-library/src/main/resources/python/ct630-search.py)

## 区间合并

[返回分类索引](#分类索引)

**CT 646 · 3 次**　[759 · 员工空闲时间](https://leetcode.cn/problems/employee-free-time/)　·　困难　·　[题目与示例](QUESTIONS.md#646-员工空闲时间)

- **最优解**　合并忙碌时段　[Java](../algo-library/src/main/resources/lessons/ct646-merge.algo) · [C++](../algo-library/src/main/resources/cpp/ct646-merge.cpp) · [Python](../algo-library/src/main/resources/python/ct646-merge.py)
  - 把所有员工的忙碌时段按开始时间排序，只记录目前覆盖到的最右端点。公共空闲时间恰好是合并后相邻忙碌段之间的空隙。
- 时间差分扫描　[Java](../algo-library/src/main/resources/lessons/ct646-delta.algo) · [C++](../algo-library/src/main/resources/cpp/ct646-delta.cpp) · [Python](../algo-library/src/main/resources/python/ct646-delta.py)

## 构造

[返回分类索引](#分类索引)

**CT 693 · 2 次**　[667 · 优美的排列 II](https://leetcode.cn/problems/beautiful-arrangement-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#693-优美的排列-ii)

- **最优解**　小区间两端交替　[Java](../algo-library/src/main/resources/lessons/ct693-ends.algo) · [C++](../algo-library/src/main/resources/cpp/ct693-ends.cpp) · [Python](../algo-library/src/main/resources/python/ct693-ends.py)
  - 把前 K 加一项从两端交替取数，可以直接制造 K 种连续递减的差值。剩余数字接成单位步长的连续段，只需线性构造。
- 逐次翻转后缀　[Java](../algo-library/src/main/resources/lessons/ct693-flip.algo) · [C++](../algo-library/src/main/resources/cpp/ct693-flip.cpp) · [Python](../algo-library/src/main/resources/python/ct693-flip.py)

## 最长递增子序列

[返回分类索引](#分类索引)

**CT 716 · 2 次**　[面试题 17.08 · 马戏团人塔](https://leetcode.cn/problems/circus-tower-lcci/)　·　中等　·　[题目与示例](QUESTIONS.md#716-马戏团人塔)

- **最优解**　同高逆序与二分维护末尾体重　[Java](../algo-library/src/main/resources/lessons/ct716-tails.algo) · [C++](../algo-library/src/main/resources/cpp/ct716-tails.cpp) · [Python](../algo-library/src/main/resources/python/ct716-tails.py)
  - 先按身高升序排列，同高时按体重降序排列。严格增加的体重序列自然不会同时选择两个同高的人，再用二分更新每个长度下最小的末尾体重。
- 以每名队员为底递推塔高　[Java](../algo-library/src/main/resources/lessons/ct716-tower.algo) · [C++](../algo-library/src/main/resources/cpp/ct716-tower.cpp) · [Python](../algo-library/src/main/resources/python/ct716-tower.py)

## 依赖图

[返回分类索引](#分类索引)

**CT 730 · 2 次**　[631 · 设计 Excel 求和公式](https://leetcode.cn/problems/design-excel-sum-formula/)　·　困难　·　[题目与示例](QUESTIONS.md#730-设计-excel-求和公式)

- **最优解**　查询时栈式求值　[Java](../algo-library/src/main/resources/lessons/ct730-lazy.algo) · [C++](../algo-library/src/main/resources/cpp/ct730-lazy.cpp) · [Python](../algo-library/src/main/resources/python/ct730-lazy.py)
  - 把常量和引用分开保存，读取时只展开目标单元格的依赖，并在本次查询中缓存已算结果。旧公式被重写时直接替换即可避免增量传播遗漏。
- 逐层同步重算　[Java](../algo-library/src/main/resources/lessons/ct730-levels.algo) · [C++](../algo-library/src/main/resources/cpp/ct730-levels.cpp) · [Python](../algo-library/src/main/resources/python/ct730-levels.py)

## 候选消除

[返回分类索引](#分类索引)

**CT 748 · 2 次**　[277 · 搜寻名人](https://leetcode.cn/problems/find-the-celebrity/)　·　中等　·　[题目与示例](QUESTIONS.md#748-搜寻名人)

- **最优解**　逐人淘汰候选　[Java](../algo-library/src/main/resources/lessons/ct748-candidate.algo) · [C++](../algo-library/src/main/resources/cpp/ct748-candidate.cpp) · [Python](../algo-library/src/main/resources/python/ct748-candidate.py)
  - 询问一个人是否认识另一个人，必然可以淘汰其中一人。顺序比较后只剩一个候选，再逐项验证即可把关系查询次数降到线性。
- 统计认识关系　[Java](../algo-library/src/main/resources/lessons/ct748-degree.algo) · [C++](../algo-library/src/main/resources/cpp/ct748-degree.cpp) · [Python](../algo-library/src/main/resources/python/ct748-degree.py)

## 顺序统计

[返回分类索引](#分类索引)

**CT 749 · 2 次**　[176 · 第二高的薪水](https://leetcode.cn/problems/second-highest-salary/)　·　简单　·　[题目与示例](QUESTIONS.md#749-第二高的薪水)

- **最优解**　两个不同最大值　[Java](../algo-library/src/main/resources/lessons/ct749-top.algo) · [C++](../algo-library/src/main/resources/cpp/ct749-top.cpp) · [Python](../algo-library/src/main/resources/python/ct749-top.py) · [SQL](../algo-library/src/main/resources/sql/ct749-top.sql)
  - 只需维护最高和严格次高两个不同的工资，无需排序整个表。用低于所有合法值的宽整数作哨兵，同时覆盖负值和极端工资。
- 排序后跳过重复　[Java](../algo-library/src/main/resources/lessons/ct749-ordered.algo) · [C++](../algo-library/src/main/resources/cpp/ct749-ordered.cpp) · [Python](../algo-library/src/main/resources/python/ct749-ordered.py) · [SQL](../algo-library/src/main/resources/sql/ct749-ordered.sql)

## 倍增

[返回分类索引](#分类索引)

**CT 773 · 2 次**　[1483 · 树节点的第 K 个祖先](https://leetcode.cn/problems/kth-ancestor-of-a-tree-node/)　·　困难　·　[题目与示例](QUESTIONS.md#773-树节点的第-k-个祖先)

- **最优解**　二进制倍增跳转　[Java](../algo-library/src/main/resources/lessons/ct773-lift.algo) · [C++](../algo-library/src/main/resources/cpp/ct773-lift.cpp) · [Python](../algo-library/src/main/resources/python/ct773-lift.py)
  - 多组查询共享同一棵树。先为每个节点保存向上走一、二、四等步后的祖先。查询时按 k 的二进制位组合跳跃，单次只需对数步。
- 沿父节点逐步上行　[Java](../algo-library/src/main/resources/lessons/ct773-walk.algo) · [C++](../algo-library/src/main/resources/cpp/ct773-walk.cpp) · [Python](../algo-library/src/main/resources/python/ct773-walk.py)

## 概率动态规划

[返回分类索引](#分类索引)

**CT 795 · 2 次**　[688 · “马”在棋盘上的概率](https://leetcode.cn/problems/knight-probability-in-chessboard/)　·　中等　·　[题目与示例](QUESTIONS.md#795-马在棋盘上的概率)

- **最优解**　逆推各格存活率　[Java](../algo-library/src/main/resources/lessons/ct795-survival.algo) · [C++](../algo-library/src/main/resources/cpp/ct795-survival.cpp) · [Python](../algo-library/src/main/resources/python/ct795-survival.py)
  - 从剩余步数为零时的必然存活出发，每增加一步只需平均八个下一格的存活概率。越界方向贡献零，仍要计入分母。
- 正推路径计数　[Java](../algo-library/src/main/resources/lessons/ct795-paths.algo) · [C++](../algo-library/src/main/resources/cpp/ct795-paths.cpp) · [Python](../algo-library/src/main/resources/python/ct795-paths.py)

## 换根动态规划

[返回分类索引](#分类索引)

**CT 820 · 2 次**　[834 · 树中距离之和](https://leetcode.cn/problems/sum-of-distances-in-tree/)　·　困难　·　[题目与示例](QUESTIONS.md#820-树中距离之和)

- **最优解**　子树计数与换根　[Java](../algo-library/src/main/resources/lessons/ct820-reroot.algo) · [C++](../algo-library/src/main/resources/cpp/ct820-reroot.cpp) · [Python](../algo-library/src/main/resources/python/ct820-reroot.py)
  - 把根沿一条边移动时，一侧所有点都近一步，其余点都远一步。先求子树大小和零号点答案，就能按父子顺序在线性时间内推出所有答案。
- 逐点分层求和　[Java](../algo-library/src/main/resources/lessons/ct820-distances.algo) · [C++](../algo-library/src/main/resources/cpp/ct820-distances.cpp) · [Python](../algo-library/src/main/resources/python/ct820-distances.py)

## 图遍历

[返回分类索引](#分类索引)

**CT 833 · 2 次**　[457 · 环形数组循环](https://leetcode.cn/problems/circular-array-loop/)　·　中等　·　[题目与示例](QUESTIONS.md#833-环形数组循环)

- **最优解**　逐轮路径标记　[Java](../algo-library/src/main/resources/lessons/ct833-marks.algo) · [C++](../algo-library/src/main/resources/cpp/ct833-marks.cpp) · [Python](../algo-library/src/main/resources/python/ct833-marks.py)
  - 每个位置只有一条跳转，先去掉自环和跨方向跳转。遍历时给本轮经过的位置打上同一编号，遇到当前编号便能确认存在同向的非平凡环。
- 剥离零入度顶点　[Java](../algo-library/src/main/resources/lessons/ct833-peel.algo) · [C++](../algo-library/src/main/resources/cpp/ct833-peel.cpp) · [Python](../algo-library/src/main/resources/python/ct833-peel.py)

## 前缀和与二分查找

[返回分类索引](#分类索引)

**CT 909 · 1 次**　[497 · 非重叠矩形中的随机点](https://leetcode.cn/problems/random-point-in-non-overlapping-rectangles/)　·　中等　·　[题目与示例](QUESTIONS.md#909-非重叠矩形中的随机点)

- **最优解**　整点前缀和与二分　[Java](../algo-library/src/main/resources/lessons/ct909-binary.algo) · [C++](../algo-library/src/main/resources/cpp/ct909-binary.cpp) · [Python](../algo-library/src/main/resources/python/ct909-binary.py)
  - 每个矩形的权重是含边界的整点数。把所有整点连续编号，实际 pick 均匀抽取一个票号，二分定位矩形后再按行列还原，整个过程无需展开整点。
- 逐块扣除点数　[Java](../algo-library/src/main/resources/lessons/ct909-subtract.algo) · [C++](../algo-library/src/main/resources/cpp/ct909-subtract.cpp) · [Python](../algo-library/src/main/resources/python/ct909-subtract.py)

## 极角排序

[返回分类索引](#分类索引)

**CT 954 · 1 次**　[1610 · 可见点的最大数目](https://leetcode.cn/problems/maximum-number-of-visible-points/)　·　困难　·　[题目与示例](QUESTIONS.md#954-可见点的最大数目)

- **最优解**　极角排序与双指针　[Java](../algo-library/src/main/resources/lessons/ct954-window.algo) · [C++](../algo-library/src/main/resources/cpp/ct954-window.cpp) · [Python](../algo-library/src/main/resources/python/ct954-window.py)
  - 将每个非重合点化为相对观察者的极角。排序后把角度再复制一圈，就能用滑动窗口处理跨过零度的观察范围，同位置的点独立加入答案。
- 枚举边界射线　[Java](../algo-library/src/main/resources/lessons/ct954-rays.algo) · [C++](../algo-library/src/main/resources/cpp/ct954-rays.cpp) · [Python](../algo-library/src/main/resources/python/ct954-rays.py)

## 凸包与二分查找

[返回分类索引](#分类索引)

**CT 956 · 1 次**　[644 · 最大平均子段和 II](https://leetcode.cn/problems/maximum-average-subarray-ii/)　·　困难　·　[题目与示例](QUESTIONS.md#956-最大平均子段和-ii)

- **最优解**　前缀点下凸包与斜率二分　[Java](../algo-library/src/main/resources/lessons/ct956-hull.algo) · [C++](../algo-library/src/main/resources/cpp/ct956-hull.cpp) · [Python](../algo-library/src/main/resources/python/ct956-hull.py)
  - 每段平均数都是两前缀点连线的斜率。扫描右端时维护满足最短长度的左端点下凸包，利用相邻边斜率递增的性质二分寻找最大斜率，全程可用整数比较。
- 枚举起点增量求和　[Java](../algo-library/src/main/resources/lessons/ct956-scan.algo) · [C++](../algo-library/src/main/resources/cpp/ct956-scan.cpp) · [Python](../algo-library/src/main/resources/python/ct956-scan.py)

## 有序集合

[返回分类索引](#分类索引)

**CT 958 · 1 次**　[363 · 矩形区域不超过 K 的最大数值和](https://leetcode.cn/problems/max-sum-of-rectangle-no-larger-than-k/)　·　困难　·　[题目与示例](QUESTIONS.md#958-矩形区域不超过-k-的最大数值和)

- **最优解**　压缩列和与有序前缀　[Java](../algo-library/src/main/resources/lessons/ct958-ordered.algo) · [C++](../algo-library/src/main/resources/cpp/ct958-ordered.cpp) · [Python](../algo-library/src/main/resources/python/ct958-ordered.py)
  - 固定上下边界后，矩形和就等于一段列和。对当前前缀值在有序集合中查找不小于它减 K 的最小旧前缀，即可得到以当前列结尾的最大可行和。
- 二维前缀和枚举边界　[Java](../algo-library/src/main/resources/lessons/ct958-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/ct958-prefix.cpp) · [Python](../algo-library/src/main/resources/python/ct958-prefix.py)

## 贡献统计

[返回分类索引](#分类索引)

**CT 966 · 1 次**　[828 · 统计子串中的唯一字符](https://leetcode.cn/problems/count-unique-characters-of-all-substrings-of-a-given-string/)　·　困难　·　[题目与示例](QUESTIONS.md#966-统计子串中的唯一字符)

- **最优解**　按位置乘左右选择数　[Java](../algo-library/src/main/resources/lessons/ct966-span.algo) · [C++](../algo-library/src/main/resources/cpp/ct966-span.cpp) · [Python](../algo-library/src/main/resources/python/ct966-span.py)
  - 对一个字母的当前出现，合法子串左端只能在上一次出现之后，右端只能在下一次出现之前。两种选择独立，乘起来就是该位置贡献的次数。
- 按右端滚动维护贡献　[Java](../algo-library/src/main/resources/lessons/ct966-ending.algo) · [C++](../algo-library/src/main/resources/cpp/ct966-ending.cpp) · [Python](../algo-library/src/main/resources/python/ct966-ending.py)

## 字符串匹配

[返回分类索引](#分类索引)

**CT 967 · 1 次**　[面试题 01.09 · 字符串轮转](https://leetcode.cn/problems/string-rotation-lcci/)　·　简单　·　[题目与示例](QUESTIONS.md#967-字符串轮转)

- **最优解**　拼接后查找一次　[Java](../algo-library/src/main/resources/lessons/ct967-double.algo) · [C++](../algo-library/src/main/resources/cpp/ct967-double.cpp) · [Python](../algo-library/src/main/resources/python/ct967-double.py)
  - 若将一个字符串首尾相接，所有轮转都变成连续窗口。长度相等后只需要在双份原串上查找一次目标串。
- 枚举切点循环核对　[Java](../algo-library/src/main/resources/lessons/ct967-offset.algo) · [C++](../algo-library/src/main/resources/cpp/ct967-offset.cpp) · [Python](../algo-library/src/main/resources/python/ct967-offset.py)

## 因数分解

[返回分类索引](#分类索引)

**CT 991 · 1 次**　[1390 · 四因数](https://leetcode.cn/problems/four-divisors/)　·　中等　·　[题目与示例](QUESTIONS.md#991-四因数)

- **最优解**　平方根内配对因数　[Java](../algo-library/src/main/resources/lessons/ct991-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/ct991-pairs.cpp) · [Python](../algo-library/src/main/resources/python/ct991-pairs.py)
  - 正因数可以按乘积等于原数配成对。枚举到平方根便能同时得到小因数和大因数，数清不同因数后只汇总恰好四个的项。
- 质因数指数分类　[Java](../algo-library/src/main/resources/lessons/ct991-factors.algo) · [C++](../algo-library/src/main/resources/cpp/ct991-factors.cpp) · [Python](../algo-library/src/main/resources/python/ct991-factors.py)

## 传递闭包

[返回分类索引](#分类索引)

**CT 1002 · 1 次**　[1462 · 课程安排 IV](https://leetcode.cn/problems/course-schedule-iv/)　·　中等　·　[题目与示例](QUESTIONS.md#1002-课程安排-iv)

- **最优解**　逐点扩展可达矩阵　[Java](../algo-library/src/main/resources/lessons/ct1002-floyd.algo) · [C++](../algo-library/src/main/resources/cpp/ct1002-floyd.cpp) · [Python](../algo-library/src/main/resources/python/ct1002-floyd.py)
  - 同一组课程要回答多次查询。按照允许中转的课程编号逐轮扩展可达关系，所有查询都可以直接查表。
- 逐问广度优先搜索　[Java](../algo-library/src/main/resources/lessons/ct1002-search.algo) · [C++](../algo-library/src/main/resources/cpp/ct1002-search.cpp) · [Python](../algo-library/src/main/resources/python/ct1002-search.py)

## 有序映射

[返回分类索引](#分类索引)

**CT 1057 · 1 次**　[181 · 超过经理收入的员工](https://leetcode.cn/problems/employees-earning-more-than-their-managers/)　·　简单　·　[题目与示例](QUESTIONS.md#1057-超过经理收入的员工)

- **最优解**　按编号建索引并关联　[Java](../algo-library/src/main/resources/lessons/ct1057-index.algo) · [C++](../algo-library/src/main/resources/cpp/ct1057-index.cpp) · [Python](../algo-library/src/main/resources/python/ct1057-index.py) · [SQL](../algo-library/src/main/resources/sql/ct1057-index.sql)
  - 同一员工表分别扮演员工和经理两种角色。按编号建立有序索引后，可直接定位每位员工的直属经理，并按要求的编号顺序输出。
- 枚举行对再排序　[Java](../algo-library/src/main/resources/lessons/ct1057-pairs.algo) · [C++](../algo-library/src/main/resources/cpp/ct1057-pairs.cpp) · [Python](../algo-library/src/main/resources/python/ct1057-pairs.py) · [SQL](../algo-library/src/main/resources/sql/ct1057-pairs.sql)

## 二维树状数组

[返回分类索引](#分类索引)

**CT 1063 · 1 次**　[308 · 二维区域和检索 - 可变](https://leetcode.cn/problems/range-sum-query-2d-mutable/)　·　困难　·　[题目与示例](QUESTIONS.md#1063-二维区域和检索---可变)

- **最优解**　二维树状数组　[Java](../algo-library/src/main/resources/lessons/ct1063-bit.algo) · [C++](../algo-library/src/main/resources/cpp/ct1063-bit.cpp) · [Python](../algo-library/src/main/resources/python/ct1063-bit.py)
  - 单点修改会影响许多前缀。二维树状数组用二进制分块压缩每个前缀，修改和查询都只需沿两条坐标轴各经过对数个位置。
- 每行独立前缀和　[Java](../algo-library/src/main/resources/lessons/ct1063-rows.algo) · [C++](../algo-library/src/main/resources/cpp/ct1063-rows.cpp) · [Python](../algo-library/src/main/resources/python/ct1063-rows.py)

## 二分图最大匹配

[返回分类索引](#分类索引)

**CT 1130 · 1 次**　[LCP 04 · 覆盖](https://leetcode.cn/problems/broken-board-dominoes/)　·　困难　·　[题目与示例](QUESTIONS.md#1130-覆盖)

- **最优解**　二分图交替增广　[Java](../algo-library/src/main/resources/lessons/ct1130-augment.algo) · [C++](../algo-library/src/main/resources/cpp/ct1130-augment.cpp) · [Python](../algo-library/src/main/resources/python/ct1130-augment.py)
  - 棋盘按行列和奇偶分色，每张骨牌恰占相邻的两个异色格。不重叠放置对应二分图匹配，沿增广路重排已放骨牌可以逐次增加数量。
- 逐格轮廓动态规划　[Java](../algo-library/src/main/resources/lessons/ct1130-profile.algo) · [C++](../algo-library/src/main/resources/cpp/ct1130-profile.cpp) · [Python](../algo-library/src/main/resources/python/ct1130-profile.py)
