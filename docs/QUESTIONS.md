# AlgoStudio 离线题库

[返回首页](../README.md)　·　[按最优解分类看 100 题](CODETOP.md)　·　[下载练习包](https://github.com/AsyncEchoX/AlgoStudio-Desktop/releases/download/v1.2.0/AlgoStudio-Exercises.zip)

这里按题合并 CodeTop 前 100 的多种解法，一共 189 个入口。每项提供独立编写的中文题意、桌面端输入输出、演示范围和第一组样例。点击题名跳到正文，点力扣链接可对照在线要求。

排名和次数来自 [CodeTop](https://codetop.cc/) 默认总榜的 2026-12-28 快照。榜单有 1,160 条记录，本页仅列课程涉及的题。直接匹配的 156 个入口对应 155 个榜单题号，树状数组和线段树都演示第 307 题。另有 28 项标注关联题的次数，5 项未查到记录，频度未知。

每道题在桌面端都可复制完整题面、查看其他样例和演示步骤。课例的长度上限、输入编码、答案顺序可能与在线判题或其他解法有差异。

代码随想录一栏可直接打开文章。“题解”讲同一道题，“专题”讲解相关知识点，“关联题”有不同的题目条件。未核实对应讲解时留空。

## 题目索引

| 题目 | CodeTop | 力扣 | 代码随想录 |
|---|---|---|---|
| [001 无重复字符的最长子串](#001-无重复字符的最长子串) | 第 1 名 · 1235 次 | [力扣 3](https://leetcode.cn/problems/longest-substring-without-repeating-characters/) | [题解](https://programmercarl.com/hot100/0003.longest-substring-without-repeating-characters.html) |
| [002 LRU 缓存](#002-lru-缓存) | 第 2 名 · 973 次 | [力扣练习 146](https://leetcode.cn/problems/lru-cache/) | [题解](https://programmercarl.com/hot100/0146.lru-cache.html) |
| [003 反转链表](#003-反转链表) | 第 3 名 · 766 次 | [力扣 206](https://leetcode.cn/problems/reverse-linked-list/) | [题解](https://programmercarl.com/algo/linked-list/0206-reverse-linked-list.html) |
| [004 数组中的第 K 个最大元素](#004-数组中的第-k-个最大元素) | 第 4 名 · 610 次 | [力扣 215](https://leetcode.cn/problems/kth-largest-element-in-an-array/) | [题解](https://programmercarl.com/hot100/0215.kth-largest-element-in-an-array.html) |
| [005 K 个一组翻转链表](#005-k-个一组翻转链表) | 第 5 名 · 543 次 | [力扣 25](https://leetcode.cn/problems/reverse-nodes-in-k-group/) | [题解](https://programmercarl.com/hot100/0025.reverse-nodes-in-k-group.html) |
| [006 三数之和](#006-三数之和) | 第 6 名 · 499 次 | [力扣 15](https://leetcode.cn/problems/3sum/) | [题解](https://programmercarl.com/algo/hash-table/0015-3sum.html) |
| [007 最大子数组和](#007-最大子数组和) | 第 7 名 · 382 次 | [力扣 53](https://leetcode.cn/problems/maximum-subarray/) | [题解](https://programmercarl.com/algo/greedy/0053-maximum-subarray.html) |
| [008 最长回文子串](#008-最长回文子串) | 第 8 名 · 367 次 | [力扣 5](https://leetcode.cn/problems/longest-palindromic-substring/) | [题解](https://programmercarl.com/algo/other/0005-longest-palindromic-substring.html) |
| [009 手撕快速排序](#009-手撕快速排序) | 第 9 名 · 361 次 | [力扣 912](https://leetcode.cn/problems/sort-an-array/) | — |
| [010 岛屿数量](#010-岛屿数量) | 第 10 名 · 339 次 | [力扣 200](https://leetcode.cn/problems/number-of-islands/) | [题解](https://programmercarl.com/algo/other/0200-number-of-islands-dfs.html) |
| [011 合并两个有序链表](#011-合并两个有序链表) | 第 11 名 · 337 次 | [力扣 21](https://leetcode.cn/problems/merge-two-sorted-lists/) | [题解](https://programmercarl.com/hot100/0021.merge-two-sorted-lists.html) |
| [012 二叉树层序遍历](#012-二叉树层序遍历) | 第 12 名 · 334 次 | [力扣 102](https://leetcode.cn/problems/binary-tree-level-order-traversal/) | [题解](https://programmercarl.com/algo/binary-tree/0102-binary-tree-level-order-traversal.html#_102-%E4%BA%8C%E5%8F%89%E6%A0%91%E7%9A%84%E5%B1%82%E5%BA%8F%E9%81%8D%E5%8E%86) |
| [013 搜索旋转排序数组](#013-搜索旋转排序数组) | 第 13 名 · 325 次 | [力扣 33](https://leetcode.cn/problems/search-in-rotated-sorted-array/) | [题解](https://programmercarl.com/hot100/0033.search-in-rotated-sorted-array.html) |
| [014 合并两个有序数组](#014-合并两个有序数组) | 第 14 名 · 308 次 | [力扣 88](https://leetcode.cn/problems/merge-sorted-array/) | — |
| [015 两数之和](#015-两数之和) | 第 15 名 · 308 次 | [力扣 1](https://leetcode.cn/problems/two-sum/) | [题解](https://programmercarl.com/algo/hash-table/0001-two-sum.html) |
| [016 全排列](#016-全排列) | 第 16 名 · 307 次 | [力扣 46](https://leetcode.cn/problems/permutations/) | [题解](https://programmercarl.com/algo/backtracking/0046-permutations.html) |
| [017 有效的括号](#017-有效的括号) | 第 17 名 · 303 次 | [力扣 20](https://leetcode.cn/problems/valid-parentheses/) | [题解](https://programmercarl.com/algo/stack-queue/0020-valid-parentheses.html) |
| [018 买卖股票的最佳时机](#018-买卖股票的最佳时机) | 第 18 名 · 284 次 | [力扣 121](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock/) | [题解](https://programmercarl.com/algo/dynamic-programming/0121-best-time-to-buy-and-sell-stock.html) |
| [019 最长递增子序列](#019-最长递增子序列) | 第 19 名 · 278 次 | [力扣 300](https://leetcode.cn/problems/longest-increasing-subsequence/) | [题解](https://programmercarl.com/algo/dynamic-programming/0300-longest-increasing-subsequence.html) |
| [020 反转链表 II](#020-反转链表-ii) | 第 20 名 · 276 次 | [力扣 92](https://leetcode.cn/problems/reverse-linked-list-ii/) | — |
| [021 二叉树的锯齿形层序遍历](#021-二叉树的锯齿形层序遍历) | 第 21 名 · 273 次 | [力扣 103](https://leetcode.cn/problems/binary-tree-zigzag-level-order-traversal/) | — |
| [022 二叉树的最近公共祖先](#022-二叉树的最近公共祖先) | 第 22 名 · 273 次 | [力扣 236](https://leetcode.cn/problems/lowest-common-ancestor-of-a-binary-tree/) | [题解](https://programmercarl.com/algo/binary-tree/0236-lowest-common-ancestor-of-a-binary-tree.html) |
| [023 合并 K 个升序链表](#023-合并-k-个升序链表) | 第 23 名 · 266 次 | [力扣 23](https://leetcode.cn/problems/merge-k-sorted-lists/) | [题解](https://programmercarl.com/hot100/0023.merge-k-sorted-lists.html) |
| [024 螺旋矩阵](#024-螺旋矩阵) | 第 24 名 · 263 次 | [力扣 54](https://leetcode.cn/problems/spiral-matrix/) | [题解](https://programmercarl.com/algo/other/0054-spiral-matrix.html) |
| [025 重排链表](#025-重排链表) | 第 25 名 · 260 次 | [力扣 143](https://leetcode.cn/problems/reorder-list/) | [题解](https://programmercarl.com/algo/other/0143-reorder-list.html) |
| [026 环形链表](#026-环形链表) | 第 26 名 · 259 次 | [力扣 141](https://leetcode.cn/problems/linked-list-cycle/) | [题解](https://programmercarl.com/algo/other/0141-linked-list-cycle.html) |
| [027 合并区间](#027-合并区间) | 第 27 名 · 251 次 | [力扣 56](https://leetcode.cn/problems/merge-intervals/) | [题解](https://programmercarl.com/algo/greedy/0056-merge-intervals.html) |
| [028 字符串相加](#028-字符串相加) | 第 28 名 · 246 次 | [力扣 415](https://leetcode.cn/problems/add-strings/) | — |
| [029 编辑距离](#029-编辑距离) | 第 29 名 · 210 次 | [力扣 72](https://leetcode.cn/problems/edit-distance/) | [题解](https://programmercarl.com/algo/dynamic-programming/0072-edit-distance.html) |
| [030 接雨水](#030-接雨水) | 第 30 名 · 203 次 | [力扣 42](https://leetcode.cn/problems/trapping-rain-water/) | [题解](https://programmercarl.com/algo/monotonic-stack/0042-trapping-rain-water.html) |
| [031 最长公共子序列](#031-最长公共子序列) | 第 31 名 · 203 次 | [力扣 1143](https://leetcode.cn/problems/longest-common-subsequence/) | [题解](https://programmercarl.com/algo/dynamic-programming/1143-longest-common-subsequence.html) |
| [032 相交链表](#032-相交链表) | 第 32 名 · 203 次 | [力扣 160](https://leetcode.cn/problems/intersection-of-two-linked-lists/) | [题解](https://programmercarl.com/hot100/0160.intersection-of-two-linked-lists.html) |
| [033 删除链表倒数第 N 个节点](#033-删除链表倒数第-n-个节点) | 第 33 名 · 191 次 | [力扣 19](https://leetcode.cn/problems/remove-nth-node-from-end-of-list/) | [题解](https://programmercarl.com/algo/linked-list/0019-remove-nth-node-from-end-of-list.html) |
| [034 删除排序链表中的重复元素 II](#034-删除排序链表中的重复元素-ii) | 第 34 名 · 188 次 | [力扣 82](https://leetcode.cn/problems/remove-duplicates-from-sorted-list-ii/) | — |
| [035 复原 IP 地址](#035-复原-ip-地址) | 第 35 名 · 188 次 | [力扣 93](https://leetcode.cn/problems/restore-ip-addresses/) | [题解](https://programmercarl.com/algo/backtracking/0093-restore-ip-addresses.html) |
| [036 二叉树中的最大路径和](#036-二叉树中的最大路径和) | 第 36 名 · 187 次 | [力扣 124](https://leetcode.cn/problems/binary-tree-maximum-path-sum/) | [题解](https://programmercarl.com/hot100/0124.binary-tree-maximum-path-sum.html) |
| [037 寻找两个正序数组的中位数](#037-寻找两个正序数组的中位数) | 第 37 名 · 175 次 | [力扣 4](https://leetcode.cn/problems/median-of-two-sorted-arrays/) | [题解](https://programmercarl.com/hot100/0004.median-of-two-sorted-arrays.html) |
| [038 环形链表 II](#038-环形链表-ii) | 第 38 名 · 173 次 | [力扣 142](https://leetcode.cn/problems/linked-list-cycle-ii/) | [题解](https://programmercarl.com/algo/linked-list/0142-linked-list-cycle-ii.html) |
| [039 比较版本号](#039-比较版本号) | 第 39 名 · 167 次 | [力扣 165](https://leetcode.cn/problems/compare-version-numbers/) | — |
| [040 滑动窗口最大值](#040-滑动窗口最大值) | 第 40 名 · 162 次 | [力扣 239](https://leetcode.cn/problems/sliding-window-maximum/) | [题解](https://programmercarl.com/algo/stack-queue/0239-sliding-window-maximum.html) |
| [041 二叉树的右视图](#041-二叉树的右视图) | 第 41 名 · 161 次 | [力扣 199](https://leetcode.cn/problems/binary-tree-right-side-view/) | [题解](https://programmercarl.com/hot100/0199.binary-tree-right-side-view.html) |
| [042 括号生成](#042-括号生成) | 第 42 名 · 154 次 | [力扣 22](https://leetcode.cn/problems/generate-parentheses/) | [题解](https://programmercarl.com/hot100/0022.generate-parentheses.html) |
| [043 二分查找](#043-二分查找) | 第 43 名 · 153 次 | [力扣 704](https://leetcode.cn/problems/binary-search/) | [题解](https://programmercarl.com/algo/array/0704-binary-search.html) |
| [044 最长有效括号](#044-最长有效括号) | 第 44 名 · 151 次 | [力扣 32](https://leetcode.cn/problems/longest-valid-parentheses/) | [题解](https://programmercarl.com/hot100/0032.longest-valid-parentheses.html) |
| [045 x 的平方根](#045-x-的平方根) | 第 45 名 · 150 次 | [力扣 69](https://leetcode.cn/problems/sqrtx/) | — |
| [046 排序链表](#046-排序链表) | 第 46 名 · 149 次 | [力扣 148](https://leetcode.cn/problems/sort-list/) | [题解](https://programmercarl.com/hot100/0148.sort-list.html) |
| [047 中序遍历](#047-中序遍历) | 第 47 名 · 144 次 | [力扣 94](https://leetcode.cn/problems/binary-tree-inorder-traversal/) | [题解](https://programmercarl.com/hot100/0094.binary-tree-inorder-traversal.html) |
| [048 用栈实现队列](#048-用栈实现队列) | 第 48 名 · 143 次 | [力扣 232](https://leetcode.cn/problems/implement-queue-using-stacks/) | [题解](https://programmercarl.com/algo/stack-queue/0232-implement-queue-using-stacks.html) |
| [049 下一个排列](#049-下一个排列) | 第 49 名 · 137 次 | [力扣 31](https://leetcode.cn/problems/next-permutation/) | [题解](https://programmercarl.com/algo/other/0031-next-permutation.html) |
| [050 字符串相乘](#050-字符串相乘) | 第 50 名 · 136 次 | [力扣 43](https://leetcode.cn/problems/multiply-strings/) | — |
| [051 零钱兑换](#051-零钱兑换) | 第 51 名 · 136 次 | [力扣 322](https://leetcode.cn/problems/coin-change/) | [题解](https://programmercarl.com/algo/dynamic-programming/0322-coin-change.html) |
| [052 爬楼梯](#052-爬楼梯) | 第 52 名 · 136 次 | [力扣 70](https://leetcode.cn/problems/climbing-stairs/) | [题解](https://programmercarl.com/algo/dynamic-programming/0070-climbing-stairs.html) |
| [053 最小覆盖子串](#053-最小覆盖子串) | 第 53 名 · 136 次 | [力扣 76](https://leetcode.cn/problems/minimum-window-substring/) | [题解](https://programmercarl.com/hot100/0076.minimum-window-substring.html) |
| [054 字符串转换整数 (atoi)](#054-字符串转换整数-atoi) | 第 54 名 · 135 次 | [力扣 8](https://leetcode.cn/problems/string-to-integer-atoi/) | — |
| [055 两数相加](#055-两数相加) | 第 55 名 · 133 次 | [力扣 2](https://leetcode.cn/problems/add-two-numbers/) | [题解](https://programmercarl.com/hot100/0002.add-two-numbers.html) |
| [056 从前序与中序遍历序列构造二叉树](#056-从前序与中序遍历序列构造二叉树) | 第 56 名 · 118 次 | [力扣 105](https://leetcode.cn/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) | [题解](https://programmercarl.com/hot100/0105.construct-binary-tree-from-preorder-and-inorder-traversal.html) |
| [057 缺失的第一个正数](#057-缺失的第一个正数) | 第 57 名 · 116 次 | [力扣 41](https://leetcode.cn/problems/first-missing-positive/) | [题解](https://programmercarl.com/hot100/0041.first-missing-positive.html) |
| [058 子集](#058-子集) | 第 58 名 · 108 次 | [力扣 78](https://leetcode.cn/problems/subsets/) | [题解](https://programmercarl.com/algo/backtracking/0078-subsets.html) |
| [059 反转字符串中的单词](#059-反转字符串中的单词) | 第 59 名 · 107 次 | [力扣 151](https://leetcode.cn/problems/reverse-words-in-a-string/) | [题解](https://programmercarl.com/algo/string/0151-reverse-words-in-a-string.html) |
| [060 查找元素的第一个和最后一个位置](#060-查找元素的第一个和最后一个位置) | 第 60 名 · 104 次 | [力扣 34](https://leetcode.cn/problems/find-first-and-last-position-of-element-in-sorted-array/) | [题解](https://programmercarl.com/algo/other/0034-find-first-and-last-position-of-element-in-sorted-array.html) |
| [061 字符串解码](#061-字符串解码) | 第 61 名 · 103 次 | [力扣 394](https://leetcode.cn/problems/decode-string/) | [题解](https://programmercarl.com/hot100/0394.decode-string.html) |
| [062 链表中倒数第 k 个节点](#062-链表中倒数第-k-个节点) | 第 62 名 · 103 次 | [力扣 LCR 140](https://leetcode.cn/problems/lian-biao-zhong-dao-shu-di-kge-jie-dian-lcof/) | — |
| [063 求根节点到叶节点数字之和](#063-求根节点到叶节点数字之和) | 第 63 名 · 100 次 | [力扣 129](https://leetcode.cn/problems/sum-root-to-leaf-numbers/) | [题解](https://programmercarl.com/algo/other/0129-sum-root-to-leaf-numbers.html) |
| [064 最小栈](#064-最小栈) | 第 64 名 · 99 次 | [力扣 155](https://leetcode.cn/problems/min-stack/) | [题解](https://programmercarl.com/hot100/0155.min-stack.html) |
| [065 最长连续序列](#065-最长连续序列) | 第 65 名 · 98 次 | [力扣 128](https://leetcode.cn/problems/longest-consecutive-sequence/) | [题解](https://programmercarl.com/hot100/0128.longest-consecutive-sequence.html) |
| [066 对称二叉树](#066-对称二叉树) | 第 66 名 · 98 次 | [力扣 101](https://leetcode.cn/problems/symmetric-tree/) | [题解](https://programmercarl.com/algo/binary-tree/0101-symmetric-tree.html) |
| [067 岛屿的最大面积](#067-岛屿的最大面积) | 第 67 名 · 97 次 | [力扣 695](https://leetcode.cn/problems/max-area-of-island/) | [题解](https://programmercarl.com/algo/other/0695-max-area-of-island.html) |
| [068 用 Rand7() 实现 Rand10()](#068-用-rand7-实现-rand10) | 第 68 名 · 97 次 | [力扣 470](https://leetcode.cn/problems/implement-rand10-using-rand7/) | — |
| [069 最小路径和](#069-最小路径和) | 第 69 名 · 97 次 | [力扣 64](https://leetcode.cn/problems/minimum-path-sum/) | [题解](https://programmercarl.com/hot100/0064.minimum-path-sum.html) |
| [070 组合总和](#070-组合总和) | 第 70 名 · 96 次 | [力扣 39](https://leetcode.cn/problems/combination-sum/) | [题解](https://programmercarl.com/algo/backtracking/0039-combination-sum.html) |
| [071 乘积最大子数组](#071-乘积最大子数组) | 第 71 名 · 92 次 | [力扣 152](https://leetcode.cn/problems/maximum-product-subarray/) | [题解](https://programmercarl.com/hot100/0152.maximum-product-subarray.html) |
| [072 二叉树的最大深度](#072-二叉树的最大深度) | 第 72 名 · 92 次 | [力扣 104](https://leetcode.cn/problems/maximum-depth-of-binary-tree/) | [题解](https://programmercarl.com/algo/binary-tree/0104-maximum-depth-of-binary-tree.html) |
| [073 买卖股票的最佳时机 II](#073-买卖股票的最佳时机-ii) | 第 73 名 · 91 次 | [力扣 122](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-ii/) | [题解](https://programmercarl.com/algo/greedy/0122-best-time-to-buy-and-sell-stock-ii.html) |
| [074 平衡二叉树](#074-平衡二叉树) | 第 74 名 · 90 次 | [力扣 110](https://leetcode.cn/problems/balanced-binary-tree/) | [题解](https://programmercarl.com/algo/binary-tree/0110-balanced-binary-tree.html) |
| [075 最大正方形](#075-最大正方形) | 第 75 名 · 89 次 | [力扣 221](https://leetcode.cn/problems/maximal-square/) | — |
| [076 回文链表](#076-回文链表) | 第 76 名 · 88 次 | [力扣 234](https://leetcode.cn/problems/palindrome-linked-list/) | [题解](https://programmercarl.com/algo/other/0234-palindrome-linked-list.html) |
| [077 和为 K 的子数组](#077-和为-k-的子数组) | 第 77 名 · 85 次 | [力扣 560](https://leetcode.cn/problems/subarray-sum-equals-k/) | [题解](https://programmercarl.com/hot100/0560.subarray-sum-equals-k.html) |
| [078 最大数](#078-最大数) | 第 78 名 · 85 次 | [力扣 179](https://leetcode.cn/problems/largest-number/) | — |
| [079 最长公共前缀](#079-最长公共前缀) | 第 79 名 · 85 次 | [力扣 14](https://leetcode.cn/problems/longest-common-prefix/) | — |
| [080 旋转图像](#080-旋转图像) | 第 80 名 · 85 次 | [力扣 48](https://leetcode.cn/problems/rotate-image/) | [题解](https://programmercarl.com/hot100/0048.rotate-image.html) |
| [081 搜索二维矩阵 II](#081-搜索二维矩阵-ii) | 第 81 名 · 85 次 | [力扣 240](https://leetcode.cn/problems/search-a-2d-matrix-ii/) | [题解](https://programmercarl.com/hot100/0240.search-a-2d-matrix-ii.html) |
| [082 二叉树最大宽度](#082-二叉树最大宽度) | 第 82 名 · 84 次 | [力扣 662](https://leetcode.cn/problems/maximum-width-of-binary-tree/) | — |
| [083 验证二叉搜索树](#083-验证二叉搜索树) | 第 83 名 · 84 次 | [力扣 98](https://leetcode.cn/problems/validate-binary-search-tree/) | [题解](https://programmercarl.com/algo/binary-tree/0098-validate-binary-search-tree.html) |
| [084 二叉树的前序遍历](#084-二叉树的前序遍历) | 第 84 名 · 84 次 | [力扣 144](https://leetcode.cn/problems/binary-tree-preorder-traversal/) | [题解](https://programmercarl.com/algo/binary-tree/iterative-binary-tree-traversal.html#%E5%89%8D%E5%BA%8F%E9%81%8D%E5%8E%86-%E8%BF%AD%E4%BB%A3%E6%B3%95) |
| [085 二叉树的直径](#085-二叉树的直径) | 第 85 名 · 83 次 | [力扣 543](https://leetcode.cn/problems/diameter-of-binary-tree/) | [题解](https://programmercarl.com/hot100/0543.diameter-of-binary-tree.html) |
| [086 寻找峰值](#086-寻找峰值) | 第 86 名 · 80 次 | [力扣 162](https://leetcode.cn/problems/find-peak-element/) | — |
| [087 路径总和 II](#087-路径总和-ii) | 第 87 名 · 78 次 | [力扣 113](https://leetcode.cn/problems/path-sum-ii/) | [题解](https://programmercarl.com/algo/binary-tree/0112-path-sum.html#_113-%E8%B7%AF%E5%BE%84%E6%80%BB%E5%92%8Cii) |
| [088 不同路径](#088-不同路径) | 第 88 名 · 78 次 | [力扣 62](https://leetcode.cn/problems/unique-paths/) | [题解](https://programmercarl.com/algo/dynamic-programming/0062-unique-paths.html) |
| [089 打家劫舍](#089-打家劫舍) | 第 89 名 · 77 次 | [力扣 198](https://leetcode.cn/problems/house-robber/) | [题解](https://programmercarl.com/algo/dynamic-programming/0198-house-robber.html) |
| [090 长度最小的子数组](#090-长度最小的子数组) | 第 90 名 · 74 次 | [力扣 209](https://leetcode.cn/problems/minimum-size-subarray-sum/) | [题解](https://programmercarl.com/algo/array/0209-minimum-size-subarray-sum.html) |
| [091 两两交换链表中的节点](#091-两两交换链表中的节点) | 第 91 名 · 73 次 | [力扣 24](https://leetcode.cn/problems/swap-nodes-in-pairs/) | [题解](https://programmercarl.com/algo/other/0024-swap-nodes-in-pairs.html) |
| [092 单词拆分](#092-单词拆分) | 第 92 名 · 72 次 | [力扣 139](https://leetcode.cn/problems/word-break/) | [题解](https://programmercarl.com/algo/dynamic-programming/0139-word-break.html) |
| [093 路径总和](#093-路径总和) | 第 93 名 · 72 次 | [力扣 112](https://leetcode.cn/problems/path-sum/) | [题解](https://programmercarl.com/algo/binary-tree/0112-path-sum.html) |
| [094 课程表](#094-课程表) | 第 94 名 · 71 次 | [力扣 207](https://leetcode.cn/problems/course-schedule/) | [题解](https://programmercarl.com/algo/other/0207-course-schedule.html) |
| [095 最长重复子数组](#095-最长重复子数组) | 第 95 名 · 71 次 | [力扣 718](https://leetcode.cn/problems/maximum-length-of-repeated-subarray/) | [题解](https://programmercarl.com/algo/dynamic-programming/0718-maximum-length-of-repeated-subarray.html) |
| [096 基本计算器 II](#096-基本计算器-ii) | 第 96 名 · 70 次 | [力扣 227](https://leetcode.cn/problems/basic-calculator-ii/) | — |
| [097 删除排序链表中的重复元素](#097-删除排序链表中的重复元素) | 第 97 名 · 69 次 | [力扣 83](https://leetcode.cn/problems/remove-duplicates-from-sorted-list/) | — |
| [098 移动零](#098-移动零) | 第 98 名 · 68 次 | [力扣 283](https://leetcode.cn/problems/move-zeroes/) | [题解](https://programmercarl.com/algo/other/0283-move-zeroes.html) |
| [099 翻转二叉树](#099-翻转二叉树) | 第 99 名 · 68 次 | [力扣 226](https://leetcode.cn/problems/invert-binary-tree/) | [题解](https://programmercarl.com/algo/binary-tree/0226-invert-binary-tree.html) |
| [100 多数元素](#100-多数元素) | 第 100 名 · 68 次 | [力扣 169](https://leetcode.cn/problems/majority-element/) | [题解](https://programmercarl.com/hot100/0169.majority-element.html) |
| [101 每日温度](#101-每日温度) | 第 101 名 · 65 次 | [力扣 739](https://leetcode.cn/problems/daily-temperatures/) | [题解](https://programmercarl.com/algo/monotonic-stack/0739-daily-temperatures.html) |
| [102 堆排序](#102-堆排序) | 第 102 名 · 64 次 | [力扣 912](https://leetcode.cn/problems/sort-an-array/) | — |
| [103 单词搜索](#103-单词搜索) | 第 104 名 · 61 次 | [力扣 79](https://leetcode.cn/problems/word-search/) | [题解](https://programmercarl.com/hot100/0079.word-search.html) |
| [104 盛最多水的容器](#104-盛最多水的容器) | 第 106 名 · 59 次 | [力扣 11](https://leetcode.cn/problems/container-with-most-water/) | [题解](https://programmercarl.com/hot100/0011.container-with-most-water.html) |
| [105 寻找旋转排序数组中的最小值](#105-寻找旋转排序数组中的最小值) | 第 107 名 · 59 次 | [力扣 153](https://leetcode.cn/problems/find-minimum-in-rotated-sorted-array/) | [题解](https://programmercarl.com/hot100/0153.find-minimum-in-rotated-sorted-array.html) |
| [106 随机链表的复制](#106-随机链表的复制) | 第 108 名 · 59 次 | [力扣 138](https://leetcode.cn/problems/copy-list-with-random-pointer/) | [题解](https://programmercarl.com/hot100/0138.copy-list-with-random-pointer.html) |
| [107 全排列 II](#107-全排列-ii) | 第 110 名 · 58 次 | [力扣 47](https://leetcode.cn/problems/permutations-ii/) | [题解](https://programmercarl.com/algo/backtracking/0047-permutations-ii.html) |
| [108 跳跃游戏](#108-跳跃游戏) | 第 112 名 · 57 次 | [力扣 55](https://leetcode.cn/problems/jump-game/) | [题解](https://programmercarl.com/algo/greedy/0055-jump-game.html) |
| [109 买卖股票的最佳时机 III](#109-买卖股票的最佳时机-iii) | 第 114 名 · 56 次 | [力扣 123](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-iii/) | [题解](https://programmercarl.com/algo/dynamic-programming/0123-best-time-to-buy-and-sell-stock-iii.html) |
| [110 只出现一次的数字](#110-只出现一次的数字) | 第 119 名 · 53 次 | [力扣 136](https://leetcode.cn/problems/single-number/) | [题解](https://programmercarl.com/hot100/0136.single-number.html) |
| [111 归并排序](#111-归并排序) | 第 121 名 · 50 次 | [力扣 912](https://leetcode.cn/problems/sort-an-array/) | — |
| [112 搜索二维矩阵 · 左闭右开二分](#112-搜索二维矩阵--左闭右开二分) | 第 122 名 · 49 次 | [力扣 74](https://leetcode.cn/problems/search-a-2d-matrix/) | [题解](https://programmercarl.com/hot100/0074.search-a-2d-matrix.html) |
| [113 颜色分类 · 荷兰国旗](#113-颜色分类--荷兰国旗) | 第 124 名 · 49 次 | [力扣 75](https://leetcode.cn/problems/sort-colors/) | [题解](https://programmercarl.com/hot100/0075.sort-colors.html) |
| [114 零钱兑换 II](#114-零钱兑换-ii) | 第 127 名 · 48 次 | [力扣 518](https://leetcode.cn/problems/coin-change-ii/) | [题解](https://programmercarl.com/algo/dynamic-programming/0518-coin-change-ii.html) |
| [115 前 K 个高频元素](#115-前-k-个高频元素) | 第 131 名 · 47 次 | [力扣 347](https://leetcode.cn/problems/top-k-frequent-elements/) | [题解](https://programmercarl.com/algo/stack-queue/0347-top-k-frequent-elements.html) |
| [116 二叉树展开为链表](#116-二叉树展开为链表) | 第 132 名 · 47 次 | [力扣 114](https://leetcode.cn/problems/flatten-binary-tree-to-linked-list/) | [题解](https://programmercarl.com/hot100/0114.flatten-binary-tree-to-linked-list.html) |
| [117 有序数组去重](#117-有序数组去重) | 第 133 名 · 47 次 | [力扣 26](https://leetcode.cn/problems/remove-duplicates-from-sorted-array/) | — |
| [118 Trie 前缀树](#118-trie-前缀树) | 第 140 名 · 43 次 | [力扣练习 208](https://leetcode.cn/problems/implement-trie-prefix-tree/) | [题解](https://programmercarl.com/hot100/0208.implement-trie-prefix-tree.html) |
| [119 打家劫舍 II](#119-打家劫舍-ii) | 第 143 名 · 42 次 | [力扣 213](https://leetcode.cn/problems/house-robber-ii/) | [题解](https://programmercarl.com/algo/dynamic-programming/0213-house-robber-ii.html) |
| [120 后序遍历](#120-后序遍历) | 第 146 名 · 42 次 | [力扣 145](https://leetcode.cn/problems/binary-tree-postorder-traversal/) | [题解](https://programmercarl.com/algo/binary-tree/recursive-binary-tree-traversal.html) |
| [121 跳跃游戏 II](#121-跳跃游戏-ii) | 第 147 名 · 40 次 | [力扣 45](https://leetcode.cn/problems/jump-game-ii/) | [题解](https://programmercarl.com/algo/greedy/0045-jump-game-ii.html) |
| [122 寻找重复数 · 快慢指针](#122-寻找重复数--快慢指针) | 第 151 名 · 39 次 | [力扣 287](https://leetcode.cn/problems/find-the-duplicate-number/) | [题解](https://programmercarl.com/hot100/0287.find-the-duplicate-number.html) |
| [123 数据流的中位数](#123-数据流的中位数) | 第 154 名 · 38 次 | [力扣练习 295](https://leetcode.cn/problems/find-median-from-data-stream/) | [题解](https://programmercarl.com/hot100/0295.find-median-from-data-stream.html) |
| [124 拓扑排序](#124-拓扑排序) | 第 161 名 · 35 次 | [力扣 210](https://leetcode.cn/problems/course-schedule-ii/) | [题解](https://programmercarl.com/algo/other/0210-course-schedule-ii.html) |
| [125 轮转数组](#125-轮转数组) | 第 167 名 · 34 次 | [力扣 189](https://leetcode.cn/problems/rotate-array/) | [题解](https://programmercarl.com/algo/other/0189-rotate-array.html) |
| [126 二叉搜索树中第 K 小的元素](#126-二叉搜索树中第-k-小的元素) | 第 171 名 · 33 次 | [力扣 230](https://leetcode.cn/problems/kth-smallest-element-in-a-bst/) | [题解](https://programmercarl.com/hot100/0230.kth-smallest-element-in-a-bst.html) |
| [127 分割等和子集](#127-分割等和子集) | 第 176 名 · 31 次 | [力扣 416](https://leetcode.cn/problems/partition-equal-subset-sum/) | [题解](https://programmercarl.com/algo/dynamic-programming/0416-partition-equal-subset-sum.html) |
| [128 电话号码的字母组合](#128-电话号码的字母组合) | 第 184 名 · 28 次 | [力扣 17](https://leetcode.cn/problems/letter-combinations-of-a-phone-number/) | [题解](https://programmercarl.com/algo/backtracking/0017-letter-combinations-of-a-phone-number.html) |
| [129 N 皇后](#129-n-皇后) | 第 190 名 · 27 次 | [力扣 51](https://leetcode.cn/problems/n-queens/) | [题解](https://programmercarl.com/algo/backtracking/0051-n-queens.html) |
| [130 加油站](#130-加油站) | 第 191 名 · 27 次 | [力扣 134](https://leetcode.cn/problems/gas-station/) | [题解](https://programmercarl.com/algo/greedy/0134-gas-station.html) |
| [131 柱状图中最大的矩形](#131-柱状图中最大的矩形) | 第 193 名 · 26 次 | [力扣 84](https://leetcode.cn/problems/largest-rectangle-in-histogram/) | [题解](https://programmercarl.com/algo/monotonic-stack/0084-largest-rectangle-in-histogram.html) |
| [132 完全平方数](#132-完全平方数) | 第 204 名 · 24 次 | [力扣 279](https://leetcode.cn/problems/perfect-squares/) | [题解](https://programmercarl.com/algo/dynamic-programming/0279-perfect-squares.html) |
| [133 划分字母区间](#133-划分字母区间) | 第 218 名 · 22 次 | [力扣 763](https://leetcode.cn/problems/partition-labels/) | [题解](https://programmercarl.com/algo/greedy/0763-partition-labels.html) |
| [134 斐波那契数列](#134-斐波那契数列) | 第 226 名 · 21 次 | [力扣 509](https://leetcode.cn/problems/fibonacci-number/) | [题解](https://programmercarl.com/algo/dynamic-programming/0509-fibonacci-number.html) |
| [135 将有序数组转换为二叉搜索树](#135-将有序数组转换为二叉搜索树) | 第 248 名 · 18 次 | [力扣 108](https://leetcode.cn/problems/convert-sorted-array-to-binary-search-tree/) | [题解](https://programmercarl.com/algo/binary-tree/0108-convert-sorted-array-to-binary-search-tree.html) |
| [136 字母异位词分组](#136-字母异位词分组) | 第 256 名 · 17 次 | [力扣 49](https://leetcode.cn/problems/group-anagrams/) | [题解](https://programmercarl.com/hot100/0049.group-anagrams.html) |
| [137 买卖股票的最佳时机 IV](#137-买卖股票的最佳时机-iv) | 第 258 名 · 17 次 | [力扣 188](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-iv/) | [题解](https://programmercarl.com/algo/dynamic-programming/0188-best-time-to-buy-and-sell-stock-iv.html) |
| [138 找到字符串中所有字母异位词](#138-找到字符串中所有字母异位词) | 第 266 名 · 16 次 | [力扣 438](https://leetcode.cn/problems/find-all-anagrams-in-a-string/) | [题解](https://programmercarl.com/hot100/0438.find-all-anagrams-in-a-string.html) |
| [139 组合](#139-组合) | 第 271 名 · 16 次 | [力扣 77](https://leetcode.cn/problems/combinations/) | [题解](https://programmercarl.com/algo/backtracking/0077-combinations.html) |
| [140 路径总和 III](#140-路径总和-iii) | 第 273 名 · 15 次 | [力扣 437](https://leetcode.cn/problems/path-sum-iii/) | [题解](https://programmercarl.com/hot100/0437.path-sum-iii.html) |
| [141 腐烂的橘子](#141-腐烂的橘子) | 第 280 名 · 15 次 | [力扣 994](https://leetcode.cn/problems/rotting-oranges/) | [题解](https://programmercarl.com/hot100/0994.rotting-oranges.html) |
| [142 除了自身以外数组的乘积](#142-除了自身以外数组的乘积) | 第 282 名 · 15 次 | [力扣 238](https://leetcode.cn/problems/product-of-array-except-self/) | [题解](https://programmercarl.com/hot100/0238.product-of-array-except-self.html) |
| [143 分割回文串](#143-分割回文串) | 第 286 名 · 15 次 | [力扣 131](https://leetcode.cn/problems/palindrome-partitioning/) | [题解](https://programmercarl.com/algo/backtracking/0131-palindrome-partitioning.html) |
| [144 无重叠区间](#144-无重叠区间) | 第 293 名 · 14 次 | [力扣 435](https://leetcode.cn/problems/non-overlapping-intervals/) | [题解](https://programmercarl.com/algo/greedy/0435-non-overlapping-intervals.html) |
| [145 KMP 字符串匹配](#145-kmp-字符串匹配) | 第 317 名 · 13 次 | [力扣 28](https://leetcode.cn/problems/find-the-index-of-the-first-occurrence-in-a-string/) | [题解](https://programmercarl.com/algo/string/0028-find-the-index-of-the-first-occurrence-in-a-string.html) |
| [146 杨辉三角](#146-杨辉三角) | 第 349 名 · 11 次 | [力扣 118](https://leetcode.cn/problems/pascals-triangle/) | [题解](https://programmercarl.com/hot100/0118.pascals-triangle.html) |
| [147 矩阵置零](#147-矩阵置零) | 第 350 名 · 11 次 | [力扣 73](https://leetcode.cn/problems/set-matrix-zeroes/) | [题解](https://programmercarl.com/hot100/0073.set-matrix-zeroes.html) |
| [148 买卖股票的最佳时机含手续费](#148-买卖股票的最佳时机含手续费) | 第 412 名 · 7 次 | [力扣 714](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-with-transaction-fee/) | [题解](https://programmercarl.com/algo/dynamic-programming/0714-best-time-to-buy-and-sell-stock-with-transaction-fee-dynamic-programming.html) |
| [149 买卖股票的最佳时机含冷冻期](#149-买卖股票的最佳时机含冷冻期) | 第 437 名 · 6 次 | [力扣 309](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-with-cooldown/) | [题解](https://programmercarl.com/algo/dynamic-programming/0309-best-time-to-buy-and-sell-stock-with-cooldown.html) |
| [150 分发饼干](#150-分发饼干) | 第 519 名 · 4 次 | [力扣 455](https://leetcode.cn/problems/assign-cookies/) | [题解](https://programmercarl.com/algo/greedy/0455-assign-cookies.html) |
| [151 使用最小花费爬楼梯](#151-使用最小花费爬楼梯) | 第 530 名 · 4 次 | [力扣 746](https://leetcode.cn/problems/min-cost-climbing-stairs/) | [题解](https://programmercarl.com/algo/dynamic-programming/0746-min-cost-climbing-stairs.html) |
| [152 下一个更大元素](#152-下一个更大元素) | 第 593 名 · 3 次 | [力扣练习 496](https://leetcode.cn/problems/next-greater-element-i/) | [题解](https://programmercarl.com/algo/monotonic-stack/0496-next-greater-element-i.html) |
| [153 并查集](#153-并查集) | 第 1100 名 · 1 次 | [力扣练习 547](https://leetcode.cn/problems/number-of-provinces/) | [专题](https://programmercarl.com/algo/graph/union-find-basics.html) |
| [154 定长滑动窗口 · 子数组最大平均数](#154-定长滑动窗口--子数组最大平均数) | 第 1136 名 · 1 次 | [力扣练习 643](https://leetcode.cn/problems/maximum-average-subarray-i/) | — |
| [155 树状数组 · 单点赋值与区间和](#155-树状数组--单点赋值与区间和) | 第 1151 名 · 1 次 | [力扣练习 307](https://leetcode.cn/problems/range-sum-query-mutable/) | — |
| [156 线段树 · 单点赋值与区间和](#156-线段树--单点赋值与区间和) | 第 1151 名 · 1 次 | [力扣练习 307](https://leetcode.cn/problems/range-sum-query-mutable/) | — |
| [157 顺序查找](#157-顺序查找) | 关联「二分查找」 · 153 次 | [力扣练习 704](https://leetcode.cn/problems/binary-search/) | — |
| [158 upperBound · 右边界](#158-upperbound--右边界) | 关联「在排序数组中查找元素的第一个和最后一个位置」 · 104 次 | [力扣练习 34](https://leetcode.cn/problems/find-first-and-last-position-of-element-in-sorted-array/) | [关联题](https://programmercarl.com/algo/other/0034-find-first-and-last-position-of-element-in-sorted-array.html) |
| [159 普通栈操作](#159-普通栈操作) | 关联「用队列实现栈」 · 36 次 | [力扣练习 225](https://leetcode.cn/problems/implement-stack-using-queues/) | [专题](https://programmercarl.com/algo/stack-queue/stack-and-queue-basics.html) |
| [160 普通队列操作](#160-普通队列操作) | 关联「设计循环队列」 · 18 次 | [力扣练习 622](https://leetcode.cn/problems/design-circular-queue/) | [专题](https://programmercarl.com/algo/stack-queue/stack-and-queue-basics.html) |
| [161 哈希表与冲突链](#161-哈希表与冲突链) | 关联「设计哈希映射」 · 15 次 | [力扣练习 706](https://leetcode.cn/problems/design-hashmap/) | [专题](https://programmercarl.com/algo/hash-table/hash-table-basics.html#%E6%8B%89%E9%93%BE%E6%B3%95) |
| [162 冒泡排序](#162-冒泡排序) | 关联「排序数组」 · 14 次 | [力扣练习 912](https://leetcode.cn/problems/sort-an-array/) | — |
| [163 大根堆与小根堆](#163-大根堆与小根堆) | 关联「排序数组」 · 14 次 | [力扣练习 912](https://leetcode.cn/problems/sort-an-array/) | — |
| [164 插入排序](#164-插入排序) | 关联「排序数组」 · 14 次 | [力扣练习 912](https://leetcode.cn/problems/sort-an-array/) | — |
| [165 选择排序](#165-选择排序) | 关联「排序数组」 · 14 次 | [力扣练习 912](https://leetcode.cn/problems/sort-an-array/) | — |
| [166 递归求阶乘](#166-递归求阶乘) | 关联「阶乘后的零」 · 13 次 | [力扣练习 172](https://leetcode.cn/problems/factorial-trailing-zeroes/) | — |
| [167 lowerBound · 左边界](#167-lowerbound--左边界) | 关联「搜索插入位置」 · 8 次 | [力扣练习 35](https://leetcode.cn/problems/search-insert-position/) | [关联题](https://programmercarl.com/algo/other/0035-search-insert-position.html) |
| [168 差分数组](#168-差分数组) | 关联「航班预订统计」 · 7 次 | [力扣练习 1109](https://leetcode.cn/problems/corporate-flight-bookings/) | — |
| [169 数组插入与删除](#169-数组插入与删除) | 关联「移除元素」 · 5 次 | [力扣练习 27](https://leetcode.cn/problems/remove-element/) | [专题](https://programmercarl.com/algo/array/array-basics.html) |
| [170 前缀和](#170-前缀和) | 关联「区域和检索 - 数组不可变」 · 5 次 | [力扣练习 303](https://leetcode.cn/problems/range-sum-query-immutable/) | [专题](https://programmercarl.com/algo/array/kamacoder-0058-range-sum.html) |
| [171 Dijkstra 最短路径](#171-dijkstra-最短路径) | 关联「网络延迟时间」 · 4 次 | [力扣练习 743](https://leetcode.cn/problems/network-delay-time/) | [专题](https://programmercarl.com/algo/graph/kamacoder-0047-meeting-dijkstra-heap.html) |
| [172 二叉搜索树 · 插入、查找与删除](#172-二叉搜索树--插入查找与删除) | 关联「二叉搜索树中的搜索」 · 4 次 | [力扣练习 700](https://leetcode.cn/problems/search-in-a-binary-search-tree/) | [专题](https://programmercarl.com/algo/binary-tree/binary-tree-basics.html#%E4%BA%8C%E5%8F%89%E6%90%9C%E7%B4%A2%E6%A0%91) |
| [173 0-1 背包](#173-0-1-背包) | 关联「一和零」 · 3 次 | [力扣练习 474](https://leetcode.cn/problems/ones-and-zeroes/) | [专题](https://programmercarl.com/algo/dynamic-programming/zero-one-knapsack-basics-part-1.html) |
| [174 完全背包](#174-完全背包) | 关联「组合总和 Ⅳ」 · 3 次 | [力扣练习 377](https://leetcode.cn/problems/combination-sum-iv/) | [专题](https://programmercarl.com/algo/other/complete-knapsack-one-dimensional.html) |
| [175 二维前缀和](#175-二维前缀和) | 关联「二维区域和检索 - 矩阵不可变」 · 3 次 | [力扣练习 304](https://leetcode.cn/problems/range-sum-query-2d-immutable/) | — |
| [176 Bellman-Ford 最短路径](#176-bellman-ford-最短路径) | 关联「K 站中转内最便宜的航班」 · 2 次 | [力扣练习 787](https://leetcode.cn/problems/cheapest-flights-within-k-stops/) | [专题](https://programmercarl.com/algo/graph/kamacoder-0094-city-goods-transportation-i.html) |
| [177 Floyd 全源最短路径](#177-floyd-全源最短路径) | 关联「阈值距离内邻居最少的城市」 · 2 次 | [力扣练习 1334](https://leetcode.cn/problems/find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance/) | [专题](https://programmercarl.com/algo/graph/kamacoder-0097-xiaoming-visits-park.html) |
| [178 单链表操作](#178-单链表操作) | 关联「设计链表」 · 2 次 | [力扣练习 707](https://leetcode.cn/problems/design-linked-list/) | [专题](https://programmercarl.com/algo/linked-list/linked-list-basics.html#%E9%93%BE%E8%A1%A8%E7%9A%84%E6%93%8D%E4%BD%9C) |
| [179 双向链表操作](#179-双向链表操作) | 关联「设计链表」 · 2 次 | [力扣练习 707](https://leetcode.cn/problems/design-linked-list/) | [专题](https://programmercarl.com/algo/linked-list/linked-list-basics.html#%E5%8F%8C%E9%93%BE%E8%A1%A8) |
| [180 循环单链表操作](#180-循环单链表操作) | 关联「设计链表」 · 2 次 | [力扣练习 707](https://leetcode.cn/problems/design-linked-list/) | [专题](https://programmercarl.com/algo/linked-list/linked-list-basics.html#%E5%BE%AA%E7%8E%AF%E9%93%BE%E8%A1%A8) |
| [181 红黑树基础操作 · 左倾红黑树](#181-红黑树基础操作--左倾红黑树) | 关联「存在重复元素 III」 · 2 次 | [力扣练习 220](https://leetcode.cn/problems/contains-duplicate-iii/) | — |
| [182 AVL 树 · 高度平衡与旋转](#182-avl-树--高度平衡与旋转) | 关联「将二叉搜索树变平衡」 · 1 次 | [力扣练习 1382](https://leetcode.cn/problems/balance-a-binary-search-tree/) | [专题](https://programmercarl.com/algo/binary-tree/binary-tree-basics.html#%E5%B9%B3%E8%A1%A1%E4%BA%8C%E5%8F%89%E6%90%9C%E7%B4%A2%E6%A0%91) |
| [183 Kruskal 最小生成树](#183-kruskal-最小生成树) | 关联「连接所有点的最小费用」 · 1 次 | [力扣练习 1584](https://leetcode.cn/problems/min-cost-to-connect-all-points/) | [专题](https://programmercarl.com/algo/graph/kamacoder-0053-treasure-kruskal.html) |
| [184 Prim 最小生成树](#184-prim-最小生成树) | 关联「连接所有点的最小费用」 · 1 次 | [力扣练习 1584](https://leetcode.cn/problems/min-cost-to-connect-all-points/) | [专题](https://programmercarl.com/algo/graph/kamacoder-0053-treasure-prim.html) |
| [185 双端队列操作](#185-双端队列操作) | 未收录 | [力扣练习 641](https://leetcode.cn/problems/design-circular-deque/) | — |
| [186 图的广度优先搜索 BFS](#186-图的广度优先搜索-bfs) | 未收录 | [力扣练习 1971](https://leetcode.cn/problems/find-if-path-exists-in-graph/) | [专题](https://programmercarl.com/algo/graph/breadth-first-search-basics.html) |
| [187 图的深度优先搜索 DFS](#187-图的深度优先搜索-dfs) | 未收录 | [力扣练习 1971](https://leetcode.cn/problems/find-if-path-exists-in-graph/) | [专题](https://programmercarl.com/algo/graph/depth-first-search-basics.html) |
| [188 并查集路径压缩](#188-并查集路径压缩) | 未收录 | [力扣练习 1971](https://leetcode.cn/problems/find-if-path-exists-in-graph/) | [专题](https://programmercarl.com/algo/graph/union-find-basics.html#%E8%B7%AF%E5%BE%84%E5%8E%8B%E7%BC%A9) |
| [189 离散化](#189-离散化) | 未收录 | [力扣练习 1331](https://leetcode.cn/problems/rank-transform-of-an-array/) | — |

## CodeTop 前 100

### 001 无重复字符的最长子串

**第 1 名 · 1235 次**　·　[力扣 3](https://leetcode.cn/problems/longest-substring-without-repeating-characters/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 无重复字符的最长子串](https://programmercarl.com/hot100/0003.longest-substring-without-repeating-characters.html)

给定字符串 s，从中截取一段连续的字符，要求片段内任意两个位置上的字符都不同。求满足条件的片段的最大长度。

#### 输入与输出

一行字符串，支持空串 ""，按 Java char 统计长度。输出最长无重复连续子串的长度。

#### 数据范围与约定

输入一行，最多 128 个 UTF-16 代码单元，比较和计数都以代码单元为准。区分大小写，空格也参与比较。空串写 ""，返回 0。

#### 示例 1

输入

~~~text
abcabcbb
~~~

输出

~~~text
3
~~~

在 abcabcbb 中，开头的 abc 含有 3 个不同字符。整串只出现 a、b、c 三种字符，任何长度为 4 的片段都会有重复，所以答案是 3。

### 002 LRU 缓存

**第 2 名 · 973 次**　·　[力扣练习 146](https://leetcode.cn/problems/lru-cache/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · LRU 缓存](https://programmercarl.com/hot100/0146.lru-cache.html)

榜单题名为「LRU缓存机制」（146）。

给定容量和一串按时间排列的操作，模拟一个初始为空的 LRU 缓存。写入时新增键或覆盖旧值，读取时返回对应的值，找不到键则返回 -1。写入和成功读取都算使用该键，读取失败不改变使用次序。缓存已满时若要新增键，先移除上次使用时间最早的键。按顺序返回所有读取结果。

#### 输入与输出

第一行是容量 1 到 12。第二行用分号分隔至多 40 条操作，1 k v 写入，0 k 0 读取。输出所有读取结果，未命中返回 −1。[] 表示没有操作。

#### 数据范围与约定

首行输入容量，范围为 1 至 12 个键。次行用分号分隔至多 40 条操作，1 k v 表示将键 k 的值设为 v，0 k 0 表示读取键 k。键和值均为 32 位有符号整数。无操作写 []，没有读取时返回 []。

#### 示例 1

输入

~~~text
2
1 1 1;1 2 2;0 1 0;1 3 3;0 2 0;1 4 4;0 1 0;0 3 0;0 4 0
~~~

输出

~~~text
[1, -1, -1, 3, 4]
~~~

容量为 2。写入键 1、2 后读到键 1 的值 1，因此写入键 3 时淘汰键 2。读取键 2 失败，接着写入键 4 时淘汰键 1。最后依次读键 1、3、4，全部读取结果为 [1, -1, -1, 3, 4]。

### 003 反转链表

**第 3 名 · 766 次**　·　[力扣 206](https://leetcode.cn/problems/reverse-linked-list/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 反转链表](https://programmercarl.com/algo/linked-list/0206-reverse-linked-list.html)

给定一条单链表的头节点，反转整条链表的连接方向并返回新的头节点。所有原节点都要保留，节点上的值不变。反转后原尾节点成为头节点，原头节点成为尾节点。

#### 输入与输出

一行整数，按头到尾的次序构成单链表。输出反转后依次访问到的值。相同的数字可以对应不同节点。

#### 数据范围与约定

按从头到尾的顺序输入一行节点值，最多 48 个节点，节点值为 32 位有符号整数，允许重复。空链表写 []，返回空指针。演示按新链表的顺序显示节点值，空链表显示 []。

#### 示例 1

输入

~~~text
1 2 3 4 5
~~~

输出

~~~text
[5, 4, 3, 2, 1]
~~~

原链表为 1 → 2 → 3 → 4 → 5。反转后从节点 5 出发，依次经过 4、3、2，到节点 1 结束，显示 [5, 4, 3, 2, 1]。

### 004 数组中的第 K 个最大元素

**第 4 名 · 610 次**　·　[力扣 215](https://leetcode.cn/problems/kth-largest-element-in-an-array/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 数组中的第 K 个最大元素](https://programmercarl.com/hot100/0215.kth-largest-element-in-an-array.html)

给定整数数组和正整数 k，求所有元素按从大到小的顺序排列时排在第 k 位的数。相同的值每出现一次就占一个名次。

#### 输入与输出

第一行输入非空整数数组，第二行为从 1 开始的排名 k。重复值按出现次数各占一个名次。输出第 k 大的值。

#### 数据范围与约定

首行输入 1 至 128 个 32 位有符号整数，次行输入 k。名次从 1 开始，k 不能超过数组长度。

#### 示例 1

输入

~~~text
3 2 1 5 6 4
2
~~~

输出

~~~text
5
~~~

数组 [3, 2, 1, 5, 6, 4] 中只有 6 比 5 大，5 排在第 2 位，所以 k 为 2 时返回 5。

### 005 K 个一组翻转链表

**第 5 名 · 543 次**　·　[力扣 25](https://leetcode.cn/problems/reverse-nodes-in-k-group/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · K 个一组翻转链表](https://programmercarl.com/hot100/0025.reverse-nodes-in-k-group.html)

给定一条单链表和正整数 k，从头开始每 k 个相邻节点组成一组。反转每个完整组中节点的先后次序，保持各组的相对顺序，末尾不足 k 个节点的部分原样保留。只能改变节点之间的连接，返回新链表的头节点。

#### 输入与输出

第一行是非空链表，第二行是每组大小 k，1 ≤ k ≤ 链长 ≤ 48。输出按完整 k 项分组翻转后的值。

#### 数据范围与约定

首行按顺序输入 1 至 48 个节点的值，均为 32 位有符号整数，可以重复。次行输入 k，取值从 1 到链表长度。演示输出新链表的节点值。

#### 示例 1

输入

~~~text
1 2 3 4 5
3
~~~

输出

~~~text
[3, 2, 1, 4, 5]
~~~

k 为 3 时，前 3 个节点 1、2、3 变为 3、2、1。剩下的 4、5 不够一组，顺序不变，结果为 [3, 2, 1, 4, 5]。

### 006 三数之和

**第 6 名 · 499 次**　·　[力扣 15](https://leetcode.cn/problems/3sum/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 三数之和](https://programmercarl.com/algo/hash-table/0015-3sum.html)

给定一个整数数组，从三个互不相同的下标各取一个数，使这三个数之和为 0。返回所有符合条件的数值三元组。同一组数即使来自不同下标或取数顺序不同，也只列出一次。

#### 输入与输出

第一行整数数组，最多 36 项。输出所有不同的和为零的三元组，每组升序，按字典序排列。

#### 数据范围与约定

一行输入至多 36 个 32 位有符号整数。每组内部按非递减顺序排列，组与组之间按字典序排列。空数组写 []，不足三个数或找不到符合条件的组合时返回 []。

#### 示例 1

输入

~~~text
-1 0 1 2 -1 -4
~~~

输出

~~~text
[[-1, -1, 2], [-1, 0, 1]]
~~~

在 [-1, 0, 1, 2, -1, -4] 中，两个 -1 与 2 的和为 0，任取一个 -1 与 0、1 的和也为 0。后一种只计一次，因此结果是 [[-1, -1, 2], [-1, 0, 1]]。

### 007 最大子数组和

**第 7 名 · 382 次**　·　[力扣 53](https://leetcode.cn/problems/maximum-subarray/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 最大子数组和](https://programmercarl.com/algo/greedy/0053-maximum-subarray.html)

给定一个非空整数数组，选出一段连续且至少包含一个元素的子数组，使其中所有数的和尽可能大。返回这个最大和。

#### 输入与输出

一行 1～80 个整数，单项绝对值不超过 10⁷。输出非空连续子数组的最大和，画布同时标记一种达到最优值的区间。

#### 数据范围与约定

一行输入 1 至 80 个整数，每个数的绝对值不超过 10⁷。可以选单个元素，也可以选整个数组。即使所有数都为负，也必须选取至少一项。

#### 示例 1

输入

~~~text
-2 1 -3 4 -1 2 1 -5 4
~~~

输出

~~~text
6
~~~

在 [-2, 1, -3, 4, -1, 2, 1, -5, 4] 中，连续的 [4, -1, 2, 1] 之和为 6。向左或向右延长都会减小总和，其他连续段也没有更大的和，因此返回 6。

### 008 最长回文子串

**第 8 名 · 367 次**　·　[力扣 5](https://leetcode.cn/problems/longest-palindromic-substring/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 最长回文子串](https://programmercarl.com/algo/other/0005-longest-palindromic-substring.html)

给定字符串 s，找出其中最长的连续回文子串并返回子串本身。回文指从左向右读和从右向左读得到完全相同的字符序列。若有多个最长子串，返回起点最靠左的一个。

#### 输入与输出

一行长度不超过 18 的字符串，空串写 ""。输出最长的连续回文子串，若有多个同长答案则取最靠左的一个。

#### 数据范围与约定

输入一行，最多 18 个字符，每个字符只能占一个 UTF-16 代码单元。区分大小写。空串写 ""，结果也是空串。

#### 示例 1

输入

~~~text
babad
~~~

输出

~~~text
bab
~~~

babad 中的 bab 和 aba 正读反读都相同，长度均为 3，且没有更长的回文。bab 的起点更靠左，所以返回 bab。

### 009 手撕快速排序

**第 9 名 · 361 次**　·　[力扣 912](https://leetcode.cn/problems/sort-an-array/)　·　[返回索引](#题目索引)

给定一个整数数组，将其中的元素按从小到大的顺序重新排列并返回结果。排列后相邻两项中，前一项应小于或等于后一项，每个数的出现次数保持不变。

#### 输入与输出

一行整数数组，输出升序数组。课堂版使用中间位置的值为基准，演示三路划分。

#### 数据范围与约定

一行输入至多 96 个 32 位有符号整数，允许负数和重复值。空数组写 []，返回 []。

#### 示例 1

输入

~~~text
7 2 5 1 8 3 5
~~~

输出

~~~text
[1, 2, 3, 5, 5, 7, 8]
~~~

原数组 [7, 2, 5, 1, 8, 3, 5] 中最小的是 1，最大的是 8。两个 5 都要保留，且都排在 3 和 7 之间，结果为 [1, 2, 3, 5, 5, 7, 8]。

### 010 岛屿数量

**第 10 名 · 339 次**　·　[力扣 200](https://leetcode.cn/problems/number-of-islands/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 岛屿数量](https://programmercarl.com/algo/other/0200-number-of-islands-dfs.html)

给定一张矩形网格地图，1 表示陆地，0 表示水。从一格陆地出发，如果只经过陆地且每步向上、下、左、右移动一格就能到达另一格陆地，它们就属于同一座岛。只在角上接触的格子不能直接互通，地图外视为水。求岛屿的总数。

#### 输入与输出

输入一行 0/1 网格，各行用空格分隔，例如 110 010 001。最多 8 × 8，空网格写 []。1 是陆地，0 是水。输出四向连通的岛数。

#### 数据范围与约定

网格最多 8 行、8 列，各行等长。把每行的 0 和 1 连写，再用空格隔开各行，整张地图输入在同一行。空地图写 []，空地图和全水地图均返回 0。

#### 示例 1

输入

~~~text
11000 11000 00100 00011
~~~

输出

~~~text
3
~~~

左上角的 4 格陆地连成一座岛，第三行第三列的 1 单独成岛，最后一行最右边的两个 1 连成另一座岛。中间那格与另外两片陆地都只在角上相接，共 3 座岛。

### 011 合并两个有序链表

**第 11 名 · 337 次**　·　[力扣 21](https://leetcode.cn/problems/merge-two-sorted-lists/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 合并两个有序链表](https://programmercarl.com/hot100/0021.merge-two-sorted-lists.html)

给定两条互不共享节点的单链表，每条链表的节点值已经按非递减顺序排列。把两条链表的原节点接成一条仍然有序的单链表并返回头节点。数值相同的节点都要保留。

#### 输入与输出

两行分别是两条非降序链表，空链写 []，合计最多 40 个节点。输出拼接后的值序列。

#### 数据范围与约定

分两行按顺序输入各链表的节点值，均为 32 位有符号整数，两条链表合计最多 40 个节点。空链表写 []，两条都为空时结果为 []。演示显示合并后的节点值。

#### 示例 1

输入

~~~text
1 2 4
1 3 4
~~~

输出

~~~text
[1, 1, 2, 3, 4, 4]
~~~

第一条链为 1 → 2 → 4，第二条为 1 → 3 → 4。两条链各有一个 1 和一个 4，中间的 2 排在 3 前面，合并后得到 [1, 1, 2, 3, 4, 4]。

### 012 二叉树层序遍历

**第 12 名 · 334 次**　·　[力扣 102](https://leetcode.cn/problems/binary-tree-level-order-traversal/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 二叉树层序遍历](https://programmercarl.com/algo/binary-tree/0102-binary-tree-level-order-traversal.html#_102-%E4%BA%8C%E5%8F%89%E6%A0%91%E7%9A%84%E5%B1%82%E5%BA%8F%E9%81%8D%E5%8E%86)

榜单题名为「二叉树的层序遍历」（102）。

给定一棵二叉树，按节点到根的距离分层，根节点单独占第一层。按从上到下的顺序返回各层节点值，每层独立成组，组内从左到右排列，跳过缺失的节点。

#### 输入与输出

一行紧凑层序，null 表示空孩子，末尾空位可省略，最多 63 个位置。输出每层从左到右的值列表。

#### 数据范围与约定

一行按层输入，先写根，再依次写每个非空节点的左、右孩子。节点值为 32 位有符号整数，缺位写 null，末尾缺位可省略。含 null 在内最多 63 项。空树写 [] 或 null，返回 []。

#### 示例 1

输入

~~~text
3 9 20 null null 15 7
~~~

输出

~~~text
[[3], [9, 20], [15, 7]]
~~~

根节点是 3，下一层从左到右是 9 和 20。9 没有孩子，20 的两个孩子分别是 15 和 7，因此返回 [[3], [9, 20], [15, 7]]。

### 013 搜索旋转排序数组

**第 13 名 · 325 次**　·　[力扣 33](https://leetcode.cn/problems/search-in-rotated-sorted-array/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 搜索旋转排序数组](https://programmercarl.com/hot100/0033.search-in-rotated-sorted-array.html)

给定一个整数数组和目标值。数组由严格递增的序列旋转而来，即把开头的一段按原顺序移到末尾，也可能没有移动。求目标值在当前数组中的下标，找不到时返回 -1。

#### 输入与输出

第一行是互不相同的升序数组一次旋转后的序列，第二行给出 target。输出命中的下标，缺失返回 −1。

#### 数据范围与约定

首行输入至多 128 个互不相同的整数，次行输入目标值。所有数均为 32 位有符号整数。下标从 0 开始。空数组写 []，返回 -1。

#### 示例 1

输入

~~~text
4 5 6 7 0 1 2
0
~~~

输出

~~~text
4
~~~

数组 [4, 5, 6, 7, 0, 1, 2] 中，目标值 0 前面有 4 个元素，所以它在旋转后的下标为 4。

### 014 合并两个有序数组

**第 14 名 · 308 次**　·　[力扣 88](https://leetcode.cn/problems/merge-sorted-array/)　·　[返回索引](#题目索引)

给定按非递减顺序排列的两个整数数组 A 和 B，有效长度分别为 m 和 n。A 的末尾另有 n 个空位。请将两组有效元素全部合并到 A 中，使它的 m + n 个元素仍然有序，并保留所有重复值。

#### 输入与输出

两行分别为非递减数组 A 和 B，空数组填 []。ACM 入口为 A 在末尾预留 B.length 个位置，原地向后填入合并结果。

#### 数据范围与约定

分两行输入 A 和 B 的有效元素，每行至多 128 个 32 位有符号整数。系统自动为 A 预留空间，输入中的 0 均算有效元素。空数组写 []，两行都为空数组时输出 []。

#### 示例 1

输入

~~~text
1 2 3
2 5 6
~~~

输出

~~~text
[1, 2, 2, 3, 5, 6]
~~~

A 的有效元素是 [1, 2, 3]，B 是 [2, 5, 6]。两份数据中的 2 都排在 1 和 3 之间，5 和 6 排在末尾，最终 A 为 [1, 2, 2, 3, 5, 6]。

### 015 两数之和

**第 15 名 · 308 次**　·　[力扣 1](https://leetcode.cn/problems/two-sum/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 两数之和](https://programmercarl.com/algo/hash-table/0001-two-sum.html)

给定一个整数数组和目标和，找出两个不同位置，使这两个位置上的数相加恰好等于目标和。按从小到大的顺序返回这两个下标。若有多组答案，优先选第二个下标最小的一组，仍并列时选第一个下标最小的一组。

#### 输入与输出

第一行整数数组，第二行目标和。返回一对不同下标 [j, i]。若有多解先选 i 最小的，再选 j 最小的，无解输出 []。

#### 数据范围与约定

首行输入至多 128 个整数，次行输入目标和，均为 32 位有符号整数。下标从 0 开始，允许不同位置的数值相同。空数组写 []，无解时返回 []。

#### 示例 1

输入

~~~text
2 7 11 15
9
~~~

输出

~~~text
[0, 1]
~~~

数组 [2, 7, 11, 15] 中，下标 0 和 1 对应的数是 2 和 7，两数之和恰好为 9，所以返回 [0, 1]。

### 016 全排列

**第 16 名 · 307 次**　·　[力扣 46](https://leetcode.cn/problems/permutations/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 全排列](https://programmercarl.com/algo/backtracking/0046-permutations.html)

给定一组互不相同的整数，列出由这组数构成的全部排列。每个排列必须恰好使用每个数一次，两个排列只要有一个位置的数不同就算不同。结果中每个排列只出现一次。

#### 输入与输出

一行 0 至 5 个互异整数，按字典序输出所有排列。空输入只有一个空排列。

#### 数据范围与约定

一行输入至多 5 个互不相同的 32 位有符号整数。空数组写 []，它有一个空排列，因此返回 [[]]。本课按字典序列出结果。

#### 示例 1

输入

~~~text
1 2 3
~~~

输出

~~~text
[[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
~~~

输入 1、2、3 时，首位有 3 种选择，每种选择下另两个数又有 2 种次序，共 6 个排列。以 3 开头的两项依次为 [3, 1, 2] 和 [3, 2, 1]。

### 017 有效的括号

**第 17 名 · 303 次**　·　[力扣 20](https://leetcode.cn/problems/valid-parentheses/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 有效的括号](https://programmercarl.com/algo/stack-queue/0020-valid-parentheses.html)

给定一串圆括号、方括号和花括号，判断所有括号能否正确配对。每个右括号必须与它左侧最近的尚未配对的左括号类型相同，且最后不能余下任何未配对的括号。符合条件时返回 true，否则返回 false。

#### 输入与输出

输入一行只含 ()、[]、{} 的字符串，最多 128 个字符。空串用 ""。若能按正确类型和嵌套顺序配对，输出 true，否则输出 false。

#### 数据范围与约定

一行最多 128 个字符，只能使用 ()、[]、{} 中的六种半角括号。空串写 ""，视为有效。单独输入 [] 表示一对方括号。

#### 示例 1

输入

~~~text
({[]})
~~~

输出

~~~text
true
~~~

在 ({[]}) 中，最内层的方括号先闭合，接着闭合花括号，最后闭合圆括号。三对括号的类型和嵌套顺序都正确，返回 true。

### 018 买卖股票的最佳时机

**第 18 名 · 284 次**　·　[力扣 121](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 买卖股票的最佳时机](https://programmercarl.com/algo/dynamic-programming/0121-best-time-to-buy-and-sell-stock.html)

给定一只股票按日期先后排列的每日价格。你可以选一天买入一股，再选严格晚于买入日的一天卖出，最多完成一次交易，也可以不交易。利润等于卖价减去买价，求能获得的最大利润。

#### 输入与输出

输入一行按日期排列的非负股价，最多买入并卖出一次，必须先买后卖。输出最大利润，允许不交易。

#### 数据范围与约定

一行按日期顺序输入至多 128 天的价格，每个价格是 0 至 2147483647 之间的整数。空数组写 []。天数不足两天或无法获利时返回 0。

#### 示例 1

输入

~~~text
7 1 5 3 6 4
~~~

输出

~~~text
5
~~~

价格依次是 [7, 1, 5, 3, 6, 4]。第 2 天以 1 买入，第 5 天以 6 卖出，获利 5。价格 7 出现在买入之前，不能用它作为这笔交易的卖价。

### 019 最长递增子序列

**第 19 名 · 278 次**　·　[力扣 300](https://leetcode.cn/problems/longest-increasing-subsequence/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 最长递增子序列](https://programmercarl.com/algo/dynamic-programming/0300-longest-increasing-subsequence.html)

榜单题名为「最长上升子序列」（300）。

给定一个整数数组，按原有顺序选出若干元素，要求从选中的第二个数起，每个数都严格大于上一个选中的数。允许跳过元素，但不能调换先后次序。求这样的递增子序列最多能包含多少个元素。

#### 输入与输出

一行最多 60 个整数。允许跳过元素，但选中下标必须严格递增，数值也必须严格递增。输出最大长度，画布额外还原一条符合原顺序的序列。

#### 数据范围与约定

一行输入至多 60 个 32 位有符号整数。相等的值不能同时出现在严格递增的子序列中。空数组写 []，返回 0。

#### 示例 1

输入

~~~text
10 9 2 5 3 7 101 18
~~~

输出

~~~text
4
~~~

可依次选出 2、3、7、18。把原数组分成 [10, 9, 2]、[5, 3]、[7]、[101, 18] 四段，每段内部都不递增，最多选一个数，所以最大长度为 4。

### 020 反转链表 II

**第 20 名 · 276 次**　·　[力扣 92](https://leetcode.cn/problems/reverse-linked-list-ii/)　·　[返回索引](#题目索引)

给定一条单链表和位置 left、right，将从第 left 个到第 right 个节点的顺序反转，包括两端节点。区间之外的节点顺序不变，所有节点上的值保持原样。返回调整后的头节点。

#### 输入与输出

第一行按节点顺序输入 1 至 48 个整数，第二行输入 left 和 right，均从 1 开始且 left ≤ right。输出局部反转后的值序列。

#### 数据范围与约定

首行输入 1 至 48 个节点的值，均为 32 位有符号整数。次行输入两个位置，满足 1 ≤ left ≤ right ≤ 节点数。两端位置相同时链表不变，演示按顺序显示结果中的节点值。

#### 示例 1

输入

~~~text
1 2 3 4 5
2 4
~~~

输出

~~~text
[1, 4, 3, 2, 5]
~~~

原链表为 1 → 2 → 3 → 4 → 5。需要反转第 2 至第 4 个节点，因此中间一段变为 4 → 3 → 2，首尾的 1 和 5 保持原位，结果为 [1, 4, 3, 2, 5]。

### 021 二叉树的锯齿形层序遍历

**第 21 名 · 273 次**　·　[力扣 103](https://leetcode.cn/problems/binary-tree-zigzag-level-order-traversal/)　·　[返回索引](#题目索引)

榜单题名为「二叉树的锯齿形层次遍历」（103）。

给定一棵二叉树，从根节点所在的第一层起逐层返回节点值，每层独立成组。奇数层从左向右读，偶数层从右向左读。缺失的节点不占输出位置，即使某层只有一个节点，下一层也要换方向。

#### 输入与输出

一行紧凑层序，null 表示空位，最多 63 个位置，[] 表示空树。输出按层分组的锯齿顺序。

#### 数据范围与约定

一行按层输入，先写根，再依次写每个非空节点的左、右孩子。节点值为 32 位有符号整数，缺位写 null，末尾缺位可省略。含 null 在内最多 63 项。空树写 [] 或 null，返回 []。

#### 示例 1

输入

~~~text
3 9 20 null null 15 7
~~~

输出

~~~text
[[3], [20, 9], [15, 7]]
~~~

第一层只有 3。第二层的 9 在左、20 在右，反向读为 [20, 9]。第三层只有 20 的两个孩子，按从左到右读为 [15, 7]。结果是 [[3], [20, 9], [15, 7]]。

### 022 二叉树的最近公共祖先

**第 22 名 · 273 次**　·　[力扣 236](https://leetcode.cn/problems/lowest-common-ancestor-of-a-binary-tree/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 二叉树的最近公共祖先](https://programmercarl.com/algo/binary-tree/0236-lowest-common-ancestor-of-a-binary-tree.html)

给定一棵二叉树和树中两个不同的节点 p、q，求它们的最近公共祖先。一个节点的祖先包括它自己以及从它到根的路径上的所有节点。在两者共有的祖先中，返回离根最远的那个节点。

#### 输入与输出

第一行为互异节点值的紧凑层序，空孩子用 null，至多 63 个位置。第二、三行分别是实际存在的两个不同目标值。输出最近公共祖先的值。

#### 数据范围与约定

首行按层写根和每个非空节点的左、右孩子，缺位写 null，末尾缺位可省略，合计最多 63 项。节点值是互不相同的 32 位有符号整数。第二、三行各写一个目标值，两者互异且都在树中。演示输出祖先的值。

#### 示例 1

输入

~~~text
3 5 1 6 2 0 8 null null 7 4
5
1
~~~

输出

~~~text
3
~~~

目标节点 5 和 1 分别是根节点 3 的左、右孩子。除 3 以外，没有节点能同时成为它们的祖先，所以答案为 3。

### 023 合并 K 个升序链表

**第 23 名 · 266 次**　·　[力扣 23](https://leetcode.cn/problems/merge-k-sorted-lists/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 合并 K 个升序链表](https://programmercarl.com/hot100/0023.merge-k-sorted-lists.html)

榜单题名为「合并K个排序链表」（23）。

给定 k 条单链表，每条链表上的值都按非递减顺序排列。将所有链表中的节点合成一条同样按非递减顺序排列的单链表，返回它的头节点。即使多个节点的值相同，每个节点也都要保留一次。

#### 输入与输出

第一行是链表条数 k（0 到 10），接下来每行一条非降序链，空链写 []。共最多 40 项。输出合并后的值序列。

#### 数据范围与约定

首行输入链表条数 k，范围为 0 至 10。接着每条链表占一行，空链表写 []。节点值为 32 位有符号整数，合计最多 40 个节点。演示输出合并后的节点值，k 为 0 或所有链表都为空时输出 []。

#### 示例 1

输入

~~~text
3
1 4 5
1 3 4
2 6
~~~

输出

~~~text
[1, 1, 2, 3, 4, 4, 5, 6]
~~~

三条链的值依次是 [1, 4, 5]、[1, 3, 4] 和 [2, 6]。前两条链各有一个 1 和一个 4，第三条链的 2 排在两个 1 之后，6 排在末尾，结果为 [1, 1, 2, 3, 4, 4, 5, 6]。

### 024 螺旋矩阵

**第 24 名 · 263 次**　·　[力扣 54](https://leetcode.cn/problems/spiral-matrix/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 螺旋矩阵](https://programmercarl.com/algo/other/0054-spiral-matrix.html)

给定一个矩形整数矩阵，从左上角出发先向右，按顺时针方向沿外圈读取，再按同样的方向逐圈向内读取。每个位置恰好访问一次，返回按访问顺序排列的元素列表。

#### 输入与输出

输入矩形整数矩阵，数字用空格分隔，行间用英文分号分隔，最多 16 行、16 列。输出从左上角开始按顺时针螺旋顺序访问的数值列表。空矩阵用 []。

#### 数据范围与约定

矩阵最多 16 行、16 列，各行等长，元素为 32 位有符号整数。整张矩阵写在一行，同行数字用空格分隔，不同行用分号隔开。空矩阵写 []，返回 []。

#### 示例 1

输入

~~~text
1 2 3;4 5 6;7 8 9
~~~

输出

~~~text
[1, 2, 3, 6, 9, 8, 7, 4, 5]
~~~

这个 3 × 3 矩阵的第一行是 1、2、3，沿右边向下读到 6、9，再向左读到 8、7，向上读到 4。最后读中心的 5，得到 [1, 2, 3, 6, 9, 8, 7, 4, 5]。

### 025 重排链表

**第 25 名 · 260 次**　·　[力扣 143](https://leetcode.cn/problems/reorder-list/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 重排链表](https://programmercarl.com/algo/other/0143-reorder-list.html)

给定一条单链表，将原节点依次排成第一个、最后一个、第二个、倒数第二个的顺序，照此交替，直到每个节点恰好出现一次。只能调整节点之间的连接，不能改写节点值。

#### 输入与输出

一行整数按原链顺序排列，最多 48 个。空链写 []。方法就地重排，控制台按新顺序输出。

#### 数据范围与约定

一行按原顺序输入至多 48 个节点的值，均为 32 位有符号整数，允许重复。空链表写 []。空链表和单节点链表保持原样，演示输出重排后的节点值。

#### 示例 1

输入

~~~text
1 2 3 4 5
~~~

输出

~~~text
[1, 5, 2, 4, 3]
~~~

原链表为 1 → 2 → 3 → 4 → 5。首尾的 1、5 排在最前，接着是 2、4，居中的 3 只放一次，得到 [1, 5, 2, 4, 3]。

### 026 环形链表

**第 26 名 · 259 次**　·　[力扣 141](https://leetcode.cn/problems/linked-list-cycle/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 环形链表](https://programmercarl.com/algo/other/0141-linked-list-cycle.html)

给定单链表的头节点，判断沿 next 指针不断前进时，是否会再次到达已经经过的同一个节点。若会则链表中存在环，返回 true，否则返回 false。两个不同节点的值相同并不表示有环。

#### 输入与输出

第一行是节点值，第二行是尾节点接回的下标 pos，−1 表示无环。最多 48 个节点，输出 true 或 false。

#### 数据范围与约定

首行输入至多 48 个节点的值，均为 32 位有符号整数。次行的 pos 仅用于构造链表，-1 表示链尾指向空，否则表示尾节点接回的下标，从 0 开始且小于节点数。空链表写 []，此时 pos 只能为 -1，返回 false。

#### 示例 1

输入

~~~text
3 2 0 -4
1
~~~

输出

~~~text
true
~~~

节点值依次为 3、2、0、-4。pos 为 1，表示尾节点 -4 指回下标 1 的节点 2。此后会反复经过 2 → 0 → -4 → 2，所以返回 true。

### 027 合并区间

**第 27 名 · 251 次**　·　[力扣 56](https://leetcode.cn/problems/merge-intervals/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 合并区间](https://programmercarl.com/algo/greedy/0056-merge-intervals.html)

给定若干闭区间，每个区间包含自己的两个端点。将所有存在交集的区间合并，返回一组互不相交的闭区间，要求覆盖的范围与原来完全一致。两个区间即使只共用一个端点也要合并。

#### 输入与输出

输入一行闭区间，按“起点 终点”书写，区间间用英文分号分隔。起点可以等于终点。输出按起点升序、合并后互不相交的区间，[] 代表空集合。

#### 数据范围与约定

在一行内输入至多 128 个区间，用分号隔开。每个区间用空格分隔起点和终点，两者均为 32 位有符号整数，且起点不大于终点。结果按起点从小到大排列。空集合写 []，返回 []。

#### 示例 1

输入

~~~text
1 3;2 6;8 10;15 18
~~~

输出

~~~text
[[1, 6], [8, 10], [15, 18]]
~~~

[1, 3] 与 [2, 6] 共同覆盖 [2, 3]，合起来覆盖 [1, 6]。另外两个区间 [8, 10] 和 [15, 18] 与其他区间都没有交集，结果为 [[1, 6], [8, 10], [15, 18]]。

### 028 字符串相加

**第 28 名 · 246 次**　·　[力扣 415](https://leetcode.cn/problems/add-strings/)　·　[返回索引](#题目索引)

给定两个字符串，各自表示一个非负十进制整数。计算它们的和，并将完整结果以十进制字符串返回。不能将整个输入直接转成整数，也不能使用大整数库。

#### 输入与输出

两行各一个无符号十进制整数，每行 1 至 120 位。除 0 本身外不能有前导零。输出十进制和。

#### 数据范围与约定

分两行输入，每行由 1 至 120 个半角数字组成。只有数字 0 本身可以以 0 开头。结果也应去掉多余的前导零，和为零时写 0。

#### 示例 1

输入

~~~text
999
76
~~~

输出

~~~text
1075
~~~

999 比 1000 少 1，所以 999 加 76 等于 1000 加 75，返回字符串「1075」。

### 029 编辑距离

**第 29 名 · 210 次**　·　[力扣 72](https://leetcode.cn/problems/edit-distance/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 编辑距离](https://programmercarl.com/algo/dynamic-programming/0072-edit-distance.html)

给定源字符串 a 和目标字符串 b。每次可以在任意位置插入一个字符、删除一个字符，或把一个字符替换成另一个字符。三种操作每次都计 1 步，求把 a 变成 b 的最少步数。

#### 输入与输出

两行字符串，分别至多 15 个单 UTF-16 单元字符。空串用 "" 表示。输出编辑距离。

#### 数据范围与约定

两行依次输入 a 和 b，每行最多 15 个字符，每个字符只能占一个 UTF-16 代码单元。区分大小写。空串写 ""，两串相同则返回 0。

#### 示例 1

输入

~~~text
horse
ros
~~~

输出

~~~text
3
~~~

把 horse 中的 h 改为 r，得到 rorse，再删掉中间的 r 和末尾的 e，得到 ros，共 3 步。若只用 2 步就必须全是删除，但原串中 r 在 o 后面，无法只靠删除得到 ros。

### 030 接雨水

**第 30 名 · 203 次**　·　[力扣 42](https://leetcode.cn/problems/trapping-rain-water/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 接雨水](https://programmercarl.com/algo/monotonic-stack/0042-trapping-rain-water.html)

给定一排紧挨着的柱子的高度，每根柱子的宽度为 1，底部在同一水平线上。降雨充足后，水会从两端流走，只有被两侧柱子围住的部分可以积水。求整排柱子上方最终能留下多少单位的水。

#### 输入与输出

一行非负整数柱高，每根柱子宽 1。输出下雨后可以接住的总水量。柱形图可在动画工具栏切换。

#### 数据范围与约定

一行输入至多 128 根柱子从左到右的高度，均为 0 至 2147483647 之间的整数。宽和高均为 1 的一格水计 1 单位。空数组写 []，没有积水时返回 0。

#### 示例 1

输入

~~~text
0 1 0 2 1 0 1 3 2 1 2 1
~~~

输出

~~~text
6
~~~

在 [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1] 中，从左数第 3 根柱子上方存水 1 单位，第 5、6、7 根分别存水 1、2、1 单位，第 10 根再存 1 单位，合计 6 单位。

### 031 最长公共子序列

**第 31 名 · 203 次**　·　[力扣 1143](https://leetcode.cn/problems/longest-common-subsequence/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 最长公共子序列](https://programmercarl.com/algo/dynamic-programming/1143-longest-common-subsequence.html)

给定两个字符串。可以从每个字符串中删去任意多个字符，也可以一个都不删，但要保持余下字符的相对顺序。若两边能得到同一串字符，它就是一个公共子序列。求最长公共子序列的长度。

#### 输入与输出

两行字符串，分别至多 15 个单 UTF-16 单元字符。空串用 "" 表示。输出最长公共子序列长度。

#### 数据范围与约定

两行各输入一个字符串，每行最多 15 个字符，每个字符只能占一个 UTF-16 代码单元。区分大小写。空串写 ""，任一串为空或两串没有共同字符时返回 0。

#### 示例 1

输入

~~~text
abcde
ace
~~~

输出

~~~text
3
~~~

从 abcde 中删去 b 和 d 就得到 ace，与第二个字符串完全一致。第二个字符串总共只有 3 个字符，因此公共子序列最长为 3。

### 032 相交链表

**第 32 名 · 203 次**　·　[力扣 160](https://leetcode.cn/problems/intersection-of-two-linked-lists/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 相交链表](https://programmercarl.com/hot100/0160.intersection-of-two-linked-lists.html)

给定两条无环单链表 A 和 B，找出从两条链的头部出发后遇到的第一个共用节点。相交要求两条链指向同一个节点，从该节点起共用整个尾段。节点值相同不足以判定相交。请保持两条链的结构不变，无交点时返回空指针。

#### 输入与输出

三行依次为 A 的独有前缀、B 的独有前缀、共用后缀，总节点数至多 40。算法返回交点对象，输出其在 A 中的下标；两链不交输出 −1。

#### 数据范围与约定

分三行输入 A 独有的前段、B 独有的前段和共用尾段，各段为空可写 []。三段合计最多 40 个节点，值为 32 位有符号整数，共用节点只计一次。演示输出交点在 A 中从 0 开始的下标，无交点输出 -1。

#### 示例 1

输入

~~~text
4 1
5 6 1
8 4 5
~~~

输出

~~~text
2
~~~

A 独有 [4, 1]，B 独有 [5, 6, 1]，两段末尾的 1 是不同节点。两条链从 [8, 4, 5] 的首节点开始相交，节点 8 在 A 中的下标是 2。

### 033 删除链表倒数第 N 个节点

**第 33 名 · 191 次**　·　[力扣 19](https://leetcode.cn/problems/remove-nth-node-from-end-of-list/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 删除链表倒数第 N 个节点](https://programmercarl.com/algo/linked-list/0019-remove-nth-node-from-end-of-list.html)

榜单题名为「删除链表的倒数第N个节点」（19）。

给定一条非空单链表和正整数 n，删除倒数第 n 个节点，保留其他节点的相对顺序，并返回删除后的头节点。计数从链尾开始，尾节点算倒数第 1 个。

#### 输入与输出

第一行输入链表节点值，第二行输入 n，1 ≤ n ≤ 链长 ≤ 48。输出删去倒数第 n 项后的链表。

#### 数据范围与约定

首行按顺序输入 1 至 48 个节点的值，均为 32 位有符号整数。次行输入 n，范围为 1 至链表长度。演示输出剩余节点的值，删除唯一的节点时输出 []。

#### 示例 1

输入

~~~text
1 2 3 4 5
2
~~~

输出

~~~text
[1, 2, 3, 5]
~~~

对于 1 → 2 → 3 → 4 → 5，倒数第 1 个节点是 5，倒数第 2 个是 4。n 为 2，应删去 4，让 3 直接连到 5，结果为 [1, 2, 3, 5]。

### 034 删除排序链表中的重复元素 II

**第 34 名 · 188 次**　·　[力扣 82](https://leetcode.cn/problems/remove-duplicates-from-sorted-list-ii/)　·　[返回索引](#题目索引)

给定一条节点值按非递减顺序排列的单链表。凡是在原链表中出现两次或更多次的值，都要删除对应的全部节点。保留只出现过一次的节点，顺序不变，返回剩余链表的头节点。

#### 输入与输出

一行最多 48 个非递减整数。空表写 []，输出删除所有重复值节点后的链表。

#### 数据范围与约定

一行按顺序输入至多 48 个节点的值，均为 32 位有符号整数。空链表写 []。演示输出剩余节点的值，原链表为空或所有值均重复时输出 []。

#### 示例 1

输入

~~~text
1 1 2 3 3 4 5 5
~~~

输出

~~~text
[2, 4]
~~~

在 [1, 1, 2, 3, 3, 4, 5, 5] 中，1、3、5 都出现了两次，这 6 个节点全部删除。只有 2 和 4 各出现一次，结果为 [2, 4]。

### 035 复原 IP 地址

**第 35 名 · 188 次**　·　[力扣 93](https://leetcode.cn/problems/restore-ip-addresses/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 复原 IP 地址](https://programmercarl.com/algo/backtracking/0093-restore-ip-addresses.html)

给定一串数字，在数字之间插入三个点，使它成为合法的 IPv4 地址。四段都必须是 0 至 255 的十进制整数，每段至少一位，除单独的 0 外不能有前导零。必须使用全部数字且不能改变顺序，返回所有不同的合法地址。

#### 输入与输出

一行 1 至 20 位十进制字符。返回所有合法 IPv4 字符串，各段优先尝试较短长度。长度不在 4 至 12 内时没有答案。

#### 数据范围与约定

一行输入 1 至 20 个半角数字，不含点。结果从第一段起逐段比较位数，遇到首个长度不同的段时，段较短的地址在前。原串不足 4 位、超过 12 位或无法合法分段时返回 []。

#### 示例 1

输入

~~~text
25525511135
~~~

输出

~~~text
[255.255.11.135, 255.255.111.35]
~~~

25525511135 有 11 位，所以四段中恰有一段是两位数，其余三段各有三位。若前两段之一只有两位，就会出现 525 或 511，超过 255。合法结果只有 255.255.11.135 和 255.255.111.35。

### 036 二叉树中的最大路径和

**第 36 名 · 187 次**　·　[力扣 124](https://leetcode.cn/problems/binary-tree-maximum-path-sum/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 二叉树中的最大路径和](https://programmercarl.com/hot100/0124.binary-tree-maximum-path-sum.html)

给定一棵非空二叉树，在树中任选一条路径，使路径上的节点值之和最大，返回这个最大和。路径可以从任意节点开始和结束，相邻节点之间必须有父子关系，同一节点不能重复经过。路径至少包含一个节点，可以不经过根节点。

#### 输入与输出

一行非空二叉树紧凑层序，null 表示空孩子，最多 63 个位置。输出非空简单路径最大节点和。ACM 用 long 扩展，标准题目入口返回 int。

#### 数据范围与约定

一行按层输入根和每个非空节点的左、右孩子。节点值为 32 位有符号整数，缺位写 null，末尾缺位可省略，含 null 在内最多 63 项。演示用 64 位整数表示路径和，全为负数时也必须选节点。

#### 示例 1

输入

~~~text
-10 9 20 null null 15 7
~~~

输出

~~~text
42
~~~

在根为 -10 的树中，路径 15 → 20 → 7 的和为 42。若改走根节点再到 9，就要放弃 15 或 7 中的一端，且 -10 与 9 相加为 -1，因此最大和为 42。

### 037 寻找两个正序数组的中位数

**第 37 名 · 175 次**　·　[力扣 4](https://leetcode.cn/problems/median-of-two-sorted-arrays/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 寻找两个正序数组的中位数](https://programmercarl.com/hot100/0004.median-of-two-sorted-arrays.html)

给定两个各自按非递减顺序排列的整数数组，求把所有元素放在一起按大小排列后的中位数。总个数为奇数时取正中的数，为偶数时取正中两个数的算术平均值。重复值按出现次数分别计算。

#### 输入与输出

两行非递减整数数组，允许其中一个为 []。输出合并后中位数，偶数项取中间两数的平均，至少提供一个值。

#### 数据范围与约定

分两行输入，每行至多 128 个 32 位有符号整数。一个数组可以为空，写作 []，但两个数组不能同时为空。结果可带小数。

#### 示例 1

输入

~~~text
1 3
2
~~~

输出

~~~text
2.0
~~~

[1, 3] 和 [2] 合在一起按从小到大的顺序为 [1, 2, 3]。一共 3 项，中间一项为 2，所以输出 2.0。

### 038 环形链表 II

**第 38 名 · 173 次**　·　[力扣 142](https://leetcode.cn/problems/linked-list-cycle-ii/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 环形链表 II](https://programmercarl.com/algo/linked-list/0142-linked-list-cycle-ii.html)

给定一条单链表的头节点。若沿 next 指针前进会进入一个环，返回从头节点出发首次进入环时经过的那个节点。若没有环，返回空指针。不能改变链表的连接，判断节点是否相同要看节点本身，不能只看值。

#### 输入与输出

第一行是节点值，第二行是尾节点接回的下标 pos，−1 表示无环。最多 48 个节点。算法返回入口引用，演示输出其原始下标，无环输出 −1。

#### 数据范围与约定

首行输入至多 48 个节点的值，均为 32 位有符号整数。次行的 pos 只用于构造链表，-1 表示无环，否则为链尾接回的下标，从 0 开始且小于节点数。空链表写 []，此时 pos 为 -1。演示输出入口下标，无环输出 -1。

#### 示例 1

输入

~~~text
3 2 0 -4
1
~~~

输出

~~~text
1
~~~

从 3 出发，依次经过 2、0、-4 后又回到原来的节点 2。环由 2、0、-4 组成，第一次进入环时到达节点 2，它在原链表中的下标为 1。

### 039 比较版本号

**第 39 名 · 167 次**　·　[力扣 165](https://leetcode.cn/problems/compare-version-numbers/)　·　[返回索引](#题目索引)

给定两个版本号，每个版本号都由一段或多段数字组成，段与段之间用点分隔。从左到右按段比较对应的十进制数值，忽略每段的前导零，缺失的尾段视为 0。遇到首个不同的段就能确定大小。第一个版本较小时返回 -1，较大时返回 1，全部相等时返回 0。

#### 输入与输出

分两行输入两个版本号，每行至多 120 个字符，只含数字和分隔点。每个修订段至少一位。首个版本较小输出 −1，较大输出 1，相等输出 0。

#### 数据范围与约定

分两行输入，每个版本号含 1 至 120 个字符，分隔点计入长度。每段仅含半角数字且不能为空，段之间用单个英文句点连接。单段数值可能超过 32 位整数范围。

#### 示例 1

输入

~~~text
1.001.10
1.1.2
~~~

输出

~~~text
1
~~~

比较 1.001.10 和 1.1.2 时，第一段都是 1，第二段 001 与 1 的数值相同。第三段 10 大于 2，所以第一个版本较大，返回 1。

### 040 滑动窗口最大值

**第 40 名 · 162 次**　·　[力扣 239](https://leetcode.cn/problems/sliding-window-maximum/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 滑动窗口最大值](https://programmercarl.com/algo/stack-queue/0239-sliding-window-maximum.html)

给定一个整数数组和正整数 k。用一个长度固定为 k 的窗口覆盖数组最左侧的 k 个元素，此后每次向右移动一个位置，直到覆盖最右侧的 k 个元素。按窗口出现的先后顺序返回每个窗口中的最大值。

#### 输入与输出

第一行输入整数数组，第二行输入窗口长度 k，满足 1 ≤ k ≤ 数组长度。输出从左往右的各窗口最大值。

#### 数据范围与约定

首行输入 1 至 128 个 32 位有符号整数，次行输入 k，满足 1 ≤ k ≤ 数组长度 n。只统计完整窗口，结果共有 n - k + 1 项。

#### 示例 1

输入

~~~text
1 3 -1 -3 5 3 6 7
3
~~~

输出

~~~text
[3, 3, 5, 5, 6, 7]
~~~

窗口长度为 3。最初 [1, 3, -1] 和 [3, -1, -3] 的最大值都是 3，随后两个窗口的最大值都是 5，最后两个窗口分别以 6 和 7 为最大值，得到 [3, 3, 5, 5, 6, 7]。

### 041 二叉树的右视图

**第 41 名 · 161 次**　·　[力扣 199](https://leetcode.cn/problems/binary-tree-right-side-view/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 二叉树的右视图](https://programmercarl.com/hot100/0199.binary-tree-right-side-view.html)

给定一棵二叉树，从它的正右侧观察。每一层只有最靠右的实际节点可见，缺失的节点不会挡住其他节点。按从上到下的顺序返回各层可见节点的值。

#### 输入与输出

一行紧凑层序，null 表示空孩子，末尾空位可省略，最多 63 个位置。输出从右侧观察时自上而下可见的值。

#### 数据范围与约定

一行按层输入，先写根，再依次写每个非空节点的左、右孩子。节点值为 32 位有符号整数，缺位写 null，末尾缺位可省略。含 null 在内最多 63 项。空树写 [] 或 null，返回 []。

#### 示例 1

输入

~~~text
1 2 3 null 5 null 4
~~~

输出

~~~text
[1, 3, 4]
~~~

第一层只有根节点 1，第二层的 3 在 2 右边，第三层的 4 在 5 右边。从右侧依次看到 1、3、4，返回 [1, 3, 4]。

### 042 括号生成

**第 42 名 · 154 次**　·　[力扣 22](https://leetcode.cn/problems/generate-parentheses/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 括号生成](https://programmercarl.com/hot100/0022.generate-parentheses.html)

给定正整数 n，使用恰好 n 个左圆括号和 n 个右圆括号，列出所有不同的合法括号串。合法要求每个右括号都能与前面一个尚未配对的左括号匹配，最后所有括号都恰好用完。允许多对括号并列或相互嵌套。

#### 输入与输出

输入括号对数 n（1～5），输出所有合法括号串，优先尝试左括号。

#### 数据范围与约定

一行输入括号对数 n，取值为 1 至 5。每个结果含 2n 个字符，且只出现一次。不同解法的列举顺序可以不同。

#### 示例 1

输入

~~~text
3
~~~

输出

~~~text
[((())), (()()), (())(), ()(()), ()()()]
~~~

当 n 为 3 时，三对括号可以逐层嵌套、部分嵌套或全部并列。合法结果恰好有 5 个，分别为 ((()))、(()())、(())()、()(()) 和 ()()()。

### 043 二分查找

**第 43 名 · 153 次**　·　[力扣 704](https://leetcode.cn/problems/binary-search/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 二分查找](https://programmercarl.com/algo/array/0704-binary-search.html)

给定一个按非递减顺序排列的整数数组和一个目标值，返回与目标值相等的元素的下标。有多项匹配时取最靠左的一项，没有匹配时返回 -1。

#### 输入与输出

第一行非递减整数数组，第二行目标值 target。下标从 0 开始，返回第一次出现的下标，不存在返回 −1。

#### 数据范围与约定

首行输入至多 128 个整数，次行输入目标值，均为 32 位有符号整数。下标从 0 开始。空数组写 []，此时返回 -1。

#### 示例 1

输入

~~~text
1 2 2 2 4 6 8
2
~~~

输出

~~~text
1
~~~

数组 [1, 2, 2, 2, 4, 6, 8] 中，目标值 2 出现在下标 1、2、3。最靠左的是下标 1，所以返回 1。

### 044 最长有效括号

**第 44 名 · 151 次**　·　[力扣 32](https://leetcode.cn/problems/longest-valid-parentheses/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 最长有效括号](https://programmercarl.com/hot100/0032.longest-valid-parentheses.html)

给定一个只包含左右圆括号的字符串，找出其中最长的连续合法括号片段，返回它的字符个数。合法片段中每个右括号都能在片段内匹配前面尚未配对的左括号，且没有剩余的左括号。

#### 输入与输出

输入一行仅含左右圆括号的字符串，最长 80 个字符，空串写 ""。输出最长连续合法括号片段的长度。

#### 数据范围与约定

一行最多 80 个字符，仅允许半角圆括号。空串写 ""。空串或没有非空合法片段时返回 0。长度按字符数计算，每对括号占 2 个字符。

#### 示例 1

输入

~~~text
)()())
~~~

输出

~~~text
4
~~~

在「)()())」中，开头和末尾的右括号都多余。中间的「()()」由两对完整的括号组成，连续占 4 个字符，因此返回 4。

### 045 x 的平方根

**第 45 名 · 150 次**　·　[力扣 69](https://leetcode.cn/problems/sqrtx/)　·　[返回索引](#题目索引)

给定一个非负整数 x，只用整数运算求它的平方根向下取整后的值。也就是找出最大的非负整数 r，使 r 的平方不超过 x。

#### 输入与输出

一行整数 x，范围为 0 至 2147483647。输出最大整数 r，使 r 的平方不超过 x。

#### 数据范围与约定

一行输入一个整数，范围为 0 至 2147483647。完全平方数返回准确的非负平方根，其中 0 的结果为 0。

#### 示例 1

输入

~~~text
2147395599
~~~

输出

~~~text
46339
~~~

46339 的平方是 2147302921，46340 的平方是 2147395600。输入 2147395599 比后者小 1，仍然只能取到 46339。

### 046 排序链表

**第 46 名 · 149 次**　·　[力扣 148](https://leetcode.cn/problems/sort-list/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 排序链表](https://programmercarl.com/hot100/0148.sort-list.html)

给定一条单链表，重新排列链上的节点，使节点值从头到尾按非递减顺序排列。返回排好序的链表的头节点，每个原节点都要保留一次。

#### 输入与输出

一行链表节点值，最多 48 项，可含负数和重复值。输出升序链表。

#### 数据范围与约定

一行按原顺序输入至多 48 个节点的值，均为 32 位有符号整数，允许负数和重复值。演示输出排序后的节点值。空链表写 []，输出 []。

#### 示例 1

输入

~~~text
4 2 1 3
~~~

输出

~~~text
[1, 2, 3, 4]
~~~

原链表为 4 → 2 → 1 → 3。节点 1 的值最小，应成为新头节点。剩下的节点按 2、3、4 的顺序排列，得到 [1, 2, 3, 4]。

### 047 中序遍历

**第 47 名 · 144 次**　·　[力扣 94](https://leetcode.cn/problems/binary-tree-inorder-traversal/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 中序遍历](https://programmercarl.com/hot100/0094.binary-tree-inorder-traversal.html)

榜单题名为「二叉树的中序遍历」（94）。

给定一棵二叉树，返回按中序遍历访问到的节点值。对树中的每个节点，都要先读完它的左子树，再读该节点，最后读完它的右子树。跳过空位置，值相同的节点也要分别记录。

#### 输入与输出

一行层序节点值，空孩子用 null 占位，末尾的 null 可省略。输出按左 → 根 → 右 顺序访问到的值，最多 63 个位置。

#### 数据范围与约定

一行按层输入，先写根，再依次写每个非空节点的左、右孩子。节点值为 32 位有符号整数，缺位写 null，末尾缺位可省略。含 null 在内最多 63 项。空树写 [] 或 null，返回 []。

#### 示例 1

输入

~~~text
1 2 3 4 5 null 6
~~~

输出

~~~text
[4, 2, 5, 1, 3, 6]
~~~

根节点 1 的左子树以 2 为根，中序次序是 4、2、5。读完 1 后，右边的 3 没有左孩子，只有右孩子 6，因此完整结果为 [4, 2, 5, 1, 3, 6]。

### 048 用栈实现队列

**第 48 名 · 143 次**　·　[力扣 232](https://leetcode.cn/problems/implement-queue-using-stacks/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 用栈实现队列](https://programmercarl.com/algo/stack-queue/0232-implement-queue-using-stacks.html)

只使用两个栈的标准操作实现一个初始为空的先进先出队列。push x 将整数 x 加入队尾，pop 删除并返回队首，peek 只读取队首，empty 在队列为空时返回 true，否则返回 false。按执行顺序收集并返回除 push 外的所有操作结果。

#### 输入与输出

用空格分隔操作，push 后带一个整数，pop 出队，peek 读队首，empty 判空。最多 64 个词元，[] 表示无操作。输出按顺序收集的查询和出队结果。

#### 数据范围与约定

一行用空格分隔指令和参数，指令名与整数参数各算一项，合计最多 64 项。x 是 32 位有符号整数，只有非空时才能执行 pop 或 peek。无操作写 []，没有产生返回值时输出 []。

#### 示例 1

输入

~~~text
push 1 push 2 peek push 3 pop peek empty pop pop empty
~~~

输出

~~~text
[1, 1, 2, false, 2, 3, true]
~~~

1 和 2 入队后先读到 1，再加入 3，首次出队的仍是 1。此时队首是 2，队列非空。依次取出 2 和 3 后队列变空，结果为 [1, 1, 2, false, 2, 3, true]。

### 049 下一个排列

**第 49 名 · 137 次**　·　[力扣 31](https://leetcode.cn/problems/next-permutation/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 下一个排列](https://programmercarl.com/algo/other/0031-next-permutation.html)

给定一个整数数组，把它就地改成由相同元素组成、字典序紧随当前排列之后的排列。比较两个排列时，从左往右第一个不同的位置上，数值较大的排列更大。如果当前已是最大排列，则改为最小排列。

#### 输入与输出

输入一行整数，允许重复。原地得到按字典序紧随其后的排列。若原排列已经最大，则回到最小排列。空输入用 []。

#### 数据范围与约定

一行输入至多 128 个 32 位有符号整数，可以重复。各数的出现次数保持不变。空数组写 []，空数组、单元素数组和所有值都相同的数组均保持原样。

#### 示例 1

输入

~~~text
1 3 2
~~~

输出

~~~text
[2, 1, 3]
~~~

在 1、2、3 的所有排列中，[1, 3, 2] 已是以 1 开头的最大排列。紧接着的是以 2 开头的最小排列 [2, 1, 3]。

### 050 字符串相乘

**第 50 名 · 136 次**　·　[力扣 43](https://leetcode.cn/problems/multiply-strings/)　·　[返回索引](#题目索引)

给定两个用字符串表示的非负十进制整数，求它们的乘积，并以十进制字符串返回完整结果。不能把整个输入直接转成整数，也不能使用大整数库。

#### 输入与输出

两行各一个 1 至 200 位非负整数，只有 0 本身允许以零开头。乘积超过 8000 对数位时，动画把同一列的相邻乘法最多八次合为一个累计步骤。

#### 数据范围与约定

分两行输入，每行由 1 至 200 个半角数字组成。只有 0 本身能以 0 开头。结果不保留多余的前导零，任一因子为 0 时结果为 0。

#### 示例 1

输入

~~~text
123
456
~~~

输出

~~~text
56088
~~~

123 是 100、20、3 的和。它们与 456 的乘积分别是 45600、9120、1368，合计 56088，因此返回字符串「56088」。

### 051 零钱兑换

**第 51 名 · 136 次**　·　[力扣 322](https://leetcode.cn/problems/coin-change/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 零钱兑换](https://programmercarl.com/algo/dynamic-programming/0322-coin-change.html)

给定一组硬币面额和目标金额 amount，每种硬币都可以取任意多枚。求总面额恰好等于 amount 时最少需要多少枚硬币。如果无论怎样组合都凑不出目标金额，返回 -1。

#### 输入与输出

第一行至多 10 个互异正整数面额，第二行给出目标金额 amount（0～60）。每种硬币不限枚数。输出恰好凑出金额的最少硬币数，不可达返回 −1。

#### 数据范围与约定

第一行输入至多 10 个互不相同的正整数面额，没有面额时写 []。第二行输入 0～60 的整数金额。金额为 0 时无需硬币，返回 0。

#### 示例 1

输入

~~~text
1 3 4
6
~~~

输出

~~~text
2
~~~

面额为 1、3、4，没有面额为 6 的单枚硬币。两枚 3 恰好凑成 6，所以最少需要 2 枚。

### 052 爬楼梯

**第 52 名 · 136 次**　·　[力扣 70](https://leetcode.cn/problems/climbing-stairs/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 爬楼梯](https://programmercarl.com/algo/dynamic-programming/0070-climbing-stairs.html)

从楼梯底部的第 0 级出发，每步只能向上走 1 级或 2 级。恰好到达第 n 级共有多少种走法？只要有一步跨过的级数不同，就算不同走法。

#### 输入与输出

一行输入整数 n（0～45）。每步只能上 1 级或 2 级，输出从地面到达第 n 级的不同走法总数。

#### 数据范围与约定

一行输入整数 n，范围为 0～45。n 为 0 时，留在原地也算一种走法。

#### 示例 1

输入

~~~text
5
~~~

输出

~~~text
8
~~~

上 5 级时，每步都上 1 级只有 1 种走法。若有一步跨 2 级，这一步可以排在 4 个位置中的任意一个。若有两步各跨 2 级，剩下的一步可以排在 3 个位置之一。合计 1 + 4 + 3 = 8 种。

### 053 最小覆盖子串

**第 53 名 · 136 次**　·　[力扣 76](https://leetcode.cn/problems/minimum-window-substring/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 最小覆盖子串](https://programmercarl.com/hot100/0076.minimum-window-substring.html)

给定主串 s 和目标串 p，找出 s 中最短的连续子串，使 p 中每个字符在子串里出现的次数都不少于它在 p 里的次数。字符顺序不限，可以夹杂其他字符。若有多个最短答案，返回起点最靠左的那个。

#### 输入与输出

第一行输入主串 s，第二行输入目标串 p，每串最多 128 个 Java char。输出覆盖 p 每个字符及其出现次数的最短连续片段。无解或 p 为空时输出空串，同长度保留最早出现者。

#### 数据范围与约定

两行依次输入 s 和 p，每串至多 128 个 UTF-16 编码单元，区分大小写。空串写作 ""。若 p 为空或不存在覆盖它的子串，返回空串。

#### 示例 1

输入

~~~text
ADOBECODEBANC
ABC
~~~

输出

~~~text
BANC
~~~

ADOBECODEBANC 末尾的 BANC 同时含有 A、B、C。主串中没有任何连续 3 个字符能凑齐这三个字母，所以长度为 4 的 BANC 最短。

### 054 字符串转换整数 (atoi)

**第 54 名 · 135 次**　·　[力扣 8](https://leetcode.cn/problems/string-to-integer-atoi/)　·　[返回索引](#题目索引)

将字符串开头表示的十进制数转换为有符号 32 位整数。跳过开头的普通空格，允许紧跟一个正号或负号，再读取连续数字，遇到其他字符就停止。没有读到数字时返回 0，超出整数范围时返回最接近的边界值。

#### 输入与输出

输入一行至多 200 个可打印 ASCII 字符。只忽略开头的普通空格，正负号只能出现一次。无有效数字时输出 0，空串写两个英文双引号。

#### 数据范围与约定

一行输入至多 200 个可打印 ASCII 字符，空串写作 ""。前导零不改变数值。返回值的下界为 -2147483648，上界为 2147483647。

#### 示例 1

输入

~~~text
-0042xyz
~~~

输出

~~~text
-42
~~~

在 -0042xyz 中，负号后的数字 0042 表示 42。遇到 x 就结束读取，保留负号得到 -42。

### 055 两数相加

**第 55 名 · 133 次**　·　[力扣 2](https://leetcode.cn/problems/add-two-numbers/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 两数相加](https://programmercarl.com/hot100/0002.add-two-numbers.html)

两条非空单链表各表示一个非负整数。每个节点存一位十进制数字，链头是个位，后面依次是十位、百位等。求这两个整数的和，返回按同样顺序存储结果的链表。

#### 输入与输出

两行是两个非负整数的倒序数字链，低位在前，每项为 0 到 9，合计最多 40 位。除数字 0 外最后一项不能为 0。输出和的倒序数字。

#### 数据范围与约定

每条链表占一行，按链头到链尾输入 0～9 的整数，两条链表合计至多 40 个节点。零用单个 0 表示，其他数的尾节点不能为 0。

#### 示例 1

输入

~~~text
2 4 3
5 6 4
~~~

输出

~~~text
[7, 0, 8]
~~~

链表 [2, 4, 3] 和 [5, 6, 4] 分别表示 342 和 465。两数之和为 807，从个位开始写出得到 [7, 0, 8]。

### 056 从前序与中序遍历序列构造二叉树

**第 56 名 · 118 次**　·　[力扣 105](https://leetcode.cn/problems/construct-binary-tree-from-preorder-and-inorder-traversal/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 从前序与中序遍历序列构造二叉树](https://programmercarl.com/hot100/0105.construct-binary-tree-from-preorder-and-inorder-traversal.html)

同一棵二叉树的节点值各不相同。已知它的前序遍历和中序遍历，恢复这棵树并返回根节点。前序按根、左子树、右子树的顺序访问，中序按左子树、根、右子树的顺序访问，两种规则在每棵子树中同样适用。

#### 输入与输出

两行依次是同一棵树的前序与中序遍历，节点值互异且最多 31 个。输出紧凑层序，内部空位保留 null。

#### 数据范围与约定

第一行为前序序列，第二行为中序序列。两行等长，包含相同的至多 31 个互异整数，且确实对应同一棵树。两行均为 [] 表示空树。结果按层从左至右列出，缺少的孩子写 null，省略末尾的 null。

#### 示例 1

输入

~~~text
3 9 20 15 7
9 3 15 20 7
~~~

输出

~~~text
[3, 9, 20, null, null, 15, 7]
~~~

根节点为 3，左孩子 9 没有孩子，右孩子 20 的左右孩子分别是 15 和 7。按层写成 [3, 9, 20, null, null, 15, 7]，两种遍历都与输入吻合。

### 057 缺失的第一个正数

**第 57 名 · 116 次**　·　[力扣 41](https://leetcode.cn/problems/first-missing-positive/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 缺失的第一个正数](https://programmercarl.com/hot100/0041.first-missing-positive.html)

给定一个无序整数数组，返回没有在数组中出现过的最小正整数。正整数从 1 开始，重复出现的值不改变答案。

#### 输入与输出

一行无序整数数组，输出缺失的最小正整数。允许原地重排，不需要保留原始顺序。

#### 数据范围与约定

一行输入至多 128 个 32 位整数，允许重复、负数和零。可以改变数组中元素的顺序。空数组写作 []，此时返回 1。

#### 示例 1

输入

~~~text
3 4 -1 1
~~~

输出

~~~text
2
~~~

数组 [3, 4, -1, 1] 已经包含 1，却没有 2。负数 -1 不参与正整数的比较，所以答案为 2。

### 058 子集

**第 58 名 · 108 次**　·　[力扣 78](https://leetcode.cn/problems/subsets/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 子集](https://programmercarl.com/algo/backtracking/0078-subsets.html)

给定一个元素互不相同的整数数组，返回由其中任意多个元素组成的所有子集。每个元素最多选一次，选中相同元素的集合只算一次。空集和包含全部元素的集合都要列出。

#### 输入与输出

一行至多 7 个互异整数。按原下标递增选取，输出深度优先顺序的所有子集，包含空集。

#### 数据范围与约定

一行输入至多 7 个互异整数。子集内部保持原顺序，各子集按所选下标序列的字典序排列，若一个序列是另一个的前缀，较短的排在前面。输入 [] 时只输出一个空集，即 [[]]。

#### 示例 1

输入

~~~text
1 2 3
~~~

输出

~~~text
[[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]
~~~

1、2、3 各自都能选或不选，共有 8 个子集。空集排第一，随后是 [1]、[1, 2]、[1, 2, 3]、[1, 3]，最后是 [2]、[2, 3] 和 [3]。

### 059 反转字符串中的单词

**第 59 名 · 107 次**　·　[力扣 151](https://leetcode.cn/problems/reverse-words-in-a-string/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 反转字符串中的单词](https://programmercarl.com/algo/string/0151-reverse-words-in-a-string.html)

榜单题名为「翻转字符串里的单词」（151）。

给定一行文字，把其中的单词按相反顺序排成新句子。单词是由普通半角空格分隔的一段连续非空格字符。保留每个单词内部的字符顺序，词与词之间只留一个空格，句首和句尾都不留空格。

#### 输入与输出

输入一行最多 128 个 UTF-16 编码单元。单词以普通半角空格分隔，允许连续空格。输出重新排列的句子。空串可写两个英文双引号。

#### 数据范围与约定

输入长度不超过 128 个 UTF-16 编码单元。允许连续空格和首尾空格。空串写作 ""，空串或只含空格的输入都返回空串。

#### 示例 1

输入

~~~text
the   sky is blue
~~~

输出

~~~text
blue is sky the
~~~

原句中的四个单词依次为 the、sky、is、blue。颠倒词序并把多余的空格去掉，得到 blue is sky the。

### 060 查找元素的第一个和最后一个位置

**第 60 名 · 104 次**　·　[力扣 34](https://leetcode.cn/problems/find-first-and-last-position-of-element-in-sorted-array/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 查找元素的第一个和最后一个位置](https://programmercarl.com/algo/other/0034-find-first-and-last-position-of-element-in-sorted-array.html)

榜单题名为「在排序数组中查找元素的第一个和最后一个位置」（34）。

给定一个按非递减顺序排列的整数数组和一个整数 target，返回 target 第一次和最后一次出现的下标。如果只出现一次，两个下标相同。如果没有出现，返回 [-1, -1]。

#### 输入与输出

第一行非递减数组，第二行目标 target。输出首次和末次出现的下标，未出现则为 [-1, -1]。

#### 数据范围与约定

第一行输入至多 128 个整数，允许相邻元素相等。第二行输入目标整数。下标从 0 开始。数组为空时第一行写 []，结果为 [-1, -1]。

#### 示例 1

输入

~~~text
5 7 7 8 8 10
8
~~~

输出

~~~text
[3, 4]
~~~

在 [5, 7, 7, 8, 8, 10] 中，两处 8 分别位于下标 3 和 4，前后是 7 和 10，所以返回 [3, 4]。

### 061 字符串解码

**第 61 名 · 103 次**　·　[力扣 394](https://leetcode.cn/problems/decode-string/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 字符串解码](https://programmercarl.com/hot100/0394.decode-string.html)

给定一段编码文本，返回它完全展开后的字符串。普通字母保持不变，k[片段] 表示把方括号里的内容完整展开后连续写 k 遍。片段可以嵌套，多段内容按原顺序连接。

#### 输入与输出

一行输入字母和形如 k[片段] 的编码，可嵌套，k 为 1 至 300 的十进制正整数且无前导零。演示最多读 128 个字符，展开后不超过 1024 个字符。空串用 ""。

#### 数据范围与约定

输入一行，编码和展开结果分别至多为 128 和 1024 个 UTF-16 编码单元。允许字母、汉字和合法重复分组。方括号须配对，倍数为 1～300 的十进制整数，不能有前导零。空串写作 ""，展开后仍为空串。

#### 示例 1

输入

~~~text
3[a2[c]]
~~~

输出

~~~text
accaccacc
~~~

3[a2[c]] 里的 2[c] 表示 cc，加上前面的 a 得到 acc。最外层要求重复 3 遍，结果就是 accaccacc。

### 062 链表中倒数第 k 个节点

**第 62 名 · 103 次**　·　[力扣 LCR 140](https://leetcode.cn/problems/lian-biao-zhong-dao-shu-di-kge-jie-dian-lcof/)　·　[返回索引](#题目索引)

给定一条单链表的头节点和整数 k，返回从链尾往前数的第 k 个节点。尾节点算倒数第 1 个。即使节点的值一样，也要按节点在链表中的实际位置区分。

#### 输入与输出

第一行按顺序给出 1 至 100 个整数，第二行给出 k，从 1 开始且不超过节点数。题解返回节点，控制台输出节点值。剑指 Offer 22 现为 LCR 140。

#### 数据范围与约定

第一行按从头到尾的顺序输入 1～100 个整数。第二行输入整数 k，最小为 1，最大为链表长度。程序展示返回节点的值。

#### 示例 1

输入

~~~text
10 20 30 40 50
2
~~~

输出

~~~text
40
~~~

在 10 → 20 → 30 → 40 → 50 中，50 排在倒数第 1，40 排在倒数第 2。k 为 2，显示 40。

### 063 求根节点到叶节点数字之和

**第 63 名 · 100 次**　·　[力扣 129](https://leetcode.cn/problems/sum-root-to-leaf-numbers/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 求根节点到叶节点数字之和](https://programmercarl.com/algo/other/0129-sum-root-to-leaf-numbers.html)

榜单题名为「求根到叶子节点数字之和」（129）。

二叉树的每个节点都存着一位十进制数字。沿一条从根节点到叶节点的路径，把经过的数字从高位到低位依次拼成一个整数。求所有这类路径对应的整数之和。叶节点指没有任何孩子的节点，计算结束后应保留原树。

#### 输入与输出

紧凑层序，null 表示空孩子，最多 63 个位置、10 层，节点为 0 至 9。要求总和不超过 2147483647。空树输出 0。

#### 数据范围与约定

一行按层从左到右输入，节点值为 0～9，缺少的孩子写 null，空位不再列孩子。含空位至多 63 项，树高至多 10 层，总和不能超过 2147483647。空树用 [] 表示，返回 0。

#### 示例 1

输入

~~~text
4 9 0 5 1
~~~

输出

~~~text
1026
~~~

从根 4 到三个叶节点 5、1、0 的路径分别组成 495、491 和 40。三数相加得到 1026。

### 064 最小栈

**第 64 名 · 99 次**　·　[力扣 155](https://leetcode.cn/problems/min-stack/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 最小栈](https://programmercarl.com/hot100/0155.min-stack.html)

设计一个初始为空的栈，让压入、弹出、读取栈顶和查询当前最小值都能在常数时间内完成。弹出时移除最近压入且仍在栈内的一个元素。两种查询都不改变栈，按操作顺序返回所有查询值。

#### 输入与输出

输入一行操作，空格分隔。整数表示压入该数，pop 弹栈，top 查询栈顶，min 查询最小值。输出所有 top 和 min 的查询结果。空序列用 []，不得查询或弹出空栈。

#### 数据范围与约定

一行输入至多 128 项操作，空格分隔。32 位整数表示压入该数，pop 表示弹出，top 读取栈顶，min 读取最小值。空栈上只能压入。无操作可写 []，没有查询时返回 []。

#### 示例 1

输入

~~~text
-2 0 -3 min pop top min
~~~

输出

~~~text
[-3, 0, -2]
~~~

依次压入 -2、0、-3 后，min 得到 -3。弹出 -3 后，栈顶是 0，最小值是 -2，所以查询结果为 [-3, 0, -2]。

### 065 最长连续序列

**第 65 名 · 98 次**　·　[力扣 128](https://leetcode.cn/problems/longest-consecutive-sequence/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 最长连续序列](https://programmercarl.com/hot100/0128.longest-consecutive-sequence.html)

给定一个无序整数数组，求能用其中的数排出的最长连续整数序列的长度。序列中后一个数必须恰好比前一个数大 1。选取的数不必在原数组中相邻，也不必保持原顺序。

#### 输入与输出

第一行是无序整数数组。输出可由其中的值组成的最长连续整数段长度，重复值只算一次，无须在原数组相邻。

#### 数据范围与约定

一行输入至多 128 个 32 位整数，允许负数和零。同一个数出现多次也只算一次。空数组写作 []，返回 0。

#### 示例 1

输入

~~~text
100 4 200 1 3 2
~~~

输出

~~~text
4
~~~

数组中的 1、2、3、4 可以连成一段。缺少 0 和 5，这一段无法延长，而 100 和 200 各自孤立，所以最长长度为 4。

### 066 对称二叉树

**第 66 名 · 98 次**　·　[力扣 101](https://leetcode.cn/problems/symmetric-tree/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 对称二叉树](https://programmercarl.com/algo/binary-tree/0101-symmetric-tree.html)

给定一棵二叉树，判断它是否关于穿过根节点的竖直中线对称。对称要求每一对镜像位置要么都为空，要么都存在且节点值相同。若满足要求则返回 true，否则返回 false。

#### 输入与输出

一行紧凑层序，null 表示空孩子，末尾空位可省略，最多 63 个位置。输出整棵树是否左右镜像。

#### 数据范围与约定

一行从上到下、每层从左到右输入整数节点值，缺失的孩子写 null，空位不再列孩子，末尾的空位可省略。含空位至多 63 项。空树 [] 和单节点树都视为对称。

#### 示例 1

输入

~~~text
1 2 2 3 4 4 3
~~~

输出

~~~text
true
~~~

根节点 1 两侧的孩子都是 2。下一层最外侧的两个节点都是 3，内侧的两个节点都是 4，结构和值都镜像对应，返回 true。

### 067 岛屿的最大面积

**第 67 名 · 97 次**　·　[力扣 695](https://leetcode.cn/problems/max-area-of-island/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 岛屿的最大面积](https://programmercarl.com/algo/other/0695-max-area-of-island.html)

一张矩形地图用 1 表示陆地、0 表示水域。上下左右相邻的陆地相通，只在角上接触不算相通。一座岛由一整块相通的陆地组成，每格面积为 1。求所有岛屿中最大的面积。

#### 输入与输出

每行由空格分隔的 0 或 1 构成，各行之间用分号。最多 16 行 16 列，[] 表示空图。方法允许修改矩阵，输出最大面积。

#### 数据范围与约定

将整张地图写在一行，列用空格、行用分号分隔。各行等长，至多 16 行、16 列，只能填 0 或 1，允许修改地图。空地图 [] 或全为水域时返回 0。

#### 示例 1

输入

~~~text
1 1 0 0 1;0 1 1 0 1;1 0 1 0 0
~~~

输出

~~~text
5
~~~

从左上角出发，可以连到第一行的 2 格、第二行的 2 格和第三行的 1 格。最右侧的岛只有 2 格，左下角单独占 1 格，所以最大面积为 5。

### 068 用 Rand7() 实现 Rand10()

**第 68 名 · 97 次**　·　[力扣 470](https://leetcode.cn/problems/implement-rand10-using-rand7/)　·　[返回索引](#题目索引)

已知每次调用 rand7() 都会独立地等概率返回 1～7 中的一个整数。只用它作为随机来源，实现 rand10()，使 1～10 中的每个整数被返回的概率都恰好是 1/10。

#### 输入与输出

输入一行 1 至 7 的整数，作为可重放的 rand7 返回序列，至多 128 项。输出一次 rand10 的值。若用完仍不能接受就提示补充。在线判题使用平台的 rand7。

#### 数据范围与约定

一行依次写出至多 128 个 1～7 的整数，模拟 rand7() 的返回值。只演示一次 rand10()，没用到的数可以剩下。序列为空或耗尽后仍不能确定结果时需补充输入。

#### 示例 1

输入

~~~text
7 5 4 2
~~~

输出

~~~text
6
~~~

7、5 在 49 种组合中对应从 0 数起的编号 46。前 40 种以外还剩 9 种，它排在其中的第 7 位。再读到 4 时，对应新编号 6 × 7 + 3 = 45，每十个一组排第 6，返回 6。最后的 2 未用到。

### 069 最小路径和

**第 69 名 · 97 次**　·　[力扣 64](https://leetcode.cn/problems/minimum-path-sum/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 最小路径和](https://programmercarl.com/hot100/0064.minimum-path-sum.html)

一个矩形网格的每格都有非负费用。从左上角出发，每步只能向右或向下移动一格，直到右下角。求所有可行路径中最小的费用总和，起点和终点的费用都要计入。

#### 输入与输出

一行非负整数矩阵，列用空格、行用分号分隔。例如 1 3 1;1 5 1;4 2 1。最多 10 × 10，单项不超过 10⁷。仅可向右或向下，输出含起点终点的最小路径和。

#### 数据范围与约定

一行输入非空矩阵，列用空格、行用分号分隔。各行等长，行数和列数均为 1～10，每格为 0～10000000 的整数。若只有一格，只计这格一次。

#### 示例 1

输入

~~~text
1 3 1;1 5 1;4 2 1
~~~

输出

~~~text
7
~~~

沿第一行走到最右侧再直下，依次经过 1、3、1、1、1，总和为 7。其他路线要经过中间的 5 或左下的 4，费用都更高。

### 070 组合总和

**第 70 名 · 96 次**　·　[力扣 39](https://leetcode.cn/problems/combination-sum/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 组合总和](https://programmercarl.com/algo/backtracking/0039-combination-sum.html)

给定若干互不相同的正整数和目标值 target，列出总和恰好为 target 的全部组合。每个候选数可以重复使用。各个数的使用次数都相同的组合只算一次，不区分选取顺序。

#### 输入与输出

第一行至多 6 个互不相同的正整数，第二行目标值 0～12。每个数可重复选取，输出所有和等于目标的组合，组合内按非降序排列。

#### 数据范围与约定

第一行输入至多 6 个互异正整数，空列表写 []。第二行输入 0～12 的整数目标值。每个组合内按非递减顺序列数。无解返回 []，目标为 0 时只有空组合，返回 [[]]。

#### 示例 1

输入

~~~text
2 3 6 7
7
~~~

输出

~~~text
[[2, 2, 3], [7]]
~~~

候选数为 2、3、6、7。两个 2 和一个 3 的和为 7，也可以单独取 7。取 6 后缺少 1，无法凑齐，所以只有 [2, 2, 3] 和 [7]。

### 071 乘积最大子数组

**第 71 名 · 92 次**　·　[力扣 152](https://leetcode.cn/problems/maximum-product-subarray/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 乘积最大子数组](https://programmercarl.com/hot100/0152.maximum-product-subarray.html)

给定一个非空整数数组，选取其中连续的一段，使这段内所有元素的乘积尽可能大，返回这个最大乘积。选取的区间至少包含一个元素，不能跳过中间的元素。

#### 输入与输出

一行 1～40 个整数。所有连续段的乘积必须落在 int 范围，否则拒绝本次演示。输出非空连续段的最大乘积。

#### 数据范围与约定

一行输入 1～40 个整数，允许负数和零。任意非空连续段的乘积都必须在 -2147483648～2147483647 之间。

#### 示例 1

输入

~~~text
-2 3 -4
~~~

输出

~~~text
24
~~~

取整段时，(-2) × 3 × (-4) = 24。两个长度为 2 的片段乘积分别为 -6 和 -12，单项最大为 3，均小于 24。

### 072 二叉树的最大深度

**第 72 名 · 92 次**　·　[力扣 104](https://leetcode.cn/problems/maximum-depth-of-binary-tree/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 二叉树的最大深度](https://programmercarl.com/algo/binary-tree/0104-maximum-depth-of-binary-tree.html)

给定一棵二叉树，求它的最大深度，也就是从根节点到最远叶节点的路径上共有多少个节点。叶节点没有左右孩子，路径的起点和终点都要计入。

#### 输入与输出

一行紧凑层序，null 表示空孩子，末尾空位可省略，最多 63 个位置。输出根到最深叶子的路径上的节点数。

#### 数据范围与约定

一行按层从左到右输入整数节点值，缺少的孩子写 null，空位不再列孩子，末尾空位可省略。含空位至多 63 项。空树 [] 的深度为 0，单节点树的深度为 1。

#### 示例 1

输入

~~~text
3 9 20 null null 15 7
~~~

输出

~~~text
3
~~~

从根 3 到叶节点 9 经过 2 个节点，到 15 或 7 则要经过 3、20 和该叶节点，共 3 个节点，因此最大深度为 3。

### 073 买卖股票的最佳时机 II

**第 73 名 · 91 次**　·　[力扣 122](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-ii/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 买卖股票的最佳时机 II](https://programmercarl.com/algo/greedy/0122-best-time-to-buy-and-sell-stock-ii.html)

给定一只股票按天排列的价格，开始时没有持股。可以按当天价格买入或卖出，交易次数不限，但任何时刻至多持有一股，卖出前必须已买入。没有手续费和冷冻期。求所有已完成买卖能带来的最大利润总和。

#### 输入与输出

输入一行每天的非负价格，最多 60 天，价格不超过 10⁷。交易次数不限，同一时刻只能持有一股，无手续费和冷冻期，输出最大已实现利润。

#### 数据范围与约定

一行按日期先后输入至多 60 个整数价格，每个价格在 0～10000000 之间。可以全程不交易。价格列表为空时写 []，此时利润为 0。

#### 示例 1

输入

~~~text
7 1 5 3 6 4
~~~

输出

~~~text
7
~~~

第 2 天以 1 买入，第 3 天以 5 卖出，赚 4。第 4 天以 3 买入，第 5 天以 6 卖出，再赚 3。两段上涨都已利用，总利润为 7。

### 074 平衡二叉树

**第 74 名 · 90 次**　·　[力扣 110](https://leetcode.cn/problems/balanced-binary-tree/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 平衡二叉树](https://programmercarl.com/algo/binary-tree/0110-balanced-binary-tree.html)

给定一棵二叉树，判断它是否高度平衡。树高按从根到最深叶节点的路径上的节点数计算。若每个节点的左、右子树高度之差的绝对值都不超过 1，返回 true，否则返回 false。

#### 输入与输出

一行紧凑层序，空位写 null，最多 63 个位置。[] 表示空树。输出 true 或 false。

#### 数据范围与约定

一行按层从左到右输入整数节点值，缺少的孩子写 null，空位不再列孩子，末尾空位可省略。含空位至多 63 项。空树 [] 高度为 0，视为平衡。

#### 示例 1

输入

~~~text
1 2 2 3 3 null null 4 4
~~~

输出

~~~text
false
~~~

根节点 1 的左子树中，最长路径 2 → 3 → 4 共有 3 个节点。右子树只有一个节点 2。两侧高度相差 2，超过 1，因此返回 false。

### 075 最大正方形

**第 75 名 · 89 次**　·　[力扣 221](https://leetcode.cn/problems/maximal-square/)　·　[返回索引](#题目索引)

给定一个只含 0 和 1 的矩形网格，找出内部全部格子都为 1 的最大正方形。正方形的边必须沿网格线，覆盖连续且数量相同的行和列。返回它所占的格子数，即面积。

#### 输入与输出

一行输入等长的 01 串，用空格分隔各行。最多 16 行 16 列，[] 表示空矩阵。输出面积而非边长。

#### 数据范围与约定

输入写在一行，每个矩阵行写成一串连续的 0 和 1，各串等长并用空格分隔。至多 16 行、16 列。空矩阵 [] 或全零矩阵的结果为 0。

#### 示例 1

输入

~~~text
10100 10111 11111 10010
~~~

输出

~~~text
4
~~~

第 2～3 行与第 3～4 列相交的四格都是 1。任何连续 3 行都会包含首行或末行，这两行都没有连续 3 个 1，因此最大面积为 2 × 2 = 4。

### 076 回文链表

**第 76 名 · 88 次**　·　[力扣 234](https://leetcode.cn/problems/palindrome-linked-list/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 回文链表](https://programmercarl.com/algo/other/0234-palindrome-linked-list.html)

给定一条单链表，判断从头到尾读出的节点值序列与反向读出的序列是否完全一致。若一致，返回 true，否则返回 false。判断结束时，各节点以及它们之间的连接关系应与输入相同。

#### 输入与输出

输入一行节点值，最多 48 项。输出正读与倒读是否一致，空链按回文处理。返回前恢复原链。

#### 数据范围与约定

一行从头到尾输入至多 48 个整数节点值，可以重复。空链表写作 []，空链表和单节点链表都算回文。

#### 示例 1

输入

~~~text
1 2 2 1
~~~

输出

~~~text
true
~~~

链表 1 → 2 → 2 → 1 两端都是 1，中间两个节点都是 2。倒过来读仍为 1、2、2、1，返回 true。

### 077 和为 K 的子数组

**第 77 名 · 85 次**　·　[力扣 560](https://leetcode.cn/problems/subarray-sum-equals-k/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 和为 K 的子数组](https://programmercarl.com/hot100/0560.subarray-sum-equals-k.html)

给定一个整数数组和整数 k，统计元素之和恰好等于 k 的非空连续子数组的个数。只要起点或终点不同就分别计数，允许这些区间互相重叠。

#### 输入与输出

第一行整数数组，第二行目标和 k，输出和恰为 k 的非空连续子数组个数。允许负数。

#### 数据范围与约定

第一行输入至多 128 个整数，第二行输入目标和 k。元素和 k 都可以为负数、零或正数。空数组写作 []，即使 k 为 0 也返回 0。

#### 示例 1

输入

~~~text
1 1 1
2
~~~

输出

~~~text
2
~~~

在 [1, 1, 1] 中，前两个数相加得到 2，后两个数相加也得到 2。两段虽然共享中间的 1，但起点不同，所以一共计 2 次。

### 078 最大数

**第 78 名 · 85 次**　·　[力扣 179](https://leetcode.cn/problems/largest-number/)　·　[返回索引](#题目索引)

给定一组非负整数，把每个整数的十进制写法看作不可拆分的整体，重新排列并依次拼接，得到尽可能大的十进制数。每一项都必须使用一次。由于结果可能很长，请用字符串返回。

#### 输入与输出

一行 1 至 100 个整数，每项 0 至 1000000000，输出最大值的字符串形式。画布按当前参与排序的数字显示桶计数和落点。

#### 数据范围与约定

一行输入 1～100 个整数，每项在 0～1000000000 之间，允许重复。若所有项都是 0，结果只写一个 0。

#### 示例 1

输入

~~~text
3 30 34 5 9
~~~

输出

~~~text
9534330
~~~

9 和 5 放在开头可得到最大的前两位。剩余三项都以 3 开头，34 排在最前面能让下一位达到 4。最后两项拼成 330 比 303 大，因此结果为 9534330。

### 079 最长公共前缀

**第 79 名 · 85 次**　·　[力扣 14](https://leetcode.cn/problems/longest-common-prefix/)　·　[返回索引](#题目索引)

给定若干单词，返回所有单词共同拥有的最长前缀。前缀必须从单词的第一个字符开始，且字符连续。只有一个单词时，它本身就是最长公共前缀。

#### 输入与输出

第一行输入至多 32 个小写英文单词，每个最多 80 个字母，用空格分开。两个英文双引号表示空单词，[] 表示空列表。输出公共前缀。

#### 数据范围与约定

一行用空格分隔至多 32 个单词，每个单词至多含 80 个小写英文字母。空单词写作 ""，空列表写作 []。列表为空、含空单词或没有共同开头时返回空串。

#### 示例 1

输入

~~~text
flower flow flight
~~~

输出

~~~text
fl
~~~

flower、flow 和 flight 的前两个字母都是 fl。第三个字母在前两个词中为 o，在 flight 中为 i，所以最长公共前缀是 fl。

### 080 旋转图像

**第 80 名 · 85 次**　·　[力扣 48](https://leetcode.cn/problems/rotate-image/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 旋转图像](https://programmercarl.com/hot100/0048.rotate-image.html)

给定一幅用 n × n 整数方阵表示的图像，每个格子对应一个像素。将整幅图像绕中心顺时针旋转 90°，把旋转后的像素写回原矩阵，输出更新后的矩阵。

#### 输入与输出

输入 n×n 方阵，使用空格分隔整数，行间用英文分号分隔。n 最多为 16。原地顺时针旋转 90°，输出旋转后的矩阵。空矩阵用 []。

#### 数据范围与约定

一行输入方阵，同行整数用空格分隔，各行用英文分号分隔。行数与列数相等且不超过 16。本课要求原地旋转。空矩阵 [] 和单格矩阵保持不变。

#### 示例 1

输入

~~~text
1 2 3;4 5 6;7 8 9
~~~

输出

~~~text
[[7, 4, 1], [8, 5, 2], [9, 6, 3]]
~~~

旋转后，原来的左下角 7 到达左上角，左上角 1 到达右上角，中心 5 不动。新矩阵的三行依次为 [7, 4, 1]、[8, 5, 2]、[9, 6, 3]。

### 081 搜索二维矩阵 II

**第 81 名 · 85 次**　·　[力扣 240](https://leetcode.cn/problems/search-a-2d-matrix-ii/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 搜索二维矩阵 II](https://programmercarl.com/hot100/0240.search-a-2d-matrix-ii.html)

给定一个整数矩阵和目标整数 target。矩阵每一行从左到右、每一列从上到下都按非递减顺序排列。判断是否至少有一个格子的值等于 target，有则返回 true，否则返回 false。

#### 输入与输出

第一行输入矩阵，空格分隔整数，行间用英文分号分隔。各行从左到右、各列从上到下非递减。第二行输入 target，输出是否存在该值。演示最多 16 行、16 列，空矩阵用 []。

#### 数据范围与约定

第一行输入矩阵，列用空格、行用英文分号分隔。各行等长，至多 16 行、16 列，允许重复值。第二行输入目标整数。空矩阵写作 []，返回 false。

#### 示例 1

输入

~~~text
1 4 7 11;2 5 8 12;3 6 9 16;10 13 14 17
6
~~~

输出

~~~text
true
~~~

按从上到下、从左到右的顺序数，第 3 行为 [3, 6, 9, 16]，其中第 2 列正是目标值 6，所以返回 true。

### 082 二叉树最大宽度

**第 82 名 · 84 次**　·　[力扣 662](https://leetcode.cn/problems/maximum-width-of-binary-tree/)　·　[返回索引](#题目索引)

给定一棵二叉树，求各层宽度中的最大值。把树放在同样高度的满二叉树的对应位置上。每层从最左边的实际节点到最右边的实际节点所占的位置总数就是该层的宽度，两端节点及其间的所有空位都要计入。

#### 输入与输出

一行紧凑层序，最多 63 个位置，null 表示缺失孩子。空树 [] 的宽度为 0，输出所有层中的最大宽度。

#### 数据范围与约定

一行按层从左到右输入整数节点值，缺少的孩子写 null，空位不再列孩子，末尾空位可省略。含空位至多 63 项。空树 [] 宽度为 0，只有一个节点的层宽度为 1。

#### 示例 1

输入

~~~text
1 3 2 5 3 null 9
~~~

输出

~~~text
4
~~~

第 3 层依次是 5、3、空位、9。虽然只有 3 个节点，首尾之间的空位也要算上，宽度为 4，大于前两层的 1 和 2。

### 083 验证二叉搜索树

**第 83 名 · 84 次**　·　[力扣 98](https://leetcode.cn/problems/validate-binary-search-tree/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 验证二叉搜索树](https://programmercarl.com/algo/binary-tree/0098-validate-binary-search-tree.html)

判断给定的二叉树是否为二叉搜索树。对树中每一个节点，其左子树内所有节点的值必须严格小于它，右子树内所有节点的值必须严格大于它。全部满足时返回 true，否则返回 false。

#### 输入与输出

一行紧凑层序，null 表示空孩子，末尾空位可省略，最多 63 个位置。输出是否满足严格二叉搜索树次序。

#### 数据范围与约定

一行按层从左到右输入整数节点值，缺少的孩子写 null，空位不再列孩子，末尾空位可省略。含空位至多 63 项。空树 [] 合法。若有两个节点的值相同，判定为 false。

#### 示例 1

输入

~~~text
5 1 7 null null 4 8
~~~

输出

~~~text
false
~~~

节点 4 是 7 的左孩子，虽然 4 小于 7，但它也在根节点 5 的右子树内，理应大于 5。因此这棵树不符合要求，返回 false。

### 084 二叉树的前序遍历

**第 84 名 · 84 次**　·　[力扣 144](https://leetcode.cn/problems/binary-tree-preorder-traversal/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 二叉树的前序遍历](https://programmercarl.com/algo/binary-tree/iterative-binary-tree-traversal.html#%E5%89%8D%E5%BA%8F%E9%81%8D%E5%8E%86-%E8%BF%AD%E4%BB%A3%E6%B3%95)

给定一棵二叉树，返回按前序遍历顺序得到的节点值列表。对任意一棵非空子树，先访问根节点，再完整访问左子树，最后完整访问右子树。每个节点都要访问一次，值相同的节点也分别保留。

#### 输入与输出

一行层序节点值，空孩子用 null 占位，末尾的 null 可省略。输出按根 → 左 → 右 顺序访问到的值，最多 63 个位置。

#### 数据范围与约定

一行按层从左到右输入整数节点值，缺少的孩子写 null，空位不再列孩子，末尾空位可省略。含空位至多 63 项。输出不含空位，空树 [] 返回空列表 []。

#### 示例 1

输入

~~~text
1 2 3 4 5 null 6
~~~

输出

~~~text
[1, 2, 4, 5, 3, 6]
~~~

首先访问根 1。左子树的顺序为 2、4、5，右子树的根 3 只有右孩子 6，合起来得到 [1, 2, 4, 5, 3, 6]。

### 085 二叉树的直径

**第 85 名 · 83 次**　·　[力扣 543](https://leetcode.cn/problems/diameter-of-binary-tree/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 二叉树的直径](https://programmercarl.com/hot100/0543.diameter-of-binary-tree.html)

给定一棵二叉树，返回它的直径，即树中任意两节点之间最长路径所经过的边数。路径可沿父子边向上或向下走，不能重复经过节点，也不要求经过根节点。

#### 输入与输出

一行紧凑层序，null 表示空孩子，末尾空位可省略，最多 63 个位置。输出树中任意两节点之间最长简单路径的边数。

#### 数据范围与约定

一行按层从左到右输入整数节点值，缺少的孩子写 null，空位不再列孩子，末尾空位可省略。含空位至多 63 项。空树 [] 和单节点树的直径都为 0。

#### 示例 1

输入

~~~text
1 2 3 4 5
~~~

输出

~~~text
3
~~~

从节点 4 沿 4 → 2 → 1 → 3 走过 3 条边，从 5 出发也能走到同样的长度。这棵树没有更长的路径，直径为 3。

### 086 寻找峰值

**第 86 名 · 80 次**　·　[力扣 162](https://leetcode.cn/problems/find-peak-element/)　·　[返回索引](#题目索引)

给定一个非空整数数组，返回一个峰值元素的下标。峰值必须严格大于它左右两侧相邻的值，数组两端之外都视为负无穷，因此首项和末项也可能是峰值。若有多个峰值，返回其中任意一个的下标即可。

#### 输入与输出

一行 1 至 128 个整数，相邻两数必须不同。输出从 0 开始的一个峰值下标。多个峰时按课件的确定性二分路径返回。

#### 数据范围与约定

一行输入 1～128 个整数，相邻的数不能相等。下标从 0 开始。只有一个元素时返回 0。

#### 示例 1

输入

~~~text
1 2 1 3 5 6 4
~~~

输出

~~~text
5
~~~

下标 5 的值为 6，左邻是 5，右邻是 4，满足峰值条件。下标 1 也符合条件，本次返回 5。

### 087 路径总和 II

**第 87 名 · 78 次**　·　[力扣 113](https://leetcode.cn/problems/path-sum-ii/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 路径总和 II](https://programmercarl.com/algo/binary-tree/0112-path-sum.html#_113-%E8%B7%AF%E5%BE%84%E6%80%BB%E5%92%8Cii)

给定一棵二叉树和一个目标和，列出所有从根节点出发、恰好到达叶节点且沿途节点值之和等于目标的路径。叶节点没有孩子。每条路径用从根到叶的节点值列表表示，不同路径即使数值序列相同也要分别保留。

#### 输入与输出

第一行是紧凑层序，最多 63 个位置，空孩子写 null。第二行给出目标和。按先左后右的访问顺序输出路径列表。

#### 数据范围与约定

第一行按层从左到右输入整数节点值，空孩子写 null，空位不再列孩子，含空位至多 63 项。第二行输入整数目标和。先列左子树的路径，再列右子树的路径。空树 [] 或无匹配时返回 []。

#### 示例 1

输入

~~~text
5 4 8 11 null 13 4 7 2 null null 5 1
22
~~~

输出

~~~text
[[5, 4, 11, 2], [5, 8, 4, 5]]
~~~

5 + 4 + 11 + 2 和 5 + 8 + 4 + 5 都等于 22，两条路径都在叶节点结束。其余三条路径的和为 27、26 和 18，所以只返回这两条。

### 088 不同路径

**第 88 名 · 78 次**　·　[力扣 62](https://leetcode.cn/problems/unique-paths/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 不同路径](https://programmercarl.com/algo/dynamic-programming/0062-unique-paths.html)

机器人位于一个 m 行 n 列的无障碍网格的左上角。每一步只能向右或向下走一格，直到到达右下角。求不同路径的总数。只要有一步的移动方向不同，就算作两条路径。

#### 输入与输出

第一行网格行数 m，第二行列数 n，均为 1～17。机器人从左上角到右下角，每步只能向下或向右，输出不同路径总数。

#### 数据范围与约定

第一行输入行数 m，第二行输入列数 n，两者都是 1～17 的整数。只有一格时无需移动，也计为一条路径。

#### 示例 1

输入

~~~text
3
7
~~~

输出

~~~text
28
~~~

3 行 7 列的网格需要向下走 2 步、向右走 6 步。在全部 8 步里给两次向下移动选定位置，共有 8 × 7 ÷ 2 = 28 种选法。

### 089 打家劫舍

**第 89 名 · 77 次**　·　[力扣 198](https://leetcode.cn/problems/house-robber/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 打家劫舍](https://programmercarl.com/algo/dynamic-programming/0198-house-robber.html)

一排房屋从左到右各存有一笔钱。可以选择若干间房屋取走其中的钱，但不能同时选中相邻的两间。每间房屋至多选一次，求能取得的最大总金额。

#### 输入与输出

一行非负整数数组，最多 80 项，每项不超过 10⁷。输出不选相邻房屋的最大收益。

#### 数据范围与约定

一行按房屋顺序输入至多 80 个整数，每间的金额在 0～10000000 之间。没有房屋时输入 []，返回 0。

#### 示例 1

输入

~~~text
2 7 9 3 1
~~~

输出

~~~text
12
~~~

选第 1、3、5 间互不相邻的房屋，得到 2 + 9 + 1 = 12。若不选第 3 间，则前两间最多取 7，后两间最多取 3，共 10。因此最高总额为 12。

### 090 长度最小的子数组

**第 90 名 · 74 次**　·　[力扣 209](https://leetcode.cn/problems/minimum-size-subarray-sum/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 长度最小的子数组](https://programmercarl.com/algo/array/0209-minimum-size-subarray-sum.html)

给定一个正整数数组和一个正整数 target，找出元素之和大于或等于 target 的最短非空连续子数组，返回它的元素个数。若没有符合条件的区间，返回 0。

#### 输入与输出

第一行是正整数数组，允许 []。第二行输入正整数 target。输出总和至少为 target 的最短连续子数组长度，无解返回 0。

#### 数据范围与约定

第一行输入至多 128 个整数，第二行输入 target。数组中的数和 target 均为 1～2147483647 的整数。数组为空时第一行写 []，返回 0。

#### 示例 1

输入

~~~text
2 3 1 2 4 3
7
~~~

输出

~~~text
2
~~~

末尾连续的 4 和 3 相加恰好等于 7，而任何单个元素都小于 7。因此最短区间是 [4, 3]，长度为 2。

### 091 两两交换链表中的节点

**第 91 名 · 73 次**　·　[力扣 24](https://leetcode.cn/problems/swap-nodes-in-pairs/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 两两交换链表中的节点](https://programmercarl.com/algo/other/0024-swap-nodes-in-pairs.html)

给定一条单链表，从头开始，每两个相邻节点分成一组，各组互不重叠。交换每组内两个节点的位置，保持各组间的顺序，返回新的头节点。必须调整节点间的连接，不能改写节点值。

#### 输入与输出

输入一行节点值，最多 48 个。每两项互换节点，最后单独一项保留。输出调整后的值序列。

#### 数据范围与约定

一行按原链表顺序输入至多 48 个整数节点值。长度为奇数时，最后落单的节点保持原位。输入 [] 表示空链表。结果按新链表的顺序展示，空链表仍为 []。

#### 示例 1

输入

~~~text
1 2 3 4
~~~

输出

~~~text
[2, 1, 4, 3]
~~~

第一对 1 → 2 交换成 2 → 1，第二对 3 → 4 交换成 4 → 3。按原来的分组顺序连接后，得到 [2, 1, 4, 3]。

### 092 单词拆分

**第 92 名 · 72 次**　·　[力扣 139](https://leetcode.cn/problems/word-break/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 单词拆分](https://programmercarl.com/algo/dynamic-programming/0139-word-break.html)

给定字符串 s 和一份词典，判断能否把 s 切成若干个连续且互不重叠的片段，每个片段都必须是词典中的完整单词。所有字符都要按原顺序用完，同一个词可以重复使用。可以完成拆分则返回 true，否则返回 false。

#### 输入与输出

第一行目标串 s，第二行若干词组成的字典，空格分隔。空串写 ""，空字典写 []。使用小写英文字母，字符串最长 40，字典至多 16 词，每词最长 20。输出是否可用字典词完整拼接，可重复使用。

#### 数据范围与约定

第一行输入至多 40 个小写英文字母，空串写 ""。第二行用空格分隔至多 16 个词，每个词含 1～20 个小写英文字母。空词典写 []。空串可以用零个词拼成，非空串配空词典时返回 false。

#### 示例 1

输入

~~~text
leetcode
leet code
~~~

输出

~~~text
true
~~~

把 leetcode 分为 leet 和 code，两段都在词典里，拼起来正好覆盖全部 8 个字符，所以返回 true。

### 093 路径总和

**第 93 名 · 72 次**　·　[力扣 112](https://leetcode.cn/problems/path-sum/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 路径总和](https://programmercarl.com/algo/binary-tree/0112-path-sum.html)

给定一棵二叉树和一个目标和，判断是否存在一条从根节点到叶节点的路径，使沿途所有节点值之和恰好等于目标。叶节点没有孩子。若存在这样的路径则返回 true，否则返回 false。

#### 输入与输出

第一行是紧凑层序，null 表示空孩子，至多 63 个位置。第二行是整数目标和。输出是否存在从根到叶子且节点和等于目标的路径。

#### 数据范围与约定

第一行按层从左到右输入整数节点值，空孩子写 null，空位不再列孩子，含空位至多 63 项。第二行输入整数目标和。允许负数。空树 [] 没有路径，即使目标为 0 也返回 false。

#### 示例 1

输入

~~~text
5 4 8 11 null 13 4 7 2 null null null 1
22
~~~

输出

~~~text
true
~~~

从根节点 5 依次走到 4、11 和叶节点 2，沿途的和为 5 + 4 + 11 + 2 = 22，恰好等于目标，返回 true。

### 094 课程表

**第 94 名 · 71 次**　·　[力扣 207](https://leetcode.cn/problems/course-schedule/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 课程表](https://programmercarl.com/algo/other/0207-course-schedule.html)

共有 n 门课程，编号为 0 到 n - 1。给定若干先修关系，每一对 a b 表示必须先修完 b 才能学习 a。一门课有多门先修课时，所有要求都要满足。判断是否存在一种顺序能修完全部课程，存在返回 true，否则返回 false。

#### 输入与输出

第一行课程总数 n（1～16），第二行为先修关系 a b（表示学 a 前先学 b），多对用分号分隔，至多 48 对，无关系写 []。课程编号为 0～n−1。输出能否修完全部课程。

#### 数据范围与约定

第一行输入课程数 n，范围为 1～16。第二行输入至多 48 对课程编号，同一对用空格分隔，不同对用分号分隔。没有先修要求时写 []，此时返回 true。

#### 示例 1

输入

~~~text
4
1 0;2 0;3 1;3 2
~~~

输出

~~~text
true
~~~

修完课程 0 后，就能依次修 1 和 2。两门都修完后，课程 3 的先修要求也已满足。顺序 [0, 1, 2, 3] 可行，返回 true。

### 095 最长重复子数组

**第 95 名 · 71 次**　·　[力扣 718](https://leetcode.cn/problems/maximum-length-of-repeated-subarray/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 最长重复子数组](https://programmercarl.com/algo/dynamic-programming/0718-maximum-length-of-repeated-subarray.html)

给定两个整数数组，在两边各选一段连续的元素，要求两段长度相同、对应位置的值完全相同。求这样的公共连续片段最长有多少个元素。两边的起始位置可以不同，片段内部不能跳过元素。

#### 输入与输出

两行分别输入整数数组，每行最多 64 项，元素范围为 0 至 100，[] 表示空数组。输出最长共同连续片段的长度。

#### 数据范围与约定

两行各输入一个数组，每行至多 64 项，元素为 0～100 的整数。空数组写作 []。任一数组为空或两边没有相同的元素时，返回 0。

#### 示例 1

输入

~~~text
1 2 2 3
1 2 3 2 2 3
~~~

输出

~~~text
3
~~~

两个数组的最后 3 项都是 [2, 2, 3]。要再多匹配一项，就必须在第二个数组中完整找到 [1, 2, 2, 3]，但它没有出现，所以答案为 3。

### 096 基本计算器 II

**第 96 名 · 70 次**　·　[力扣 227](https://leetcode.cn/problems/basic-calculator-ii/)　·　[返回索引](#题目索引)

给定一条只含整数与加减乘除的算术表达式，返回它的计算结果。先算乘除，再算加减，同一优先级从左到右运算。每次整数除法都立即舍去小数部分，向 0 取整。

#### 输入与输出

一行最多 128 个字符，使用非负整数、半角空格与 + - * /。不含括号和一元符号，除数不能为零，数值和中间乘除项须在 32 位整数范围内。

#### 数据范围与约定

一行输入非空表达式，含空格至多 128 个字符。使用非负十进制整数和 +、-、*、/，可在数字与运算符之间留半角空格。不允许括号、一元正负号或除以 0。输入的数、带符号的乘除项和最终结果须在有符号 32 位整数范围内。

#### 示例 1

输入

~~~text
14 - 3 / 2 + 2 * 5
~~~

输出

~~~text
23
~~~

在 14 - 3 / 2 + 2 * 5 中，3 / 2 向 0 取整得到 1，2 * 5 得到 10。因此整个表达式的值为 14 - 1 + 10 = 23。

### 097 删除排序链表中的重复元素

**第 97 名 · 69 次**　·　[力扣 83](https://leetcode.cn/problems/remove-duplicates-from-sorted-list/)　·　[返回索引](#题目索引)

给定一条节点值按非递减顺序排列的单链表，删除其中的重复节点，使每一种原有的值都恰好保留一个节点。保持剩余节点的有序性，返回去重后链表的头节点。

#### 输入与输出

一行非递减整数，最多 48 个，空表输入 []。输出每个值只保留一次的链表。

#### 数据范围与约定

一行按链表顺序输入至多 48 个整数，后一个值不能小于前一个值。结果按顺序展示去重后的节点值。空链表用 [] 表示，去重后仍为 []。

#### 示例 1

输入

~~~text
1 1 1 2 3 3
~~~

输出

~~~text
[1, 2, 3]
~~~

原链表中 1 出现 3 次，2 出现 1 次，3 出现 2 次。每种值各保留一次，得到 [1, 2, 3]。

### 098 移动零

**第 98 名 · 68 次**　·　[力扣 283](https://leetcode.cn/problems/move-zeroes/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 移动零](https://programmercarl.com/algo/other/0283-move-zeroes.html)

给定一个整数数组，将所有值为 0 的元素移到数组末尾，同时保持所有非零元素原有的相对顺序。更新原数组，数组长度以及每个数的出现次数都不能改变。

#### 输入与输出

一行整数数组。原地把所有 0 移到末尾，保持非零元素的相对顺序。演示输出修改后的数组。

#### 数据范围与约定

一行输入至多 128 个整数，可以为负数。本课要求原地移动，输出修改后的数组。空数组 []、全零数组和不含零的数组都保持不变。

#### 示例 1

输入

~~~text
0 1 0 3 12
~~~

输出

~~~text
[1, 3, 12, 0, 0]
~~~

原数组 [0, 1, 0, 3, 12] 中的非零元素依次为 1、3、12。两个 0 都移到末尾，得到 [1, 3, 12, 0, 0]。

### 099 翻转二叉树

**第 99 名 · 68 次**　·　[力扣 226](https://leetcode.cn/problems/invert-binary-tree/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 翻转二叉树](https://programmercarl.com/algo/binary-tree/0226-invert-binary-tree.html)

给定一棵二叉树，返回它左右翻转后的根节点。翻转要求每个节点的左右孩子互换，只有一个孩子时也要把它移到另一侧。节点值保持不变，整棵树应与原树互为镜像。

#### 输入与输出

一行紧凑层序，null 表示空孩子，末尾空位可省略，最多 63 个位置。输出左右翻转后的紧凑层序。

#### 数据范围与约定

一行按层从左到右输入整数节点值，缺少的孩子写 null，空位不再列孩子，末尾空位可省略。含空位至多 63 项。按同样的层序格式输出。空树 [] 翻转后仍是 []。

#### 示例 1

输入

~~~text
4 2 7 1 3 6 9
~~~

输出

~~~text
[4, 7, 2, 9, 6, 3, 1]
~~~

根节点 4 的左右孩子变为 7、2。节点 7 的孩子变为 9、6，节点 2 的孩子变为 3、1。因此结果为 [4, 7, 2, 9, 6, 3, 1]。

### 100 多数元素

**第 100 名 · 68 次**　·　[力扣 169](https://leetcode.cn/problems/majority-element/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 多数元素](https://programmercarl.com/hot100/0169.majority-element.html)

给定一个长度为 n 的非空整数数组，已知其中存在一个出现次数严格大于 n/2 的数。这个数称为多数元素，请返回它的值。

#### 输入与输出

输入一行非空整数，其中一个数的出现次数严格超过一半。输出该数。若没有多数元素，演示会提示不满足原题前提。

#### 数据范围与约定

一行输入 1～128 个整数，允许负数和零。输入必须包含多数元素，出现次数恰好等于数组长度一半的数不符合要求。

#### 示例 1

输入

~~~text
2 2 1 1 1 2 2
~~~

输出

~~~text
2
~~~

数组 [2, 2, 1, 1, 1, 2, 2] 共 7 项，2 出现了 4 次，1 只出现了 3 次。只有 2 的次数超过总数的一半，返回 2。

## 更多上榜题

### 101 每日温度

**第 101 名 · 65 次**　·　[力扣 739](https://leetcode.cn/problems/daily-temperatures/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 每日温度](https://programmercarl.com/algo/monotonic-stack/0739-daily-temperatures.html)

给定按日期先后记录的一组气温。对每一天，求从当天起还要等多少天，才会第一次遇到气温严格高于当天的日子。如果以后都没有更暖的一天，该位置填 0。按原日期顺序返回等待天数。

#### 输入与输出

一行整数温度，输出每天等待下一个严格更暖日的天数。等不到时填 0。

#### 数据范围与约定

一行输入 0～128 个 32 位整数，每项表示一天的温度，允许负温和连续同温。空数组写 []，结果也为 []。

#### 示例 1

输入

~~~text
73 74 75 71 69 72 76 73
~~~

输出

~~~text
[1, 1, 4, 2, 1, 1, 0, 0]
~~~

第 3 天为 75，直到第 7 天的 76 才更暖，需等 4 天。第 4 天的 71 只需等 2 天。最后两天都等不到更高温，结果为 [1, 1, 4, 2, 1, 1, 0, 0]。

### 102 堆排序

**第 102 名 · 64 次**　·　[力扣 912](https://leetcode.cn/problems/sort-an-array/)　·　[返回索引](#题目索引)

榜单题名为「手撕堆排序」（补充题6）。

给定一个整数数组，使用堆排序将其排成非递减顺序。结果中任意两个相邻元素都应满足前者小于或等于后者，每个数出现的次数与输入相同。返回排好序的数组。

#### 输入与输出

一行整数数组，输出从小到大的排列。支持重复值、负数和空数组。

#### 数据范围与约定

一行输入至多 80 个 32 位整数，允许负数和重复值。空数组写 []。长度不足 2 时原样返回。

#### 示例 1

输入

~~~text
7 2 5 1 8 3 5
~~~

输出

~~~text
[1, 2, 3, 5, 5, 7, 8]
~~~

输入中的 1、2、3 都小于 5，7、8 都大于 5。保留两个 5 并按从小到大的顺序排列，得到 [1, 2, 3, 5, 5, 7, 8]。

### 103 单词搜索

**第 104 名 · 61 次**　·　[力扣 79](https://leetcode.cn/problems/word-search/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 单词搜索](https://programmercarl.com/hot100/0079.word-search.html)

给定一个矩形字母网格和一个目标单词，判断能否从任意格出发，依次读出目标单词的全部字母。每一步只能移到上、下、左、右相邻的一格，同一条路径不能重复使用任何格子。能拼出返回 true，否则返回 false。

#### 输入与输出

第一行是字符网格，每行之间用空格隔开，例如 ABCE SFCS ADEE，空网格写 []。第二行给目标串。网格最多 5 × 5，目标最多 7 个英文字母。输出能否沿上下左右相邻且不重复的格子拼出目标。

#### 数据范围与约定

第一行输入至多 5 行、5 列的网格，每行字母连写，各行等长，以空格隔开。第二行输入长度至多 7 的单词。网格和单词只含英文字母，区分大小写。空网格写 []，只能拼出空串。空串写 ""，始终返回 true。

#### 示例 1

输入

~~~text
ABCE SFCS ADEE
ABCCED
~~~

输出

~~~text
true
~~~

从左上角的 A 向右经过 B、C，再向下经过第 2 行的 C 和第 3 行的 E，最后向左到 D。沿途读出 ABCCED，每个格子只用一次，所以返回 true。

### 104 盛最多水的容器

**第 106 名 · 59 次**　·　[力扣 11](https://leetcode.cn/problems/container-with-most-water/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 盛最多水的容器](https://programmercarl.com/hot100/0011.container-with-most-water.html)

一排竖板从同一水平面竖起，相邻位置相距 1 个单位。给定每块板的高度，任选两块板和它们之间的底边组成容器。可装水的截面积等于两板的距离乘以较矮一块的高度。求最大的截面积。

#### 输入与输出

第一行非负整数，表示每块竖板高度。两板宽度是其下标之差，输出可容纳的最大面积。

#### 数据范围与约定

一行输入至多 128 个非负 32 位整数，依次表示各板的高度。空数组写 []。不足两块板时返回 0。

#### 示例 1

输入

~~~text
1 8 6 2 5 4 8 3 7
~~~

输出

~~~text
49
~~~

下标 1 和 8 的板高分别为 8 和 7，相距 7，截面积为 7×7 = 49。宽度至多为 6 时面积最多为 6×8 = 48。其他宽度达到 7 的组合都含高度为 1 的首板。

### 105 寻找旋转排序数组中的最小值

**第 107 名 · 59 次**　·　[力扣 153](https://leetcode.cn/problems/find-minimum-in-rotated-sorted-array/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 寻找旋转排序数组中的最小值](https://programmercarl.com/hot100/0153.find-minimum-in-rotated-sorted-array.html)

给定一个由严格升序数组循环移位得到的非空数组。循环移位相当于选一个切分点，把后半段整体移到前半段之前，两段内部顺序不变，也允许数组保持原样。返回数组中的最小值。

#### 输入与输出

一行非空的互异整数，它来自严格升序数组旋转，输出其中最小的值。

#### 数据范围与约定

一行输入 1～128 个互不相同的 32 位整数，必须能由同一个严格递增序列循环移位得到。只含一个数时返回它本身。

#### 示例 1

输入

~~~text
4 5 6 7 0 1 2
~~~

输出

~~~text
0
~~~

[4, 5, 6, 7, 0, 1, 2] 可以由 [0, 1, 2, 4, 5, 6, 7] 将从 4 起的部分移到开头得到。最小的数仍然是 0，位于下标 4。

### 106 随机链表的复制

**第 108 名 · 59 次**　·　[力扣 138](https://leetcode.cn/problems/copy-list-with-random-pointer/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 随机链表的复制](https://programmercarl.com/hot100/0138.copy-list-with-random-pointer.html)

榜单题名为「复制带随机指针的链表」（138）。

给定一条带有 next 和 random 两种指针的链表。next 按给定顺序连接节点，random 可指向表中任意节点或为空。请创建一份深拷贝，保留所有节点值及指针关系，副本中的指针只能指向副本节点或为空。按 next 顺序输出副本各节点的 [值, random 目标下标]。

#### 输入与输出

第一行是节点值，第二行是同长度的 random 目标下标，−1 表示 null。最多 24 个节点，输出副本的 [值, random 下标] 列表。

#### 数据范围与约定

首行输入 n 个 32 位整数节点值，第二行输入 n 个 random 目标下标，0 ≤ n ≤ 24。目标下标范围为 0～n-1，-1 表示空指针，允许自指和多个节点指向同一节点。空链表两行都写 []，结果为 []。

#### 示例 1

输入

~~~text
7 13 11 10 1
-1 0 4 2 0
~~~

输出

~~~text
[[7, -1], [13, 0], [11, 4], [10, 2], [1, 0]]
~~~

副本保留 7、13、11、10、1 的顺序。7 的 random 为空，13 和 1 都指向下标 0 的 7，11 指向下标 4 的 1，10 指向下标 2 的 11。目标下标依次为 [-1, 0, 4, 2, 0]。

### 107 全排列 II

**第 110 名 · 58 次**　·　[力扣 47](https://leetcode.cn/problems/permutations-ii/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 全排列 II](https://programmercarl.com/algo/backtracking/0047-permutations-ii.html)

给定一个可能含重复值的整数数组，重新排列其中的所有元素，列出每一种不同的排列。每种排列都必须保留每个数原有的出现次数。交换两个相同数值得到的序列只算一次。按数值字典序返回。

#### 输入与输出

第一行输入 0～5 个整数，允许重复。输出按数值字典序排列的互不相同的全排列。

#### 数据范围与约定

一行输入 0～5 个 32 位整数，可含负数。空数组写 []，只有一个空排列，结果为 [[]]。

#### 示例 1

输入

~~~text
1 1 2
~~~

输出

~~~text
[[1, 1, 2], [1, 2, 1], [2, 1, 1]]
~~~

两个 1 无法通过交换产生不同序列。把唯一的 2 放在末位、中间或首位，依次得到 [1, 1, 2]、[1, 2, 1] 和 [2, 1, 1]。

### 108 跳跃游戏

**第 112 名 · 57 次**　·　[力扣 55](https://leetcode.cn/problems/jump-game/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 跳跃游戏](https://programmercarl.com/algo/greedy/0055-jump-game.html)

给定一个非负整数数组，从下标 0 出发。位于 i 时，最多可以向右跳数组第 i 项所示的格数，也可以跳得更短。判断是否存在一系列跳跃能恰好落在最后一个位置，能则返回 true，否则返回 false。

#### 输入与输出

一行非负整数，表示每个下标最多可跳的格数。输出能否到达末尾。空数组没有起点，返回 false。

#### 数据范围与约定

一行输入 0～128 个整数，每项为 0～10⁹。值为 0 的位置不能继续前进。空数组 [] 没有起点，返回 false。只有一个元素时已经到达终点，返回 true。

#### 示例 1

输入

~~~text
2 3 1 1 4
~~~

输出

~~~text
true
~~~

从下标 0 向右跳 1 格到下标 1，这里的数为 3，恰好能再跳 3 格到下标 4。存在到达末尾的路线，所以返回 true。

### 109 买卖股票的最佳时机 III

**第 114 名 · 56 次**　·　[力扣 123](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-iii/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 买卖股票的最佳时机 III](https://programmercarl.com/algo/dynamic-programming/0123-best-time-to-buy-and-sell-stock-iii.html)

给定一只股票每天的价格，起初不持有股票，可以完成至多两笔交易。每笔交易都要先买入一股，再于之后某天卖出，卖出后才可进行下一次买入。求两笔以内的交易所能带来的最大总利润。

#### 输入与输出

输入一行非负股价，最多 60 天，单价不超过 10⁷。最多完成两次买卖，卖出之后才能再次买入。输出最大利润。

#### 数据范围与约定

一行按日期顺序输入至多 60 个整数价格，每项为 0～10⁷。可以只交易一次或不交易，空数组 [] 和只有一天时均返回 0。

#### 示例 1

输入

~~~text
3 3 5 0 0 3 1 4
~~~

输出

~~~text
6
~~~

第 4 天以 0 买入，第 6 天以 3 卖出，赚 3。第 7 天再以 1 买入，第 8 天以 4 卖出，又赚 3。两笔合计最多赚 6。

### 110 只出现一次的数字

**第 119 名 · 53 次**　·　[力扣 136](https://leetcode.cn/problems/single-number/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 只出现一次的数字](https://programmercarl.com/hot100/0136.single-number.html)

给定一个非空整数数组，已知其中恰好有一个数只出现了一次，其余每个不同的数都恰好出现两次。找出并返回只出现一次的那个数。

#### 输入与输出

一行非空整数。恰好一个数出现一次，其他每个数都出现两次。输出只出现一次的数。图中 32 位按高位到低位排列，负数用 Java int 的补码表示。

#### 数据范围与约定

一行输入 1～128 个 32 位整数，长度必须为奇数，且满足上述次数条件。允许 0 和负数，只有一个元素时直接返回它。

#### 示例 1

输入

~~~text
4 1 2 1 2
~~~

输出

~~~text
4
~~~

在 [4, 1, 2, 1, 2] 中，1 和 2 各出现两次，只有 4 没有第二次出现，所以返回 4。

### 111 归并排序

**第 121 名 · 50 次**　·　[力扣 912](https://leetcode.cn/problems/sort-an-array/)　·　[返回索引](#题目索引)

榜单题名为「手撕归并排序」（补充题5）。

给定一组整数，使用归并排序得到非递减排列。结果应包含全部输入元素，且值相等的元素要保持它们在原序列中的先后关系。返回排好序的数组。

#### 输入与输出

一行整数数组，输出从小到大的排列。支持重复值、负数和空数组。

#### 数据范围与约定

一行输入至多 80 个 32 位整数，允许负数和重复项。空数组写 []，长度不足 2 时原样返回。

#### 示例 1

输入

~~~text
7 2 5 1 8 3 5
~~~

输出

~~~text
[1, 2, 3, 5, 5, 7, 8]
~~~

对 [7, 2, 5, 1, 8, 3, 5] 排序后，小于 5 的三个数依次为 1、2、3，两个 5 按原顺序紧随其后，最后是 7、8，结果为 [1, 2, 3, 5, 5, 7, 8]。

### 112 搜索二维矩阵 · 左闭右开二分

**第 122 名 · 49 次**　·　[力扣 74](https://leetcode.cn/problems/search-a-2d-matrix/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 搜索二维矩阵](https://programmercarl.com/hot100/0074.search-a-2d-matrix.html)

榜单题名为「搜索二维矩阵」（74）。

给定一个矩形整数矩阵和一个目标值。每行中的数从左到右按非递减顺序排列，下一行第一个数严格大于上一行最后一个数。判断矩阵中是否存在等于目标值的元素，存在返回 true，否则返回 false。

#### 输入与输出

第一行输入矩阵，空格分隔整数、行间用英文分号分隔。各行非递减，且下一行首项严格大于前一行末项。第二行输入 target，输出是否存在。演示最多 16 行、16 列且总格数不超过 128。空矩阵用 []。

#### 数据范围与约定

首行输入矩阵，列间以空格分隔，行间以分号分隔，各行等长。最多 16 行、16 列，总格数不超过 128。第二行输入目标值。矩阵元素和目标均为 32 位整数。空矩阵 [] 返回 false。

#### 示例 1

输入

~~~text
1 3 5 7;10 11 16 20;23 30 34 60
3
~~~

输出

~~~text
true
~~~

第一行是 [1, 3, 5, 7]，其中第 2 个元素与目标 3 相等，所以返回 true。

### 113 颜色分类 · 荷兰国旗

**第 124 名 · 49 次**　·　[力扣 75](https://leetcode.cn/problems/sort-colors/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 颜色分类](https://programmercarl.com/hot100/0075.sort-colors.html)

榜单题名为「颜色分类」（75）。

给定一排用整数表示的物品，0、1、2 分别代表红、白、蓝。原地调整它们的位置，让同种颜色的物品排在一起，所有红色在最前，白色居中，蓝色在最后。保持每种颜色的数量不变，输出调整后的数组。

#### 输入与输出

输入一行 0、1、2 组成的数组，分别表示红、白、蓝。原地按红、白、蓝的顺序归类，输出处理后的数组。允许 []。

#### 数据范围与约定

一行输入 0～128 个整数，每个只能是 0、1 或 2。允许某些颜色完全缺失。空数组 [] 仍为 []。

#### 示例 1

输入

~~~text
2 0 2 1 1 0
~~~

输出

~~~text
[0, 0, 1, 1, 2, 2]
~~~

[2, 0, 2, 1, 1, 0] 中红、白、蓝各有两个。按颜色顺序放好，结果为 [0, 0, 1, 1, 2, 2]。

### 114 零钱兑换 II

**第 127 名 · 48 次**　·　[力扣 518](https://leetcode.cn/problems/coin-change-ii/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 零钱兑换 II](https://programmercarl.com/algo/dynamic-programming/0518-coin-change-ii.html)

给定若干种硬币面额和一个目标金额，每种硬币都可以使用任意多枚。求总金额恰好等于目标的组合数。只有至少一种面额的使用枚数不同时，才算不同组合。

#### 输入与输出

第一行给出至多 10 种互异正整数面额，第二行目标金额 amount（0～60）。同种可无限使用，只按枚数构成计数，顺序不同不算新组合。输出精确凑出目标的方案数。

#### 数据范围与约定

首行输入至多 10 个互不相同的 32 位正整数，表示面额，无硬币写 []。第二行输入 0～60 的整数金额。金额为 0 时有一个空组合，正金额无法凑出时返回 0。

#### 示例 1

输入

~~~text
1 2 5
5
~~~

输出

~~~text
4
~~~

用面额 1、2、5 凑出 5，可以用 5、2+2+1、2+1+1+1 或 1+1+1+1+1。调换硬币顺序不会增加组合，因此共 4 种。

### 115 前 K 个高频元素

**第 131 名 · 47 次**　·　[力扣 347](https://leetcode.cn/problems/top-k-frequent-elements/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 前 K 个高频元素](https://programmercarl.com/algo/stack-queue/0347-top-k-frequent-elements.html)

给定一个整数数组和一个整数 k，选出出现次数最多的 k 个不同数值。按出现次数从多到少返回这些值。若出现次数相同，原数组中第一次出现得更早的值排在前面。

#### 输入与输出

第一行输入整数数组，第二行输入 k，范围 0 至不同数的数量。按频率从高到低输出 k 个值。同频时保留首次出现顺序。k 为 0 时输出 []。

#### 数据范围与约定

首行输入至多 128 个 32 位整数。第二行输入 k，范围为 0 到数组中不同数值的个数。空数组 [] 只能搭配 k = 0，k = 0 时返回 []。

#### 示例 1

输入

~~~text
1 1 1 2 2 3
2
~~~

输出

~~~text
[1, 2]
~~~

1 出现 3 次，2 出现 2 次，3 只出现 1 次。要求取前两个高频值，所以依次返回 [1, 2]。

### 116 二叉树展开为链表

**第 132 名 · 47 次**　·　[力扣 114](https://leetcode.cn/problems/flatten-binary-tree-to-linked-list/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 二叉树展开为链表](https://programmercarl.com/hot100/0114.flatten-binary-tree-to-linked-list.html)

给定一棵二叉树，把原有节点原地连接成一条从根开始的单链。链中节点的顺序应与原树的前序遍历一致，即先根、再左子树、最后右子树。所有 left 指针都要置空，right 指向下一节点，末节点的 right 为空。输出沿链读到的值。

#### 输入与输出

一行紧凑层序，空孩子用 null，最多 63 个位置。原地展开后输出沿 right 引用读取的值，所有 left 均应为空。

#### 数据范围与约定

一行按紧凑层序输入至多 63 个位置，值为 32 位整数。每个非空节点依次对应左右两个孩子，缺失位置写 null，末尾的空位可省略。空树写 [] 或 null，返回 []。

#### 示例 1

输入

~~~text
1 2 5 3 4 null 6
~~~

输出

~~~text
[1, 2, 3, 4, 5, 6]
~~~

根为 1，左子树按前序依次是 2、3、4，右子树是 5、6。展开后从 1 沿 right 读到 [1, 2, 3, 4, 5, 6]。

### 117 有序数组去重

**第 133 名 · 47 次**　·　[力扣 26](https://leetcode.cn/problems/remove-duplicates-from-sorted-array/)　·　[返回索引](#题目索引)

榜单题名为「删除排序数组中的重复项」（26）。

给定已按非递减顺序排列的整数数组，在原数组中去除重复值，使每个不同的数只保留一次且相对顺序不变。函数返回有效长度 k，前 k 项存放去重结果，后面的内容不限。本课输出去重后前 k 项的值。

#### 输入与输出

一行非递减整数。原地去重，解法返回有效长度 k，ACM 入口只输出有效前缀的 k 个值。

#### 数据范围与约定

一行输入至多 128 个 32 位整数，后一项必须大于或等于前一项。空数组写 []，此时 k 为 0，输出 []。

#### 示例 1

输入

~~~text
0 0 1 1 1 2 2 3 3 4
~~~

输出

~~~text
[0, 1, 2, 3, 4]
~~~

输入中 0 出现两次，1 出现三次，2 和 3 各出现两次，4 出现一次。每个值留下一个，k 为 5，有效部分是 [0, 1, 2, 3, 4]。

### 118 Trie 前缀树

**第 140 名 · 43 次**　·　[力扣练习 208](https://leetcode.cn/problems/implement-trie-prefix-tree/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · Trie 前缀树](https://programmercarl.com/hot100/0208.implement-trie-prefix-tree.html)

榜单题名为「实现 Trie (前缀树)」（208）。

从空词典开始执行命令。+word 把单词 word 加入词典，?word 判断词典中是否已有这个完整单词，^word 判断是否有单词以 word 开头，单词自身也算它的前缀。按查询顺序返回 true 或 false 组成的列表。

#### 输入与输出

一行用空格分隔操作。+abc 插入，?abc 查完整单词，^ab 查前缀。每个单词含 1 到 12 个小写英文字母，操作中的字母合计至多 60 个。输出查询布尔值列表。

#### 数据范围与约定

所有命令写在一行，用空格分隔。每个命令符后紧跟 1～12 个小写英文字母，全部命令中的字母总数不超过 60。重复插入不改变查询结果。无命令写 []，没有查询时返回 []。

#### 示例 1

输入

~~~text
+apple ?apple ?app ^app +app ?app
~~~

输出

~~~text
[true, false, true, true]
~~~

加入 apple 后，完整单词 apple 存在，app 尚未单独加入，但已是 apple 的前缀。再加入 app 后就能查到这个完整单词，依次得到 [true, false, true, true]。

### 119 打家劫舍 II

**第 143 名 · 42 次**　·　[力扣 213](https://leetcode.cn/problems/house-robber-ii/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 打家劫舍 II](https://programmercarl.com/algo/dynamic-programming/0213-house-robber-ii.html)

一圈房屋首尾相接，给定按环上顺序排列的各户金额。从中选取若干户，任意两户都不能相邻，第一户和最后一户也算相邻。每户最多选一次。求能获得的最大金额之和。

#### 输入与输出

输入一行环形房屋的非负金额，最多 60 项，每项不超过 10⁷。首尾也相邻，输出不同时选择相邻房屋时的最大收益。

#### 数据范围与约定

一行输入至多 60 个整数，每户金额为 0～10⁷。没有房屋时写 []，返回 0。只有一户时可以选取该户。

#### 示例 1

输入

~~~text
2 3 2
~~~

输出

~~~text
3
~~~

三户金额依次为 2、3、2。两户金额为 2 的房屋首尾相邻，不能同时选。三户中最多只能选一户，所以取最大金额 3。

### 120 后序遍历

**第 146 名 · 42 次**　·　[力扣 145](https://leetcode.cn/problems/binary-tree-postorder-traversal/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 二叉树的后序遍历](https://programmercarl.com/algo/binary-tree/recursive-binary-tree-traversal.html)

榜单题名为「二叉树的后序遍历」（145）。

给定一棵二叉树，返回它的后序遍历结果。对树中的任意节点，先按同一规则访问它的左子树，再访问右子树，最后记录节点自己的值。每个节点恰好记录一次，值相同的不同节点也要分别保留。

#### 输入与输出

一行层序节点值，空孩子用 null 占位，末尾的 null 可省略。输出按左 → 右 → 根 顺序访问到的值，最多 63 个位置。

#### 数据范围与约定

一行按紧凑层序输入最多 63 个位置，非空节点值为 32 位整数。依次给出每个非空节点的左右孩子，缺位写 null，末尾空位可省略。空树写 [] 或 null，返回 []。

#### 示例 1

输入

~~~text
1 2 3 4 5 null 6
~~~

输出

~~~text
[4, 5, 2, 6, 3, 1]
~~~

先访问节点 2 的两个孩子 4、5，再记录 2。右子树先记录 6，后记录 3。最后才轮到根节点 1，结果为 [4, 5, 2, 6, 3, 1]。

### 121 跳跃游戏 II

**第 147 名 · 40 次**　·　[力扣 45](https://leetcode.cn/problems/jump-game-ii/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 跳跃游戏 II](https://programmercarl.com/algo/greedy/0045-jump-game-ii.html)

给定非负整数数组，从下标 0 出发，每次可向右跳任意正整数格，跳跃距离不超过当前位置的数值。求恰好到达最后一个位置所需的最少跳跃次数。若终点不可达，返回 -1。

#### 输入与输出

一行非负整数，每项为最多可跳的步数。起点为下标 0，目标为末尾。原题保证可达，本课扩展为不可达返回 −1，空数组也返回 −1。

#### 数据范围与约定

一行输入至多 128 个整数，每项为 0～10⁹。在值为 0 的位置不能再前进。空数组 [] 返回 -1，只有一个元素时返回 0。

#### 示例 1

输入

~~~text
2 3 1 1 4
~~~

输出

~~~text
2
~~~

下标 0 最多跳 2 格，无法直接到下标 4。先跳 1 格到下标 1，再跳 3 格即可到达终点，所以最少需要 2 次。

### 122 寻找重复数 · 快慢指针

**第 151 名 · 39 次**　·　[力扣 287](https://leetcode.cn/problems/find-the-duplicate-number/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 寻找重复数](https://programmercarl.com/hot100/0287.find-the-duplicate-number.html)

榜单题名为「寻找重复数」（287）。

给定一个长度为 n+1 的整数数组，所有值都在 1 到 n 之间。已知恰好有一种数值出现不止一次，请返回这个重复的数值。

#### 输入与输出

输入一行 n+1 个整数，每个数都在 [1,n]，恰好一个数重复出现，允许该数出现两次以上。输出重复的值。图中节点为下标，边 i → nums[i] 表示下一步。

#### 数据范围与约定

一行输入 2～128 个整数。每个数至少为 1，至多为数组长度减 1。重复的数可以出现两次以上，其余数至多出现一次。

#### 示例 1

输入

~~~text
1 3 4 2 2
~~~

输出

~~~text
2
~~~

在 [1, 3, 4, 2, 2] 中，1、3、4 各出现一次，只有 2 出现两次，所以返回 2。

### 123 数据流的中位数

**第 154 名 · 38 次**　·　[力扣练习 295](https://leetcode.cn/problems/find-median-from-data-stream/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 数据流的中位数](https://programmercarl.com/hot100/0295.find-median-from-data-stream.html)

给定按到达顺序排列的一串整数。每收到一个新整数，求截至此时所有已收到数的中位数。将这些数由小到大排列，数量为奇数时中位数是正中间的数，为偶数时取中间两数的平均值。按到达顺序返回每次的中位数。

#### 输入与输出

输入一行按到达顺序排列的整数，演示依次插入并在每次插入后查询中位数，输出所有查询结果。MedianFinder 是数据结构本体。空流用 []。

#### 数据范围与约定

一行输入至多 128 个 32 位整数，可以包含负数。重复值每次到达都计入总数，平均数保留小数部分。空数据流写 []，返回 []。

#### 示例 1

输入

~~~text
1 2 3
~~~

输出

~~~text
[1.0, 1.5, 2.0]
~~~

收到 1 时中位数是 1.0，收到 2 时中位数是 (1+2)÷2 = 1.5，收到 3 后中间的数为 2。依次得到 [1.0, 1.5, 2.0]。

### 124 拓扑排序

**第 161 名 · 35 次**　·　[力扣 210](https://leetcode.cn/problems/course-schedule-ii/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 课程表 II](https://programmercarl.com/algo/other/0210-course-schedule-ii.html)

榜单题名为「课程表 II」（210）。

给定 n 门课和若干先修关系。每对 a b 表示学习课程 a 之前必须先学完课程 b。请给出一种满足所有先修要求、且每门课恰好出现一次的学习顺序。若有循环依赖导致无法完成全部课程，返回 []。

#### 输入与输出

第一行是课程数 n（1～16），第二行为先修关系 a b，表示 b 先于 a，分号分隔且至多 48 对，无关系写 []。输出一种合法学习顺序，存在环时返回 []。

#### 数据范围与约定

首行输入课程数 n，1 ≤ n ≤ 16，编号为 0～n-1。第二行输入至多 48 对关系，用分号分隔，无关系写 []。本课优先安排先满足条件的课。初始可选课程按编号升序安排，同一步新满足条件的课程按先修关系的输入顺序排列。

#### 示例 1

输入

~~~text
4
1 0;2 0;3 1;3 2
~~~

输出

~~~text
[0, 1, 2, 3]
~~~

课程 1、2 都要先学 0，课程 3 要等 1 和 2 都学完。完成 0 后按关系的输入顺序先学 1，再学 2，最后学 3，得到 [0, 1, 2, 3]。

### 125 轮转数组

**第 167 名 · 34 次**　·　[力扣 189](https://leetcode.cn/problems/rotate-array/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 轮转数组](https://programmercarl.com/algo/other/0189-rotate-array.html)

给定一个整数数组和非负整数 k，将数组原地向右轮转 k 个位置。每向右轮转一次，最后一个元素移到开头，其余元素各向右移动一位。输出轮转后的数组。

#### 输入与输出

第一行整数数组，第二行非负整数 k。将数组向右轮转 k 个位置，输出原地修改后的结果。

#### 数据范围与约定

首行输入至多 128 个 32 位整数，第二行输入非负 32 位整数 k，允许 k 大于数组长度。空数组 [] 仍为空，k 为 0 时原样返回。

#### 示例 1

输入

~~~text
1 2 3 4 5 6 7
3
~~~

输出

~~~text
[5, 6, 7, 1, 2, 3, 4]
~~~

将 [1, 2, 3, 4, 5, 6, 7] 右移 3 位，末尾的 5、6、7 依次绕回最前面，原来的前四项跟在后面，得到 [5, 6, 7, 1, 2, 3, 4]。

### 126 二叉搜索树中第 K 小的元素

**第 171 名 · 33 次**　·　[力扣 230](https://leetcode.cn/problems/kth-smallest-element-in-a-bst/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 二叉搜索树中第 K 小的元素](https://programmercarl.com/hot100/0230.kth-smallest-element-in-a-bst.html)

给定一棵非空二叉搜索树和整数 k。树中每个节点的左子树只包含比它小的值，右子树只包含比它大的值。将所有节点值按从小到大编号，返回排在第 k 位的值，最小值排第 1 位。

#### 输入与输出

第一行是严格二叉搜索树的紧凑层序，空孩子用 null，最多 63 个位置。第二行 k 从 1 开始，输出第 k 小的值。

#### 数据范围与约定

首行按紧凑层序输入至多 63 个位置，每个非空节点依次对应左右孩子，缺位用 null，末尾空位可省略。节点值为互不相同的 32 位整数。第二行输入 k，范围为 1 到实际节点数。

#### 示例 1

输入

~~~text
5 3 6 2 4 null null 1
3
~~~

输出

~~~text
3
~~~

树中六个节点的值从小到大为 1、2、3、4、5、6。k 为 3，排在第 3 位的值就是 3。

### 127 分割等和子集

**第 176 名 · 31 次**　·　[力扣 416](https://leetcode.cn/problems/partition-equal-subset-sum/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 分割等和子集](https://programmercarl.com/algo/dynamic-programming/0416-partition-equal-subset-sum.html)

给定一个正整数数组，判断能否将所有元素分成两组，使两组的元素和相等。每个位置恰好归入一组，不要求位置连续。相同数值的不同元素可以分到不同组。可以做到时返回 true，否则返回 false。

#### 输入与输出

输入一行 1～32 个正整数，总和不超过 160。输出能否把所有数分成两个和相同的子集。相同数值的不同下标可以各用一次。

#### 数据范围与约定

一行输入 1～32 个正整数，每个数为 1～160，所有数的总和不能超过 160。仅有一个正整数时无法等分。

#### 示例 1

输入

~~~text
1 5 11 5
~~~

输出

~~~text
true
~~~

将 11 单独放在一组，把 1 和两个 5 放在另一组。两组的和都是 11，且每个数都使用了一次，所以返回 true。

### 128 电话号码的字母组合

**第 184 名 · 28 次**　·　[力扣 17](https://leetcode.cn/problems/letter-combinations-of-a-phone-number/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 电话号码的字母组合](https://programmercarl.com/algo/backtracking/0017-letter-combinations-of-a-phone-number.html)

给定一串电话按键数字，每一位都要换成该键对应的一个字母，保留原来的按键顺序。按键 2 到 9 依次对应 abc、def、ghi、jkl、mno、pqrs、tuv、wxyz。列出能组成的所有小写字母串，按字典序返回。

#### 输入与输出

输入最多 3 位由 2～9 组成的数字串，空串写 ""。输出电话按键对应字母的所有组合，按按键上的字母顺序排列。

#### 数据范围与约定

一行输入至多 3 位数字，每位只能是 2～9，允许重复按同一个键。空串写 ""，返回 []。

#### 示例 1

输入

~~~text
23
~~~

输出

~~~text
[ad, ae, af, bd, be, bf, cd, ce, cf]
~~~

按键 2 可以选 a、b、c，按键 3 可以选 d、e、f。每个首字母对应三个末字母，因此得到 ad、ae、af、bd、be、bf、cd、ce、cf 共 9 种组合。

### 129 N 皇后

**第 190 名 · 27 次**　·　[力扣 51](https://leetcode.cn/problems/n-queens/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · N 皇后](https://programmercarl.com/algo/backtracking/0051-n-queens.html)

在 n 行 n 列的棋盘上放置 n 个皇后，任意两个皇后都不能位于同一行、同一列或同一条斜线上。列出所有不同的摆法。每种摆法用自上而下的 n 行字符串表示，Q 表示皇后，点号表示空位。

#### 输入与输出

输入整数 n（1～6）。输出 n × n 棋盘的所有互不攻击方案。Q 表示皇后，点号表示空格。按每行列号从小到大搜索。

#### 数据范围与约定

输入一行整数 n，1 ≤ n ≤ 6。把每行皇后所在的列号从上到下组成序列，按这些序列的字典序输出。镜像位置不同算作不同摆法，无解时返回 []。

#### 示例 1

输入

~~~text
4
~~~

输出

~~~text
[[.Q.., ...Q, Q..., ..Q.], [..Q., Q..., ...Q, .Q..]]
~~~

在 4×4 棋盘上，从上往下把皇后放在第 2、4、1、3 列，四个皇后互不攻击。左右镜像得到第 3、1、4、2 列的摆法。这是全部两种方案。

### 130 加油站

**第 191 名 · 27 次**　·　[力扣 134](https://leetcode.cn/problems/gas-station/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 加油站](https://programmercarl.com/algo/greedy/0134-gas-station.html)

若干加油站首尾相连，按编号从小到大行驶，末站的下一站是第 0 站。到达站 i 后可加入 gas[i] 单位的油，开往下一站要消耗 cost[i] 单位的油。油箱容量不限，出发时为空。求能全程不缺油并回到出发站的最小起点下标，无法完成返回 -1。

#### 输入与输出

第一行输入每站可加油量 gas，第二行输入到下一站的耗油量 cost。两行等长，数值非负。输出空油箱出发能绕行一圈的起点下标，无法完成或输入为空返回 −1。

#### 数据范围与约定

两行分别给出加油量和耗油量，长度相同，每行至多 128 个非负 32 位整数。编号从 0 开始，油量恰好耗尽时仍可到站。两行都是 [] 时返回 -1。

#### 示例 1

输入

~~~text
1 2 3 4 5
3 4 5 1 2
~~~

输出

~~~text
3
~~~

从站 3 出发，依次经过站 4、0、1、2 再回到站 3，每段行程结束后的余油为 3、6、4、2、0。站 0、1、2 的油都不够走出第一段，最小可行下标为 3。

### 131 柱状图中最大的矩形

**第 193 名 · 26 次**　·　[力扣 84](https://leetcode.cn/problems/largest-rectangle-in-histogram/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 柱状图中最大的矩形](https://programmercarl.com/algo/monotonic-stack/0084-largest-rectangle-in-histogram.html)

给定一排底边对齐、宽度均为 1 且彼此紧邻的柱子。任选一段连续的柱子，在它们覆盖的范围内放置一个底边水平的矩形，矩形不能超出任何一根所选柱子的高度。求可以放下的最大矩形面积。

#### 输入与输出

输入一行柱高，范围 0 至 10000。每根柱宽 1，输出连续柱子中能放下的最大矩形面积。可切换到柱状图视图观察宽度。

#### 数据范围与约定

一行输入至多 128 个整数，依次为各柱高度，每项在 0～10000 之间。空数组写 []，此时面积为 0。

#### 示例 1

输入

~~~text
2 1 5 6 2 3
~~~

输出

~~~text
10
~~~

高度为 5 和 6 的两根相邻柱子可以容纳宽 2、高 5 的矩形，面积为 10。宽为 1 时面积至多为 6，宽为 3 或 4 时高度至多为 2，宽为 5 或 6 时高度至多为 1。

### 132 完全平方数

**第 204 名 · 24 次**　·　[力扣 279](https://leetcode.cn/problems/perfect-squares/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 完全平方数](https://programmercarl.com/algo/dynamic-programming/0279-perfect-squares.html)

给定非负整数 n，把它表示为若干个正完全平方数之和。正完全平方数是某个正整数与自身的乘积，同一个平方数可以重复使用。求所需平方数的最少个数。

#### 输入与输出

输入整数 n（0～80）。输出和为 n 所需的最少正平方数个数，同一个平方数可多次使用。

#### 数据范围与约定

一行输入整数 n，0 ≤ n ≤ 80。n 为 0 时无需任何数，返回 0。若 n 本身是正完全平方数，则答案为 1。

#### 示例 1

输入

~~~text
12
~~~

输出

~~~text
3
~~~

不超过 12 的正完全平方数是 1、4、9。一个或两个这样的数都无法凑出 12，而 4+4+4 = 12，所以最少需要 3 个。

### 133 划分字母区间

**第 218 名 · 22 次**　·　[力扣 763](https://leetcode.cn/problems/partition-labels/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 划分字母区间](https://programmercarl.com/algo/greedy/0763-partition-labels.html)

给定一个字符串，将它按原来的顺序分成尽可能多的连续非空片段，要求每个字符的所有出现位置都落在同一段中。所有片段拼接起来必须等于原串。按从左到右的顺序返回各段长度。

#### 输入与输出

一行字符串，同一字母只能出现在一段中。输出分成最多段时各段的长度，按 Java char 处理。

#### 数据范围与约定

输入一行长度不超过 128 的字符串，按 UTF-16 代码单元区分字符并计算长度，区分大小写。空串写 ""，返回 []。

#### 示例 1

输入

~~~text
ababcbacadefegdehijhklij
~~~

输出

~~~text
[9, 7, 8]
~~~

可分为 ababcbaca、defegde 和 hijhklij 三段。每段中的字符都只在该段出现，继续拆分任一段都会把相同字符分开，得到 [9, 7, 8]。

### 134 斐波那契数列

**第 226 名 · 21 次**　·　[力扣 509](https://leetcode.cn/problems/fibonacci-number/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 斐波那契数列](https://programmercarl.com/algo/dynamic-programming/0509-fibonacci-number.html)

榜单题名为「斐波那契数」（509）。

斐波那契数列从第 0 项开始编号，第 0 项是 0，第 1 项是 1，此后的每一项都等于紧邻它的前两项之和。给定下标 n，返回该项的值 F(n)。

#### 输入与输出

输入 n（0～30），输出第 n 项 F(n)。从 F(0) = 0 和 F(1) = 1 开始编号。

#### 数据范围与约定

输入一行整数，0 ≤ n ≤ 30。n 为 0 或 1 时，分别返回 0 或 1。

#### 示例 1

输入

~~~text
6
~~~

输出

~~~text
8
~~~

从第 0 项到第 6 项依次为 0、1、1、2、3、5、8，所求的 F(6) 为 8。

### 135 将有序数组转换为二叉搜索树

**第 248 名 · 18 次**　·　[力扣 108](https://leetcode.cn/problems/convert-sorted-array-to-binary-search-tree/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 将有序数组转换为二叉搜索树](https://programmercarl.com/algo/binary-tree/0108-convert-sorted-array-to-binary-search-tree.html)

给定一个严格递增的整数数组，把每个数恰好用一次，构造高度平衡的二叉搜索树。对每个节点，左子树的键都更小，右子树的键都更大，两棵子树的高度相差至多 1。按紧凑层序返回节点值，缺失的孩子用 null 占位，末尾空位省略。

#### 输入与输出

一行严格递增整数，最多 31 个。每次取左闭右开区间的中点，偶数长度选择靠右的中位数。输出紧凑层序，缺位用 null。

#### 数据范围与约定

一行输入至多 31 个互不相同且严格递增的 32 位整数。为统一输出，每棵子树的根取这棵子树所有键的中间值，键数为偶数时取中间两个数中较大的一个。空数组 [] 对应空树，返回 []。

#### 示例 1

输入

~~~text
-10 -3 0 5 9
~~~

输出

~~~text
[0, -3, 9, -10, null, 5]
~~~

五个数的中位数是 0。左侧两项中取 -3 为左孩子，其左孩子为 -10。右侧两项中取 9 为右孩子，其左孩子为 5。按层读取并保留中间的空位，得到 [0, -3, 9, -10, null, 5]。

### 136 字母异位词分组

**第 256 名 · 17 次**　·　[力扣 49](https://leetcode.cn/problems/group-anagrams/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 字母异位词分组](https://programmercarl.com/hot100/0049.group-anagrams.html)

给定一组单词，把可以通过重新排列字母互相得到的单词分在同一组。各字母的出现次数都必须一致。各组按其第一个成员在输入中出现的顺序排列，组内按输入顺序保留所有单词，包括重复项。返回分组后的列表。

#### 输入与输出

输入一行空格分隔的小写英文单词，空单词写 ""，空列表为 []。输出同组单词列表，组和组内项都按首次出现顺序排列。

#### 数据范围与约定

一行输入至多 45 个以空格分隔的单词，每个单词含 0～32 个小写英文字母。空单词写 ""，空列表写 []。

#### 示例 1

输入

~~~text
eat tea tan ate nat bat
~~~

输出

~~~text
[[eat, tea, ate], [tan, nat], [bat]]
~~~

eat、tea、ate 都恰含 a、e、t 各一次，组成第一组。tan 和 nat 组成第二组。bat 中的 b 使它不能和前两组中的单词互相重排，单独成组。

### 137 买卖股票的最佳时机 IV

**第 258 名 · 17 次**　·　[力扣 188](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-iv/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 买卖股票的最佳时机 IV](https://programmercarl.com/algo/dynamic-programming/0188-best-time-to-buy-and-sell-stock-iv.html)

给定一只股票的每日价格和交易次数上限 k。起初不持股，每笔交易包括一次买入和之后的一次卖出。任意时刻最多持有一股，前一笔卖出后才能开始下一笔。求最多完成 k 笔交易能获得的最大总利润。

#### 输入与输出

第一行是每日非负股价，最多 60 天，每项不超过 10⁷。第二行是交易上限 k（0～10）。最多持有一股，输出至多 k 笔买卖所得的最大利润。

#### 数据范围与约定

第一行按时间先后输入至多 60 个整数价格，每项为 0～10⁷。第二行输入整数 k，0 ≤ k ≤ 10。允许少做或不做交易，价格数组为 [] 或 k 为 0 时返回 0。

#### 示例 1

输入

~~~text
3 2 6 5 0 3
2
~~~

输出

~~~text
7
~~~

最多交易 2 次。第 2 天以 2 买入，第 3 天以 6 卖出，赚 4。第 5 天以 0 买入，第 6 天以 3 卖出，再赚 3。总利润为 7。

### 138 找到字符串中所有字母异位词

**第 266 名 · 16 次**　·　[力扣 438](https://leetcode.cn/problems/find-all-anagrams-in-a-string/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 找到字符串中所有字母异位词](https://programmercarl.com/hot100/0438.find-all-anagrams-in-a-string.html)

给定主串 s 和模式串 p，找出 s 中所有能通过重新排列 p 的字符得到的连续子串。每个字符及其出现次数都必须相同，允许不同匹配互相重叠。按从小到大的顺序返回这些子串的起始下标。

#### 输入与输出

第一行输入主串 s，第二行输入非空模式串 p，每串最多 128 个 Java char。输出所有与 p 字符频次相同的连续子串的起点下标。

#### 数据范围与约定

分两行输入 s 和 p，长度分别为 0～128 和 1～128 个 UTF-16 代码单元。区分大小写，下标从 0 开始，空串可写 ""。主串过短或无匹配时返回 []。

#### 示例 1

输入

~~~text
cbaebabacd
abc
~~~

输出

~~~text
[0, 6]
~~~

在 cbaebabacd 中，从下标 0 开始的 cba 和从下标 6 开始的 bac 都含有 a、b、c 各一个。其余长度为 3 的片段均不符合条件，所以得到 [0, 6]。

### 139 组合

**第 271 名 · 16 次**　·　[力扣 77](https://leetcode.cn/problems/combinations/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 组合](https://programmercarl.com/algo/backtracking/0077-combinations.html)

给定整数 n 和 k，从 1 到 n 中选出 k 个不同的整数，列出所有可能的组合。选取顺序不同但成员相同的组合只保留一份。每组内按升序排列，各组按字典序返回。

#### 输入与输出

第一行整数 n，第二行整数 k，0 ≤ k ≤ n ≤ 8。按字典序输出从 1 到 n 选 k 个不同数的所有组合。

#### 数据范围与约定

两行分别输入 n、k，满足 0 ≤ k ≤ n ≤ 8。k 为 0 时只存在空组合，返回 [[]]。

#### 示例 1

输入

~~~text
4
2
~~~

输出

~~~text
[[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]
~~~

从 1、2、3、4 中选两个数，以 1 开头有 3 组，以 2 开头有 2 组，以 3 开头只有 [3, 4]，共得到 6 组。

### 140 路径总和 III

**第 273 名 · 15 次**　·　[力扣 437](https://leetcode.cn/problems/path-sum-iii/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 路径总和 III](https://programmercarl.com/hot100/0437.path-sum-iii.html)

给定一棵二叉树和目标和，统计节点值之和恰好等于目标的非空路径条数。路径可以从任意节点出发，也可以在任意节点结束，每步只能从父节点走到它的一个孩子。单个节点也算路径，经过的节点不同就分别计数。

#### 输入与输出

第一行紧凑层序，null 表示空孩子，最多 63 个位置。第二行输入目标和。输出沿父到子方向、可从任意节点起止且和为目标的非空路径条数。

#### 数据范围与约定

首行按紧凑层序输入至多 63 个位置，为每个非空节点依次指定左右孩子，缺位写 null，末尾的空位可省略。第二行输入目标和。节点值与目标均为 32 位整数。空树 [] 或 null 返回 0。

#### 示例 1

输入

~~~text
10 5 -3 3 2 null 11 3 -2 null 1
8
~~~

输出

~~~text
3
~~~

和为 8 的向下路径有 5→3、5→2→1 和 -3→11。前两条可以共用节点 5，三条都符合条件，所以答案为 3。

### 141 腐烂的橘子

**第 280 名 · 15 次**　·　[力扣 994](https://leetcode.cn/problems/rotting-oranges/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 腐烂的橘子](https://programmercarl.com/hot100/0994.rotting-oranges.html)

给定一个矩形网格，0 表示空格，1 表示新鲜橘子，2 表示腐烂橘子。每过一分钟，所有在这一分钟开始时已腐烂的橘子都会使其上、下、左、右相邻的新鲜橘子腐烂。求所有橘子都腐烂所需的最少分钟数。若仍有橘子永远无法腐烂，返回 -1。

#### 输入与输出

输入一行矩阵，行间用分号分隔，如 2 1 1;1 1 0;0 1 1。0 为空格，1 为新鲜，2 为腐烂。最多 8 × 8，空矩阵写 []。输出腐烂全部橘子的最少分钟数，无法完成返回 −1。

#### 数据范围与约定

一行输入至多 8 行、8 列的网格，行内以空格分隔，各行等长，以分号分隔。空格不能传播腐烂，对角相邻也不会传播。空矩阵 [] 或起初没有新鲜橘子时返回 0。

#### 示例 1

输入

~~~text
2 1 1;1 1 0;0 1 1
~~~

输出

~~~text
4
~~~

左上角的腐烂橘子在第 1 分钟影响右侧和下方，第 2 分钟传到右上角和中心，第 3 分钟传到底行中间，第 4 分钟才传到右下角，所以需要 4 分钟。

### 142 除了自身以外数组的乘积

**第 282 名 · 15 次**　·　[力扣 238](https://leetcode.cn/problems/product-of-array-except-self/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 除了自身以外数组的乘积](https://programmercarl.com/hot100/0238.product-of-array-except-self.html)

榜单题名为「除自身以外数组的乘积」（238）。

给定一个整数数组，构造一个等长的新数组。新数组第 i 项等于原数组中除下标 i 这一项外所有元素的乘积。即使有多个相等的数，每次也只排除指定位置上的一个。返回新数组。

#### 输入与输出

输入一行整数，输出每项以外所有数的乘积。演示使用 long，要求相关前缀、后缀和答案都在有符号 64 位范围内，超出时提示调整输入。

#### 数据范围与约定

一行输入至多 128 个 32 位整数，允许 0 和负数。每个位置左侧、右侧的乘积及最终结果均须在有符号 64 位整数范围内。空数组 [] 返回 []，只有一项时其余元素的空积为 1，返回 [1]。

#### 示例 1

输入

~~~text
1 2 3 4
~~~

输出

~~~text
[24, 12, 8, 6]
~~~

在 [1, 2, 3, 4] 中，排除 1 得 2×3×4 = 24，排除 2 得 1×3×4 = 12。排除 3 和 4 时分别得到 8 和 6，所以结果为 [24, 12, 8, 6]。

### 143 分割回文串

**第 286 名 · 15 次**　·　[力扣 131](https://leetcode.cn/problems/palindrome-partitioning/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 分割回文串](https://programmercarl.com/algo/backtracking/0131-palindrome-partitioning.html)

给定一个字符串，将它切成若干个连续、非空的片段，使每个片段都从左到右和从右到左读起来相同。各片段按原顺序拼接必须恰好还原整个字符串。列出所有符合要求的切分方案。

#### 输入与输出

输入一行长度不超过 7 的字符串，空串写 ""。从左到右优先尝试较短片段，输出所有每段都是回文的切分。

#### 数据范围与约定

输入一行至多 7 个字符，每个字符只能占一个 UTF-16 代码单元。方案按从左到右第一个不同片段的长度从短到长排列。空串写 ""，只有一种切成零段的方案，返回 [[]]。

#### 示例 1

输入

~~~text
aab
~~~

输出

~~~text
[[a, a, b], [aa, b]]
~~~

aab 可切成 a、a、b 三个单字符，也可切成 aa 和 b。ab 和 aab 都不对称，不能单独成段，所以只有这两种切法。

### 144 无重叠区间

**第 293 名 · 14 次**　·　[力扣 435](https://leetcode.cn/problems/non-overlapping-intervals/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 无重叠区间](https://programmercarl.com/algo/greedy/0435-non-overlapping-intervals.html)

给定若干个区间，删除尽量少的区间，使剩余区间两两没有长度大于 0 的公共部分。两个区间仅在端点处相接时可以同时保留。返回需要删除的最少区间数。

#### 输入与输出

输入一行“起点 终点”组成的区间，各段用英文分号分隔，要求起点严格小于终点。只在端点相接时允许同时保留。输出最少删除数。

#### 数据范围与约定

一行输入至多 128 个区间，用分号分隔。每个区间写两个 32 位整数，起点必须严格小于终点。重复的区间分别计数，空列表 [] 返回 0。

#### 示例 1

输入

~~~text
1 2;2 3;3 4;1 3
~~~

输出

~~~text
1
~~~

区间 [1, 3] 与 [1, 2] 和 [2, 3] 都有重叠。删除 [1, 3] 后，剩下的 [1, 2]、[2, 3]、[3, 4] 仅端点相接，所以最少删除 1 个。

### 145 KMP 字符串匹配

**第 317 名 · 13 次**　·　[力扣 28](https://leetcode.cn/problems/find-the-index-of-the-first-occurrence-in-a-string/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 找出字符串中第一个匹配项的下标](https://programmercarl.com/algo/string/0028-find-the-index-of-the-first-occurrence-in-a-string.html)

榜单题名为「实现 strStr()」（28）。

给定主串 text 和模式串 pattern，找出 pattern 第一次完整、连续地出现在 text 中的起始下标。字符顺序和大小写都必须一致。没有匹配时返回 -1，空模式一律在下标 0 匹配。

#### 输入与输出

第一行主串 text，第二行模式串 pattern，空字符串用 "" 表示。返回模式首次完整出现的起始下标，未出现返回 −1。下标按 Java char 计算。

#### 数据范围与约定

第一行输入主串，第二行输入模式串，长度上限分别为 128 和 64 个 UTF-16 代码单元。下标从 0 开始，也按 UTF-16 代码单元计算。空串写 ""。

#### 示例 1

输入

~~~text
abababca
ababca
~~~

输出

~~~text
2
~~~

主串 abababca 的前六个字符是 ababab，与模式 ababca 不同。下标 1 的字符是 b，也不能作为起点。从下标 2 起的六个字符恰好是 ababca，故返回 2。

### 146 杨辉三角

**第 349 名 · 11 次**　·　[力扣 118](https://leetcode.cn/problems/pascals-triangle/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 杨辉三角](https://programmercarl.com/hot100/0118.pascals-triangle.html)

给定行数 numRows，从上到下返回杨辉三角的前 numRows 行。第 1 行只有一个 1，此后每行比上一行多一个数。每行首尾的数都是 1，中间每个数等于上一行中它左上方与右上方两个数之和。

#### 输入与输出

一行输入需要的行数 numRows（0～30），从顶层的 [1] 开始输出整个杨辉三角。

#### 数据范围与约定

一行输入整数 numRows，0 ≤ numRows ≤ 30。行数为 0 时返回 []，为 1 时返回 [[1]]。

#### 示例 1

输入

~~~text
5
~~~

输出

~~~text
[[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
~~~

前四行依次是 [1]、[1, 1]、[1, 2, 1] 和 [1, 3, 3, 1]。第 5 行中间三个数为 1+3、3+3、3+1，得到 [1, 4, 6, 4, 1]。合起来正好是所需的五行。

### 147 矩阵置零

**第 350 名 · 11 次**　·　[力扣 73](https://leetcode.cn/problems/set-matrix-zeroes/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 矩阵置零](https://programmercarl.com/hot100/0073.set-matrix-zeroes.html)

给定一个矩形整数矩阵。对输入中每个原本为 0 的位置，把它所在的整行和整列都改成 0。修改过程中新出现的 0 不会引起额外改动。原地完成修改，并输出修改后的矩阵。

#### 输入与输出

输入矩形整数矩阵，每行用空格分隔数值，行间用英文分号分隔。演示最多 16 行、16 列，空矩阵用 []。把原始零所在的整行和整列置零，输出最终矩阵。

#### 数据范围与约定

一行输入矩阵，行内各数以空格分隔，各行以分号分隔。最多 16 行、16 列，各行等长且非空，元素为 32 位整数。空矩阵写 []，原样返回。

#### 示例 1

输入

~~~text
1 1 1;1 0 1;1 1 1
~~~

输出

~~~text
[[1, 0, 1], [0, 0, 0], [1, 0, 1]]
~~~

这个 3×3 矩阵只有中心格原本为 0，因此中间一行和中间一列都变成 0。四个角仍为 1，得到 [[1, 0, 1], [0, 0, 0], [1, 0, 1]]。

### 148 买卖股票的最佳时机含手续费

**第 412 名 · 7 次**　·　[力扣 714](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-with-transaction-fee/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 买卖股票的最佳时机含手续费](https://programmercarl.com/algo/dynamic-programming/0714-best-time-to-buy-and-sell-stock-with-transaction-fee-dynamic-programming.html)

给定某只股票每天的价格和固定手续费 fee。起初不持股，最多持有一股，可以完成任意多笔买卖。每笔交易先买入再在之后某天卖出，卖出后才能再次买入。每笔完整交易只扣一次手续费，求能获得的最大净利润。

#### 输入与输出

第一行每日非负价格，最多 60 天，每项不超过 10⁷。第二行手续费 fee（0～10⁷）。不限交易次数，每笔完整买卖只收费一次，输出最大净利润。

#### 数据范围与约定

首行输入至多 60 天的整数价格，第二行输入整数手续费。价格和手续费均在 0～10⁷ 之间。可以不交易，价格数组为 [] 或仅有一天时利润为 0。

#### 示例 1

输入

~~~text
1 3 2 8 4 9
2
~~~

输出

~~~text
8
~~~

以 1 买入、8 卖出，扣费 2 后赚 5。再以 4 买入、9 卖出，扣费 2 后赚 3。两笔净利润合计为 8。

### 149 买卖股票的最佳时机含冷冻期

**第 437 名 · 6 次**　·　[力扣 309](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-with-cooldown/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 买卖股票的最佳时机含冷冻期](https://programmercarl.com/algo/dynamic-programming/0309-best-time-to-buy-and-sell-stock-with-cooldown.html)

榜单题名为「最佳买卖股票时机含冷冻期」（309）。

给定某只股票每天的价格，起初不持股，任意时刻最多持有一股。一次交易是先买入再在之后某天卖出。交易次数不限，但卖出后的下一天为冷冻期，不能买入。求所有已完成交易能获得的最大总利润。

#### 输入与输出

一行每日非负价格，至多 60 天，每项不超过 10⁷。不限交易次数，卖出后的下一天不能买入。输出最大已实现利润。

#### 数据范围与约定

一行按日期输入至多 60 个整数价格，每项为 0～10⁷。允许不交易。没有交易日时写 []，只有一天或完全无法获利时也返回 0。

#### 示例 1

输入

~~~text
1 2 3 0 2
~~~

输出

~~~text
3
~~~

第 1 天以 1 买入，第 2 天以 2 卖出赚 1。第 3 天休息，第 4 天以 0 买入，第 5 天以 2 卖出再赚 2，总利润为 3。

### 150 分发饼干

**第 519 名 · 4 次**　·　[力扣 455](https://leetcode.cn/problems/assign-cookies/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 分发饼干](https://programmercarl.com/algo/greedy/0455-assign-cookies.html)

给定每个孩子的最低需求和每块饼干的尺寸。每个孩子至多得到一块，每块至多给一个孩子，不能拆分。饼干尺寸达到或超过孩子的需求就算满足。求最多能满足多少个孩子。

#### 输入与输出

第一行输入孩子们的正整数胃口，第二行输入饼干尺寸，均可为 []。每人至多一块，每块只给一人。输出最多满足人数。

#### 数据范围与约定

首行输入孩子们的需求，第二行输入饼干尺寸。每行最多 128 个 32 位正整数，允许重复。任一行为空数组 [] 时返回 0。

#### 示例 1

输入

~~~text
3 1 2
2 1
~~~

输出

~~~text
2
~~~

把尺寸 2 和 1 的饼干分别给需求为 2 和 1 的孩子，正好能满足两人。没有饼干能满足需求为 3 的孩子，答案为 2。

### 151 使用最小花费爬楼梯

**第 530 名 · 4 次**　·　[力扣 746](https://leetcode.cn/problems/min-cost-climbing-stairs/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 使用最小花费爬楼梯](https://programmercarl.com/algo/dynamic-programming/0746-min-cost-climbing-stairs.html)

楼梯有 n 个收费台阶，编号从 0 到 n-1，楼顶位于 n。给定各级费用 cost，可以免费从第 0 或第 1 级出发。每次离开某级时支付该级费用，再上 1 级或 2 级。求恰好到达楼顶所需的最小总费用。

#### 输入与输出

输入一行非负费用数组 cost，至多 60 项，每项不超过 10⁷。可从下标 0 或 1 免费出发，每次离开某级付该级费用并上 1 或 2 级。输出到达楼顶的最小费用。

#### 数据范围与约定

一行输入 0～60 个整数，每级费用在 0～10⁷ 之间。空数组写 []。不足两级时可以直接从楼顶出发，费用为 0。

#### 示例 1

输入

~~~text
10 15 20
~~~

输出

~~~text
15
~~~

费用为 [10, 15, 20] 时，从第 1 级直接跨两级到楼顶只花 15。从第 0 级出发要先付 10，再付至少 15，花费更高。

### 152 下一个更大元素

**第 593 名 · 3 次**　·　[力扣练习 496](https://leetcode.cn/problems/next-greater-element-i/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 下一个更大元素](https://programmercarl.com/algo/monotonic-stack/0496-next-greater-element-i.html)

榜单题名为「下一个更大元素 I」（496）。

给定查询数组和原数组。对于每个查询值，找到它在原数组中的位置，再向右找第一个严格大于它的元素。按查询顺序返回找到的元素值，若右侧没有更大的数，该项记为 -1。

#### 输入与输出

第一行是查询数组 nums1，第二行是原数组 nums2。两行各自无重复，nums1 是 nums2 的子集。对每个查询值，输出它在原数组右侧第一个严格更大的数，没有就填 −1。

#### 数据范围与约定

首行是查询数组，第二行是原数组。每行至多 128 个互不相同的 32 位整数，查询数组中的每个值都须在原数组中出现。查询为空时写 []，返回 []。

#### 示例 1

输入

~~~text
4 1 2
1 3 4 2
~~~

输出

~~~text
[-1, 3, -1]
~~~

在 [1, 3, 4, 2] 中，4 右边只有更小的 2，1 右边第一个更大的数是 3，2 已在末尾。按 4、1、2 的查询顺序得到 [-1, 3, -1]。

### 153 并查集

**第 1100 名 · 1 次**　·　[力扣练习 547](https://leetcode.cn/problems/number-of-provinces/)　·　[返回索引](#题目索引)

[代码随想录 · 专题 · 并查集](https://programmercarl.com/algo/graph/union-find-basics.html)

榜单题名为「无向图中连通分量的数目」（323）。

给定 n 个起初互不相连的顶点和一组依次加入的无向边。所有能沿边互相到达的顶点属于同一个连通分量，孤立顶点单独算一个分量。求加入全部边之后图中共有多少个连通分量。

#### 输入与输出

第一行点数 n（1～16），第二行无向边 u v，分号分隔，至多 48 条，无边写 []。按顺序合并，输出最终连通分量数。关联题「省份数量」使用邻接矩阵输入。

#### 数据范围与约定

首行输入顶点数 n，1 ≤ n ≤ 16，编号为 0～n-1。第二行给出至多 48 条边，每条写 u v，用分号分隔。允许自环和重复边。无边写 []，此时返回 n。

#### 示例 1

输入

~~~text
6
0 1;2 3;1 2;0 3;4 5
~~~

输出

~~~text
2
~~~

边 0–1、2–3 和 1–2 已将 0、1、2、3 连在一起，边 0–3 仍在这组内部。4 和 5 相连且与前四点不通，所以共有 2 个分量。

### 154 定长滑动窗口 · 子数组最大平均数

**第 1136 名 · 1 次**　·　[力扣练习 643](https://leetcode.cn/problems/maximum-average-subarray-i/)　·　[返回索引](#题目索引)

榜单题名为「子数组最大平均数 I」（643）。

给定一个整数数组和正整数 k，从中取恰好 k 个连续元素。求所有这样的片段中最大的算术平均数。平均数等于片段内各数之和除以 k，保留小数部分。

#### 输入与输出

第一行输入整数数组，第二行输入窗口长度 k，满足 1 ≤ k ≤ n。输出长度恰好为 k 的子数组的最大平均数。

#### 数据范围与约定

首行给出 1～128 个 32 位整数，允许负数。第二行给出整数 k，满足 1 ≤ k ≤ 数组长度。k 等于数组长度时只能选整个数组。

#### 示例 1

输入

~~~text
1 12 -5 -6 50 3
4
~~~

输出

~~~text
12.75
~~~

长度为 4 的三个片段的和依次为 2、51、42。其中 [12, -5, -6, 50] 的平均数最大，等于 51÷4 = 12.75。

### 155 树状数组 · 单点赋值与区间和

**第 1151 名 · 1 次**　·　[力扣练习 307](https://leetcode.cn/problems/range-sum-query-mutable/)　·　[返回索引](#题目索引)

榜单题名为「区域和检索 - 数组可修改」（307）。

给定一个整数数组，按顺序响应赋值和求和两种操作。1 i x 将下标 i 处的值替换为 x，0 l r 查询当前数组中从下标 l 到 r 的元素之和，含两端。按查询发生的顺序返回所有求和结果。

#### 输入与输出

第一行输入 1 至 32 个整数，第二行用分号分隔至多 30 个操作。0 l r 查询零基闭区间 [l,r] 的和，1 i x 把下标 i 赋为 x。输出所有查询值，演示使用 long。

#### 数据范围与约定

首行输入 n 个 32 位整数，1 ≤ n ≤ 32。第二行最多 30 条操作，用分号分隔，0 ≤ i < n，0 ≤ l ≤ r < n，x 是 32 位整数。无操作写 []，没有查询时返回 []。

#### 示例 1

输入

~~~text
1 3 5 7 9 11
0 1 4;1 2 10;0 1 4;0 0 5
~~~

输出

~~~text
[24, 29, 41]
~~~

下标 1～4 的初值之和为 3+5+7+9 = 24。把下标 2 从 5 改成 10 后，同一区间的和变为 29，全数组的和为 41，所以返回 [24, 29, 41]。

### 156 线段树 · 单点赋值与区间和

**第 1151 名 · 1 次**　·　[力扣练习 307](https://leetcode.cn/problems/range-sum-query-mutable/)　·　[返回索引](#题目索引)

榜单题名为「区域和检索 - 数组可修改」（307）。

给定一个整数数组和一串操作，依次处理单点赋值与区间求和。1 i x 将下标 i 的元素改成 x，0 l r 求当前下标 l 到 r 之间所有元素的和，包含两个端点。每次求和都应反映此前的赋值，按出现顺序返回所有查询结果。

#### 输入与输出

第一行输入 1 至 16 个整数，第二行用分号分隔至多 30 个操作。0 l r 查询零基闭区间 [l,r] 的和，1 i x 将该下标赋值为 x。树内统一使用左闭右开，输出所有查询结果。

#### 数据范围与约定

首行输入 n 个 32 位整数，1 ≤ n ≤ 16。第二行输入至多 30 条操作，用分号分隔，无操作写 []。下标满足 0 ≤ i < n 和 0 ≤ l ≤ r < n，赋入值 x 为 32 位整数。没有查询时返回 []。

#### 示例 1

输入

~~~text
1 3 5 7 9 11
0 1 4;1 2 10;0 1 4;0 0 5
~~~

输出

~~~text
[24, 29, 41]
~~~

首次查询 [1, 4] 的和为 3+5+7+9 = 24。把下标 2 处的 5 换成 10 后，区间和增加到 29。查询 [0, 5] 还要加上两端的 1 和 11，因此结果为 [24, 29, 41]。

## 关联练习

### 157 顺序查找

**关联「二分查找」 · 153 次**　·　[力扣练习 704](https://leetcode.cn/problems/binary-search/)　·　[返回索引](#题目索引)

给定一个整数数组和目标值 target，找出第一个等于 target 的元素，返回它在原数组中的下标。若目标出现多次，返回最小下标。若完全没有出现，返回 -1。

#### 输入与输出

第一行整数数组，第二行目标 target。返回第一次命中的下标，未出现返回 −1。数组可无序；对比二分查找时请提供非递减数组。

#### 数据范围与约定

第一行输入至多 128 个整数，无需排序。第二行输入目标值。数组元素与目标均为 32 位整数，下标从 0 开始。空数组 [] 返回 -1。

#### 示例 1

输入

~~~text
1 2 2 2 4 6 8
2
~~~

输出

~~~text
1
~~~

目标 2 出现在下标 1、2、3。下标 0 的值为 1，所以最早命中的是下标 1。

### 158 upperBound · 右边界

**关联「在排序数组中查找元素的第一个和最后一个位置」 · 104 次**　·　[力扣练习 34](https://leetcode.cn/problems/find-first-and-last-position-of-element-in-sorted-array/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 区间右边界与最后位置](https://programmercarl.com/algo/other/0034-find-first-and-last-position-of-element-in-sorted-array.html)

给定按非递减顺序排列的整数数组和一个目标值，返回第一个严格大于目标值的元素下标。若没有这样的元素，返回数组长度。这个位置也就是把目标值插到所有相等元素之后时应使用的位置。

#### 输入与输出

第一行非递减整数数组，第二行目标值 target。下标从 0 开始，返回首个大于 target 的位置，不存在返回数组长度。

#### 数据范围与约定

首行输入 0～128 个已排好序的 32 位整数，可有重复值。第二行输入 32 位整数目标值。下标从 0 开始，空数组 [] 返回 0。

#### 示例 1

输入

~~~text
1 2 2 2 4 6 8
2
~~~

输出

~~~text
4
~~~

目标为 2。下标 1、2、3 的值都与它相等，下标 4 的值是 4，首次严格大于 2，所以返回下标 4。

### 159 普通栈操作

**关联「用队列实现栈」 · 36 次**　·　[力扣练习 225](https://leetcode.cn/problems/implement-stack-using-queues/)　·　[返回索引](#题目索引)

[代码随想录 · 专题 · 栈与队列](https://programmercarl.com/algo/stack-queue/stack-and-queue-basics.html)

给定一个后进先出的栈和一系列命令。push x 把 x 压到栈顶，top 读取并保留栈顶元素，pop 移除栈顶元素。执行完全部命令后，按从栈底到栈顶的顺序返回剩余元素。

#### 输入与输出

首行为初始栈，按照栈底到栈顶排列。后续每行一条指令，push x 压入整数，top 查看栈顶，pop 弹出。最终输出从底到顶的内容。空栈写 -，最多 60 条指令、64 个在栈元素。

#### 数据范围与约定

首行按栈底到栈顶输入 32 位整数，空栈写 -。随后每行一条命令，至多 60 条。栈内同时最多 64 项，空栈不能执行 top 或 pop。

#### 示例 1

输入

~~~text
2 5
push 8
top
pop
push 1
~~~

输出

~~~text
[2, 5, 1]
~~~

从栈底到栈顶原为 2、5，压入 8 后 top 读到 8。pop 将它移除，再压入 1 后从底到顶为 [2, 5, 1]。

### 160 普通队列操作

**关联「设计循环队列」 · 18 次**　·　[力扣练习 622](https://leetcode.cn/problems/design-circular-queue/)　·　[返回索引](#题目索引)

[代码随想录 · 专题 · 栈与队列](https://programmercarl.com/algo/stack-queue/stack-and-queue-basics.html)

给定一个先进先出的队列和一组命令。offer x 把 x 加到队尾，peek 读取队首但保留它，poll 移除队首。按命令顺序完成操作，返回最终从队首到队尾的所有元素。

#### 输入与输出

第一行按队首到队尾列出整数，空队列写 -。接着每行一条操作，offer x 入队，peek 看队首，poll 出队。输出最终队列。最多 60 条操作，同时在队不超过 64 项。

#### 数据范围与约定

首行按队首到队尾的顺序给出 32 位整数，空队列写 -。随后每行一条命令，至多 60 条。队列中最多同时保留 64 项，空队列不能执行 peek 或 poll。

#### 示例 1

输入

~~~text
7 3
offer 5
peek
poll
offer 4
~~~

输出

~~~text
[3, 5, 4]
~~~

在 [7, 3] 的队尾加入 5 后，peek 读到 7，poll 随后移除 7。把 4 加到队尾，最终队列为 [3, 5, 4]。

### 161 哈希表与冲突链

**关联「设计哈希映射」 · 15 次**　·　[力扣练习 706](https://leetcode.cn/problems/design-hashmap/)　·　[返回索引](#题目索引)

[代码随想录 · 专题 · 哈希冲突与拉链法](https://programmercarl.com/algo/hash-table/hash-table-basics.html#%E6%8B%89%E9%93%BE%E6%B3%95)

给定若干初始键值对，按顺序维护一张哈希表。put k v 将键 k 对应的值设为 v，get k 读取其当前值，remove k 删除该键。变量区展示查询值或删除前的值，键不存在时显示“未找到”。最终按键从小到大返回所有仍在表中的 [键, 值]。

#### 输入与输出

第一行写若干对整数，按「键 值 键 值」排列。空表写 - 或 []，初始至多 64 对。后续每行一条命令，共至多 60 条。put k v 插入或更新，get k 查找，remove k 删除。
每个键和值都允许使用带符号的 32 位整数。重复键以最后一次写入为准，表内同时最多有 64 个不同键。输出最终的 [[键, 值], …]，按键升序排列。查询值和删除前的值见变量区，未命中显示「未找到」。

#### 数据范围与约定

首行交替输入键和值，最多 64 对，空表写 - 或 []。随后每行一条命令，至多 60 条。键和值均为 32 位整数，重复写入以最后一次为准。表内最多 64 个不同键，删除缺失键不改变表。

#### 示例 1

输入

~~~text
1 10 6 60 11 110
put 6 61
get 6
remove 6
get 11
put -4 7
get 6
~~~

输出

~~~text
[[-4, 7], [1, 10], [11, 110]]
~~~

键 6 的值由 60 改为 61，第一次查询读到 61，删除后再查就找不到了。键 11 仍对应 110。加入键 -4 后，按键排序得到 [[-4, 7], [1, 10], [11, 110]]。

### 162 冒泡排序

**关联「排序数组」 · 14 次**　·　[力扣练习 912](https://leetcode.cn/problems/sort-an-array/)　·　[返回索引](#题目索引)

给定一组整数，使用冒泡排序将它们排成非递减顺序并返回结果。每个输入元素都要保留，值相等的元素应保持原来的相对顺序。

#### 输入与输出

一行整数数组，输出从小到大的排列。支持重复值、负数和空数组。

#### 数据范围与约定

一行输入 0～80 个 32 位整数，可重复、可为负。空数组写 []，空数组和单元素数组原样返回。

#### 示例 1

输入

~~~text
7 2 5 1 8 3 5
~~~

输出

~~~text
[1, 2, 3, 5, 5, 7, 8]
~~~

输入中 1 最小，8 最大，两个 5 排好后都应在 3 和 7 之间。七个数的排列为 [1, 2, 3, 5, 5, 7, 8]。

### 163 大根堆与小根堆

**关联「排序数组」 · 14 次**　·　[力扣练习 912](https://leetcode.cn/problems/sort-an-array/)　·　[返回索引](#题目索引)

给定一组整数和堆的类型。min 模式下堆顶为当前最小值，max 模式下为当前最大值。依次加入初始元素后执行命令。build 保留当前堆，push x 插入 x，top 读取堆顶，pop 读取并移除堆顶，drain 依次取走所有堆顶直至清空。按顺序返回读出的值，未给命令时默认执行一次 drain。

#### 输入与输出

首行是整数数组，空堆写 []。第二行填 min 或 max。只有两行时，先依次插入，再依次删除并输出全部堆顶。
从第三行起可每行发一条操作。build 保留当前堆，push x 插入，top 查看堆顶，pop 取走堆顶，drain 依次取走所有剩余元素。
给出操作时只输出 top、pop、drain 实际读出的值，顺序与操作一致。只有 build 或 push 时输出 []，堆保留在画面中。至多 60 条操作，同时在堆中的元素不超过 128 个。

#### 数据范围与约定

首行输入至多 128 个 32 位整数，空堆写 []。第二行写 min 或 max。随后每行一条命令，最多 60 条。堆内同时最多 128 项，空堆不能执行 top 或 pop。没有读出值时返回 []。

#### 示例 1

输入

~~~text
5 2 8 1 7 3
min
~~~

输出

~~~text
[1, 2, 3, 5, 7, 8]
~~~

这组数选用 min 模式且没有额外命令。先取出最小的 1，随后依次取出剩余元素中的最小值 2、3、5、7、8，得到 [1, 2, 3, 5, 7, 8]。

### 164 插入排序

**关联「排序数组」 · 14 次**　·　[力扣练习 912](https://leetcode.cn/problems/sort-an-array/)　·　[返回索引](#题目索引)

给定一个整数数组，使用插入排序将所有元素从小到大排好并返回。相同数值的元素不能遗漏，它们在结果中的相对顺序与输入一致。

#### 输入与输出

一行整数数组，输出从小到大的排列。支持重复值、负数和空数组。

#### 数据范围与约定

一行输入 0～80 个 32 位整数，可以有负数和重复项。空数组写 []。数组为空或仅有一项时保持原样。

#### 示例 1

输入

~~~text
7 2 5 1 8 3 5
~~~

输出

~~~text
[1, 2, 3, 5, 5, 7, 8]
~~~

七个数中 1 最小、8 最大，两个 5 分别来自原数组的第 3 和第 7 个位置，排序后依次位于第 4 和第 5 个位置，结果为 [1, 2, 3, 5, 5, 7, 8]。

### 165 选择排序

**关联「排序数组」 · 14 次**　·　[力扣练习 912](https://leetcode.cn/problems/sort-an-array/)　·　[返回索引](#题目索引)

给定一个整数数组，使用选择排序将它排成从小到大的顺序，返回排好序的数组。允许相邻元素相等，每种数值在结果中的出现次数要与输入相同。

#### 输入与输出

一行整数数组，输出从小到大的排列。支持重复值、负数和空数组。

#### 数据范围与约定

一行输入至多 80 个 32 位整数，可以包含负数。空数组写 []。只有一个元素或没有元素时保持原样。

#### 示例 1

输入

~~~text
7 2 5 1 8 3 5
~~~

输出

~~~text
[1, 2, 3, 5, 5, 7, 8]
~~~

原数组有七项，最小的三个数依次为 1、2、3，最大的两个数是 7 和 8。两个 5 都应排在中间，得到 [1, 2, 3, 5, 5, 7, 8]。

### 166 递归求阶乘

**关联「阶乘后的零」 · 13 次**　·　[力扣练习 172](https://leetcode.cn/problems/factorial-trailing-zeroes/)　·　[返回索引](#题目索引)

给定一个非负整数 n，求它的阶乘 n!，即从 1 到 n 的所有正整数的乘积。约定 0! 等于 1。返回完整的十进制整数。

#### 输入与输出

输入一个整数 n（0～20），输出 n! 的十进制值。关联的「阶乘后的零」进一步讨论怎样避免直接求出大阶乘。

#### 数据范围与约定

输入一行整数，0 ≤ n ≤ 20。结果在有符号 64 位整数范围内。

#### 示例 1

输入

~~~text
5
~~~

输出

~~~text
120
~~~

n 为 5 时，要相乘的正整数是 1、2、3、4、5，乘积为 1×2×3×4×5 = 120。

### 167 lowerBound · 左边界

**关联「搜索插入位置」 · 8 次**　·　[力扣练习 35](https://leetcode.cn/problems/search-insert-position/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 搜索插入位置](https://programmercarl.com/algo/other/0035-search-insert-position.html)

给定按非递减顺序排列的整数数组和一个目标值，返回第一个大于或等于目标值的元素下标。如果所有元素都小于目标值，返回数组长度。这个位置也是把目标插到所有相等元素之前时应使用的位置。

#### 输入与输出

第一行非递减整数数组，第二行目标值 target。下标从 0 开始，返回首个大于等于 target 的位置，不存在返回数组长度。

#### 数据范围与约定

首行输入 0～128 个已排好序的 32 位整数，允许重复。第二行输入 32 位整数目标值。下标从 0 开始，空数组 [] 返回 0。

#### 示例 1

输入

~~~text
1 2 2 2 4 6 8
2
~~~

输出

~~~text
1
~~~

目标为 2，下标 0 处的 1 小于它，下标 1 处的 2 已满足大于或等于 2。尽管之后还有两个 2，所求左边界仍为 1。

### 168 差分数组

**关联「航班预订统计」 · 7 次**　·　[力扣练习 1109](https://leetcode.cn/problems/corporate-flight-bookings/)　·　[返回索引](#题目索引)

给定一个整数数组和若干次区间修改。每次修改由 l、r、delta 三个整数指定，要求把下标满足 l ≤ i < r 的元素都增加 delta。多个区间可以重叠，所有改动都要累加。返回修改完成后的数组。

#### 输入与输出

第一行是初始数组，第二行是若干组 l r delta，用分号隔开。每组对 [l,r) 加上 delta，返回全部修改后的数组。无操作填 []。

#### 数据范围与约定

首行给出长度 n 不超过 128 的数组。第二行最多 128 组 l r delta，用分号分隔，满足 0 ≤ l ≤ r ≤ n。初值和增量均为 32 位整数。空数组或无操作写 []，l = r 时不改动元素。

#### 示例 1

输入

~~~text
1 2 3 4 5
1 4 3;2 5 -1
~~~

输出

~~~text
[1, 5, 5, 6, 4]
~~~

在 [1, 2, 3, 4, 5] 的下标 1～3 各加 3，得到 [1, 5, 6, 7, 5]。再把下标 2～4 各减 1，得到 [1, 5, 5, 6, 4]。

### 169 数组插入与删除

**关联「移除元素」 · 5 次**　·　[力扣练习 27](https://leetcode.cn/problems/remove-element/)　·　[返回索引](#题目索引)

[代码随想录 · 专题 · 数组的插入与删除](https://programmercarl.com/algo/array/array-basics.html)

给定一个整数数组，依次执行编辑命令。head x 和 tail x 分别在头尾加入 x，insert i x 把 x 插到下标 i，remove i 删除该位置的元素，reverse 将数组反转。find x 记录 x 首次出现的下标，未找到记为 -1。只返回所有操作结束后的有效元素，查找结果在变量区查看。

#### 输入与输出

首行为初始整数，空数组写 -。后续每行一个命令，head x 头插，tail x 尾插，insert i x 在下标 i 插入，remove i 删除，find x 查首次出现，reverse 反转。最多 60 条指令，长度上限 64。查找结果在变量区，最终输出有效区间的内容。

#### 数据范围与约定

首行给出初始数组，空数组写 -。随后每行一条命令，最多 60 条。数组始终最多 64 项，元素为 32 位整数。设当前长度为 n，插入下标为 0～n，删除下标为 0～n-1。

#### 示例 1

输入

~~~text
10 20 30
insert 1 42
find 42
remove 2
reverse
~~~

输出

~~~text
[30, 42, 10]
~~~

在 10 与 20 之间插入 42 后，查找 42 得到下标 1。删除下标 2 的 20，剩下 [10, 42, 30]，反转后得到 [30, 42, 10]。

### 170 前缀和

**关联「区域和检索 - 数组不可变」 · 5 次**　·　[力扣练习 303](https://leetcode.cn/problems/range-sum-query-immutable/)　·　[返回索引](#题目索引)

[代码随想录 · 专题 · 前缀和与区间求和](https://programmercarl.com/algo/array/kamacoder-0058-range-sum.html)

给定一个整数数组和区间的两个端点 left、right，求下标从 left 开始、到 right 之前为止的所有元素之和。下标从 0 开始，左端点包含在内，右端点不包含在内。

#### 输入与输出

第一行整数数组，第二行给出 left right，求左闭右开区间 [left, right) 的和。支持负数与空区间。

#### 数据范围与约定

首行输入 n 个 32 位整数，0 ≤ n ≤ 128。第二行输入两个整数，满足 0 ≤ left ≤ right ≤ n。两端相等时返回 0。空数组写 []，此时两个端点都须为 0。

#### 示例 1

输入

~~~text
2 -1 3 5 -4
1 4
~~~

输出

~~~text
7
~~~

在 [2, -1, 3, 5, -4] 中，区间 [1, 4) 包含下标 1、2、3，元素和为 -1+3+5 = 7。下标 4 的 -4 不参与求和。

### 171 Dijkstra 最短路径

**关联「网络延迟时间」 · 4 次**　·　[力扣练习 743](https://leetcode.cn/problems/network-delay-time/)　·　[返回索引](#题目索引)

[代码随想录 · 专题 · Dijkstra 堆优化](https://programmercarl.com/algo/graph/kamacoder-0047-meeting-dijkstra-heap.html)

给定一张边权非负的有向图和一个起点。每条路径的长度等于沿途边权之和。按顶点编号返回从起点到各个顶点的最短距离，起点自身距离为 0，不可达的顶点记为 -1。

#### 输入与输出

三行，依次为点数 n（1～16）、起点（0～n−1）、有向边 u v w（分号隔开，至多 48 条，非负 int 边权，无边填 []）。输出到各点的最短距离，−1 表示不可达。关联题 743 还需取最大延迟并转换编号。

#### 数据范围与约定

三行依次输入顶点数 n、起点和边表。1 ≤ n ≤ 16，编号为 0～n-1。最多 48 条边，以分号分隔，u v w 表示从 u 到 v、权重为非负 32 位整数 w 的边。允许重边和自环，无边写 []。

#### 示例 1

输入

~~~text
5
0
0 1 5;0 2 1;2 1 2;2 3 6;1 3 1;3 4 2;1 4 8
~~~

输出

~~~text
[0, 3, 1, 4, 6]
~~~

从 0 到 2 只需 1，经 2 到 1 共需 3，比直接到 1 的 5 更短。沿 1→3→4 继续走，到 3 和 4 的最短距离分别为 4 和 6，结果为 [0, 3, 1, 4, 6]。

### 172 二叉搜索树 · 插入、查找与删除

**关联「二叉搜索树中的搜索」 · 4 次**　·　[力扣练习 700](https://leetcode.cn/problems/search-in-a-binary-search-tree/)　·　[返回索引](#题目索引)

[代码随想录 · 专题 · 二叉搜索树](https://programmercarl.com/algo/binary-tree/binary-tree-basics.html#%E4%BA%8C%E5%8F%89%E6%90%9C%E7%B4%A2%E6%A0%91)

给一棵初始为空的二叉搜索树，按顺序执行插入、查询和删除。每个节点的左子树所有键都小于该节点的键，右子树所有键都大于它。返回两个列表，第一个按查询顺序记录键是否存在，第二个按从小到大的顺序列出最终保留的键。

#### 输入与输出

每行示例是一组指令，用分号分隔至多 36 次操作。1 k 插入，0 k 查询，-1 k 删除，重复键只保留一次。输出 [各次查询的 1 或 0, 最终中序键表]。

#### 数据范围与约定

一行最多 36 条命令，以分号分隔，无操作写 []。1 k 插入，0 k 查询，-1 k 删除，k 为 32 位整数。同一键只保留一份，删除不存在的键无影响。查到记 1，查不到记 0。

#### 示例 1

输入

~~~text
1 8;1 3;1 10;1 6;0 3;-1 8;0 8
~~~

输出

~~~text
[[1, 0], [3, 6, 10]]
~~~

依次插入 8、3、10、6 后，查询 3 命中。删除 8 后再查 8 未命中，所以查询列表为 [1, 0]，最终键表为 [3, 6, 10]。

### 173 0-1 背包

**关联「一和零」 · 3 次**　·　[力扣练习 474](https://leetcode.cn/problems/ones-and-zeroes/)　·　[返回索引](#题目索引)

[代码随想录 · 专题 · 0-1 背包](https://programmercarl.com/algo/dynamic-programming/zero-one-knapsack-basics-part-1.html)

给定若干件物品的重量、价值和背包的载重上限。每件物品只能整件取走，最多取一次。即使重量或价值相同，不同下标仍代表不同物品。求总重量不超过上限时能获得的最大总价值，允许背包留空。

#### 输入与输出

三行依次输入物品重量数组、价值数组、容量（0～24）。两数组等长，最多 10 项，重量为正、价值非负，单项不超过 10⁷。每件最多用一次，输出不超重的最大价值。关联题 474 增加了第二种容量限制。

#### 数据范围与约定

三行依次输入重量数组、价值数组和容量，均为整数。两数组等长，最多 10 项，重量为 1～10⁷，价值为 0～10⁷，容量为 0～24。无物品时前两行都写 []，结果为 0。

#### 示例 1

输入

~~~text
1 3 4
15 20 30
4
~~~

输出

~~~text
35
~~~

容量为 4 时，可选重量为 1 和 3 的两件物品，总价值为 15+20 = 35。单选重量为 4 的物品只能得到 30，所以最大价值为 35。

### 174 完全背包

**关联「组合总和 Ⅳ」 · 3 次**　·　[力扣练习 377](https://leetcode.cn/problems/combination-sum-iv/)　·　[返回索引](#题目索引)

[代码随想录 · 专题 · 完全背包的一维数组写法](https://programmercarl.com/algo/other/complete-knapsack-one-dimensional.html)

给定若干种物品的单件重量、单件价值和背包容量。每种物品供应不限，可以取任意多件，也可不取。每件都要完整放入，所有物品的总重量不能超过容量。求可获得的最大总价值，无需恰好装满。

#### 输入与输出

三行依次是物品重量数组、价值数组、容量（0～24）。每种物品可用任意多次，输出不超过容量的最大价值。两数组等长，至多 10 项，重量为正、价值非负，单项不超过 10⁷。关联题 377 改问按顺序计数。

#### 数据范围与约定

三行依次输入重量数组、价值数组和容量，均为整数。两数组等长，最多 10 项，重量为 1～10⁷，价值为 0～10⁷，容量为 0～24。无物品时前两行写 []，结果为 0。

#### 示例 1

输入

~~~text
1 3 4
15 20 30
4
~~~

输出

~~~text
60
~~~

容量为 4 时，取 4 件重量为 1、价值为 15 的物品共得 60。改取一件重量为 3 的物品最多得 35，单取重量为 4 的物品只能得 30，因此答案为 60。

### 175 二维前缀和

**关联「二维区域和检索 - 矩阵不可变」 · 3 次**　·　[力扣练习 304](https://leetcode.cn/problems/range-sum-query-2d-immutable/)　·　[返回索引](#题目索引)

给定一个整数矩阵和矩形区域的四个边界 r1、c1、r2、c2。求行下标满足 r1 ≤ i < r2 且列下标满足 c1 ≤ j < c2 的所有元素之和。行列都从 0 开始编号。

#### 输入与输出

第一行整型矩阵，每行用分号隔开。第二行 r1 c1 r2 c2，查询行 [r1,r2)、列 [c1,c2) 的矩形和。最大 16 × 16。

#### 数据范围与约定

首行输入最多 16 行、16 列的 32 位整数矩阵，各行等长，数字之间用空格，行之间用分号。第二行输入四个整数，满足 0 ≤ r1 ≤ r2 ≤ 行数，0 ≤ c1 ≤ c2 ≤ 列数。空矩阵写 []。区域宽或高为 0 时返回 0。

#### 示例 1

输入

~~~text
1 2 3;4 5 6;7 8 9
1 1 3 3
~~~

输出

~~~text
28
~~~

行范围为 [1, 3)，列范围也是 [1, 3)，选中矩阵右下角的四个数 5、6、8、9，它们的和为 28。

### 176 Bellman-Ford 最短路径

**关联「K 站中转内最便宜的航班」 · 2 次**　·　[力扣练习 787](https://leetcode.cn/problems/cheapest-flights-within-k-stops/)　·　[返回索引](#题目索引)

[代码随想录 · 专题 · Bellman-Ford 最短路径](https://programmercarl.com/algo/graph/kamacoder-0094-city-goods-transportation-i.html)

给定一张有向带权图和一个起点，路径长度等于沿途边权之和。按顶点编号返回起点到各点的最短距离，不可达的点记为 ∞。若从起点能到达某个边权之和为负的环，只返回“可达负环”。

#### 输入与输出

依次输入三行，点数 n（1～16）、起点（0～n−1）、有向边 u v w（分号分隔，至多 48 条，无边写 []）。权值可为负。输出各点最短距离，不可达显示 ∞，有可达负环则报告「可达负环」。关联题 787 另有中转次数限制。

#### 数据范围与约定

三行依次输入顶点数 n、起点和边表。1 ≤ n ≤ 16，顶点编号为 0～n-1。最多 48 条边，用分号分隔，u v w 表示从 u 到 v、权重为 32 位整数 w 的边。无边写 []，允许负权和自环。

#### 示例 1

输入

~~~text
5
0
2 3 1;1 2 -2;0 1 5;0 2 8;1 3 4
~~~

输出

~~~text
[0, 5, 3, 4, ∞]
~~~

从 0 到 1 的费用为 5，再沿权重为 -2 的边到 2 只需 3，比直达的 8 更小。经 2 到 3 共需 4，点 4 不可达，结果为 [0, 5, 3, 4, ∞]。

### 177 Floyd 全源最短路径

**关联「阈值距离内邻居最少的城市」 · 2 次**　·　[力扣练习 1334](https://leetcode.cn/problems/find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance/)　·　[返回索引](#题目索引)

[代码随想录 · 专题 · Floyd 最短路径](https://programmercarl.com/algo/graph/kamacoder-0097-xiaoming-visits-park.html)

给定一张有向带权图，求任意两个顶点之间的最短距离。路径长度为沿途边权之和。返回距离矩阵，第 i 行第 j 列表示从 i 到 j 的距离，无法到达记为 ∞。若图中任意位置存在总权重为负的环，只返回“存在负环”。

#### 输入与输出

第一行点数 n（1～8），第二行有向边 u v w（分号分隔，至多 32 条，无边写 []）。点号从 0 开始。输出全源最短距离矩阵，∞ 表示不可达。若存在负环则报告「存在负环」。关联题 1334 是无向带阈值变体。

#### 数据范围与约定

首行输入顶点数 n，1 ≤ n ≤ 8，编号为 0～n-1。第二行输入至多 32 条边，用分号分隔，u v w 表示从 u 到 v、权重为 32 位整数 w 的边。允许负边、重边和自环。无边写 []，每个点到自己允许走长度为 0 的空路径。

#### 示例 1

输入

~~~text
4
0 1 3;0 2 9;1 2 2;2 3 1;1 3 7
~~~

输出

~~~text
[[0, 3, 5, 6], [∞, 0, 2, 3], [∞, ∞, 0, 1], [∞, ∞, ∞, 0]]
~~~

0→1→2 的长度为 5，短于直达的 9。再到 3 共需 6，1 经 2 到 3 只需 3。因此首行为 [0, 3, 5, 6]，次行为 [∞, 0, 2, 3]。所有边都指向更大的编号，所以对角线下方全是 ∞。

### 178 单链表操作

**关联「设计链表」 · 2 次**　·　[力扣练习 707](https://leetcode.cn/problems/design-linked-list/)　·　[返回索引](#题目索引)

[代码随想录 · 专题 · 单链表的操作](https://programmercarl.com/algo/linked-list/linked-list-basics.html#%E9%93%BE%E8%A1%A8%E7%9A%84%E6%93%8D%E4%BD%9C)

给定一条单链表，按顺序执行命令。head x、tail x 分别在头尾添加值为 x 的节点，insert i x 将新节点插到下标 i，remove i 删除该位置的节点，reverse 使节点次序颠倒。find x 在变量区记录从头开始首次找到 x 的下标，未命中记为 -1。返回最终从头到尾的节点值。

#### 输入与输出

首行写初始整数，空表用 - 或 []。接着每行一条操作，最多 60 条。head x 头插，tail x 尾插，insert i x 在位置 i 插入，remove i 删除，find x 找首个匹配，reverse 反转。下标从 0 起，插入允许 i 等于长度。任意时刻最多 64 项。查找位置显示在变量区，最终输出表内的值。

#### 数据范围与约定

首行输入 32 位整数，空表写 - 或 []。随后每行一条命令，最多 60 条。链表最多 64 项，当前长度为 n 时可插入的位置为 0～n，可删除的位置为 0～n-1。

#### 示例 1

输入

~~~text
3 8 5
insert 1 6
find 8
remove 2
reverse
~~~

输出

~~~text
[5, 6, 3]
~~~

将 6 插入 3 和 8 之间后，链表为 3→6→8→5，查到 8 位于下标 2。移除这个节点后反转链表，依次读到 [5, 6, 3]。

### 179 双向链表操作

**关联「设计链表」 · 2 次**　·　[力扣练习 707](https://leetcode.cn/problems/design-linked-list/)　·　[返回索引](#题目索引)

[代码随想录 · 专题 · 双向链表](https://programmercarl.com/algo/linked-list/linked-list-basics.html#%E5%8F%8C%E9%93%BE%E8%A1%A8)

给定一条双向链表，按顺序执行编辑命令，并保持相邻节点前后关系一致。head x、tail x 分别在头尾添加 x，insert i x 在位置 i 插入 x，remove i 删除该位置的节点，reverse 反转整条链表。find x 在变量区记录首次匹配的下标，未找到记为 -1。最后从头到尾输出节点值。

#### 输入与输出

首行写初始整数，空表用 - 或 []。接着每行一条操作，最多 60 条。head x 头插，tail x 尾插，insert i x 在位置 i 插入，remove i 删除，find x 找首个匹配，reverse 反转。下标从 0 起，插入允许 i 等于长度。任意时刻最多 64 项。查找位置显示在变量区，最终输出表内的值。

#### 数据范围与约定

首行输入 32 位整数，空表写 - 或 []。随后每行一条命令，至多 60 条。链表最多保留 64 项。设当前有 n 项，插入位置为 0～n，删除位置为 0～n-1。

#### 示例 1

输入

~~~text
3 8 5
insert 1 6
find 8
remove 2
reverse
~~~

输出

~~~text
[5, 6, 3]
~~~

在 [3, 8, 5] 的下标 1 插入 6，此时 8 位于下标 2。删掉该节点后剩 [3, 6, 5]，反转后得到 [5, 6, 3]。

### 180 循环单链表操作

**关联「设计链表」 · 2 次**　·　[力扣练习 707](https://leetcode.cn/problems/design-linked-list/)　·　[返回索引](#题目索引)

[代码随想录 · 专题 · 循环链表](https://programmercarl.com/algo/linked-list/linked-list-basics.html#%E5%BE%AA%E7%8E%AF%E9%93%BE%E8%A1%A8)

给定一条带虚拟头节点的循环单链表，末节点指回虚拟头节点。head x、tail x 分别在首尾添加 x，insert i x 在下标 i 插入 x，remove i 删除该位置的节点，reverse 反转数据节点顺序。find x 在变量区记录首次命中的下标，未找到记为 -1。最终从首个数据节点起走一圈，按顺序返回节点值。

#### 输入与输出

首行写初始整数，空表用 - 或 []。接着每行一条操作，最多 60 条。head x 头插，tail x 尾插，insert i x 在位置 i 插入，remove i 删除，find x 找首个匹配，reverse 反转。下标从 0 起，插入允许 i 等于长度。任意时刻最多 64 项。查找位置显示在变量区，最终输出表内的值。

#### 数据范围与约定

首行输入 32 位整数，空表写 - 或 []。随后每行一条命令，最多 60 条。虚拟头节点不计入长度，最多 64 个数据节点。当前长度为 n 时，插入下标为 0～n，删除下标为 0～n-1。

#### 示例 1

输入

~~~text
3 8 5
insert 1 6
find 8
remove 2
reverse
~~~

输出

~~~text
[5, 6, 3]
~~~

在 3 和 8 之间插入 6 后，8 的下标是 2。删去它并反转剩余节点后，从虚拟头节点出发依次经过 5、6、3，再回到虚拟头节点，输出 [5, 6, 3]。

### 181 红黑树基础操作 · 左倾红黑树

**关联「存在重复元素 III」 · 2 次**　·　[力扣练习 220](https://leetcode.cn/problems/contains-duplicate-iii/)　·　[返回索引](#题目索引)

从一棵空的左倾红黑树开始，按顺序插入、查询或删除整数键。每个节点左侧子树的键比它小，右侧子树的键比它大。每次操作后，根和空节点为黑色，红链接只向左且不能连续，从根到任一空节点经过的黑节点数相同。返回查询命中记录和最终升序键表。

#### 输入与输出

每行示例是一组指令，用分号分隔至多 36 次操作。1 k 插入，0 k 查询，-1 k 删除，重复键只保留一次。输出 [各次查询的 1 或 0, 最终中序键表]。节点颜色标记它与父节点间的链接，空节点视作黑色。

#### 数据范围与约定

一行最多 36 条命令，以分号分隔，无操作写 []。1 k 插入，0 k 查询，-1 k 删除，k 为 32 位整数。重复键只保留一份，删除缺失键无影响。查询命中记 1，未命中记 0。

#### 示例 1

输入

~~~text
1 4;1 2;1 6;1 1;1 3;1 5;1 7;0 4;-1 4;0 4;-1 1;-1 6
~~~

输出

~~~text
[[1, 0], [2, 3, 5, 7]]
~~~

插入 1 到 7 的全部键后，第一次能查到 4。删除 4 再查就找不到了，记录为 [1, 0]。随后又删除 1 和 6，最终键表为 [2, 3, 5, 7]。

### 182 AVL 树 · 高度平衡与旋转

**关联「将二叉搜索树变平衡」 · 1 次**　·　[力扣练习 1382](https://leetcode.cn/problems/balance-a-binary-search-tree/)　·　[返回索引](#题目索引)

[代码随想录 · 专题 · 平衡二叉搜索树](https://programmercarl.com/algo/binary-tree/binary-tree-basics.html#%E5%B9%B3%E8%A1%A1%E4%BA%8C%E5%8F%89%E6%90%9C%E7%B4%A2%E6%A0%91)

从空的 AVL 树开始，依次插入、查询或删除整数键。每个节点的左子树只含更小的键，右子树只含更大的键，且左右子树的高度差绝对值至多为 1。每次操作结束都要满足这些条件。返回两个列表，依次记录各次查询的命中标记和最终按升序排列的键。

#### 输入与输出

每行示例是一组指令，用分号分隔至多 36 次操作。1 k 插入，0 k 查询，-1 k 删除，重复键只保留一次。输出 [各次查询的 1 或 0, 最终中序键表]。节点内显示“键 · 高度”。

#### 数据范围与约定

一行最多 36 条命令，用分号分隔。1 k 插入，0 k 查询，-1 k 删除，k 为 32 位整数。忽略重复插入和对缺失键的删除。命中记 1，未命中记 0。无操作写 []。

#### 示例 1

输入

~~~text
1 30;1 10;1 20;1 40;1 50;0 10;-1 30;0 30
~~~

输出

~~~text
[[1, 0], [10, 20, 40, 50]]
~~~

插入 30、10、20、40、50 后能查到 10。删除 30 后再查它得到 0，因此查询记录为 [1, 0]，剩余键为 [10, 20, 40, 50]。

### 183 Kruskal 最小生成树

**关联「连接所有点的最小费用」 · 1 次**　·　[力扣练习 1584](https://leetcode.cn/problems/min-cost-to-connect-all-points/)　·　[返回索引](#题目索引)

[代码随想录 · 专题 · Kruskal 最小生成树](https://programmercarl.com/algo/graph/kamacoder-0053-treasure-kruskal.html)

给定一张无向带权图，从已有边中选取若干条，使所有顶点相互连通且不形成环。这样的边集称为生成树。返回生成树可能达到的最小边权之和。若无法连通全部顶点，返回“图不连通”。

#### 输入与输出

第一行点数 n（1～16），第二行无向边 u v w（点号从 0 开始，允许负权，分号分隔，至多 48 条，无边写 []）。输出最小生成树权值，不连通时提示。关联题 1584 的边权来自曼哈顿距离。

#### 数据范围与约定

首行输入顶点数 n，1 ≤ n ≤ 16，编号为 0～n-1。第二行输入至多 48 条边，用分号分隔，u v w 表示连接 u 和 v、权重为 32 位整数 w 的边。允许负权、重边和自环。无边写 []，单点图返回 0。

#### 示例 1

输入

~~~text
5
0 1 4;0 2 3;1 2 1;1 3 2;2 3 4;3 4 2;2 4 7
~~~

输出

~~~text
8
~~~

选边 1–2、1–3、3–4 和 0–2 即可连通五个顶点且没有环，总权重为 1+2+2+3 = 8。这四条恰好是图中最轻的四条边，因此不存在更低的总权重。

### 184 Prim 最小生成树

**关联「连接所有点的最小费用」 · 1 次**　·　[力扣练习 1584](https://leetcode.cn/problems/min-cost-to-connect-all-points/)　·　[返回索引](#题目索引)

[代码随想录 · 专题 · Prim 最小生成树](https://programmercarl.com/algo/graph/kamacoder-0053-treasure-prim.html)

给定一张无向带权图，要求从中选出一棵覆盖所有顶点的树。所选边必须让任意两点都能相互到达，且不能形成环。求所选边权重之和的最小值。若没有这样的树，返回“图不连通”。

#### 输入与输出

第一行点数 n（1～16），第二行无向边 u v w（点号从 0 开始，允许负权，分号分隔，至多 48 条，无边写 []）。输出连通所有点需要的最小总边权，不连通则提示。关联题 1584 由点坐标计算边权。

#### 数据范围与约定

首行输入顶点数 n，1 ≤ n ≤ 16，顶点从 0 编号。第二行输入至多 48 条边，每条写 u v w，表示 u 和 v 之间有权重为 w 的边，以分号分隔。边权为 32 位整数，允许负权、重边和自环。无边写 []，单顶点的费用为 0。

#### 示例 1

输入

~~~text
5
0 1 4;0 2 3;1 2 1;1 3 2;2 3 4;3 4 2;2 4 7
~~~

输出

~~~text
8
~~~

用边 0–2、2–1、1–3、3–4 可以把五个点连成一条链，总权重为 3+1+2+2 = 8。连通五个点至少需要四条边，而最轻的四条边之和就是 8。

## 未收录的课程

### 185 双端队列操作

**未收录**　·　[力扣练习 641](https://leetcode.cn/problems/design-circular-deque/)　·　[返回索引](#题目索引)

给定一个双端队列，按顺序处理命令。first x、last x 分别把 x 加到左端、右端，popfirst、poplast 分别移除左端、右端的一个元素。front、back 只查看左端、右端的值。返回操作结束后从左至右的所有元素。

#### 输入与输出

首行是从左到右的初始序列，空队列写 -。后面每行一条操作。first x、last x 分别向左、右加入，popfirst、poplast 分别从左、右移除，front、back 查看首尾。输出最终序列。最多 60 条操作、64 个在队元素。

#### 数据范围与约定

首行按从左到右的顺序输入 32 位整数，空队列写 -。随后每行一条命令，至多 60 条。队列中最多有 64 项，空队列不能查看或移除元素。

#### 示例 1

输入

~~~text
2 3
first 1
last 5
front
back
popfirst
poplast
~~~

输出

~~~text
[2, 3]
~~~

在 [2, 3] 左端加入 1、右端加入 5 后，两端读到 1 和 5。查看不改变队列，再从两端各移除一个，结果为 [2, 3]。

### 186 图的广度优先搜索 BFS

**未收录**　·　[力扣练习 1971](https://leetcode.cn/problems/find-if-path-exists-in-graph/)　·　[返回索引](#题目索引)

[代码随想录 · 专题 · 广度优先搜索](https://programmercarl.com/algo/graph/breadth-first-search-basics.html)

给定一张无向图和起点，按广度优先顺序返回从起点可达的所有顶点。先访问起点，再按到起点的最少边数逐层访问。同一层按首次发现的先后排列，查看某个顶点的邻居时遵循边的输入顺序。每个顶点只输出一次。

#### 输入与输出

三行依次是点数 n（1～16）、起点（0～n−1）、无向边 u v（分号分隔，至多 48 条，无边写 []）。按输入邻接顺序输出起点可达点的出队顺序。关联题 1971 可检查终点是否到达。

#### 数据范围与约定

三行依次输入顶点数 n、起点和边表。1 ≤ n ≤ 16，编号为 0～n-1。最多 48 条无向边，每条写 u v，边之间用分号分隔，无边写 []。起点孤立时只输出起点。

#### 示例 1

输入

~~~text
7
0
0 1;0 2;1 3;1 4;2 5;3 6;5 6
~~~

输出

~~~text
[0, 1, 2, 3, 4, 5, 6]
~~~

从 0 先发现 1、2，经 1 发现 3、4，经 2 发现 5。最后一层只有 6，虽然 3 和 5 都与它相连，也只记录一次，得到 [0, 1, 2, 3, 4, 5, 6]。

### 187 图的深度优先搜索 DFS

**未收录**　·　[力扣练习 1971](https://leetcode.cn/problems/find-if-path-exists-in-graph/)　·　[返回索引](#题目索引)

[代码随想录 · 专题 · 深度优先搜索](https://programmercarl.com/algo/graph/depth-first-search-basics.html)

给定一张无向图和起点，按深度优先的首次访问顺序列出所有可达顶点。对每个顶点，按边的输入顺序考虑邻居，先走完一个未访问邻居可继续深入的部分，再考虑下一个邻居。每个顶点只记录一次。

#### 输入与输出

三行依次是点数 n（1～16）、起点（0～n−1）、无向边 u v（分号隔开，至多 48 条，无边写 []）。按输入的邻接顺序输出起点可达的点。关联题 1971 只需判断终点是否被访问。

#### 数据范围与约定

三行依次输入顶点数 n、起点和边表。1 ≤ n ≤ 16，编号为 0～n-1。最多 48 条无向边，每条写 u v，以分号分隔，无边写 []。自环和重复边不会增加输出次数。

#### 示例 1

输入

~~~text
7
0
0 1;0 2;1 3;1 4;2 5;3 6;5 6
~~~

输出

~~~text
[0, 1, 3, 6, 5, 2, 4]
~~~

从 0 先进入 1，再经 3、6、5 到 2。此时 2 的邻居都已访问，回到 1 后还有 4 未访问，所以顺序为 [0, 1, 3, 6, 5, 2, 4]。

### 188 并查集路径压缩

**未收录**　·　[力扣练习 1971](https://leetcode.cn/problems/find-if-path-exists-in-graph/)　·　[返回索引](#题目索引)

[代码随想录 · 专题 · 路径压缩](https://programmercarl.com/algo/graph/union-find-basics.html#%E8%B7%AF%E5%BE%84%E5%8E%8B%E7%BC%A9)

给定一片森林的父节点数组和一组查询。parent[i] 是节点 i 的父节点，根的父节点是它自身。对每次查询，记录指定节点所在树的根，并让该节点到根的路径上所有节点直接指向根。返回各次记录的根以及全部查询结束后的父节点数组。

#### 输入与输出

第一行是至多 32 个节点的父下标数组，根指向自己。第二行是至多 40 个待查节点下标。输出 [各次查得的根, 压缩后的父下标数组]。画布把父节点放在上层。

#### 数据范围与约定

首行输入 n 个父下标，0 ≤ n ≤ 32。第二行输入最多 40 个查询下标。下标为 0～n-1，除根指向自己外不能有环。空列表写 []，没有节点时查询也须为空。

#### 示例 1

输入

~~~text
0 0 1 2 3 1 5
4 6 4
~~~

输出

~~~text
[[0, 0, 0], [0, 0, 0, 0, 0, 0, 0]]
~~~

查询 4 时路径为 4→3→2→1→0，查询 6 时路径为 6→5→1→0，最后再查 4 已直达 0。三次根都是 0，最终 7 个父下标也全为 0。

### 189 离散化

**未收录**　·　[力扣练习 1331](https://leetcode.cn/problems/rank-transform-of-an-array/)　·　[返回索引](#题目索引)

给定一组整数，把每个整数替换为它在所有不同取值中的名次。最小值的名次是 1，值相等则名次相同，相邻的两个不同取值的名次相差 1。按原数组的顺序返回每一项的名次。

#### 输入与输出

第一行整数数组。将不同的值按从小到大映射到从 1 起的连续名次，相同值名次相同，输出原顺序下的名次。

#### 数据范围与约定

一行输入至多 128 个 32 位整数，可含负数和重复值。空数组写 []，返回 []。

#### 示例 1

输入

~~~text
40 10 20 20 30
~~~

输出

~~~text
[4, 1, 2, 2, 3]
~~~

不同取值由小到大是 10、20、30、40，对应名次 1、2、3、4。原数组中两个 20 均排第 2，所以得到 [4, 1, 2, 2, 3]。
