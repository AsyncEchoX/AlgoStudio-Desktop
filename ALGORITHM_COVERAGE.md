# 算法覆盖清单

本次构建有 **168 个独立课例**，共 844 组内置样例，18318 个语义步骤，3822 次可触发的预测，另有 18816 组跨语言随机输入。多专题引用和两种编程语言均不重复计数。

## 核对方式

- 运行列的两项依次为 Java 21 和 C++20。✓ 表示内置样例全部相符，程序及短模板的独立构建验证见[测试报告](TEST_REPORT.md)。有限样例无法证明所有输入都正确。
- 动画列记录非空画布帧数 / 总帧数。逐项检查步骤解释、复杂度和边界说明。输入列表示提供可编辑的输入格式，随机列是实际通过的非固定输入数。
- 同步列记录样例触达的不重复 Java / C++ 行数。每个事件都有解释、源码行和中文注释。同一行可以触发多次事件。预测列记录所有样例中的可答题次数。
- 样例列是内置用例数，额外边界列统计补充的边界、Unicode、空值及应拒绝的输入。自动化结果源于原生交叉测试，详见[逐课结果](docs/reports/cpp-parity.tsv)。
- 点击题号访问力扣。标有“练习”的是延伸题，可能只共享一个知识点。题单归属见下方独立核对表。源码链接指向带埋点的 Java 课件和带行号映射的 C++ 课件，干净源码可从练习包或应用中导出。

## 按专题查找

### A · 基础算法（27）

| 课例 | 力扣 | Java / C++ | 动画帧 | 输入 | 解释 | 复杂度 | 边界说明 | 样例 | 额外边界 | 同步行 | 预测 | 随机 | 自动化 | 源码 |
|---|---|---|---:|---|---|---|---|---:|---:|---:|---:|---:|---|---|
| 数组插入与删除 | [力扣练习 27](https://leetcode.cn/problems/remove-element/) | ✓ / ✓ | 105/105 | ✓ | ✓ | ✓ | ✓ | 6 | 8 | 17/17 | 12 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/array-editor.algo) / [C++](algo-library/src/main/resources/cpp/array-editor.cpp) |
| 二分查找 | [力扣 704](https://leetcode.cn/problems/binary-search/) | ✓ / ✓ | 60/60 | ✓ | ✓ | ✓ | ✓ | 6 | 6 | 7/7 | 18 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/binary.algo) / [C++](algo-library/src/main/resources/cpp/binary.cpp) |
| 冒泡排序 | [力扣练习 912](https://leetcode.cn/problems/sort-an-array/) | ✓ / ✓ | 78/78 | ✓ | ✓ | ✓ | ✓ | 6 | 5 | 6/6 | 26 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/bubble.algo) / [C++](algo-library/src/main/resources/cpp/bubble.cpp) |
| 离散化 | [力扣练习 1331](https://leetcode.cn/problems/rank-transform-of-an-array/) | ✓ / ✓ | 36/36 | ✓ | ✓ | ✓ | ✓ | 4 | 5 | 5/5 | 10 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/compress.algo) / [C++](algo-library/src/main/resources/cpp/compress.cpp) |
| 差分数组 | [力扣练习 1109](https://leetcode.cn/problems/corporate-flight-bookings/) | ✓ / ✓ | 36/36 | ✓ | ✓ | ✓ | ✓ | 4 | 3 | 6/6 | 12 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/difference.algo) / [C++](algo-library/src/main/resources/cpp/difference.cpp) |
| 堆排序 | [力扣 912](https://leetcode.cn/problems/sort-an-array/) | ✓ / ✓ | 85/85 | ✓ | ✓ | ✓ | ✓ | 6 | 5 | 6/6 | 12 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/heap-sort.algo) / [C++](algo-library/src/main/resources/cpp/heap-sort.cpp) |
| 插入排序 | [力扣练习 912](https://leetcode.cn/problems/sort-an-array/) | ✓ / ✓ | 86/86 | ✓ | ✓ | ✓ | ✓ | 6 | 5 | 7/7 | 12 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/insertion.algo) / [C++](algo-library/src/main/resources/cpp/insertion.cpp) |
| KMP 字符串匹配 | [力扣 28](https://leetcode.cn/problems/find-the-index-of-the-first-occurrence-in-a-string/) | ✓ / ✓ | 76/76 | ✓ | ✓ | ✓ | ✓ | 6 | 9 | 10/10 | 10 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/kmp.algo) / [C++](algo-library/src/main/resources/cpp/kmp.cpp) |
| 顺序查找 | [力扣练习 704](https://leetcode.cn/problems/binary-search/) | ✓ / ✓ | 18/18 | ✓ | ✓ | ✓ | ✓ | 4 | 5 | 4/4 | 6 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/linear.algo) / [C++](algo-library/src/main/resources/cpp/linear.cpp) |
| 最长递增子序列 | [力扣 300](https://leetcode.cn/problems/longest-increasing-subsequence/) | ✓ / ✓ | 171/171 | ✓ | ✓ | ✓ | ✓ | 5 | 7 | 11/11 | 20 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/lis.algo) / [C++](algo-library/src/main/resources/cpp/lis.cpp) |
| lowerBound · 左边界 | [力扣练习 35](https://leetcode.cn/problems/search-insert-position/) | ✓ / ✓ | 60/60 | ✓ | ✓ | ✓ | ✓ | 6 | 6 | 7/7 | 18 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/lower.algo) / [C++](algo-library/src/main/resources/cpp/lower.cpp) |
| 寻找两个正序数组的中位数 | [力扣 4](https://leetcode.cn/problems/median-of-two-sorted-arrays/) | ✓ / ✓ | 46/46 | ✓ | ✓ | ✓ | ✓ | 6 | 4 | 7/7 | 11 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/median-two.algo) / [C++](algo-library/src/main/resources/cpp/median-two.cpp) |
| 合并区间 | [力扣 56](https://leetcode.cn/problems/merge-intervals/) | ✓ / ✓ | 56/56 | ✓ | ✓ | ✓ | ✓ | 5 | 1 | 7/7 | 17 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/merge-intervals.algo) / [C++](algo-library/src/main/resources/cpp/merge-intervals.cpp) |
| 归并排序 | [力扣 912](https://leetcode.cn/problems/sort-an-array/) | ✓ / ✓ | 207/207 | ✓ | ✓ | ✓ | ✓ | 6 | 5 | 10/10 | 35 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/merge.algo) / [C++](algo-library/src/main/resources/cpp/merge.cpp) |
| 二维前缀和 | [力扣练习 304](https://leetcode.cn/problems/range-sum-query-2d-immutable/) | ✓ / ✓ | 38/38 | ✓ | ✓ | ✓ | ✓ | 4 | 3 | 4/4 | 13 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/prefix-grid.algo) / [C++](algo-library/src/main/resources/cpp/prefix-grid.cpp) |
| 前缀和 | [力扣练习 303](https://leetcode.cn/problems/range-sum-query-immutable/) | ✓ / ✓ | 21/21 | ✓ | ✓ | ✓ | ✓ | 4 | 3 | 3/3 | 9 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/prefix.algo) / [C++](algo-library/src/main/resources/cpp/prefix.cpp) |
| 除了自身以外数组的乘积 | [力扣 238](https://leetcode.cn/problems/product-of-array-except-self/) | ✓ / ✓ | 66/66 | ✓ | ✓ | ✓ | ✓ | 6 | 6 | 8/8 | 27 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/product-except.algo) / [C++](algo-library/src/main/resources/cpp/product-except.cpp) |
| 快速排序 | [力扣 912](https://leetcode.cn/problems/sort-an-array/) | ✓ / ✓ | 134/134 | ✓ | ✓ | ✓ | ✓ | 4 | 5 | 12/12 | 24 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/quick.algo) / [C++](algo-library/src/main/resources/cpp/quick.cpp) |
| 查找元素的第一个和最后一个位置 | [力扣 34](https://leetcode.cn/problems/find-first-and-last-position-of-element-in-sorted-array/) | ✓ / ✓ | 76/76 | ✓ | ✓ | ✓ | ✓ | 5 | 6 | 7/7 | 18 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/range-search.algo) / [C++](algo-library/src/main/resources/cpp/range-search.cpp) |
| 寻找旋转排序数组中的最小值 | [力扣 153](https://leetcode.cn/problems/find-minimum-in-rotated-sorted-array/) | ✓ / ✓ | 28/28 | ✓ | ✓ | ✓ | ✓ | 4 | 3 | 4/4 | 8 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/rotated-min.algo) / [C++](algo-library/src/main/resources/cpp/rotated-min.cpp) |
| 搜索旋转排序数组 | [力扣 33](https://leetcode.cn/problems/search-in-rotated-sorted-array/) | ✓ / ✓ | 33/33 | ✓ | ✓ | ✓ | ✓ | 5 | 3 | 7/7 | 8 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/rotated.algo) / [C++](algo-library/src/main/resources/cpp/rotated.cpp) |
| 搜索二维矩阵 · 左闭右开二分 | [力扣 74](https://leetcode.cn/problems/search-a-2d-matrix/) | ✓ / ✓ | 57/57 | ✓ | ✓ | ✓ | ✓ | 6 | 2 | 6/6 | 26 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/search-matrix.algo) / [C++](algo-library/src/main/resources/cpp/search-matrix.cpp) |
| 选择排序 | [力扣练习 912](https://leetcode.cn/problems/sort-an-array/) | ✓ / ✓ | 76/76 | ✓ | ✓ | ✓ | ✓ | 6 | 5 | 6/6 | 30 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/selection.algo) / [C++](algo-library/src/main/resources/cpp/selection.cpp) |
| 只出现一次的数字 | [力扣 136](https://leetcode.cn/problems/single-number/) | ✓ / ✓ | 45/45 | ✓ | ✓ | ✓ | ✓ | 5 | 1 | 4/4 | 15 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/single-number.algo) / [C++](algo-library/src/main/resources/cpp/single-number.cpp) |
| 螺旋矩阵 | [力扣 54](https://leetcode.cn/problems/spiral-matrix/) | ✓ / ✓ | 58/58 | ✓ | ✓ | ✓ | ✓ | 5 | 2 | 10/10 | 27 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/spiral-matrix.algo) / [C++](algo-library/src/main/resources/cpp/spiral-matrix.cpp) |
| 和为 K 的子数组 | [力扣 560](https://leetcode.cn/problems/subarray-sum-equals-k/) | ✓ / ✓ | 59/59 | ✓ | ✓ | ✓ | ✓ | 5 | 5 | 6/6 | 11 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/subarray-k.algo) / [C++](algo-library/src/main/resources/cpp/subarray-k.cpp) |
| upperBound · 右边界 | [力扣练习 34](https://leetcode.cn/problems/find-first-and-last-position-of-element-in-sorted-array/) | ✓ / ✓ | 60/60 | ✓ | ✓ | ✓ | ✓ | 6 | 6 | 7/7 | 18 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/upper.algo) / [C++](algo-library/src/main/resources/cpp/upper.cpp) |

### B · 数组与双指针（34）

| 课例 | 力扣 | Java / C++ | 动画帧 | 输入 | 解释 | 复杂度 | 边界说明 | 样例 | 额外边界 | 同步行 | 预测 | 随机 | 自动化 | 源码 |
|---|---|---|---:|---|---|---|---|---:|---:|---:|---:|---:|---|---|
| 数组插入与删除 | [力扣练习 27](https://leetcode.cn/problems/remove-element/) | ✓ / ✓ | 105/105 | ✓ | ✓ | ✓ | ✓ | 6 | 8 | 17/17 | 12 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/array-editor.algo) / [C++](algo-library/src/main/resources/cpp/array-editor.cpp) |
| 二分查找 | [力扣 704](https://leetcode.cn/problems/binary-search/) | ✓ / ✓ | 60/60 | ✓ | ✓ | ✓ | ✓ | 6 | 6 | 7/7 | 18 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/binary.algo) / [C++](algo-library/src/main/resources/cpp/binary.cpp) |
| 盛最多水的容器 | [力扣 11](https://leetcode.cn/problems/container-with-most-water/) | ✓ / ✓ | 48/48 | ✓ | ✓ | ✓ | ✓ | 5 | 4 | 5/5 | 11 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/container.algo) / [C++](algo-library/src/main/resources/cpp/container.cpp) |
| 分发饼干 | [力扣 455](https://leetcode.cn/problems/assign-cookies/) | ✓ / ✓ | 39/39 | ✓ | ✓ | ✓ | ✓ | 5 | 2 | 6/6 | 8 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/cookies.algo) / [C++](algo-library/src/main/resources/cpp/cookies.cpp) |
| 有序数组去重 | [力扣 26](https://leetcode.cn/problems/remove-duplicates-from-sorted-array/) | ✓ / ✓ | 37/37 | ✓ | ✓ | ✓ | ✓ | 4 | 3 | 4/4 | 16 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/dedup.algo) / [C++](algo-library/src/main/resources/cpp/dedup.cpp) |
| 寻找重复数 · 快慢指针 | [力扣 287](https://leetcode.cn/problems/find-the-duplicate-number/) | ✓ / ✓ | 72/72 | ✓ | ✓ | ✓ | ✓ | 5 | 2 | 8/8 | 32 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/find-duplicate.algo) / [C++](algo-library/src/main/resources/cpp/find-duplicate.cpp) |
| 缺失的第一个正数 | [力扣 41](https://leetcode.cn/problems/first-missing-positive/) | ✓ / ✓ | 63/63 | ✓ | ✓ | ✓ | ✓ | 6 | 5 | 8/8 | 14 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/first-missing.algo) / [C++](algo-library/src/main/resources/cpp/first-missing.cpp) |
| 字母异位词分组 | [力扣 49](https://leetcode.cn/problems/group-anagrams/) | ✓ / ✓ | 67/67 | ✓ | ✓ | ✓ | ✓ | 5 | 5 | 5/5 | 13 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/group-anagrams.algo) / [C++](algo-library/src/main/resources/cpp/group-anagrams.cpp) |
| 数组中的第 K 个最大元素 · 快速选择 | [力扣 215](https://leetcode.cn/problems/kth-largest-element-in-an-array/) | ✓ / ✓ | 143/143 | ✓ | ✓ | ✓ | ✓ | 5 | 5 | 12/12 | 54 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/kth-largest.algo) / [C++](algo-library/src/main/resources/cpp/kth-largest.cpp) |
| 最长连续序列 | [力扣 128](https://leetcode.cn/problems/longest-consecutive-sequence/) | ✓ / ✓ | 66/66 | ✓ | ✓ | ✓ | ✓ | 5 | 5 | 6/6 | 14 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/longest-sequence.algo) / [C++](algo-library/src/main/resources/cpp/longest-sequence.cpp) |
| lowerBound · 左边界 | [力扣练习 35](https://leetcode.cn/problems/search-insert-position/) | ✓ / ✓ | 60/60 | ✓ | ✓ | ✓ | ✓ | 6 | 6 | 7/7 | 18 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/lower.algo) / [C++](algo-library/src/main/resources/cpp/lower.cpp) |
| 矩阵置零 | [力扣 73](https://leetcode.cn/problems/set-matrix-zeroes/) | ✓ / ✓ | 77/77 | ✓ | ✓ | ✓ | ✓ | 6 | 2 | 12/12 | 23 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/matrix-zeroes.algo) / [C++](algo-library/src/main/resources/cpp/matrix-zeroes.cpp) |
| 寻找两个正序数组的中位数 | [力扣 4](https://leetcode.cn/problems/median-of-two-sorted-arrays/) | ✓ / ✓ | 46/46 | ✓ | ✓ | ✓ | ✓ | 6 | 4 | 7/7 | 11 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/median-two.algo) / [C++](algo-library/src/main/resources/cpp/median-two.cpp) |
| 合并两个有序数组 | [力扣 88](https://leetcode.cn/problems/merge-sorted-array/) | ✓ / ✓ | 29/29 | ✓ | ✓ | ✓ | ✓ | 5 | 3 | 4/4 | 7 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/merge-arrays.algo) / [C++](algo-library/src/main/resources/cpp/merge-arrays.cpp) |
| 合并区间 | [力扣 56](https://leetcode.cn/problems/merge-intervals/) | ✓ / ✓ | 56/56 | ✓ | ✓ | ✓ | ✓ | 5 | 1 | 7/7 | 17 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/merge-intervals.algo) / [C++](algo-library/src/main/resources/cpp/merge-intervals.cpp) |
| 移动零 | [力扣 283](https://leetcode.cn/problems/move-zeroes/) | ✓ / ✓ | 31/31 | ✓ | ✓ | ✓ | ✓ | 4 | 5 | 5/5 | 10 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/move-zero.algo) / [C++](algo-library/src/main/resources/cpp/move-zero.cpp) |
| 下一个排列 | [力扣 31](https://leetcode.cn/problems/next-permutation/) | ✓ / ✓ | 40/40 | ✓ | ✓ | ✓ | ✓ | 6 | 7 | 9/9 | 7 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/next-permutation.algo) / [C++](algo-library/src/main/resources/cpp/next-permutation.cpp) |
| 前缀和 | [力扣练习 303](https://leetcode.cn/problems/range-sum-query-immutable/) | ✓ / ✓ | 21/21 | ✓ | ✓ | ✓ | ✓ | 4 | 3 | 3/3 | 9 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/prefix.algo) / [C++](algo-library/src/main/resources/cpp/prefix.cpp) |
| 除了自身以外数组的乘积 | [力扣 238](https://leetcode.cn/problems/product-of-array-except-self/) | ✓ / ✓ | 66/66 | ✓ | ✓ | ✓ | ✓ | 6 | 6 | 8/8 | 27 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/product-except.algo) / [C++](algo-library/src/main/resources/cpp/product-except.cpp) |
| 接雨水 | [力扣 42](https://leetcode.cn/problems/trapping-rain-water/) | ✓ / ✓ | 63/63 | ✓ | ✓ | ✓ | ✓ | 5 | 4 | 5/5 | 24 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/rain.algo) / [C++](algo-library/src/main/resources/cpp/rain.cpp) |
| 查找元素的第一个和最后一个位置 | [力扣 34](https://leetcode.cn/problems/find-first-and-last-position-of-element-in-sorted-array/) | ✓ / ✓ | 76/76 | ✓ | ✓ | ✓ | ✓ | 5 | 6 | 7/7 | 18 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/range-search.algo) / [C++](algo-library/src/main/resources/cpp/range-search.cpp) |
| 旋转图像 | [力扣 48](https://leetcode.cn/problems/rotate-image/) | ✓ / ✓ | 71/71 | ✓ | ✓ | ✓ | ✓ | 5 | 2 | 5/5 | 23 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/rotate-image.algo) / [C++](algo-library/src/main/resources/cpp/rotate-image.cpp) |
| 轮转数组 | [力扣 189](https://leetcode.cn/problems/rotate-array/) | ✓ / ✓ | 43/43 | ✓ | ✓ | ✓ | ✓ | 4 | 3 | 9/9 | 3 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/rotate.algo) / [C++](algo-library/src/main/resources/cpp/rotate.cpp) |
| 寻找旋转排序数组中的最小值 | [力扣 153](https://leetcode.cn/problems/find-minimum-in-rotated-sorted-array/) | ✓ / ✓ | 28/28 | ✓ | ✓ | ✓ | ✓ | 4 | 3 | 4/4 | 8 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/rotated-min.algo) / [C++](algo-library/src/main/resources/cpp/rotated-min.cpp) |
| 搜索旋转排序数组 | [力扣 33](https://leetcode.cn/problems/search-in-rotated-sorted-array/) | ✓ / ✓ | 33/33 | ✓ | ✓ | ✓ | ✓ | 5 | 3 | 7/7 | 8 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/rotated.algo) / [C++](algo-library/src/main/resources/cpp/rotated.cpp) |
| 搜索二维矩阵 II | [力扣 240](https://leetcode.cn/problems/search-a-2d-matrix-ii/) | ✓ / ✓ | 51/51 | ✓ | ✓ | ✓ | ✓ | 6 | 2 | 7/7 | 10 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/search-matrix-ii.algo) / [C++](algo-library/src/main/resources/cpp/search-matrix-ii.cpp) |
| 搜索二维矩阵 · 左闭右开二分 | [力扣 74](https://leetcode.cn/problems/search-a-2d-matrix/) | ✓ / ✓ | 57/57 | ✓ | ✓ | ✓ | ✓ | 6 | 2 | 6/6 | 26 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/search-matrix.algo) / [C++](algo-library/src/main/resources/cpp/search-matrix.cpp) |
| 颜色分类 · 荷兰国旗 | [力扣 75](https://leetcode.cn/problems/sort-colors/) | ✓ / ✓ | 60/60 | ✓ | ✓ | ✓ | ✓ | 5 | 1 | 9/9 | 13 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/sort-colors.algo) / [C++](algo-library/src/main/resources/cpp/sort-colors.cpp) |
| 螺旋矩阵 | [力扣 54](https://leetcode.cn/problems/spiral-matrix/) | ✓ / ✓ | 58/58 | ✓ | ✓ | ✓ | ✓ | 5 | 2 | 10/10 | 27 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/spiral-matrix.algo) / [C++](algo-library/src/main/resources/cpp/spiral-matrix.cpp) |
| 和为 K 的子数组 | [力扣 560](https://leetcode.cn/problems/subarray-sum-equals-k/) | ✓ / ✓ | 59/59 | ✓ | ✓ | ✓ | ✓ | 5 | 5 | 6/6 | 11 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/subarray-k.algo) / [C++](algo-library/src/main/resources/cpp/subarray-k.cpp) |
| 三数之和 | [力扣 15](https://leetcode.cn/problems/3sum/) | ✓ / ✓ | 50/50 | ✓ | ✓ | ✓ | ✓ | 5 | 4 | 7/7 | 12 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/three-sum.algo) / [C++](algo-library/src/main/resources/cpp/three-sum.cpp) |
| 前 K 个高频元素 | [力扣 347](https://leetcode.cn/problems/top-k-frequent-elements/) | ✓ / ✓ | 71/71 | ✓ | ✓ | ✓ | ✓ | 5 | 2 | 7/7 | 18 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/top-frequency.algo) / [C++](algo-library/src/main/resources/cpp/top-frequency.cpp) |
| 两数之和 | [力扣 1](https://leetcode.cn/problems/two-sum/) | ✓ / ✓ | 34/34 | ✓ | ✓ | ✓ | ✓ | 5 | 5 | 6/6 | 7 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/two-sum.algo) / [C++](algo-library/src/main/resources/cpp/two-sum.cpp) |
| upperBound · 右边界 | [力扣练习 34](https://leetcode.cn/problems/find-first-and-last-position-of-element-in-sorted-array/) | ✓ / ✓ | 60/60 | ✓ | ✓ | ✓ | ✓ | 6 | 6 | 7/7 | 18 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/upper.algo) / [C++](algo-library/src/main/resources/cpp/upper.cpp) |

### C · 滑动窗口（8）

| 课例 | 力扣 | Java / C++ | 动画帧 | 输入 | 解释 | 复杂度 | 边界说明 | 样例 | 额外边界 | 同步行 | 预测 | 随机 | 自动化 | 源码 |
|---|---|---|---:|---|---|---|---|---:|---:|---:|---:|---:|---|---|
| 找到字符串中所有字母异位词 | [力扣 438](https://leetcode.cn/problems/find-all-anagrams-in-a-string/) | ✓ / ✓ | 92/92 | ✓ | ✓ | ✓ | ✓ | 5 | 10 | 7/7 | 22 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/anagrams.algo) / [C++](algo-library/src/main/resources/cpp/anagrams.cpp) |
| 定长滑动窗口 · 子数组最大平均数 | [力扣练习 643](https://leetcode.cn/problems/maximum-average-subarray-i/) | ✓ / ✓ | 40/40 | ✓ | ✓ | ✓ | ✓ | 5 | 6 | 5/5 | 11 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/fixed-window.algo) / [C++](algo-library/src/main/resources/cpp/fixed-window.cpp) |
| 最小覆盖子串 | [力扣 76](https://leetcode.cn/problems/minimum-window-substring/) | ✓ / ✓ | 146/146 | ✓ | ✓ | ✓ | ✓ | 6 | 12 | 11/11 | 40 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/min-cover.algo) / [C++](algo-library/src/main/resources/cpp/min-cover.cpp) |
| 长度最小的子数组 | [力扣 209](https://leetcode.cn/problems/minimum-size-subarray-sum/) | ✓ / ✓ | 61/61 | ✓ | ✓ | ✓ | ✓ | 5 | 1 | 6/6 | 23 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/min-subarray.algo) / [C++](algo-library/src/main/resources/cpp/min-subarray.cpp) |
| 划分字母区间 | [力扣 763](https://leetcode.cn/problems/partition-labels/) | ✓ / ✓ | 141/141 | ✓ | ✓ | ✓ | ✓ | 4 | 7 | 8/8 | 37 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/partition.algo) / [C++](algo-library/src/main/resources/cpp/partition.cpp) |
| 无重复字符的最长子串 | [力扣 3](https://leetcode.cn/problems/longest-substring-without-repeating-characters/) | ✓ / ✓ | 153/153 | ✓ | ✓ | ✓ | ✓ | 6 | 7 | 7/7 | 27 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/unique.algo) / [C++](algo-library/src/main/resources/cpp/unique.cpp) |
| 滑动窗口最大值 · 单调队列 | [力扣 239](https://leetcode.cn/problems/sliding-window-maximum/) | ✓ / ✓ | 98/98 | ✓ | ✓ | ✓ | ✓ | 5 | 2 | 8/8 | 31 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/window-max.algo) / [C++](algo-library/src/main/resources/cpp/window-max.cpp) |
| 滑动窗口最大值 · 逐窗扫描 | [力扣练习 239](https://leetcode.cn/problems/sliding-window-maximum/) | ✓ / ✓ | 64/64 | ✓ | ✓ | ✓ | ✓ | 4 | 2 | 6/6 | 26 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/window-slow.algo) / [C++](algo-library/src/main/resources/cpp/window-slow.cpp) |

### D · 链表（18）

| 课例 | 力扣 | Java / C++ | 动画帧 | 输入 | 解释 | 复杂度 | 边界说明 | 样例 | 额外边界 | 同步行 | 预测 | 随机 | 自动化 | 源码 |
|---|---|---|---:|---|---|---|---|---:|---:|---:|---:|---:|---|---|
| 两数相加 | [力扣 2](https://leetcode.cn/problems/add-two-numbers/) | ✓ / ✓ | 57/57 | ✓ | ✓ | ✓ | ✓ | 4 | 3 | 7/7 | 10 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/add-lists.algo) / [C++](algo-library/src/main/resources/cpp/add-lists.cpp) |
| 环形链表 II | [力扣 142](https://leetcode.cn/problems/linked-list-cycle-ii/) | ✓ / ✓ | 48/48 | ✓ | ✓ | ✓ | ✓ | 5 | 4 | 9/9 | 11 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/cycle-entry.algo) / [C++](algo-library/src/main/resources/cpp/cycle-entry.cpp) |
| 环形链表 | [力扣 141](https://leetcode.cn/problems/linked-list-cycle/) | ✓ / ✓ | 27/27 | ✓ | ✓ | ✓ | ✓ | 4 | 4 | 6/6 | 5 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/cycle.algo) / [C++](algo-library/src/main/resources/cpp/cycle.cpp) |
| 双向链表操作 | [力扣练习 707](https://leetcode.cn/problems/design-linked-list/) | ✓ / ✓ | 274/274 | ✓ | ✓ | ✓ | ✓ | 6 | 8 | 47/47 | 17 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/double-editor.algo) / [C++](algo-library/src/main/resources/cpp/double-editor.cpp) |
| 哈希表与冲突链 | [力扣练习 706](https://leetcode.cn/problems/design-hashmap/) | ✓ / ✓ | 372/372 | ✓ | ✓ | ✓ | ✓ | 8 | 12 | 23/23 | 98 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/hash-editor.algo) / [C++](algo-library/src/main/resources/cpp/hash-editor.cpp) |
| 相交链表 | [力扣 160](https://leetcode.cn/problems/intersection-of-two-linked-lists/) | ✓ / ✓ | 54/54 | ✓ | ✓ | ✓ | ✓ | 5 | 4 | 4/4 | 13 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/intersection.algo) / [C++](algo-library/src/main/resources/cpp/intersection.cpp) |
| 单链表操作 | [力扣练习 707](https://leetcode.cn/problems/design-linked-list/) | ✓ / ✓ | 240/240 | ✓ | ✓ | ✓ | ✓ | 6 | 8 | 38/38 | 17 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/list-editor.algo) / [C++](algo-library/src/main/resources/cpp/list-editor.cpp) |
| LRU 缓存 | [力扣练习 146](https://leetcode.cn/problems/lru-cache/) | ✓ / ✓ | 91/91 | ✓ | ✓ | ✓ | ✓ | 4 | 2 | 13/13 | 20 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/lru.algo) / [C++](algo-library/src/main/resources/cpp/lru.cpp) |
| 合并 K 个升序链表 | [力扣 23](https://leetcode.cn/problems/merge-k-sorted-lists/) | ✓ / ✓ | 52/52 | ✓ | ✓ | ✓ | ✓ | 4 | 3 | 7/7 | 10 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/merge-k-lists.algo) / [C++](algo-library/src/main/resources/cpp/merge-k-lists.cpp) |
| 合并两个有序链表 | [力扣 21](https://leetcode.cn/problems/merge-two-sorted-lists/) | ✓ / ✓ | 40/40 | ✓ | ✓ | ✓ | ✓ | 4 | 3 | 9/9 | 6 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/merge-lists.algo) / [C++](algo-library/src/main/resources/cpp/merge-lists.cpp) |
| 回文链表 | [力扣 234](https://leetcode.cn/problems/palindrome-linked-list/) | ✓ / ✓ | 62/62 | ✓ | ✓ | ✓ | ✓ | 5 | 5 | 12/12 | 5 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/palindrome-list.algo) / [C++](algo-library/src/main/resources/cpp/palindrome-list.cpp) |
| 随机链表的复制 | [力扣 138](https://leetcode.cn/problems/copy-list-with-random-pointer/) | ✓ / ✓ | 44/44 | ✓ | ✓ | ✓ | ✓ | 4 | 3 | 6/6 | 8 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/random-copy.algo) / [C++](algo-library/src/main/resources/cpp/random-copy.cpp) |
| 删除链表倒数第 N 个节点 | [力扣 19](https://leetcode.cn/problems/remove-nth-node-from-end-of-list/) | ✓ / ✓ | 36/36 | ✓ | ✓ | ✓ | ✓ | 4 | 4 | 6/6 | 4 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/remove-nth.algo) / [C++](algo-library/src/main/resources/cpp/remove-nth.cpp) |
| K 个一组翻转链表 | [力扣 25](https://leetcode.cn/problems/reverse-nodes-in-k-group/) | ✓ / ✓ | 87/87 | ✓ | ✓ | ✓ | ✓ | 4 | 4 | 10/10 | 9 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/reverse-k.algo) / [C++](algo-library/src/main/resources/cpp/reverse-k.cpp) |
| 反转链表 | [力扣 206](https://leetcode.cn/problems/reverse-linked-list/) | ✓ / ✓ | 61/61 | ✓ | ✓ | ✓ | ✓ | 4 | 5 | 7/7 | 9 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/reverse.algo) / [C++](algo-library/src/main/resources/cpp/reverse.cpp) |
| 循环单链表操作 | [力扣练习 707](https://leetcode.cn/problems/design-linked-list/) | ✓ / ✓ | 240/240 | ✓ | ✓ | ✓ | ✓ | 6 | 8 | 38/38 | 17 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/ring-editor.algo) / [C++](algo-library/src/main/resources/cpp/ring-editor.cpp) |
| 排序链表 | [力扣 148](https://leetcode.cn/problems/sort-list/) | ✓ / ✓ | 332/332 | ✓ | ✓ | ✓ | ✓ | 5 | 5 | 17/17 | 38 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/sort-list.algo) / [C++](algo-library/src/main/resources/cpp/sort-list.cpp) |
| 两两交换链表中的节点 | [力扣 24](https://leetcode.cn/problems/swap-nodes-in-pairs/) | ✓ / ✓ | 27/27 | ✓ | ✓ | ✓ | ✓ | 4 | 5 | 7/7 | 3 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/swap-pairs.algo) / [C++](algo-library/src/main/resources/cpp/swap-pairs.cpp) |

### E · 栈队列与堆（21）

| 课例 | 力扣 | Java / C++ | 动画帧 | 输入 | 解释 | 复杂度 | 边界说明 | 样例 | 额外边界 | 同步行 | 预测 | 随机 | 自动化 | 源码 |
|---|---|---|---:|---|---|---|---|---:|---:|---:|---:|---:|---|---|
| 图的广度优先搜索 BFS | [力扣练习 1971](https://leetcode.cn/problems/find-if-path-exists-in-graph/) | ✓ / ✓ | 82/82 | ✓ | ✓ | ✓ | ✓ | 4 | 3 | 9/9 | 22 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/bfs.algo) / [C++](algo-library/src/main/resources/cpp/bfs.cpp) |
| 每日温度 | [力扣 739](https://leetcode.cn/problems/daily-temperatures/) | ✓ / ✓ | 90/90 | ✓ | ✓ | ✓ | ✓ | 5 | 5 | 7/7 | 34 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/daily.algo) / [C++](algo-library/src/main/resources/cpp/daily.cpp) |
| 字符串解码 | [力扣 394](https://leetcode.cn/problems/decode-string/) | ✓ / ✓ | 100/100 | ✓ | ✓ | ✓ | ✓ | 6 | 18 | 9/9 | 27 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/decode-string.algo) / [C++](algo-library/src/main/resources/cpp/decode-string.cpp) |
| 双端队列操作 | [力扣练习 641](https://leetcode.cn/problems/design-circular-deque/) | ✓ / ✓ | 62/62 | ✓ | ✓ | ✓ | ✓ | 5 | 9 | 15/15 | 19 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/deque-editor.algo) / [C++](algo-library/src/main/resources/cpp/deque-editor.cpp) |
| Dijkstra 最短路径 | [力扣练习 743](https://leetcode.cn/problems/network-delay-time/) | ✓ / ✓ | 183/183 | ✓ | ✓ | ✓ | ✓ | 6 | 7 | 13/13 | 24 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/dijkstra.algo) / [C++](algo-library/src/main/resources/cpp/dijkstra.cpp) |
| 大根堆与小根堆 | [力扣练习 912](https://leetcode.cn/problems/sort-an-array/) | ✓ / ✓ | 474/474 | ✓ | ✓ | ✓ | ✓ | 10 | 16 | 26/26 | 94 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/heap-ops.algo) / [C++](algo-library/src/main/resources/cpp/heap-ops.cpp) |
| 堆排序 | [力扣 912](https://leetcode.cn/problems/sort-an-array/) | ✓ / ✓ | 85/85 | ✓ | ✓ | ✓ | ✓ | 6 | 5 | 6/6 | 12 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/heap-sort.algo) / [C++](algo-library/src/main/resources/cpp/heap-sort.cpp) |
| 柱状图中最大的矩形 | [力扣 84](https://leetcode.cn/problems/largest-rectangle-in-histogram/) | ✓ / ✓ | 132/132 | ✓ | ✓ | ✓ | ✓ | 6 | 2 | 8/8 | 57 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/histogram.algo) / [C++](algo-library/src/main/resources/cpp/histogram.cpp) |
| 数组中的第 K 个最大元素 · 小根堆 | [力扣 215](https://leetcode.cn/problems/kth-largest-element-in-an-array/) | ✓ / ✓ | 85/85 | ✓ | ✓ | ✓ | ✓ | 5 | 4 | 7/7 | 22 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/kth-largest-heap.algo) / [C++](algo-library/src/main/resources/cpp/kth-largest-heap.cpp) |
| 数组中的第 K 个最大元素 · 快速选择 | [力扣 215](https://leetcode.cn/problems/kth-largest-element-in-an-array/) | ✓ / ✓ | 143/143 | ✓ | ✓ | ✓ | ✓ | 5 | 5 | 12/12 | 54 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/kth-largest.algo) / [C++](algo-library/src/main/resources/cpp/kth-largest.cpp) |
| 合并 K 个升序链表 | [力扣 23](https://leetcode.cn/problems/merge-k-sorted-lists/) | ✓ / ✓ | 52/52 | ✓ | ✓ | ✓ | ✓ | 4 | 3 | 7/7 | 10 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/merge-k-lists.algo) / [C++](algo-library/src/main/resources/cpp/merge-k-lists.cpp) |
| 最小栈 | [力扣练习 155](https://leetcode.cn/problems/min-stack/) | ✓ / ✓ | 80/80 | ✓ | ✓ | ✓ | ✓ | 5 | 1 | 12/12 | 15 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/min-stack.algo) / [C++](algo-library/src/main/resources/cpp/min-stack.cpp) |
| 下一个更大元素 | [力扣练习 496](https://leetcode.cn/problems/next-greater-element-i/) | ✓ / ✓ | 98/98 | ✓ | ✓ | ✓ | ✓ | 5 | 1 | 9/9 | 28 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/next-greater.algo) / [C++](algo-library/src/main/resources/cpp/next-greater.cpp) |
| 腐烂的橘子 | [力扣 994](https://leetcode.cn/problems/rotting-oranges/) | ✓ / ✓ | 180/180 | ✓ | ✓ | ✓ | ✓ | 6 | 2 | 13/13 | 11 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/oranges.algo) / [C++](algo-library/src/main/resources/cpp/oranges.cpp) |
| 普通队列操作 | [力扣练习 622](https://leetcode.cn/problems/design-circular-queue/) | ✓ / ✓ | 54/54 | ✓ | ✓ | ✓ | ✓ | 5 | 7 | 10/10 | 15 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/queue-editor.algo) / [C++](algo-library/src/main/resources/cpp/queue-editor.cpp) |
| 普通栈操作 | [力扣练习 225](https://leetcode.cn/problems/implement-stack-using-queues/) | ✓ / ✓ | 52/52 | ✓ | ✓ | ✓ | ✓ | 5 | 7 | 10/10 | 15 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/stack-editor.algo) / [C++](algo-library/src/main/resources/cpp/stack-editor.cpp) |
| 数据流的中位数 | [力扣练习 295](https://leetcode.cn/problems/find-median-from-data-stream/) | ✓ / ✓ | 96/96 | ✓ | ✓ | ✓ | ✓ | 5 | 10 | 11/11 | 15 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/stream-median.algo) / [C++](algo-library/src/main/resources/cpp/stream-median.cpp) |
| 前 K 个高频元素 | [力扣 347](https://leetcode.cn/problems/top-k-frequent-elements/) | ✓ / ✓ | 71/71 | ✓ | ✓ | ✓ | ✓ | 5 | 2 | 7/7 | 18 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/top-frequency.algo) / [C++](algo-library/src/main/resources/cpp/top-frequency.cpp) |
| 拓扑排序 | [力扣 210](https://leetcode.cn/problems/course-schedule-ii/) | ✓ / ✓ | 75/75 | ✓ | ✓ | ✓ | ✓ | 5 | 1 | 8/8 | 14 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/topological.algo) / [C++](algo-library/src/main/resources/cpp/topological.cpp) |
| 有效的括号 | [力扣 20](https://leetcode.cn/problems/valid-parentheses/) | ✓ / ✓ | 60/60 | ✓ | ✓ | ✓ | ✓ | 6 | 3 | 7/7 | 22 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/valid-brackets.algo) / [C++](algo-library/src/main/resources/cpp/valid-brackets.cpp) |
| 滑动窗口最大值 · 单调队列 | [力扣 239](https://leetcode.cn/problems/sliding-window-maximum/) | ✓ / ✓ | 98/98 | ✓ | ✓ | ✓ | ✓ | 5 | 2 | 8/8 | 31 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/window-max.algo) / [C++](algo-library/src/main/resources/cpp/window-max.cpp) |

### F · 二叉树（21）

| 课例 | 力扣 | Java / C++ | 动画帧 | 输入 | 解释 | 复杂度 | 边界说明 | 样例 | 额外边界 | 同步行 | 预测 | 随机 | 自动化 | 源码 |
|---|---|---|---:|---|---|---|---|---:|---:|---:|---:|---:|---|---|
| AVL 树 · 高度平衡与旋转 | [力扣练习 1382](https://leetcode.cn/problems/balance-a-binary-search-tree/) | ✓ / ✓ | 379/379 | ✓ | ✓ | ✓ | ✓ | 8 | 3 | 36/36 | 57 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/avl.algo) / [C++](algo-library/src/main/resources/cpp/avl.cpp) |
| 二叉搜索树 · 插入、查找与删除 | [力扣练习 700](https://leetcode.cn/problems/search-in-a-binary-search-tree/) | ✓ / ✓ | 137/137 | ✓ | ✓ | ✓ | ✓ | 5 | 3 | 24/24 | 17 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/bst.algo) / [C++](algo-library/src/main/resources/cpp/bst.cpp) |
| 从前序与中序遍历序列构造二叉树 | [力扣 105](https://leetcode.cn/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) | ✓ / ✓ | 110/110 | ✓ | ✓ | ✓ | ✓ | 4 | 3 | 11/11 | 9 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/build-tree.algo) / [C++](algo-library/src/main/resources/cpp/build-tree.cpp) |
| 二叉树的最大深度 | [力扣 104](https://leetcode.cn/problems/maximum-depth-of-binary-tree/) | ✓ / ✓ | 90/90 | ✓ | ✓ | ✓ | ✓ | 4 | 5 | 8/8 | 10 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/depth.algo) / [C++](algo-library/src/main/resources/cpp/depth.cpp) |
| 二叉树的直径 | [力扣 543](https://leetcode.cn/problems/diameter-of-binary-tree/) | ✓ / ✓ | 118/118 | ✓ | ✓ | ✓ | ✓ | 4 | 5 | 8/8 | 14 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/diameter.algo) / [C++](algo-library/src/main/resources/cpp/diameter.cpp) |
| 二叉树展开为链表 | [力扣 114](https://leetcode.cn/problems/flatten-binary-tree-to-linked-list/) | ✓ / ✓ | 57/57 | ✓ | ✓ | ✓ | ✓ | 4 | 5 | 8/8 | 14 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/flatten.algo) / [C++](algo-library/src/main/resources/cpp/flatten.cpp) |
| 中序遍历 | [力扣 94](https://leetcode.cn/problems/binary-tree-inorder-traversal/) | ✓ / ✓ | 90/90 | ✓ | ✓ | ✓ | ✓ | 4 | 5 | 8/8 | 10 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/inorder.algo) / [C++](algo-library/src/main/resources/cpp/inorder.cpp) |
| 翻转二叉树 | [力扣 226](https://leetcode.cn/problems/invert-binary-tree/) | ✓ / ✓ | 56/56 | ✓ | ✓ | ✓ | ✓ | 4 | 5 | 6/6 | 11 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/invert.algo) / [C++](algo-library/src/main/resources/cpp/invert.cpp) |
| 二叉搜索树中第 K 小的元素 | [力扣 230](https://leetcode.cn/problems/kth-smallest-element-in-a-bst/) | ✓ / ✓ | 57/57 | ✓ | ✓ | ✓ | ✓ | 4 | 3 | 7/7 | 9 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/kth-bst.algo) / [C++](algo-library/src/main/resources/cpp/kth-bst.cpp) |
| 二叉树的最近公共祖先 | [力扣 236](https://leetcode.cn/problems/lowest-common-ancestor-of-a-binary-tree/) | ✓ / ✓ | 104/104 | ✓ | ✓ | ✓ | ✓ | 4 | 2 | 8/8 | 12 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/lca.algo) / [C++](algo-library/src/main/resources/cpp/lca.cpp) |
| 二叉树层序遍历 | [力扣 102](https://leetcode.cn/problems/binary-tree-level-order-traversal/) | ✓ / ✓ | 57/57 | ✓ | ✓ | ✓ | ✓ | 4 | 5 | 9/9 | 7 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/level.algo) / [C++](algo-library/src/main/resources/cpp/level.cpp) |
| 二叉树中的最大路径和 | [力扣 124](https://leetcode.cn/problems/binary-tree-maximum-path-sum/) | ✓ / ✓ | 137/137 | ✓ | ✓ | ✓ | ✓ | 5 | 4 | 9/9 | 14 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/max-path.algo) / [C++](algo-library/src/main/resources/cpp/max-path.cpp) |
| 路径总和 III | [力扣 437](https://leetcode.cn/problems/path-sum-iii/) | ✓ / ✓ | 195/195 | ✓ | ✓ | ✓ | ✓ | 5 | 4 | 11/11 | 17 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/path-count.algo) / [C++](algo-library/src/main/resources/cpp/path-count.cpp) |
| 路径总和 | [力扣 112](https://leetcode.cn/problems/path-sum/) | ✓ / ✓ | 51/51 | ✓ | ✓ | ✓ | ✓ | 5 | 4 | 7/7 | 10 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/path-sum.algo) / [C++](algo-library/src/main/resources/cpp/path-sum.cpp) |
| 后序遍历 | [力扣 145](https://leetcode.cn/problems/binary-tree-postorder-traversal/) | ✓ / ✓ | 90/90 | ✓ | ✓ | ✓ | ✓ | 4 | 5 | 8/8 | 10 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/postorder.algo) / [C++](algo-library/src/main/resources/cpp/postorder.cpp) |
| 二叉树 DFS · 前序遍历 | [力扣 144](https://leetcode.cn/problems/binary-tree-preorder-traversal/) | ✓ / ✓ | 90/90 | ✓ | ✓ | ✓ | ✓ | 4 | 5 | 8/8 | 10 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/preorder.algo) / [C++](algo-library/src/main/resources/cpp/preorder.cpp) |
| 红黑树基础操作 · 左倾红黑树 | [力扣练习 220](https://leetcode.cn/problems/contains-duplicate-iii/) | ✓ / ✓ | 490/490 | ✓ | ✓ | ✓ | ✓ | 7 | 3 | 43/43 | 41 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/red-black.algo) / [C++](algo-library/src/main/resources/cpp/red-black.cpp) |
| 二叉树的右视图 | [力扣 199](https://leetcode.cn/problems/binary-tree-right-side-view/) | ✓ / ✓ | 53/53 | ✓ | ✓ | ✓ | ✓ | 4 | 5 | 8/8 | 17 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/right-view.algo) / [C++](algo-library/src/main/resources/cpp/right-view.cpp) |
| 将有序数组转换为二叉搜索树 | [力扣 108](https://leetcode.cn/problems/convert-sorted-array-to-binary-search-tree/) | ✓ / ✓ | 113/113 | ✓ | ✓ | ✓ | ✓ | 5 | 3 | 9/9 | 11 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/sorted-bst.algo) / [C++](algo-library/src/main/resources/cpp/sorted-bst.cpp) |
| 对称二叉树 | [力扣 101](https://leetcode.cn/problems/symmetric-tree/) | ✓ / ✓ | 46/46 | ✓ | ✓ | ✓ | ✓ | 5 | 5 | 8/8 | 5 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/symmetric.algo) / [C++](algo-library/src/main/resources/cpp/symmetric.cpp) |
| 验证二叉搜索树 | [力扣 98](https://leetcode.cn/problems/validate-binary-search-tree/) | ✓ / ✓ | 83/83 | ✓ | ✓ | ✓ | ✓ | 5 | 5 | 8/8 | 12 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/valid-bst.algo) / [C++](algo-library/src/main/resources/cpp/valid-bst.cpp) |

### G · 递归与回溯（21）

| 课例 | 力扣 | Java / C++ | 动画帧 | 输入 | 解释 | 复杂度 | 边界说明 | 样例 | 额外边界 | 同步行 | 预测 | 随机 | 自动化 | 源码 |
|---|---|---|---:|---|---|---|---|---:|---:|---:|---:|---:|---|---|
| 组合总和 | [力扣 39](https://leetcode.cn/problems/combination-sum/) | ✓ / ✓ | 182/182 | ✓ | ✓ | ✓ | ✓ | 5 | 2 | 10/10 | 39 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/combination-sum.algo) / [C++](algo-library/src/main/resources/cpp/combination-sum.cpp) |
| 组合 | [力扣 77](https://leetcode.cn/problems/combinations/) | ✓ / ✓ | 171/171 | ✓ | ✓ | ✓ | ✓ | 5 | 6 | 14/14 | 37 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/combine.algo) / [C++](algo-library/src/main/resources/cpp/combine.cpp) |
| 课程表 | [力扣 207](https://leetcode.cn/problems/course-schedule/) | ✓ / ✓ | 92/92 | ✓ | ✓ | ✓ | ✓ | 5 | 1 | 11/11 | 11 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/courses.algo) / [C++](algo-library/src/main/resources/cpp/courses.cpp) |
| 图的深度优先搜索 DFS | [力扣练习 1971](https://leetcode.cn/problems/find-if-path-exists-in-graph/) | ✓ / ✓ | 90/90 | ✓ | ✓ | ✓ | ✓ | 4 | 3 | 8/8 | 22 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/dfs.algo) / [C++](algo-library/src/main/resources/cpp/dfs.cpp) |
| 递归求阶乘 | [力扣练习 172](https://leetcode.cn/problems/factorial-trailing-zeroes/) | ✓ / ✓ | 146/146 | ✓ | ✓ | ✓ | ✓ | 4 | 4 | 5/5 | 26 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/factorial.algo) / [C++](algo-library/src/main/resources/cpp/factorial.cpp) |
| 斐波那契数列 | [力扣 509](https://leetcode.cn/problems/fibonacci-number/) | ✓ / ✓ | 337/337 | ✓ | ✓ | ✓ | ✓ | 4 | 2 | 11/11 | 72 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/fibonacci.algo) / [C++](algo-library/src/main/resources/cpp/fibonacci.cpp) |
| 中序遍历 | [力扣 94](https://leetcode.cn/problems/binary-tree-inorder-traversal/) | ✓ / ✓ | 90/90 | ✓ | ✓ | ✓ | ✓ | 4 | 5 | 8/8 | 10 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/inorder.algo) / [C++](algo-library/src/main/resources/cpp/inorder.cpp) |
| 岛屿数量 | [力扣 200](https://leetcode.cn/problems/number-of-islands/) | ✓ / ✓ | 183/183 | ✓ | ✓ | ✓ | ✓ | 5 | 2 | 9/9 | 48 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/islands.algo) / [C++](algo-library/src/main/resources/cpp/islands.cpp) |
| N 皇后 | [力扣 51](https://leetcode.cn/problems/n-queens/) | ✓ / ✓ | 289/289 | ✓ | ✓ | ✓ | ✓ | 4 | 2 | 10/10 | 85 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/n-queens.algo) / [C++](algo-library/src/main/resources/cpp/n-queens.cpp) |
| 分割回文串 | [力扣 131](https://leetcode.cn/problems/palindrome-partitioning/) | ✓ / ✓ | 97/97 | ✓ | ✓ | ✓ | ✓ | 4 | 9 | 11/11 | 13 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/palindrome-cut.algo) / [C++](algo-library/src/main/resources/cpp/palindrome-cut.cpp) |
| 括号生成 | [力扣 22](https://leetcode.cn/problems/generate-parentheses/) | ✓ / ✓ | 168/168 | ✓ | ✓ | ✓ | ✓ | 3 | 1 | 11/11 | 25 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/parentheses.algo) / [C++](algo-library/src/main/resources/cpp/parentheses.cpp) |
| 全排列 II | [力扣 47](https://leetcode.cn/problems/permutations-ii/) | ✓ / ✓ | 146/146 | ✓ | ✓ | ✓ | ✓ | 4 | 3 | 13/13 | 20 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/permute-unique.algo) / [C++](algo-library/src/main/resources/cpp/permute-unique.cpp) |
| 全排列 | [力扣 46](https://leetcode.cn/problems/permutations/) | ✓ / ✓ | 130/130 | ✓ | ✓ | ✓ | ✓ | 4 | 2 | 9/9 | 20 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/permute.algo) / [C++](algo-library/src/main/resources/cpp/permute.cpp) |
| 电话号码的字母组合 | [力扣 17](https://leetcode.cn/problems/letter-combinations-of-a-phone-number/) | ✓ / ✓ | 181/181 | ✓ | ✓ | ✓ | ✓ | 4 | 2 | 9/9 | 10 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/phone.algo) / [C++](algo-library/src/main/resources/cpp/phone.cpp) |
| 后序遍历 | [力扣 145](https://leetcode.cn/problems/binary-tree-postorder-traversal/) | ✓ / ✓ | 90/90 | ✓ | ✓ | ✓ | ✓ | 4 | 5 | 8/8 | 10 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/postorder.algo) / [C++](algo-library/src/main/resources/cpp/postorder.cpp) |
| 二叉树 DFS · 前序遍历 | [力扣 144](https://leetcode.cn/problems/binary-tree-preorder-traversal/) | ✓ / ✓ | 90/90 | ✓ | ✓ | ✓ | ✓ | 4 | 5 | 8/8 | 10 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/preorder.algo) / [C++](algo-library/src/main/resources/cpp/preorder.cpp) |
| 快速排序 | [力扣 912](https://leetcode.cn/problems/sort-an-array/) | ✓ / ✓ | 134/134 | ✓ | ✓ | ✓ | ✓ | 4 | 5 | 12/12 | 24 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/quick.algo) / [C++](algo-library/src/main/resources/cpp/quick.cpp) |
| 打家劫舍 · 记忆化搜索 | [力扣 198](https://leetcode.cn/problems/house-robber/) | ✓ / ✓ | 155/155 | ✓ | ✓ | ✓ | ✓ | 6 | 4 | 11/11 | 30 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/rob-memo.algo) / [C++](algo-library/src/main/resources/cpp/rob-memo.cpp) |
| 打家劫舍 · 普通递归 | [力扣 198](https://leetcode.cn/problems/house-robber/) | ✓ / ✓ | 189/189 | ✓ | ✓ | ✓ | ✓ | 6 | 4 | 9/9 | 17 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/rob-rec.algo) / [C++](algo-library/src/main/resources/cpp/rob-rec.cpp) |
| 子集 | [力扣 78](https://leetcode.cn/problems/subsets/) | ✓ / ✓ | 79/79 | ✓ | ✓ | ✓ | ✓ | 4 | 2 | 7/7 | 15 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/subsets.algo) / [C++](algo-library/src/main/resources/cpp/subsets.cpp) |
| 单词搜索 | [力扣 79](https://leetcode.cn/problems/word-search/) | ✓ / ✓ | 185/185 | ✓ | ✓ | ✓ | ✓ | 9 | 8 | 15/15 | 18 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/word-search.algo) / [C++](algo-library/src/main/resources/cpp/word-search.cpp) |

### H · 贪心（12）

| 课例 | 力扣 | Java / C++ | 动画帧 | 输入 | 解释 | 复杂度 | 边界说明 | 样例 | 额外边界 | 同步行 | 预测 | 随机 | 自动化 | 源码 |
|---|---|---|---:|---|---|---|---|---:|---:|---:|---:|---:|---|---|
| 分发饼干 | [力扣 455](https://leetcode.cn/problems/assign-cookies/) | ✓ / ✓ | 39/39 | ✓ | ✓ | ✓ | ✓ | 5 | 2 | 6/6 | 8 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/cookies.algo) / [C++](algo-library/src/main/resources/cpp/cookies.cpp) |
| 加油站 | [力扣 134](https://leetcode.cn/problems/gas-station/) | ✓ / ✓ | 56/56 | ✓ | ✓ | ✓ | ✓ | 5 | 2 | 6/6 | 24 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/gas-station.algo) / [C++](algo-library/src/main/resources/cpp/gas-station.cpp) |
| 跳跃游戏 | [力扣 55](https://leetcode.cn/problems/jump-game/) | ✓ / ✓ | 32/32 | ✓ | ✓ | ✓ | ✓ | 5 | 7 | 6/6 | 9 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/jump.algo) / [C++](algo-library/src/main/resources/cpp/jump.cpp) |
| 跳跃游戏 II | [力扣 45](https://leetcode.cn/problems/jump-game-ii/) | ✓ / ✓ | 78/78 | ✓ | ✓ | ✓ | ✓ | 6 | 7 | 12/12 | 11 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/jump2.algo) / [C++](algo-library/src/main/resources/cpp/jump2.cpp) |
| Kruskal 最小生成树 | [力扣练习 1584](https://leetcode.cn/problems/min-cost-to-connect-all-points/) | ✓ / ✓ | 119/119 | ✓ | ✓ | ✓ | ✓ | 5 | 3 | 13/13 | 10 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/kruskal.algo) / [C++](algo-library/src/main/resources/cpp/kruskal.cpp) |
| 多数元素 · 摩尔投票 | [力扣 169](https://leetcode.cn/problems/majority-element/) | ✓ / ✓ | 48/48 | ✓ | ✓ | ✓ | ✓ | 4 | 2 | 5/5 | 14 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/majority-element.algo) / [C++](algo-library/src/main/resources/cpp/majority-element.cpp) |
| 合并区间 | [力扣 56](https://leetcode.cn/problems/merge-intervals/) | ✓ / ✓ | 56/56 | ✓ | ✓ | ✓ | ✓ | 5 | 1 | 7/7 | 17 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/merge-intervals.algo) / [C++](algo-library/src/main/resources/cpp/merge-intervals.cpp) |
| 无重叠区间 | [力扣 435](https://leetcode.cn/problems/non-overlapping-intervals/) | ✓ / ✓ | 68/68 | ✓ | ✓ | ✓ | ✓ | 5 | 1 | 8/8 | 13 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/non-overlap.algo) / [C++](algo-library/src/main/resources/cpp/non-overlap.cpp) |
| 划分字母区间 | [力扣 763](https://leetcode.cn/problems/partition-labels/) | ✓ / ✓ | 141/141 | ✓ | ✓ | ✓ | ✓ | 4 | 7 | 8/8 | 37 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/partition.algo) / [C++](algo-library/src/main/resources/cpp/partition.cpp) |
| Prim 最小生成树 | [力扣练习 1584](https://leetcode.cn/problems/min-cost-to-connect-all-points/) | ✓ / ✓ | 132/132 | ✓ | ✓ | ✓ | ✓ | 5 | 3 | 10/10 | 14 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/prim.algo) / [C++](algo-library/src/main/resources/cpp/prim.cpp) |
| 买卖股票的最佳时机 | [力扣 121](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock/) | ✓ / ✓ | 58/58 | ✓ | ✓ | ✓ | ✓ | 6 | 2 | 7/7 | 12 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/stock-once.algo) / [C++](algo-library/src/main/resources/cpp/stock-once.cpp) |
| 买卖股票的最佳时机 II | [力扣 122](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-ii/) | ✓ / ✓ | 71/71 | ✓ | ✓ | ✓ | ✓ | 5 | 2 | 8/8 | 13 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/stock-unlimited.algo) / [C++](algo-library/src/main/resources/cpp/stock-unlimited.cpp) |

### I · 动态规划（34）

| 课例 | 力扣 | Java / C++ | 动画帧 | 输入 | 解释 | 复杂度 | 边界说明 | 样例 | 额外边界 | 同步行 | 预测 | 随机 | 自动化 | 源码 |
|---|---|---|---:|---|---|---|---|---:|---:|---:|---:|---:|---|---|
| Bellman-Ford 最短路径 | [力扣练习 787](https://leetcode.cn/problems/cheapest-flights-within-k-stops/) | ✓ / ✓ | 136/136 | ✓ | ✓ | ✓ | ✓ | 6 | 4 | 12/12 | 28 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/bellman-ford.algo) / [C++](algo-library/src/main/resources/cpp/bellman-ford.cpp) |
| 使用最小花费爬楼梯 | [力扣 746](https://leetcode.cn/problems/min-cost-climbing-stairs/) | ✓ / ✓ | 51/51 | ✓ | ✓ | ✓ | ✓ | 5 | 1 | 5/5 | 12 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/climb-cost.algo) / [C++](algo-library/src/main/resources/cpp/climb-cost.cpp) |
| 爬楼梯 | [力扣 70](https://leetcode.cn/problems/climbing-stairs/) | ✓ / ✓ | 122/122 | ✓ | ✓ | ✓ | ✓ | 5 | 1 | 6/6 | 49 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/climb.algo) / [C++](algo-library/src/main/resources/cpp/climb.cpp) |
| 零钱兑换 | [力扣 322](https://leetcode.cn/problems/coin-change/) | ✓ / ✓ | 292/292 | ✓ | ✓ | ✓ | ✓ | 5 | 2 | 13/13 | 42 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/coin-change.algo) / [C++](algo-library/src/main/resources/cpp/coin-change.cpp) |
| 零钱兑换 II | [力扣 518](https://leetcode.cn/problems/coin-change-ii/) | ✓ / ✓ | 58/58 | ✓ | ✓ | ✓ | ✓ | 5 | 2 | 4/4 | 18 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/coin-count.algo) / [C++](algo-library/src/main/resources/cpp/coin-count.cpp) |
| 编辑距离 | [力扣 72](https://leetcode.cn/problems/edit-distance/) | ✓ / ✓ | 373/373 | ✓ | ✓ | ✓ | ✓ | 6 | 14 | 14/14 | 85 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/edit.algo) / [C++](algo-library/src/main/resources/cpp/edit.cpp) |
| 斐波那契数列 | [力扣 509](https://leetcode.cn/problems/fibonacci-number/) | ✓ / ✓ | 337/337 | ✓ | ✓ | ✓ | ✓ | 4 | 2 | 11/11 | 72 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/fibonacci.algo) / [C++](algo-library/src/main/resources/cpp/fibonacci.cpp) |
| Floyd 全源最短路径 | [力扣练习 1334](https://leetcode.cn/problems/find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance/) | ✓ / ✓ | 116/116 | ✓ | ✓ | ✓ | ✓ | 5 | 4 | 7/7 | 39 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/floyd.algo) / [C++](algo-library/src/main/resources/cpp/floyd.cpp) |
| 0-1 背包 | [力扣练习 474](https://leetcode.cn/problems/ones-and-zeroes/) | ✓ / ✓ | 96/96 | ✓ | ✓ | ✓ | ✓ | 5 | 1 | 9/9 | 18 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/knapsack-01.algo) / [C++](algo-library/src/main/resources/cpp/knapsack-01.cpp) |
| 完全背包 | [力扣练习 377](https://leetcode.cn/problems/combination-sum-iv/) | ✓ / ✓ | 64/64 | ✓ | ✓ | ✓ | ✓ | 5 | 1 | 5/5 | 21 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/knapsack-full.algo) / [C++](algo-library/src/main/resources/cpp/knapsack-full.cpp) |
| 最长公共子序列 | [力扣 1143](https://leetcode.cn/problems/longest-common-subsequence/) | ✓ / ✓ | 120/120 | ✓ | ✓ | ✓ | ✓ | 5 | 14 | 8/8 | 41 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/lcs.algo) / [C++](algo-library/src/main/resources/cpp/lcs.cpp) |
| 最长递增子序列 | [力扣 300](https://leetcode.cn/problems/longest-increasing-subsequence/) | ✓ / ✓ | 171/171 | ✓ | ✓ | ✓ | ✓ | 5 | 7 | 11/11 | 20 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/lis.algo) / [C++](algo-library/src/main/resources/cpp/lis.cpp) |
| 最长回文子串 | [力扣 5](https://leetcode.cn/problems/longest-palindromic-substring/) | ✓ / ✓ | 106/106 | ✓ | ✓ | ✓ | ✓ | 5 | 11 | 5/5 | 41 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/longest-palindrome.algo) / [C++](algo-library/src/main/resources/cpp/longest-palindrome.cpp) |
| 乘积最大子数组 | [力扣 152](https://leetcode.cn/problems/maximum-product-subarray/) | ✓ / ✓ | 75/75 | ✓ | ✓ | ✓ | ✓ | 5 | 4 | 8/8 | 10 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/max-product.algo) / [C++](algo-library/src/main/resources/cpp/max-product.cpp) |
| 最大子数组和 | [力扣 53](https://leetcode.cn/problems/maximum-subarray/) | ✓ / ✓ | 60/60 | ✓ | ✓ | ✓ | ✓ | 5 | 2 | 6/6 | 16 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/max-subarray.algo) / [C++](algo-library/src/main/resources/cpp/max-subarray.cpp) |
| 最小路径和 | [力扣 64](https://leetcode.cn/problems/minimum-path-sum/) | ✓ / ✓ | 87/87 | ✓ | ✓ | ✓ | ✓ | 5 | 1 | 6/6 | 23 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/min-path.algo) / [C++](algo-library/src/main/resources/cpp/min-path.cpp) |
| 分割回文串 | [力扣 131](https://leetcode.cn/problems/palindrome-partitioning/) | ✓ / ✓ | 97/97 | ✓ | ✓ | ✓ | ✓ | 4 | 9 | 11/11 | 13 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/palindrome-cut.algo) / [C++](algo-library/src/main/resources/cpp/palindrome-cut.cpp) |
| 分割等和子集 | [力扣 416](https://leetcode.cn/problems/partition-equal-subset-sum/) | ✓ / ✓ | 81/81 | ✓ | ✓ | ✓ | ✓ | 5 | 1 | 7/7 | 27 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/partition-equal.algo) / [C++](algo-library/src/main/resources/cpp/partition-equal.cpp) |
| 打家劫舍 II | [力扣 213](https://leetcode.cn/problems/house-robber-ii/) | ✓ / ✓ | 65/65 | ✓ | ✓ | ✓ | ✓ | 5 | 4 | 10/10 | 3 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/rob-cycle.algo) / [C++](algo-library/src/main/resources/cpp/rob-cycle.cpp) |
| 打家劫舍 · 记忆化搜索 | [力扣 198](https://leetcode.cn/problems/house-robber/) | ✓ / ✓ | 155/155 | ✓ | ✓ | ✓ | ✓ | 6 | 4 | 11/11 | 30 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/rob-memo.algo) / [C++](algo-library/src/main/resources/cpp/rob-memo.cpp) |
| 打家劫舍 · 滚动变量 | [力扣 198](https://leetcode.cn/problems/house-robber/) | ✓ / ✓ | 86/86 | ✓ | ✓ | ✓ | ✓ | 6 | 4 | 6/6 | 17 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/rob-opt.algo) / [C++](algo-library/src/main/resources/cpp/rob-opt.cpp) |
| 打家劫舍 · 普通递归 | [力扣 198](https://leetcode.cn/problems/house-robber/) | ✓ / ✓ | 189/189 | ✓ | ✓ | ✓ | ✓ | 6 | 4 | 9/9 | 17 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/rob-rec.algo) / [C++](algo-library/src/main/resources/cpp/rob-rec.cpp) |
| 打家劫舍 | [力扣 198](https://leetcode.cn/problems/house-robber/) | ✓ / ✓ | 117/117 | ✓ | ✓ | ✓ | ✓ | 6 | 4 | 13/13 | 12 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/rob.algo) / [C++](algo-library/src/main/resources/cpp/rob.cpp) |
| 完全平方数 | [力扣 279](https://leetcode.cn/problems/perfect-squares/) | ✓ / ✓ | 267/267 | ✓ | ✓ | ✓ | ✓ | 5 | 1 | 5/5 | 102 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/squares.algo) / [C++](algo-library/src/main/resources/cpp/squares.cpp) |
| 买卖股票的最佳时机含冷冻期 | [力扣 309](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-with-cooldown/) | ✓ / ✓ | 80/80 | ✓ | ✓ | ✓ | ✓ | 5 | 2 | 7/7 | 13 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/stock-cooldown.algo) / [C++](algo-library/src/main/resources/cpp/stock-cooldown.cpp) |
| 买卖股票的最佳时机含手续费 | [力扣 714](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-with-transaction-fee/) | ✓ / ✓ | 64/64 | ✓ | ✓ | ✓ | ✓ | 5 | 1 | 7/7 | 15 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/stock-fee.algo) / [C++](algo-library/src/main/resources/cpp/stock-fee.cpp) |
| 买卖股票的最佳时机 IV | [力扣 188](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-iv/) | ✓ / ✓ | 167/167 | ✓ | ✓ | ✓ | ✓ | 6 | 1 | 6/6 | 42 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/stock-k.algo) / [C++](algo-library/src/main/resources/cpp/stock-k.cpp) |
| 买卖股票的最佳时机 | [力扣 121](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock/) | ✓ / ✓ | 58/58 | ✓ | ✓ | ✓ | ✓ | 6 | 2 | 7/7 | 12 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/stock-once.algo) / [C++](algo-library/src/main/resources/cpp/stock-once.cpp) |
| 买卖股票的最佳时机 III | [力扣 123](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-iii/) | ✓ / ✓ | 119/119 | ✓ | ✓ | ✓ | ✓ | 5 | 2 | 9/9 | 20 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/stock-two.algo) / [C++](algo-library/src/main/resources/cpp/stock-two.cpp) |
| 买卖股票的最佳时机 II | [力扣 122](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-ii/) | ✓ / ✓ | 71/71 | ✓ | ✓ | ✓ | ✓ | 5 | 2 | 8/8 | 13 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/stock-unlimited.algo) / [C++](algo-library/src/main/resources/cpp/stock-unlimited.cpp) |
| 杨辉三角 | [力扣 118](https://leetcode.cn/problems/pascals-triangle/) | ✓ / ✓ | 45/45 | ✓ | ✓ | ✓ | ✓ | 4 | 1 | 5/5 | 19 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/triangle.algo) / [C++](algo-library/src/main/resources/cpp/triangle.cpp) |
| 不同路径 | [力扣 62](https://leetcode.cn/problems/unique-paths/) | ✓ / ✓ | 606/606 | ✓ | ✓ | ✓ | ✓ | 5 | 1 | 4/4 | 270 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/unique-paths.algo) / [C++](algo-library/src/main/resources/cpp/unique-paths.cpp) |
| 最长有效括号 | [力扣 32](https://leetcode.cn/problems/longest-valid-parentheses/) | ✓ / ✓ | 55/55 | ✓ | ✓ | ✓ | ✓ | 5 | 4 | 8/8 | 7 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/valid-parens-length.algo) / [C++](algo-library/src/main/resources/cpp/valid-parens-length.cpp) |
| 单词拆分 | [力扣 139](https://leetcode.cn/problems/word-break/) | ✓ / ✓ | 165/165 | ✓ | ✓ | ✓ | ✓ | 6 | 10 | 6/6 | 59 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/word-break.algo) / [C++](algo-library/src/main/resources/cpp/word-break.cpp) |

### J · 图论（15）

| 课例 | 力扣 | Java / C++ | 动画帧 | 输入 | 解释 | 复杂度 | 边界说明 | 样例 | 额外边界 | 同步行 | 预测 | 随机 | 自动化 | 源码 |
|---|---|---|---:|---|---|---|---|---:|---:|---:|---:|---:|---|---|
| Bellman-Ford 最短路径 | [力扣练习 787](https://leetcode.cn/problems/cheapest-flights-within-k-stops/) | ✓ / ✓ | 136/136 | ✓ | ✓ | ✓ | ✓ | 6 | 4 | 12/12 | 28 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/bellman-ford.algo) / [C++](algo-library/src/main/resources/cpp/bellman-ford.cpp) |
| 图的广度优先搜索 BFS | [力扣练习 1971](https://leetcode.cn/problems/find-if-path-exists-in-graph/) | ✓ / ✓ | 82/82 | ✓ | ✓ | ✓ | ✓ | 4 | 3 | 9/9 | 22 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/bfs.algo) / [C++](algo-library/src/main/resources/cpp/bfs.cpp) |
| 并查集路径压缩 | [力扣练习 1971](https://leetcode.cn/problems/find-if-path-exists-in-graph/) | ✓ / ✓ | 103/103 | ✓ | ✓ | ✓ | ✓ | 5 | 3 | 9/9 | 14 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/compression.algo) / [C++](algo-library/src/main/resources/cpp/compression.cpp) |
| 课程表 | [力扣 207](https://leetcode.cn/problems/course-schedule/) | ✓ / ✓ | 92/92 | ✓ | ✓ | ✓ | ✓ | 5 | 1 | 11/11 | 11 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/courses.algo) / [C++](algo-library/src/main/resources/cpp/courses.cpp) |
| 图的深度优先搜索 DFS | [力扣练习 1971](https://leetcode.cn/problems/find-if-path-exists-in-graph/) | ✓ / ✓ | 90/90 | ✓ | ✓ | ✓ | ✓ | 4 | 3 | 8/8 | 22 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/dfs.algo) / [C++](algo-library/src/main/resources/cpp/dfs.cpp) |
| Dijkstra 最短路径 | [力扣练习 743](https://leetcode.cn/problems/network-delay-time/) | ✓ / ✓ | 183/183 | ✓ | ✓ | ✓ | ✓ | 6 | 7 | 13/13 | 24 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/dijkstra.algo) / [C++](algo-library/src/main/resources/cpp/dijkstra.cpp) |
| Floyd 全源最短路径 | [力扣练习 1334](https://leetcode.cn/problems/find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance/) | ✓ / ✓ | 116/116 | ✓ | ✓ | ✓ | ✓ | 5 | 4 | 7/7 | 39 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/floyd.algo) / [C++](algo-library/src/main/resources/cpp/floyd.cpp) |
| 岛屿数量 | [力扣 200](https://leetcode.cn/problems/number-of-islands/) | ✓ / ✓ | 183/183 | ✓ | ✓ | ✓ | ✓ | 5 | 2 | 9/9 | 48 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/islands.algo) / [C++](algo-library/src/main/resources/cpp/islands.cpp) |
| Kruskal 最小生成树 | [力扣练习 1584](https://leetcode.cn/problems/min-cost-to-connect-all-points/) | ✓ / ✓ | 119/119 | ✓ | ✓ | ✓ | ✓ | 5 | 3 | 13/13 | 10 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/kruskal.algo) / [C++](algo-library/src/main/resources/cpp/kruskal.cpp) |
| 腐烂的橘子 | [力扣 994](https://leetcode.cn/problems/rotting-oranges/) | ✓ / ✓ | 180/180 | ✓ | ✓ | ✓ | ✓ | 6 | 2 | 13/13 | 11 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/oranges.algo) / [C++](algo-library/src/main/resources/cpp/oranges.cpp) |
| Prim 最小生成树 | [力扣练习 1584](https://leetcode.cn/problems/min-cost-to-connect-all-points/) | ✓ / ✓ | 132/132 | ✓ | ✓ | ✓ | ✓ | 5 | 3 | 10/10 | 14 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/prim.algo) / [C++](algo-library/src/main/resources/cpp/prim.cpp) |
| 拓扑排序 | [力扣 210](https://leetcode.cn/problems/course-schedule-ii/) | ✓ / ✓ | 75/75 | ✓ | ✓ | ✓ | ✓ | 5 | 1 | 8/8 | 14 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/topological.algo) / [C++](algo-library/src/main/resources/cpp/topological.cpp) |
| Trie 前缀树 | [力扣练习 208](https://leetcode.cn/problems/implement-trie-prefix-tree/) | ✓ / ✓ | 119/119 | ✓ | ✓ | ✓ | ✓ | 4 | 3 | 14/14 | 22 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/trie.algo) / [C++](algo-library/src/main/resources/cpp/trie.cpp) |
| 并查集 | [力扣练习 547](https://leetcode.cn/problems/number-of-provinces/) | ✓ / ✓ | 96/96 | ✓ | ✓ | ✓ | ✓ | 4 | 1 | 10/10 | 10 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/union-find.algo) / [C++](algo-library/src/main/resources/cpp/union-find.cpp) |
| 单词搜索 | [力扣 79](https://leetcode.cn/problems/word-search/) | ✓ / ✓ | 185/185 | ✓ | ✓ | ✓ | ✓ | 9 | 8 | 15/15 | 18 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/word-search.algo) / [C++](algo-library/src/main/resources/cpp/word-search.cpp) |

### K · 进阶数据结构（10）

| 课例 | 力扣 | Java / C++ | 动画帧 | 输入 | 解释 | 复杂度 | 边界说明 | 样例 | 额外边界 | 同步行 | 预测 | 随机 | 自动化 | 源码 |
|---|---|---|---:|---|---|---|---|---:|---:|---:|---:|---:|---|---|
| AVL 树 · 高度平衡与旋转 | [力扣练习 1382](https://leetcode.cn/problems/balance-a-binary-search-tree/) | ✓ / ✓ | 379/379 | ✓ | ✓ | ✓ | ✓ | 8 | 3 | 36/36 | 57 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/avl.algo) / [C++](algo-library/src/main/resources/cpp/avl.cpp) |
| 二叉搜索树 · 插入、查找与删除 | [力扣练习 700](https://leetcode.cn/problems/search-in-a-binary-search-tree/) | ✓ / ✓ | 137/137 | ✓ | ✓ | ✓ | ✓ | 5 | 3 | 24/24 | 17 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/bst.algo) / [C++](algo-library/src/main/resources/cpp/bst.cpp) |
| 并查集路径压缩 | [力扣练习 1971](https://leetcode.cn/problems/find-if-path-exists-in-graph/) | ✓ / ✓ | 103/103 | ✓ | ✓ | ✓ | ✓ | 5 | 3 | 9/9 | 14 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/compression.algo) / [C++](algo-library/src/main/resources/cpp/compression.cpp) |
| 树状数组 · 单点赋值与区间和 | [力扣练习 307](https://leetcode.cn/problems/range-sum-query-mutable/) | ✓ / ✓ | 152/152 | ✓ | ✓ | ✓ | ✓ | 5 | 3 | 15/15 | 23 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/fenwick.algo) / [C++](algo-library/src/main/resources/cpp/fenwick.cpp) |
| 哈希表与冲突链 | [力扣练习 706](https://leetcode.cn/problems/design-hashmap/) | ✓ / ✓ | 372/372 | ✓ | ✓ | ✓ | ✓ | 8 | 12 | 23/23 | 98 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/hash-editor.algo) / [C++](algo-library/src/main/resources/cpp/hash-editor.cpp) |
| Kruskal 最小生成树 | [力扣练习 1584](https://leetcode.cn/problems/min-cost-to-connect-all-points/) | ✓ / ✓ | 119/119 | ✓ | ✓ | ✓ | ✓ | 5 | 3 | 13/13 | 10 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/kruskal.algo) / [C++](algo-library/src/main/resources/cpp/kruskal.cpp) |
| 红黑树基础操作 · 左倾红黑树 | [力扣练习 220](https://leetcode.cn/problems/contains-duplicate-iii/) | ✓ / ✓ | 490/490 | ✓ | ✓ | ✓ | ✓ | 7 | 3 | 43/43 | 41 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/red-black.algo) / [C++](algo-library/src/main/resources/cpp/red-black.cpp) |
| 线段树 · 单点赋值与区间和 | [力扣练习 307](https://leetcode.cn/problems/range-sum-query-mutable/) | ✓ / ✓ | 222/222 | ✓ | ✓ | ✓ | ✓ | 5 | 3 | 19/19 | 36 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/segment-tree.algo) / [C++](algo-library/src/main/resources/cpp/segment-tree.cpp) |
| Trie 前缀树 | [力扣练习 208](https://leetcode.cn/problems/implement-trie-prefix-tree/) | ✓ / ✓ | 119/119 | ✓ | ✓ | ✓ | ✓ | 4 | 3 | 14/14 | 22 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/trie.algo) / [C++](algo-library/src/main/resources/cpp/trie.cpp) |
| 并查集 | [力扣练习 547](https://leetcode.cn/problems/number-of-provinces/) | ✓ / ✓ | 96/96 | ✓ | ✓ | ✓ | ✓ | 4 | 1 | 10/10 | 10 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/union-find.algo) / [C++](algo-library/src/main/resources/cpp/union-find.cpp) |

### 技巧（8）

| 课例 | 力扣 | Java / C++ | 动画帧 | 输入 | 解释 | 复杂度 | 边界说明 | 样例 | 额外边界 | 同步行 | 预测 | 随机 | 自动化 | 源码 |
|---|---|---|---:|---|---|---|---|---:|---:|---:|---:|---:|---|---|
| 寻找重复数 · 快慢指针 | [力扣 287](https://leetcode.cn/problems/find-the-duplicate-number/) | ✓ / ✓ | 72/72 | ✓ | ✓ | ✓ | ✓ | 5 | 2 | 8/8 | 32 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/find-duplicate.algo) / [C++](algo-library/src/main/resources/cpp/find-duplicate.cpp) |
| 多数元素 · 摩尔投票 | [力扣 169](https://leetcode.cn/problems/majority-element/) | ✓ / ✓ | 48/48 | ✓ | ✓ | ✓ | ✓ | 4 | 2 | 5/5 | 14 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/majority-element.algo) / [C++](algo-library/src/main/resources/cpp/majority-element.cpp) |
| 矩阵置零 | [力扣 73](https://leetcode.cn/problems/set-matrix-zeroes/) | ✓ / ✓ | 77/77 | ✓ | ✓ | ✓ | ✓ | 6 | 2 | 12/12 | 23 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/matrix-zeroes.algo) / [C++](algo-library/src/main/resources/cpp/matrix-zeroes.cpp) |
| 下一个排列 | [力扣 31](https://leetcode.cn/problems/next-permutation/) | ✓ / ✓ | 40/40 | ✓ | ✓ | ✓ | ✓ | 6 | 7 | 9/9 | 7 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/next-permutation.algo) / [C++](algo-library/src/main/resources/cpp/next-permutation.cpp) |
| 旋转图像 | [力扣 48](https://leetcode.cn/problems/rotate-image/) | ✓ / ✓ | 71/71 | ✓ | ✓ | ✓ | ✓ | 5 | 2 | 5/5 | 23 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/rotate-image.algo) / [C++](algo-library/src/main/resources/cpp/rotate-image.cpp) |
| 搜索二维矩阵 II | [力扣 240](https://leetcode.cn/problems/search-a-2d-matrix-ii/) | ✓ / ✓ | 51/51 | ✓ | ✓ | ✓ | ✓ | 6 | 2 | 7/7 | 10 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/search-matrix-ii.algo) / [C++](algo-library/src/main/resources/cpp/search-matrix-ii.cpp) |
| 只出现一次的数字 | [力扣 136](https://leetcode.cn/problems/single-number/) | ✓ / ✓ | 45/45 | ✓ | ✓ | ✓ | ✓ | 5 | 1 | 4/4 | 15 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/single-number.algo) / [C++](algo-library/src/main/resources/cpp/single-number.cpp) |
| 颜色分类 · 荷兰国旗 | [力扣 75](https://leetcode.cn/problems/sort-colors/) | ✓ / ✓ | 60/60 | ✓ | ✓ | ✓ | ✓ | 5 | 1 | 9/9 | 13 | 112 | 通过 | [J](algo-library/src/main/resources/lessons/sort-colors.algo) / [C++](algo-library/src/main/resources/cpp/sort-colors.cpp) |

## LeetCode 热题 100

[力扣官方学习计划](https://leetcode.cn/studyplan/top-100-liked/)核对日期为 2026-12-26。题号和链接短名逐项匹配。按题单顺序列出每道题的首选课程，其他课程对同一题的引用不增加计数。

| 序 | 题单分组 | 官方题目 | 应用内课例 | 编号 |
|---:|---|---|---|---|
| 1 | 哈希 | [1 · 两数之和](https://leetcode.cn/problems/two-sum/) | 两数之和 | two-sum |
| 2 | 哈希 | [49 · 字母异位词分组](https://leetcode.cn/problems/group-anagrams/) | 字母异位词分组 | group-anagrams |
| 3 | 哈希 | [128 · 最长连续序列](https://leetcode.cn/problems/longest-consecutive-sequence/) | 最长连续序列 | longest-sequence |
| 4 | 双指针 | [283 · 移动零](https://leetcode.cn/problems/move-zeroes/) | 移动零 | move-zero |
| 5 | 双指针 | [11 · 盛最多水的容器](https://leetcode.cn/problems/container-with-most-water/) | 盛最多水的容器 | container |
| 6 | 双指针 | [15 · 三数之和](https://leetcode.cn/problems/3sum/) | 三数之和 | three-sum |
| 7 | 双指针 | [42 · 接雨水](https://leetcode.cn/problems/trapping-rain-water/) | 接雨水 | rain |
| 8 | 滑动窗口 | [3 · 无重复字符的最长子串](https://leetcode.cn/problems/longest-substring-without-repeating-characters/) | 无重复字符的最长子串 | unique |
| 9 | 滑动窗口 | [438 · 找到字符串中所有字母异位词](https://leetcode.cn/problems/find-all-anagrams-in-a-string/) | 找到字符串中所有字母异位词 | anagrams |
| 10 | 子串 | [560 · 和为 K 的子数组](https://leetcode.cn/problems/subarray-sum-equals-k/) | 和为 K 的子数组 | subarray-k |
| 11 | 子串 | [239 · 滑动窗口最大值](https://leetcode.cn/problems/sliding-window-maximum/) | 滑动窗口最大值 · 单调队列 | window-max |
| 12 | 子串 | [76 · 最小覆盖子串](https://leetcode.cn/problems/minimum-window-substring/) | 最小覆盖子串 | min-cover |
| 13 | 普通数组 | [53 · 最大子数组和](https://leetcode.cn/problems/maximum-subarray/) | 最大子数组和 | max-subarray |
| 14 | 普通数组 | [56 · 合并区间](https://leetcode.cn/problems/merge-intervals/) | 合并区间 | merge-intervals |
| 15 | 普通数组 | [189 · 轮转数组](https://leetcode.cn/problems/rotate-array/) | 轮转数组 | rotate |
| 16 | 普通数组 | [238 · 除了自身以外数组的乘积](https://leetcode.cn/problems/product-of-array-except-self/) | 除了自身以外数组的乘积 | product-except |
| 17 | 普通数组 | [41 · 缺失的第一个正数](https://leetcode.cn/problems/first-missing-positive/) | 缺失的第一个正数 | first-missing |
| 18 | 矩阵 | [73 · 矩阵置零](https://leetcode.cn/problems/set-matrix-zeroes/) | 矩阵置零 | matrix-zeroes |
| 19 | 矩阵 | [54 · 螺旋矩阵](https://leetcode.cn/problems/spiral-matrix/) | 螺旋矩阵 | spiral-matrix |
| 20 | 矩阵 | [48 · 旋转图像](https://leetcode.cn/problems/rotate-image/) | 旋转图像 | rotate-image |
| 21 | 矩阵 | [240 · 搜索二维矩阵 II](https://leetcode.cn/problems/search-a-2d-matrix-ii/) | 搜索二维矩阵 II | search-matrix-ii |
| 22 | 链表 | [160 · 相交链表](https://leetcode.cn/problems/intersection-of-two-linked-lists/) | 相交链表 | intersection |
| 23 | 链表 | [206 · 反转链表](https://leetcode.cn/problems/reverse-linked-list/) | 反转链表 | reverse |
| 24 | 链表 | [234 · 回文链表](https://leetcode.cn/problems/palindrome-linked-list/) | 回文链表 | palindrome-list |
| 25 | 链表 | [141 · 环形链表](https://leetcode.cn/problems/linked-list-cycle/) | 环形链表 | cycle |
| 26 | 链表 | [142 · 环形链表 II](https://leetcode.cn/problems/linked-list-cycle-ii/) | 环形链表 II | cycle-entry |
| 27 | 链表 | [21 · 合并两个有序链表](https://leetcode.cn/problems/merge-two-sorted-lists/) | 合并两个有序链表 | merge-lists |
| 28 | 链表 | [2 · 两数相加](https://leetcode.cn/problems/add-two-numbers/) | 两数相加 | add-lists |
| 29 | 链表 | [19 · 删除链表的倒数第 N 个结点](https://leetcode.cn/problems/remove-nth-node-from-end-of-list/) | 删除链表倒数第 N 个节点 | remove-nth |
| 30 | 链表 | [24 · 两两交换链表中的节点](https://leetcode.cn/problems/swap-nodes-in-pairs/) | 两两交换链表中的节点 | swap-pairs |
| 31 | 链表 | [25 · K 个一组翻转链表](https://leetcode.cn/problems/reverse-nodes-in-k-group/) | K 个一组翻转链表 | reverse-k |
| 32 | 链表 | [138 · 随机链表的复制](https://leetcode.cn/problems/copy-list-with-random-pointer/) | 随机链表的复制 | random-copy |
| 33 | 链表 | [148 · 排序链表](https://leetcode.cn/problems/sort-list/) | 排序链表 | sort-list |
| 34 | 链表 | [23 · 合并 K 个升序链表](https://leetcode.cn/problems/merge-k-sorted-lists/) | 合并 K 个升序链表 | merge-k-lists |
| 35 | 链表 | [146 · LRU 缓存](https://leetcode.cn/problems/lru-cache/) | LRU 缓存 | lru |
| 36 | 二叉树 | [94 · 二叉树的中序遍历](https://leetcode.cn/problems/binary-tree-inorder-traversal/) | 中序遍历 | inorder |
| 37 | 二叉树 | [104 · 二叉树的最大深度](https://leetcode.cn/problems/maximum-depth-of-binary-tree/) | 二叉树的最大深度 | depth |
| 38 | 二叉树 | [226 · 翻转二叉树](https://leetcode.cn/problems/invert-binary-tree/) | 翻转二叉树 | invert |
| 39 | 二叉树 | [101 · 对称二叉树](https://leetcode.cn/problems/symmetric-tree/) | 对称二叉树 | symmetric |
| 40 | 二叉树 | [543 · 二叉树的直径](https://leetcode.cn/problems/diameter-of-binary-tree/) | 二叉树的直径 | diameter |
| 41 | 二叉树 | [102 · 二叉树的层序遍历](https://leetcode.cn/problems/binary-tree-level-order-traversal/) | 二叉树层序遍历 | level |
| 42 | 二叉树 | [108 · 将有序数组转换为二叉搜索树](https://leetcode.cn/problems/convert-sorted-array-to-binary-search-tree/) | 将有序数组转换为二叉搜索树 | sorted-bst |
| 43 | 二叉树 | [98 · 验证二叉搜索树](https://leetcode.cn/problems/validate-binary-search-tree/) | 验证二叉搜索树 | valid-bst |
| 44 | 二叉树 | [230 · 二叉搜索树中第 K 小的元素](https://leetcode.cn/problems/kth-smallest-element-in-a-bst/) | 二叉搜索树中第 K 小的元素 | kth-bst |
| 45 | 二叉树 | [199 · 二叉树的右视图](https://leetcode.cn/problems/binary-tree-right-side-view/) | 二叉树的右视图 | right-view |
| 46 | 二叉树 | [114 · 二叉树展开为链表](https://leetcode.cn/problems/flatten-binary-tree-to-linked-list/) | 二叉树展开为链表 | flatten |
| 47 | 二叉树 | [105 · 从前序与中序遍历序列构造二叉树](https://leetcode.cn/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) | 从前序与中序遍历序列构造二叉树 | build-tree |
| 48 | 二叉树 | [437 · 路径总和 III](https://leetcode.cn/problems/path-sum-iii/) | 路径总和 III | path-count |
| 49 | 二叉树 | [236 · 二叉树的最近公共祖先](https://leetcode.cn/problems/lowest-common-ancestor-of-a-binary-tree/) | 二叉树的最近公共祖先 | lca |
| 50 | 二叉树 | [124 · 二叉树中的最大路径和](https://leetcode.cn/problems/binary-tree-maximum-path-sum/) | 二叉树中的最大路径和 | max-path |
| 51 | 图论 | [200 · 岛屿数量](https://leetcode.cn/problems/number-of-islands/) | 岛屿数量 | islands |
| 52 | 图论 | [994 · 腐烂的橘子](https://leetcode.cn/problems/rotting-oranges/) | 腐烂的橘子 | oranges |
| 53 | 图论 | [207 · 课程表](https://leetcode.cn/problems/course-schedule/) | 课程表 | courses |
| 54 | 图论 | [208 · 实现 Trie (前缀树)](https://leetcode.cn/problems/implement-trie-prefix-tree/) | Trie 前缀树 | trie |
| 55 | 回溯 | [46 · 全排列](https://leetcode.cn/problems/permutations/) | 全排列 | permute |
| 56 | 回溯 | [78 · 子集](https://leetcode.cn/problems/subsets/) | 子集 | subsets |
| 57 | 回溯 | [17 · 电话号码的字母组合](https://leetcode.cn/problems/letter-combinations-of-a-phone-number/) | 电话号码的字母组合 | phone |
| 58 | 回溯 | [39 · 组合总和](https://leetcode.cn/problems/combination-sum/) | 组合总和 | combination-sum |
| 59 | 回溯 | [22 · 括号生成](https://leetcode.cn/problems/generate-parentheses/) | 括号生成 | parentheses |
| 60 | 回溯 | [79 · 单词搜索](https://leetcode.cn/problems/word-search/) | 单词搜索 | word-search |
| 61 | 回溯 | [131 · 分割回文串](https://leetcode.cn/problems/palindrome-partitioning/) | 分割回文串 | palindrome-cut |
| 62 | 回溯 | [51 · N 皇后](https://leetcode.cn/problems/n-queens/) | N 皇后 | n-queens |
| 63 | 二分查找 | [35 · 搜索插入位置](https://leetcode.cn/problems/search-insert-position/) | lowerBound · 左边界 | lower |
| 64 | 二分查找 | [74 · 搜索二维矩阵](https://leetcode.cn/problems/search-a-2d-matrix/) | 搜索二维矩阵 · 左闭右开二分 | search-matrix |
| 65 | 二分查找 | [34 · 在排序数组中查找元素的第一个和最后一个位置](https://leetcode.cn/problems/find-first-and-last-position-of-element-in-sorted-array/) | 查找元素的第一个和最后一个位置 | range-search |
| 66 | 二分查找 | [33 · 搜索旋转排序数组](https://leetcode.cn/problems/search-in-rotated-sorted-array/) | 搜索旋转排序数组 | rotated |
| 67 | 二分查找 | [153 · 寻找旋转排序数组中的最小值](https://leetcode.cn/problems/find-minimum-in-rotated-sorted-array/) | 寻找旋转排序数组中的最小值 | rotated-min |
| 68 | 二分查找 | [4 · 寻找两个正序数组的中位数](https://leetcode.cn/problems/median-of-two-sorted-arrays/) | 寻找两个正序数组的中位数 | median-two |
| 69 | 栈 | [20 · 有效的括号](https://leetcode.cn/problems/valid-parentheses/) | 有效的括号 | valid-brackets |
| 70 | 栈 | [155 · 最小栈](https://leetcode.cn/problems/min-stack/) | 最小栈 | min-stack |
| 71 | 栈 | [394 · 字符串解码](https://leetcode.cn/problems/decode-string/) | 字符串解码 | decode-string |
| 72 | 栈 | [739 · 每日温度](https://leetcode.cn/problems/daily-temperatures/) | 每日温度 | daily |
| 73 | 栈 | [84 · 柱状图中最大的矩形](https://leetcode.cn/problems/largest-rectangle-in-histogram/) | 柱状图中最大的矩形 | histogram |
| 74 | 堆 | [215 · 数组中的第K个最大元素](https://leetcode.cn/problems/kth-largest-element-in-an-array/) | 数组中的第 K 个最大元素 · 快速选择 | kth-largest |
| 75 | 堆 | [347 · 前 K 个高频元素](https://leetcode.cn/problems/top-k-frequent-elements/) | 前 K 个高频元素 | top-frequency |
| 76 | 堆 | [295 · 数据流的中位数](https://leetcode.cn/problems/find-median-from-data-stream/) | 数据流的中位数 | stream-median |
| 77 | 贪心算法 | [121 · 买卖股票的最佳时机](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock/) | 买卖股票的最佳时机 | stock-once |
| 78 | 贪心算法 | [55 · 跳跃游戏](https://leetcode.cn/problems/jump-game/) | 跳跃游戏 | jump |
| 79 | 贪心算法 | [45 · 跳跃游戏 II](https://leetcode.cn/problems/jump-game-ii/) | 跳跃游戏 II | jump2 |
| 80 | 贪心算法 | [763 · 划分字母区间](https://leetcode.cn/problems/partition-labels/) | 划分字母区间 | partition |
| 81 | 动态规划 | [70 · 爬楼梯](https://leetcode.cn/problems/climbing-stairs/) | 爬楼梯 | climb |
| 82 | 动态规划 | [118 · 杨辉三角](https://leetcode.cn/problems/pascals-triangle/) | 杨辉三角 | triangle |
| 83 | 动态规划 | [198 · 打家劫舍](https://leetcode.cn/problems/house-robber/) | 打家劫舍 | rob |
| 84 | 动态规划 | [279 · 完全平方数](https://leetcode.cn/problems/perfect-squares/) | 完全平方数 | squares |
| 85 | 动态规划 | [322 · 零钱兑换](https://leetcode.cn/problems/coin-change/) | 零钱兑换 | coin-change |
| 86 | 动态规划 | [139 · 单词拆分](https://leetcode.cn/problems/word-break/) | 单词拆分 | word-break |
| 87 | 动态规划 | [300 · 最长递增子序列](https://leetcode.cn/problems/longest-increasing-subsequence/) | 最长递增子序列 | lis |
| 88 | 动态规划 | [152 · 乘积最大子数组](https://leetcode.cn/problems/maximum-product-subarray/) | 乘积最大子数组 | max-product |
| 89 | 动态规划 | [416 · 分割等和子集](https://leetcode.cn/problems/partition-equal-subset-sum/) | 分割等和子集 | partition-equal |
| 90 | 动态规划 | [32 · 最长有效括号](https://leetcode.cn/problems/longest-valid-parentheses/) | 最长有效括号 | valid-parens-length |
| 91 | 多维动态规划 | [62 · 不同路径](https://leetcode.cn/problems/unique-paths/) | 不同路径 | unique-paths |
| 92 | 多维动态规划 | [64 · 最小路径和](https://leetcode.cn/problems/minimum-path-sum/) | 最小路径和 | min-path |
| 93 | 多维动态规划 | [5 · 最长回文子串](https://leetcode.cn/problems/longest-palindromic-substring/) | 最长回文子串 | longest-palindrome |
| 94 | 多维动态规划 | [1143 · 最长公共子序列](https://leetcode.cn/problems/longest-common-subsequence/) | 最长公共子序列 | lcs |
| 95 | 多维动态规划 | [72 · 编辑距离](https://leetcode.cn/problems/edit-distance/) | 编辑距离 | edit |
| 96 | 技巧 | [136 · 只出现一次的数字](https://leetcode.cn/problems/single-number/) | 只出现一次的数字 | single-number |
| 97 | 技巧 | [169 · 多数元素](https://leetcode.cn/problems/majority-element/) | 多数元素 · 摩尔投票 | majority-element |
| 98 | 技巧 | [75 · 颜色分类](https://leetcode.cn/problems/sort-colors/) | 颜色分类 · 荷兰国旗 | sort-colors |
| 99 | 技巧 | [31 · 下一个排列](https://leetcode.cn/problems/next-permutation/) | 下一个排列 | next-permutation |
| 100 | 技巧 | [287 · 寻找重复数](https://leetcode.cn/problems/find-the-duplicate-number/) | 寻找重复数 · 快慢指针 | find-duplicate |
