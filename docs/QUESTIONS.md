# AlgoStudio 离线题库

[返回首页](../README.md)　·　[按最优解分类看 1160 题](CODETOP.md)　·　[练习包使用说明](../USER_GUIDE.md)

这里按题合并 CodeTop 前 1160 的多种解法，一共 1193 个入口。每项提供独立编写的中文题意、桌面端输入输出、演示范围和第一组样例。点击题名跳到正文，点力扣链接可对照在线要求。

排名和次数来自 [CodeTop](https://codetop.cc/) 默认总榜的 2026-12-29 快照。榜单有 1,160 条记录，本页仅列课程涉及的题。直接匹配的 1160 个入口对应 1160 个榜单题号。另有 28 项标注关联题的次数，5 项未查到记录，频度未知。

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
| [009 手撕快速排序](#009-手撕快速排序) | 第 9 名 · 361 次 · 补充题4 | [力扣 912](https://leetcode.cn/problems/sort-an-array/) | — |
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
| [077 最大数](#077-最大数) | 第 77 名 · 86 次 | [力扣 179](https://leetcode.cn/problems/largest-number/) | — |
| [078 和为 K 的子数组](#078-和为-k-的子数组) | 第 78 名 · 85 次 | [力扣 560](https://leetcode.cn/problems/subarray-sum-equals-k/) | [题解](https://programmercarl.com/hot100/0560.subarray-sum-equals-k.html) |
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
| [102 手撕堆排序](#102-手撕堆排序) | 第 102 名 · 64 次 · 补充题6 | [力扣 912](https://leetcode.cn/problems/sort-an-array/) | — |
| [103 验证IP地址](#103-验证ip地址) | 第 103 名 · 62 次 | [力扣 468](https://leetcode.cn/problems/validate-ip-address/) | — |
| [104 单词搜索](#104-单词搜索) | 第 104 名 · 61 次 | [力扣 79](https://leetcode.cn/problems/word-search/) | [题解](https://programmercarl.com/hot100/0079.word-search.html) |
| [105 二叉树的序列化与反序列化](#105-二叉树的序列化与反序列化) | 第 105 名 · 60 次 | [力扣 297](https://leetcode.cn/problems/serialize-and-deserialize-binary-tree/) | — |
| [106 盛最多水的容器](#106-盛最多水的容器) | 第 106 名 · 59 次 | [力扣 11](https://leetcode.cn/problems/container-with-most-water/) | [题解](https://programmercarl.com/hot100/0011.container-with-most-water.html) |
| [107 寻找旋转排序数组中的最小值](#107-寻找旋转排序数组中的最小值) | 第 107 名 · 59 次 | [力扣 153](https://leetcode.cn/problems/find-minimum-in-rotated-sorted-array/) | [题解](https://programmercarl.com/hot100/0153.find-minimum-in-rotated-sorted-array.html) |
| [108 复制带随机指针的链表](#108-复制带随机指针的链表) | 第 108 名 · 59 次 | [力扣 138](https://leetcode.cn/problems/copy-list-with-random-pointer/) | [题解](https://programmercarl.com/hot100/0138.copy-list-with-random-pointer.html) |
| [109 基本计算器](#109-基本计算器) | 第 109 名 · 58 次 | [力扣 224](https://leetcode.cn/problems/basic-calculator/) | — |
| [110 全排列 II](#110-全排列-ii) | 第 110 名 · 58 次 | [力扣 47](https://leetcode.cn/problems/permutations-ii/) | [题解](https://programmercarl.com/algo/backtracking/0047-permutations-ii.html) |
| [111 LFU缓存](#111-lfu缓存) | 第 111 名 · 58 次 | [力扣 460](https://leetcode.cn/problems/lfu-cache/) | — |
| [112 跳跃游戏](#112-跳跃游戏) | 第 112 名 · 57 次 | [力扣 55](https://leetcode.cn/problems/jump-game/) | [题解](https://programmercarl.com/algo/greedy/0055-jump-game.html) |
| [113 树的子结构](#113-树的子结构) | 第 113 名 · 56 次 | [力扣 LCR 143](https://leetcode.cn/problems/shu-de-zi-jie-gou-lcof/) | — |
| [114 买卖股票的最佳时机 III](#114-买卖股票的最佳时机-iii) | 第 114 名 · 56 次 | [力扣 123](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-iii/) | [题解](https://programmercarl.com/algo/dynamic-programming/0123-best-time-to-buy-and-sell-stock-iii.html) |
| [115 移掉K位数字](#115-移掉k位数字) | 第 115 名 · 55 次 | [力扣 402](https://leetcode.cn/problems/remove-k-digits/) | — |
| [116 最接近的三数之和](#116-最接近的三数之和) | 第 116 名 · 55 次 | [力扣 16](https://leetcode.cn/problems/3sum-closest/) | [关联题](https://programmercarl.com/algo/hash-table/0015-3sum.html) |
| [117 组合总和 II](#117-组合总和-ii) | 第 117 名 · 55 次 | [力扣 40](https://leetcode.cn/problems/combination-sum-ii/) | [题解](https://programmercarl.com/algo/backtracking/0040-combination-sum-ii.html) |
| [118 数组中的逆序对](#118-数组中的逆序对) | 第 118 名 · 54 次 | [力扣 LCR 170](https://leetcode.cn/problems/shu-zu-zhong-de-ni-xu-dui-lcof/) | — |
| [119 只出现一次的数字](#119-只出现一次的数字) | 第 119 名 · 53 次 | [力扣 136](https://leetcode.cn/problems/single-number/) | [题解](https://programmercarl.com/hot100/0136.single-number.html) |
| [120 旋转链表](#120-旋转链表) | 第 120 名 · 51 次 | [力扣 61](https://leetcode.cn/problems/rotate-list/) | — |
| [121 手撕归并排序](#121-手撕归并排序) | 第 121 名 · 50 次 · 补充题5 | [力扣 912](https://leetcode.cn/problems/sort-an-array/) | — |
| [122 搜索二维矩阵](#122-搜索二维矩阵) | 第 122 名 · 49 次 | [力扣 74](https://leetcode.cn/problems/search-a-2d-matrix/) | [题解](https://programmercarl.com/hot100/0074.search-a-2d-matrix.html) |
| [123 矩阵中的最长递增路径](#123-矩阵中的最长递增路径) | 第 123 名 · 49 次 | [力扣 329](https://leetcode.cn/problems/longest-increasing-path-in-a-matrix/) | — |
| [124 颜色分类](#124-颜色分类) | 第 124 名 · 49 次 | [力扣 75](https://leetcode.cn/problems/sort-colors/) | [题解](https://programmercarl.com/hot100/0075.sort-colors.html) |
| [125 用两个栈实现队列](#125-用两个栈实现队列) | 第 125 名 · 48 次 | [力扣 LCR 125](https://leetcode.cn/problems/yong-liang-ge-zhan-shi-xian-dui-lie-lcof/) | [关联题](https://programmercarl.com/algo/stack-queue/0232-implement-queue-using-stacks.html) |
| [126 数组中重复的数据](#126-数组中重复的数据) | 第 126 名 · 48 次 | [力扣 442](https://leetcode.cn/problems/find-all-duplicates-in-an-array/) | [关联题](https://programmercarl.com/hot100/0041.first-missing-positive.html) |
| [127 零钱兑换 II](#127-零钱兑换-ii) | 第 127 名 · 48 次 | [力扣 518](https://leetcode.cn/problems/coin-change-ii/) | [题解](https://programmercarl.com/algo/dynamic-programming/0518-coin-change-ii.html) |
| [128 对角线遍历](#128-对角线遍历) | 第 128 名 · 48 次 | [力扣 498](https://leetcode.cn/problems/diagonal-traverse/) | — |
| [129 排序奇升偶降链表](#129-排序奇升偶降链表) | 第 129 名 · 47 次 · 补充题1 | [力扣练习 148](https://leetcode.cn/problems/sort-list/) | [关联题](https://programmercarl.com/hot100/0148.sort-list.html) |
| [130 检测循环依赖](#130-检测循环依赖) | 第 130 名 · 47 次 · 补充题23 | [力扣练习 207](https://leetcode.cn/problems/course-schedule/) | [关联题](https://programmercarl.com/algo/other/0207-course-schedule.html) |
| [131 前 K 个高频元素](#131-前-k-个高频元素) | 第 131 名 · 47 次 | [力扣 347](https://leetcode.cn/problems/top-k-frequent-elements/) | [题解](https://programmercarl.com/algo/stack-queue/0347-top-k-frequent-elements.html) |
| [132 二叉树展开为链表](#132-二叉树展开为链表) | 第 132 名 · 47 次 | [力扣 114](https://leetcode.cn/problems/flatten-binary-tree-to-linked-list/) | [题解](https://programmercarl.com/hot100/0114.flatten-binary-tree-to-linked-list.html) |
| [133 删除排序数组中的重复项](#133-删除排序数组中的重复项) | 第 133 名 · 47 次 | [力扣 26](https://leetcode.cn/problems/remove-duplicates-from-sorted-array/) | — |
| [134 二叉搜索树与双向链表](#134-二叉搜索树与双向链表) | 第 134 名 · 47 次 | [力扣 LCR 155](https://leetcode.cn/problems/er-cha-sou-suo-shu-yu-shuang-xiang-lian-biao-lcof/) | — |
| [135 二叉树的完全性检验](#135-二叉树的完全性检验) | 第 135 名 · 47 次 | [力扣 958](https://leetcode.cn/problems/check-completeness-of-a-binary-tree/) | — |
| [136 分发糖果](#136-分发糖果) | 第 136 名 · 45 次 | [力扣 135](https://leetcode.cn/problems/candy/) | [题解](https://programmercarl.com/algo/greedy/0135-candy.html) |
| [137 整数反转](#137-整数反转) | 第 137 名 · 45 次 | [力扣 7](https://leetcode.cn/problems/reverse-integer/) | — |
| [138 验证回文串](#138-验证回文串) | 第 138 名 · 44 次 | [力扣 125](https://leetcode.cn/problems/valid-palindrome/) | — |
| [139 另一个树的子树](#139-另一个树的子树) | 第 139 名 · 43 次 | [力扣 572](https://leetcode.cn/problems/subtree-of-another-tree/) | [关联题](https://programmercarl.com/algo/binary-tree/0101-symmetric-tree.html) |
| [140 实现 Trie (前缀树)](#140-实现-trie-前缀树) | 第 140 名 · 43 次 | [力扣练习 208](https://leetcode.cn/problems/implement-trie-prefix-tree/) | [题解](https://programmercarl.com/hot100/0208.implement-trie-prefix-tree.html) |
| [141 解码方法](#141-解码方法) | 第 141 名 · 43 次 | [力扣 91](https://leetcode.cn/problems/decode-ways/) | — |
| [142 Pow(x, n)](#142-powx-n) | 第 142 名 · 43 次 | [力扣 50](https://leetcode.cn/problems/powx-n/) | — |
| [143 打家劫舍 II](#143-打家劫舍-ii) | 第 143 名 · 42 次 | [力扣 213](https://leetcode.cn/problems/house-robber-ii/) | [题解](https://programmercarl.com/algo/dynamic-programming/0213-house-robber-ii.html) |
| [144 字典序的第K小数字](#144-字典序的第k小数字) | 第 144 名 · 42 次 | [力扣 440](https://leetcode.cn/problems/k-th-smallest-in-lexicographical-order/) | — |
| [145 螺旋矩阵 II](#145-螺旋矩阵-ii) | 第 145 名 · 42 次 | [力扣 59](https://leetcode.cn/problems/spiral-matrix-ii/) | [题解](https://programmercarl.com/algo/array/0059-spiral-matrix-ii.html) |
| [146 二叉树的后序遍历](#146-二叉树的后序遍历) | 第 146 名 · 42 次 | [力扣 145](https://leetcode.cn/problems/binary-tree-postorder-traversal/) | [题解](https://programmercarl.com/algo/binary-tree/recursive-binary-tree-traversal.html) |
| [147 跳跃游戏 II](#147-跳跃游戏-ii) | 第 147 名 · 40 次 | [力扣 45](https://leetcode.cn/problems/jump-game-ii/) | [题解](https://programmercarl.com/algo/greedy/0045-jump-game-ii.html) |
| [148 两数相加 II](#148-两数相加-ii) | 第 148 名 · 40 次 | [力扣 445](https://leetcode.cn/problems/add-two-numbers-ii/) | [关联题](https://programmercarl.com/hot100/0002.add-two-numbers.html) |
| [149 正则表达式匹配](#149-正则表达式匹配) | 第 149 名 · 40 次 | [力扣 10](https://leetcode.cn/problems/regular-expression-matching/) | — |
| [150 最小的k个数](#150-最小的k个数) | 第 150 名 · 40 次 | [力扣 LCR 159](https://leetcode.cn/problems/zui-xiao-de-kge-shu-lcof/) | [关联题](https://programmercarl.com/hot100/0215.kth-largest-element-in-an-array.html) |
| [151 寻找重复数](#151-寻找重复数) | 第 151 名 · 39 次 | [力扣 287](https://leetcode.cn/problems/find-the-duplicate-number/) | [题解](https://programmercarl.com/hot100/0287.find-the-duplicate-number.html) |
| [152 删除二叉搜索树中的节点](#152-删除二叉搜索树中的节点) | 第 152 名 · 39 次 | [力扣 450](https://leetcode.cn/problems/delete-node-in-a-bst/) | [题解](https://programmercarl.com/algo/binary-tree/0450-delete-node-in-a-bst.html) |
| [153 二叉搜索树的第k大节点](#153-二叉搜索树的第k大节点) | 第 153 名 · 39 次 | [力扣 LCR 174](https://leetcode.cn/problems/er-cha-sou-suo-shu-de-di-kda-jie-dian-lcof/) | [关联题](https://programmercarl.com/hot100/0230.kth-smallest-element-in-a-bst.html) |
| [154 数据流的中位数](#154-数据流的中位数) | 第 154 名 · 38 次 | [力扣练习 295](https://leetcode.cn/problems/find-median-from-data-stream/) | [题解](https://programmercarl.com/hot100/0295.find-median-from-data-stream.html) |
| [155 连续子数组的最大和](#155-连续子数组的最大和) | 第 155 名 · 38 次 | [力扣 LCR 161](https://leetcode.cn/problems/lian-xu-zi-shu-zu-de-zui-da-he-lcof/) | [关联题](https://programmercarl.com/algo/greedy/0053-maximum-subarray.html) |
| [156 有效的括号字符串](#156-有效的括号字符串) | 第 156 名 · 37 次 | [力扣 678](https://leetcode.cn/problems/valid-parenthesis-string/) | — |
| [157 斐波那契数列](#157-斐波那契数列) | 第 157 名 · 37 次 | [力扣 LCR 126](https://leetcode.cn/problems/fei-bo-na-qi-shu-lie-lcof/) | [关联题](https://programmercarl.com/algo/dynamic-programming/0509-fibonacci-number.html) |
| [158 最长回文子序列](#158-最长回文子序列) | 第 158 名 · 37 次 | [力扣 516](https://leetcode.cn/problems/longest-palindromic-subsequence/) | [题解](https://programmercarl.com/algo/dynamic-programming/0516-longest-palindromic-subsequence.html) |
| [159 青蛙跳台阶问题](#159-青蛙跳台阶问题) | 第 159 名 · 37 次 | [力扣 LCR 127](https://leetcode.cn/problems/qing-wa-tiao-tai-jie-wen-ti-lcof/) | [关联题](https://programmercarl.com/algo/dynamic-programming/0070-climbing-stairs.html) |
| [160 用队列实现栈](#160-用队列实现栈) | 第 160 名 · 36 次 | [力扣 225](https://leetcode.cn/problems/implement-stack-using-queues/) | [题解](https://programmercarl.com/algo/stack-queue/0225-implement-stack-using-queues.html) |
| [161 课程表 II](#161-课程表-ii) | 第 161 名 · 35 次 | [力扣 210](https://leetcode.cn/problems/course-schedule-ii/) | [题解](https://programmercarl.com/algo/other/0210-course-schedule-ii.html) |
| [162 三角形最小路径和](#162-三角形最小路径和) | 第 162 名 · 35 次 | [力扣 120](https://leetcode.cn/problems/triangle/) | — |
| [163 奇偶链表](#163-奇偶链表) | 第 163 名 · 35 次 | [力扣 328](https://leetcode.cn/problems/odd-even-linked-list/) | — |
| [164 圆环回原点问题](#164-圆环回原点问题) | 第 164 名 · 35 次 · 补充题2 | [力扣练习 1269](https://leetcode.cn/problems/number-of-ways-to-stay-in-the-same-place-after-some-steps/) | — |
| [165 二维数组中的查找](#165-二维数组中的查找) | 第 165 名 · 35 次 | [力扣 LCR 121](https://leetcode.cn/problems/er-wei-shu-zu-zhong-de-cha-zhao-lcof/) | [关联题](https://programmercarl.com/hot100/0240.search-a-2d-matrix-ii.html) |
| [166 交错字符串](#166-交错字符串) | 第 166 名 · 34 次 | [力扣 97](https://leetcode.cn/problems/interleaving-string/) | — |
| [167 轮转数组](#167-轮转数组) | 第 167 名 · 34 次 | [力扣 189](https://leetcode.cn/problems/rotate-array/) | [题解](https://programmercarl.com/algo/other/0189-rotate-array.html) |
| [168 从中序与后序遍历序列构造二叉树](#168-从中序与后序遍历序列构造二叉树) | 第 168 名 · 34 次 | [力扣 106](https://leetcode.cn/problems/construct-binary-tree-from-inorder-and-postorder-traversal/) | [题解](https://programmercarl.com/algo/binary-tree/0106-construct-binary-tree-from-inorder-and-postorder-traversal.html) |
| [169 打乱数组](#169-打乱数组) | 第 169 名 · 33 次 | [力扣 384](https://leetcode.cn/problems/shuffle-an-array/) | — |
| [170 回文数](#170-回文数) | 第 170 名 · 33 次 | [力扣 9](https://leetcode.cn/problems/palindrome-number/) | — |
| [171 二叉搜索树中第K小的元素](#171-二叉搜索树中第k小的元素) | 第 171 名 · 33 次 | [力扣 230](https://leetcode.cn/problems/kth-smallest-element-in-a-bst/) | [题解](https://programmercarl.com/hot100/0230.kth-smallest-element-in-a-bst.html) |
| [172 通配符匹配](#172-通配符匹配) | 第 172 名 · 32 次 | [力扣 44](https://leetcode.cn/problems/wildcard-matching/) | — |
| [173 不同的二叉搜索树](#173-不同的二叉搜索树) | 第 173 名 · 32 次 | [力扣 96](https://leetcode.cn/problems/unique-binary-search-trees/) | [题解](https://programmercarl.com/algo/dynamic-programming/0096-unique-binary-search-trees.html) |
| [174 圆圈中最后剩下的数字](#174-圆圈中最后剩下的数字) | 第 174 名 · 32 次 | [力扣 LCR 187](https://leetcode.cn/problems/yuan-quan-zhong-zui-hou-sheng-xia-de-shu-zi-lcof/) | — |
| [175 最大矩形](#175-最大矩形) | 第 175 名 · 31 次 | [力扣 85](https://leetcode.cn/problems/maximal-rectangle/) | [关联题](https://programmercarl.com/algo/monotonic-stack/0084-largest-rectangle-in-histogram.html) |
| [176 分割等和子集](#176-分割等和子集) | 第 176 名 · 31 次 | [力扣 416](https://leetcode.cn/problems/partition-equal-subset-sum/) | [题解](https://programmercarl.com/algo/dynamic-programming/0416-partition-equal-subset-sum.html) |
| [177 24 点游戏](#177-24-点游戏) | 第 177 名 · 30 次 | [力扣 679](https://leetcode.cn/problems/24-game/) | — |
| [178 有效三角形的个数](#178-有效三角形的个数) | 第 178 名 · 30 次 | [力扣 611](https://leetcode.cn/problems/valid-triangle-number/) | — |
| [179 鸡蛋掉落](#179-鸡蛋掉落) | 第 179 名 · 30 次 | [力扣 887](https://leetcode.cn/problems/super-egg-drop/) | — |
| [180 调整数组顺序使奇数位于偶数前面](#180-调整数组顺序使奇数位于偶数前面) | 第 180 名 · 30 次 | [力扣 LCR 139](https://leetcode.cn/problems/diao-zheng-shu-zu-shun-xu-shi-qi-shu-wei-yu-ou-shu-qian-mian-lcof/) | — |
| [181 最大连续1的个数 III](#181-最大连续1的个数-iii) | 第 181 名 · 29 次 | [力扣 1004](https://leetcode.cn/problems/max-consecutive-ones-iii/) | [关联题](https://programmercarl.com/algo/array/0209-minimum-size-subarray-sum.html) |
| [182 第N个数字](#182-第n个数字) | 第 182 名 · 29 次 | [力扣 400](https://leetcode.cn/problems/nth-digit/) | — |
| [183 去除重复字母](#183-去除重复字母) | 第 183 名 · 28 次 | [力扣 316](https://leetcode.cn/problems/remove-duplicate-letters/) | — |
| [184 电话号码的字母组合](#184-电话号码的字母组合) | 第 184 名 · 28 次 | [力扣 17](https://leetcode.cn/problems/letter-combinations-of-a-phone-number/) | [题解](https://programmercarl.com/algo/backtracking/0017-letter-combinations-of-a-phone-number.html) |
| [185 至少有K个重复字符的最长子串](#185-至少有k个重复字符的最长子串) | 第 185 名 · 28 次 | [力扣 395](https://leetcode.cn/problems/longest-substring-with-at-least-k-repeating-characters/) | — |
| [186 会议室 II](#186-会议室-ii) | 第 186 名 · 28 次 | [力扣 253](https://leetcode.cn/problems/meeting-rooms-ii/) | — |
| [187 不同路径 II](#187-不同路径-ii) | 第 187 名 · 28 次 | [力扣 63](https://leetcode.cn/problems/unique-paths-ii/) | [题解](https://programmercarl.com/algo/dynamic-programming/0063-unique-paths-ii.html) |
| [188 最长递增子序列的个数](#188-最长递增子序列的个数) | 第 188 名 · 28 次 | [力扣 673](https://leetcode.cn/problems/number-of-longest-increasing-subsequence/) | [题解](https://programmercarl.com/algo/other/0673-number-of-longest-increasing-subsequence.html) |
| [189 有序矩阵中第K小的元素](#189-有序矩阵中第k小的元素) | 第 189 名 · 27 次 | [力扣 378](https://leetcode.cn/problems/kth-smallest-element-in-a-sorted-matrix/) | — |
| [190 N皇后](#190-n皇后) | 第 190 名 · 27 次 | [力扣 51](https://leetcode.cn/problems/n-queens/) | [题解](https://programmercarl.com/algo/backtracking/0051-n-queens.html) |
| [191 加油站](#191-加油站) | 第 191 名 · 27 次 | [力扣 134](https://leetcode.cn/problems/gas-station/) | [题解](https://programmercarl.com/algo/greedy/0134-gas-station.html) |
| [192 前K个高频单词](#192-前k个高频单词) | 第 192 名 · 26 次 | [力扣 692](https://leetcode.cn/problems/top-k-frequent-words/) | [关联题](https://programmercarl.com/algo/stack-queue/0347-top-k-frequent-elements.html) |
| [193 柱状图中最大的矩形](#193-柱状图中最大的矩形) | 第 193 名 · 26 次 | [力扣 84](https://leetcode.cn/problems/largest-rectangle-in-histogram/) | [题解](https://programmercarl.com/algo/monotonic-stack/0084-largest-rectangle-in-histogram.html) |
| [194 反转字符串](#194-反转字符串) | 第 194 名 · 25 次 | [力扣 344](https://leetcode.cn/problems/reverse-string/) | [题解](https://programmercarl.com/algo/string/0344-reverse-string.html) |
| [195 目标和](#195-目标和) | 第 195 名 · 25 次 | [力扣 494](https://leetcode.cn/problems/target-sum/) | [题解](https://programmercarl.com/algo/dynamic-programming/0494-target-sum.html) |
| [196 丑数 II](#196-丑数-ii) | 第 196 名 · 25 次 | [力扣 264](https://leetcode.cn/problems/ugly-number-ii/) | — |
| [197 36进制加法](#197-36进制加法) | 第 197 名 · 25 次 · 补充题9 | [力扣练习 415](https://leetcode.cn/problems/add-strings/) | — |
| [198 顺时针打印矩阵](#198-顺时针打印矩阵) | 第 198 名 · 25 次 | [力扣 LCR 146](https://leetcode.cn/problems/shun-shi-zhen-da-yin-ju-zhen-lcof/) | [关联题](https://programmercarl.com/algo/other/0054-spiral-matrix.html) |
| [199 二叉树的镜像](#199-二叉树的镜像) | 第 199 名 · 25 次 | [力扣 LCR 144](https://leetcode.cn/problems/er-cha-shu-de-jing-xiang-lcof/) | [关联题](https://programmercarl.com/algo/binary-tree/0226-invert-binary-tree.html) |
| [200 按权重随机选择](#200-按权重随机选择) | 第 200 名 · 24 次 | [力扣 528](https://leetcode.cn/problems/random-pick-with-weight/) | — |
| [201 最长重复子串](#201-最长重复子串) | 第 201 名 · 24 次 | [力扣 1044](https://leetcode.cn/problems/longest-duplicate-substring/) | — |
| [202 整数转罗马数字](#202-整数转罗马数字) | 第 202 名 · 24 次 | [力扣 12](https://leetcode.cn/problems/integer-to-roman/) | — |
| [203 回文子串](#203-回文子串) | 第 203 名 · 24 次 | [力扣 647](https://leetcode.cn/problems/palindromic-substrings/) | [题解](https://programmercarl.com/algo/dynamic-programming/0647-palindromic-substrings.html) |
| [204 完全平方数](#204-完全平方数) | 第 204 名 · 24 次 | [力扣 279](https://leetcode.cn/problems/perfect-squares/) | [题解](https://programmercarl.com/algo/dynamic-programming/0279-perfect-squares.html) |
| [205 简化路径](#205-简化路径) | 第 205 名 · 24 次 | [力扣 71](https://leetcode.cn/problems/simplify-path/) | — |
| [206 最大交换](#206-最大交换) | 第 206 名 · 24 次 | [力扣 670](https://leetcode.cn/problems/maximum-swap/) | — |
| [207 链表求和](#207-链表求和) | 第 207 名 · 24 次 | [力扣 面试题 02.05](https://leetcode.cn/problems/sum-lists-lcci/) | [关联题](https://programmercarl.com/hot100/0002.add-two-numbers.html) |
| [208 两个数组的交集](#208-两个数组的交集) | 第 208 名 · 24 次 | [力扣 349](https://leetcode.cn/problems/intersection-of-two-arrays/) | [题解](https://programmercarl.com/algo/hash-table/0349-intersection-of-two-arrays.html) |
| [209 数组中出现次数超过一半的数字](#209-数组中出现次数超过一半的数字) | 第 209 名 · 24 次 | [力扣 LCR 158](https://leetcode.cn/problems/shu-zu-zhong-chu-xian-ci-shu-chao-guo-yi-ban-de-shu-zi-lcof/) | [关联题](https://programmercarl.com/hot100/0169.majority-element.html) |
| [210 阿拉伯数字转中文数字](#210-阿拉伯数字转中文数字) | 第 210 名 · 24 次 · 补充题14 | [力扣练习 273](https://leetcode.cn/problems/integer-to-english-words/) | — |
| [211 四数之和](#211-四数之和) | 第 211 名 · 23 次 | [力扣 18](https://leetcode.cn/problems/4sum/) | [题解](https://programmercarl.com/algo/hash-table/0018-4sum.html) |
| [212 整数拆分](#212-整数拆分) | 第 212 名 · 23 次 | [力扣 343](https://leetcode.cn/problems/integer-break/) | [题解](https://programmercarl.com/algo/dynamic-programming/0343-integer-break.html) |
| [213 二叉树的最小深度](#213-二叉树的最小深度) | 第 213 名 · 23 次 | [力扣 111](https://leetcode.cn/problems/minimum-depth-of-binary-tree/) | [题解](https://programmercarl.com/algo/binary-tree/0111-minimum-depth-of-binary-tree.html) |
| [214 压缩字符串](#214-压缩字符串) | 第 214 名 · 23 次 | [力扣 443](https://leetcode.cn/problems/string-compression/) | — |
| [215 下一个更大元素 II](#215-下一个更大元素-ii) | 第 215 名 · 22 次 | [力扣 503](https://leetcode.cn/problems/next-greater-element-ii/) | [题解](https://programmercarl.com/algo/monotonic-stack/0503-next-greater-element-ii.html) |
| [216 最小K个数](#216-最小k个数) | 第 216 名 · 22 次 | [力扣 面试题 17.14](https://leetcode.cn/problems/smallest-k-lcci/) | [关联题](https://programmercarl.com/hot100/0215.kth-largest-element-in-an-array.html) |
| [217 分隔链表](#217-分隔链表) | 第 217 名 · 22 次 | [力扣 86](https://leetcode.cn/problems/partition-list/) | — |
| [218 划分字母区间](#218-划分字母区间) | 第 218 名 · 22 次 | [力扣 763](https://leetcode.cn/problems/partition-labels/) | [题解](https://programmercarl.com/algo/greedy/0763-partition-labels.html) |
| [219 扑克牌中的顺子](#219-扑克牌中的顺子) | 第 219 名 · 22 次 | [力扣 LCR 186](https://leetcode.cn/problems/bu-ke-pai-zhong-de-shun-zi-lcof/) | — |
| [220 两个链表的第一个公共节点](#220-两个链表的第一个公共节点) | 第 220 名 · 22 次 | [力扣 LCR 171](https://leetcode.cn/problems/liang-ge-lian-biao-de-di-yi-ge-gong-gong-jie-dian-lcof/) | [关联题](https://programmercarl.com/hot100/0160.intersection-of-two-linked-lists.html) |
| [221 删除排序数组中的重复项 II](#221-删除排序数组中的重复项-ii) | 第 221 名 · 21 次 | [力扣 80](https://leetcode.cn/problems/remove-duplicates-from-sorted-array-ii/) | — |
| [222 不同的子序列](#222-不同的子序列) | 第 222 名 · 21 次 | [力扣 115](https://leetcode.cn/problems/distinct-subsequences/) | [题解](https://programmercarl.com/algo/dynamic-programming/0115-distinct-subsequences.html) |
| [223 数组中重复的数字](#223-数组中重复的数字) | 第 223 名 · 21 次 | [力扣 LCR 120](https://leetcode.cn/problems/shu-zu-zhong-zhong-fu-de-shu-zi-lcof/) | [关联题](https://programmercarl.com/hot100/0287.find-the-duplicate-number.html) |
| [224 常数时间插入、删除和获取随机元素](#224-常数时间插入删除和获取随机元素) | 第 224 名 · 21 次 | [力扣 380](https://leetcode.cn/problems/insert-delete-getrandom-o1/) | — |
| [225 切披萨的方案数](#225-切披萨的方案数) | 第 225 名 · 21 次 | [力扣 1444](https://leetcode.cn/problems/number-of-ways-of-cutting-a-pizza/) | — |
| [226 斐波那契数](#226-斐波那契数) | 第 226 名 · 21 次 | [力扣 509](https://leetcode.cn/problems/fibonacci-number/) | [题解](https://programmercarl.com/algo/dynamic-programming/0509-fibonacci-number.html) |
| [227 重复的子字符串](#227-重复的子字符串) | 第 227 名 · 21 次 | [力扣 459](https://leetcode.cn/problems/repeated-substring-pattern/) | [题解](https://programmercarl.com/algo/string/0459-repeated-substring-pattern.html) |
| [228 Excel表列名称](#228-excel表列名称) | 第 228 名 · 21 次 | [力扣 168](https://leetcode.cn/problems/excel-sheet-column-title/) | — |
| [229 删除字符串中的所有相邻重复项](#229-删除字符串中的所有相邻重复项) | 第 229 名 · 21 次 | [力扣 1047](https://leetcode.cn/problems/remove-all-adjacent-duplicates-in-string/) | [题解](https://programmercarl.com/algo/stack-queue/1047-remove-all-adjacent-duplicates-in-string.html) |
| [230 寻找旋转排序数组中的最小值 II](#230-寻找旋转排序数组中的最小值-ii) | 第 230 名 · 20 次 | [力扣 154](https://leetcode.cn/problems/find-minimum-in-rotated-sorted-array-ii/) | [关联题](https://programmercarl.com/hot100/0153.find-minimum-in-rotated-sorted-array.html) |
| [231 可被三整除的最大和](#231-可被三整除的最大和) | 第 231 名 · 20 次 | [力扣 1262](https://leetcode.cn/problems/greatest-sum-divisible-by-three/) | — |
| [232 最大为 N 的数字组合](#232-最大为-n-的数字组合) | 第 232 名 · 20 次 | [力扣 902](https://leetcode.cn/problems/numbers-at-most-n-given-digit-set/) | — |
| [233 最大子矩阵](#233-最大子矩阵) | 第 233 名 · 20 次 | [力扣 面试题 17.24](https://leetcode.cn/problems/max-submatrix-lcci/) | — |
| [234 只出现一次的数字 III](#234-只出现一次的数字-iii) | 第 234 名 · 20 次 | [力扣 260](https://leetcode.cn/problems/single-number-iii/) | [关联题](https://programmercarl.com/hot100/0136.single-number.html) |
| [235 位1的个数](#235-位1的个数) | 第 235 名 · 20 次 | [力扣 191](https://leetcode.cn/problems/number-of-1-bits/) | — |
| [236 打家劫舍 III](#236-打家劫舍-iii) | 第 236 名 · 20 次 | [力扣 337](https://leetcode.cn/problems/house-robber-iii/) | [题解](https://programmercarl.com/algo/dynamic-programming/0337-house-robber-iii.html) |
| [237 把数组排成最小的数](#237-把数组排成最小的数) | 第 237 名 · 20 次 | [力扣 LCR 164](https://leetcode.cn/problems/ba-shu-zu-pai-cheng-zui-xiao-de-shu-lcof/) | — |
| [238 Z 字形变换](#238-z-字形变换) | 第 238 名 · 20 次 | [力扣 6](https://leetcode.cn/problems/zigzag-conversion/) | — |
| [239 二叉树中和为某一值的路径](#239-二叉树中和为某一值的路径) | 第 239 名 · 20 次 | [力扣 LCR 153](https://leetcode.cn/problems/er-cha-shu-zhong-he-wei-mou-yi-zhi-de-lu-jing-lcof/) | [关联题](https://programmercarl.com/algo/binary-tree/0112-path-sum.html#_113-%E8%B7%AF%E5%BE%84%E6%80%BB%E5%92%8Cii) |
| [240 解数独](#240-解数独) | 第 240 名 · 20 次 | [力扣 37](https://leetcode.cn/problems/sudoku-solver/) | [题解](https://programmercarl.com/algo/backtracking/0037-sudoku-solver.html) |
| [241 字符串的排列](#241-字符串的排列) | 第 241 名 · 20 次 | [力扣 567](https://leetcode.cn/problems/permutation-in-string/) | — |
| [242 下一个更大元素 III](#242-下一个更大元素-iii) | 第 242 名 · 20 次 | [力扣 556](https://leetcode.cn/problems/next-greater-element-iii/) | — |
| [243 和至少为 K 的最短子数组](#243-和至少为-k-的最短子数组) | 第 243 名 · 19 次 | [力扣 862](https://leetcode.cn/problems/shortest-subarray-with-sum-at-least-k/) | — |
| [244 在排序数组中查找数字 I](#244-在排序数组中查找数字-i) | 第 244 名 · 19 次 | [力扣 LCR 172](https://leetcode.cn/problems/zai-pai-xu-shu-zu-zhong-cha-zhao-shu-zi-lcof/) | [关联题](https://programmercarl.com/algo/other/0034-find-first-and-last-position-of-element-in-sorted-array.html) |
| [245 分割数组的最大值](#245-分割数组的最大值) | 第 245 名 · 19 次 | [力扣 410](https://leetcode.cn/problems/split-array-largest-sum/) | — |
| [246 连续数组](#246-连续数组) | 第 246 名 · 18 次 | [力扣 525](https://leetcode.cn/problems/contiguous-array/) | — |
| [247 IP地址与整数的转换](#247-ip地址与整数的转换) | 第 247 名 · 18 次 · 补充题22 | [力扣练习 468](https://leetcode.cn/problems/validate-ip-address/) | — |
| [248 将有序数组转换为二叉搜索树](#248-将有序数组转换为二叉搜索树) | 第 248 名 · 18 次 | [力扣 108](https://leetcode.cn/problems/convert-sorted-array-to-binary-search-tree/) | [题解](https://programmercarl.com/algo/binary-tree/0108-convert-sorted-array-to-binary-search-tree.html) |
| [249 有效的字母异位词](#249-有效的字母异位词) | 第 249 名 · 18 次 | [力扣 242](https://leetcode.cn/problems/valid-anagram/) | [题解](https://programmercarl.com/algo/hash-table/0242-valid-anagram.html) |
| [250 设计循环队列](#250-设计循环队列) | 第 250 名 · 18 次 | [力扣 622](https://leetcode.cn/problems/design-circular-queue/) | [专题](https://programmercarl.com/algo/stack-queue/stack-and-queue-basics.html) |
| [251 最长不含重复字符的子字符串](#251-最长不含重复字符的子字符串) | 第 251 名 · 18 次 | [力扣 LCR 167](https://leetcode.cn/problems/zui-chang-bu-han-zhong-fu-zi-fu-de-zi-zi-fu-chuan-lcof/) | [关联题](https://programmercarl.com/hot100/0003.longest-substring-without-repeating-characters.html) |
| [252 删除无效的括号](#252-删除无效的括号) | 第 252 名 · 18 次 | [力扣 301](https://leetcode.cn/problems/remove-invalid-parentheses/) | — |
| [253 将二叉搜索树转化为排序的双向链表](#253-将二叉搜索树转化为排序的双向链表) | 第 253 名 · 18 次 | [力扣 426](https://leetcode.cn/problems/convert-binary-search-tree-to-sorted-doubly-linked-list/) | — |
| [254 完全二叉树的节点个数](#254-完全二叉树的节点个数) | 第 254 名 · 18 次 | [力扣 222](https://leetcode.cn/problems/count-complete-tree-nodes/) | [题解](https://programmercarl.com/algo/binary-tree/0222-count-complete-tree-nodes.html) |
| [255 旋转数组的最小数字](#255-旋转数组的最小数字) | 第 255 名 · 18 次 | [力扣 LCR 128](https://leetcode.cn/problems/xuan-zhuan-shu-zu-de-zui-xiao-shu-zi-lcof/) | [关联题](https://programmercarl.com/hot100/0153.find-minimum-in-rotated-sorted-array.html) |
| [256 字母异位词分组](#256-字母异位词分组) | 第 256 名 · 17 次 | [力扣 49](https://leetcode.cn/problems/group-anagrams/) | [题解](https://programmercarl.com/hot100/0049.group-anagrams.html) |
| [257 二叉树的所有路径](#257-二叉树的所有路径) | 第 257 名 · 17 次 | [力扣 257](https://leetcode.cn/problems/binary-tree-paths/) | [题解](https://programmercarl.com/algo/binary-tree/0257-binary-tree-paths.html) |
| [258 买卖股票的最佳时机 IV](#258-买卖股票的最佳时机-iv) | 第 258 名 · 17 次 | [力扣 188](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-iv/) | [题解](https://programmercarl.com/algo/dynamic-programming/0188-best-time-to-buy-and-sell-stock-iv.html) |
| [259 被围绕的区域](#259-被围绕的区域) | 第 259 名 · 17 次 | [力扣 130](https://leetcode.cn/problems/surrounded-regions/) | [题解](https://programmercarl.com/algo/other/0130-surrounded-regions.html) |
| [260 二叉搜索树的后序遍历序列](#260-二叉搜索树的后序遍历序列) | 第 260 名 · 17 次 | [力扣 LCR 152](https://leetcode.cn/problems/er-cha-sou-suo-shu-de-hou-xu-bian-li-xu-lie-lcof/) | — |
| [261 二叉树中所有距离为 K 的结点](#261-二叉树中所有距离为-k-的结点) | 第 261 名 · 17 次 | [力扣 863](https://leetcode.cn/problems/all-nodes-distance-k-in-binary-tree/) | — |
| [262 最长连续递增序列](#262-最长连续递增序列) | 第 262 名 · 17 次 | [力扣 674](https://leetcode.cn/problems/longest-continuous-increasing-subsequence/) | [题解](https://programmercarl.com/algo/dynamic-programming/0674-longest-continuous-increasing-subsequence.html) |
| [263 两数之和 II - 输入有序数组](#263-两数之和-ii---输入有序数组) | 第 263 名 · 17 次 | [力扣 167](https://leetcode.cn/problems/two-sum-ii-input-array-is-sorted/) | [关联题](https://programmercarl.com/algo/hash-table/0001-two-sum.html) |
| [264 相同的树](#264-相同的树) | 第 264 名 · 17 次 | [力扣 100](https://leetcode.cn/problems/same-tree/) | [题解](https://programmercarl.com/algo/other/0100-same-tree.html) |
| [265 反转字符串中的单词 III](#265-反转字符串中的单词-iii) | 第 265 名 · 17 次 | [力扣 557](https://leetcode.cn/problems/reverse-words-in-a-string-iii/) | [关联题](https://programmercarl.com/algo/string/0151-reverse-words-in-a-string.html) |
| [266 找到字符串中所有字母异位词](#266-找到字符串中所有字母异位词) | 第 266 名 · 16 次 | [力扣 438](https://leetcode.cn/problems/find-all-anagrams-in-a-string/) | [题解](https://programmercarl.com/hot100/0438.find-all-anagrams-in-a-string.html) |
| [267 二叉树的层次遍历 II](#267-二叉树的层次遍历-ii) | 第 267 名 · 16 次 | [力扣 107](https://leetcode.cn/problems/binary-tree-level-order-traversal-ii/) | [题解](https://programmercarl.com/algo/binary-tree/0102-binary-tree-level-order-traversal.html#_107-%E4%BA%8C%E5%8F%89%E6%A0%91%E7%9A%84%E5%B1%82%E6%AC%A1%E9%81%8D%E5%8E%86-ii) |
| [268 逆波兰表达式求值](#268-逆波兰表达式求值) | 第 268 名 · 16 次 | [力扣 150](https://leetcode.cn/problems/evaluate-reverse-polish-notation/) | [题解](https://programmercarl.com/algo/stack-queue/0150-evaluate-reverse-polish-notation.html) |
| [269 二叉搜索树的最近公共祖先](#269-二叉搜索树的最近公共祖先) | 第 269 名 · 16 次 | [力扣 235](https://leetcode.cn/problems/lowest-common-ancestor-of-a-binary-search-tree/) | [题解](https://programmercarl.com/algo/binary-tree/0235-lowest-common-ancestor-of-a-binary-search-tree.html) |
| [270 有序数组的平方](#270-有序数组的平方) | 第 270 名 · 16 次 | [力扣 977](https://leetcode.cn/problems/squares-of-a-sorted-array/) | [题解](https://programmercarl.com/algo/array/0977-squares-of-a-sorted-array.html) |
| [271 组合](#271-组合) | 第 271 名 · 16 次 | [力扣 77](https://leetcode.cn/problems/combinations/) | [题解](https://programmercarl.com/algo/backtracking/0077-combinations.html) |
| [272 缺失数字](#272-缺失数字) | 第 272 名 · 16 次 | [力扣 268](https://leetcode.cn/problems/missing-number/) | — |
| [273 路径总和 III](#273-路径总和-iii) | 第 273 名 · 15 次 | [力扣 437](https://leetcode.cn/problems/path-sum-iii/) | [题解](https://programmercarl.com/hot100/0437.path-sum-iii.html) |
| [274 累加数](#274-累加数) | 第 274 名 · 15 次 | [力扣 306](https://leetcode.cn/problems/additive-number/) | — |
| [275 俄罗斯套娃信封问题](#275-俄罗斯套娃信封问题) | 第 275 名 · 15 次 | [力扣 354](https://leetcode.cn/problems/russian-doll-envelopes/) | [关联题](https://programmercarl.com/algo/dynamic-programming/0300-longest-increasing-subsequence.html) |
| [276 数字 1 的个数](#276-数字-1-的个数) | 第 276 名 · 15 次 | [力扣 233](https://leetcode.cn/problems/number-of-digit-one/) | — |
| [277 验证栈序列](#277-验证栈序列) | 第 277 名 · 15 次 | [力扣 946](https://leetcode.cn/problems/validate-stack-sequences/) | — |
| [278 字典序排数](#278-字典序排数) | 第 278 名 · 15 次 | [力扣 386](https://leetcode.cn/problems/lexicographical-numbers/) | — |
| [279 连续的子数组和](#279-连续的子数组和) | 第 279 名 · 15 次 | [力扣 523](https://leetcode.cn/problems/continuous-subarray-sum/) | [关联题](https://programmercarl.com/hot100/0560.subarray-sum-equals-k.html) |
| [280 腐烂的橘子](#280-腐烂的橘子) | 第 280 名 · 15 次 | [力扣 994](https://leetcode.cn/problems/rotting-oranges/) | [题解](https://programmercarl.com/hot100/0994.rotting-oranges.html) |
| [281 有序数组中的单一元素](#281-有序数组中的单一元素) | 第 281 名 · 15 次 | [力扣 540](https://leetcode.cn/problems/single-element-in-a-sorted-array/) | — |
| [282 除自身以外数组的乘积](#282-除自身以外数组的乘积) | 第 282 名 · 15 次 | [力扣 238](https://leetcode.cn/problems/product-of-array-except-self/) | [题解](https://programmercarl.com/hot100/0238.product-of-array-except-self.html) |
| [283 设计哈希映射](#283-设计哈希映射) | 第 283 名 · 15 次 | [力扣 706](https://leetcode.cn/problems/design-hashmap/) | [专题](https://programmercarl.com/algo/hash-table/hash-table-basics.html#%E6%8B%89%E9%93%BE%E6%B3%95) |
| [284 计数质数](#284-计数质数) | 第 284 名 · 15 次 | [力扣 204](https://leetcode.cn/problems/count-primes/) | — |
| [285 罗马数字转整数](#285-罗马数字转整数) | 第 285 名 · 15 次 | [力扣 13](https://leetcode.cn/problems/roman-to-integer/) | — |
| [286 分割回文串](#286-分割回文串) | 第 286 名 · 15 次 | [力扣 131](https://leetcode.cn/problems/palindrome-partitioning/) | [题解](https://programmercarl.com/algo/backtracking/0131-palindrome-partitioning.html) |
| [287 从上到下打印二叉树 III](#287-从上到下打印二叉树-iii) | 第 287 名 · 15 次 | [力扣 LCR 151](https://leetcode.cn/problems/cong-shang-dao-xia-da-yin-er-cha-shu-iii-lcof/) | — |
| [288 链表的中间结点](#288-链表的中间结点) | 第 288 名 · 15 次 | [力扣 876](https://leetcode.cn/problems/middle-of-the-linked-list/) | — |
| [289 砖墙](#289-砖墙) | 第 289 名 · 15 次 | [力扣 554](https://leetcode.cn/problems/brick-wall/) | — |
| [290 排序数组](#290-排序数组) | 第 290 名 · 14 次 | [力扣 912](https://leetcode.cn/problems/sort-an-array/) | — |
| [291 和可被 K 整除的子数组](#291-和可被-k-整除的子数组) | 第 291 名 · 14 次 | [力扣 974](https://leetcode.cn/problems/subarray-sums-divisible-by-k/) | [关联题](https://programmercarl.com/hot100/0560.subarray-sum-equals-k.html) |
| [292 字符串压缩](#292-字符串压缩) | 第 292 名 · 14 次 | [力扣 面试题 01.06](https://leetcode.cn/problems/compress-string-lcci/) | — |
| [293 无重叠区间](#293-无重叠区间) | 第 293 名 · 14 次 | [力扣 435](https://leetcode.cn/problems/non-overlapping-intervals/) | [题解](https://programmercarl.com/algo/greedy/0435-non-overlapping-intervals.html) |
| [294 至多包含 K 个不同字符的最长子串](#294-至多包含-k-个不同字符的最长子串) | 第 294 名 · 14 次 | [力扣 340](https://leetcode.cn/problems/longest-substring-with-at-most-k-distinct-characters/) | [关联题](https://programmercarl.com/hot100/0003.longest-substring-without-repeating-characters.html) |
| [295 验证回文字符串 Ⅱ](#295-验证回文字符串-ⅱ) | 第 295 名 · 14 次 | [力扣 680](https://leetcode.cn/problems/valid-palindrome-ii/) | — |
| [296 有序链表转换二叉搜索树](#296-有序链表转换二叉搜索树) | 第 296 名 · 14 次 | [力扣 109](https://leetcode.cn/problems/convert-sorted-list-to-binary-search-tree/) | [关联题](https://programmercarl.com/algo/binary-tree/0108-convert-sorted-array-to-binary-search-tree.html) |
| [297 合并二叉树](#297-合并二叉树) | 第 297 名 · 14 次 | [力扣 617](https://leetcode.cn/problems/merge-two-binary-trees/) | [题解](https://programmercarl.com/algo/binary-tree/0617-merge-two-binary-trees.html) |
| [298 反转链表](#298-反转链表) | 第 298 名 · 14 次 | [力扣 LCR 141](https://leetcode.cn/problems/fan-zhuan-lian-biao-lcof/) | [关联题](https://programmercarl.com/algo/linked-list/0206-reverse-linked-list.html) |
| [299 汉诺塔问题](#299-汉诺塔问题) | 第 299 名 · 14 次 | [力扣 面试题 08.06](https://leetcode.cn/problems/hanota-lcci/) | — |
| [300 搜索旋转数组](#300-搜索旋转数组) | 第 300 名 · 14 次 | [力扣 面试题 10.03](https://leetcode.cn/problems/search-rotate-array-lcci/) | [关联题](https://programmercarl.com/hot100/0033.search-in-rotated-sorted-array.html) |
| [301 山脉数组中查找目标值](#301-山脉数组中查找目标值) | 第 301 名 · 14 次 | [力扣 1095](https://leetcode.cn/problems/find-in-mountain-array/) | — |
| [302 复杂链表的复制](#302-复杂链表的复制) | 第 302 名 · 14 次 | [力扣 LCR 154](https://leetcode.cn/problems/fu-za-lian-biao-de-fu-zhi-lcof/) | [关联题](https://programmercarl.com/hot100/0138.copy-list-with-random-pointer.html) |
| [303 划分为k个相等的子集](#303-划分为k个相等的子集) | 第 303 名 · 13 次 | [力扣 698](https://leetcode.cn/problems/partition-to-k-equal-sum-subsets/) | — |
| [304 两数相除](#304-两数相除) | 第 304 名 · 13 次 | [力扣 29](https://leetcode.cn/problems/divide-two-integers/) | — |
| [305 三个数的最大乘积](#305-三个数的最大乘积) | 第 305 名 · 13 次 | [力扣 628](https://leetcode.cn/problems/maximum-product-of-three-numbers/) | — |
| [306 文本左右对齐](#306-文本左右对齐) | 第 306 名 · 13 次 | [力扣 68](https://leetcode.cn/problems/text-justification/) | — |
| [307 分数到小数](#307-分数到小数) | 第 307 名 · 13 次 | [力扣 166](https://leetcode.cn/problems/fraction-to-recurring-decimal/) | — |
| [308 行星碰撞](#308-行星碰撞) | 第 308 名 · 13 次 | [力扣 735](https://leetcode.cn/problems/asteroid-collision/) | — |
| [309 最大间距](#309-最大间距) | 第 309 名 · 13 次 | [力扣 164](https://leetcode.cn/problems/maximum-gap/) | — |
| [310 第k个排列](#310-第k个排列) | 第 310 名 · 13 次 | [力扣 60](https://leetcode.cn/problems/permutation-sequence/) | — |
| [311 戳气球](#311-戳气球) | 第 311 名 · 13 次 | [力扣 312](https://leetcode.cn/problems/burst-balloons/) | — |
| [312 递增的三元子序列](#312-递增的三元子序列) | 第 312 名 · 13 次 | [力扣 334](https://leetcode.cn/problems/increasing-triplet-subsequence/) | — |
| [313 千位分隔数](#313-千位分隔数) | 第 313 名 · 13 次 | [力扣 1556](https://leetcode.cn/problems/thousand-separator/) | — |
| [314 阶乘后的零](#314-阶乘后的零) | 第 314 名 · 13 次 | [力扣 172](https://leetcode.cn/problems/factorial-trailing-zeroes/) | — |
| [315 打开转盘锁](#315-打开转盘锁) | 第 315 名 · 13 次 | [力扣 752](https://leetcode.cn/problems/open-the-lock/) | — |
| [316 省份数量（原朋友圈）](#316-省份数量原朋友圈) | 第 316 名 · 13 次 | [力扣 547](https://leetcode.cn/problems/number-of-provinces/) | — |
| [317 找出字符串中第一个匹配项的下标](#317-找出字符串中第一个匹配项的下标) | 第 317 名 · 13 次 | [力扣 28](https://leetcode.cn/problems/find-the-index-of-the-first-occurrence-in-a-string/) | [题解](https://programmercarl.com/algo/string/0028-find-the-index-of-the-first-occurrence-in-a-string.html) |
| [318 栈的压入、弹出序列](#318-栈的压入弹出序列) | 第 318 名 · 13 次 | [力扣 LCR 148](https://leetcode.cn/problems/zhan-de-ya-ru-dan-chu-xu-lie-lcof/) | — |
| [319 重建二叉树](#319-重建二叉树) | 第 319 名 · 13 次 | [力扣 LCR 124](https://leetcode.cn/problems/zhong-jian-er-cha-shu-lcof/) | [关联题](https://programmercarl.com/hot100/0105.construct-binary-tree-from-preorder-and-inorder-traversal.html) |
| [320 第一个只出现一次的字符](#320-第一个只出现一次的字符) | 第 320 名 · 12 次 | [力扣 LCR 169](https://leetcode.cn/problems/di-yi-ge-zhi-chu-xian-yi-ci-de-zi-fu-lcof/) | — |
| [321 用最少数量的箭引爆气球](#321-用最少数量的箭引爆气球) | 第 321 名 · 12 次 | [力扣 452](https://leetcode.cn/problems/minimum-number-of-arrows-to-burst-balloons/) | [题解](https://programmercarl.com/algo/greedy/0452-minimum-number-of-arrows-to-burst-balloons.html) |
| [322 LRU缓存](#322-lru缓存) | 第 322 名 · 12 次 | [力扣 面试题 16.25](https://leetcode.cn/problems/lru-cache-lcci/) | [关联题](https://programmercarl.com/hot100/0146.lru-cache.html) |
| [323 单词接龙](#323-单词接龙) | 第 323 名 · 12 次 | [力扣 127](https://leetcode.cn/problems/word-ladder/) | [题解](https://programmercarl.com/algo/other/0127-word-ladder.html) |
| [324 最短无序连续子数组](#324-最短无序连续子数组) | 第 324 名 · 12 次 | [力扣 581](https://leetcode.cn/problems/shortest-unsorted-continuous-subarray/) | — |
| [325 恢复二叉搜索树](#325-恢复二叉搜索树) | 第 325 名 · 12 次 | [力扣 99](https://leetcode.cn/problems/recover-binary-search-tree/) | — |
| [326 只出现一次的数字 II](#326-只出现一次的数字-ii) | 第 326 名 · 12 次 | [力扣 137](https://leetcode.cn/problems/single-number-ii/) | — |
| [327 数组中的最长山脉](#327-数组中的最长山脉) | 第 327 名 · 12 次 | [力扣 845](https://leetcode.cn/problems/longest-mountain-in-array/) | — |
| [328 基本计算器 III](#328-基本计算器-iii) | 第 328 名 · 12 次 | [力扣 772](https://leetcode.cn/problems/basic-calculator-iii/) | — |
| [329 矩形重叠](#329-矩形重叠) | 第 329 名 · 12 次 | [力扣 836](https://leetcode.cn/problems/rectangle-overlap/) | — |
| [330 预测赢家](#330-预测赢家) | 第 330 名 · 12 次 | [力扣 486](https://leetcode.cn/problems/predict-the-winner/) | — |
| [331 找到 K 个最接近的元素](#331-找到-k-个最接近的元素) | 第 331 名 · 12 次 | [力扣 658](https://leetcode.cn/problems/find-k-closest-elements/) | — |
| [332 快乐数](#332-快乐数) | 第 332 名 · 12 次 | [力扣 202](https://leetcode.cn/problems/happy-number/) | [题解](https://programmercarl.com/algo/hash-table/0202-happy-number.html) |
| [333 计算右侧小于当前元素的个数](#333-计算右侧小于当前元素的个数) | 第 333 名 · 12 次 | [力扣 315](https://leetcode.cn/problems/count-of-smaller-numbers-after-self/) | — |
| [334 让字符串成为回文串的最少插入次数](#334-让字符串成为回文串的最少插入次数) | 第 334 名 · 12 次 | [力扣 1312](https://leetcode.cn/problems/minimum-insertion-steps-to-make-a-string-palindrome/) | — |
| [335 接雨水 II](#335-接雨水-ii) | 第 335 名 · 12 次 | [力扣 407](https://leetcode.cn/problems/trapping-rain-water-ii/) | — |
| [336 字符串相减](#336-字符串相减) | 第 336 名 · 12 次 · 补充题21 | [力扣练习 415](https://leetcode.cn/problems/add-strings/) | — |
| [337 字符串的排列](#337-字符串的排列) | 第 337 名 · 12 次 | [力扣 LCR 157](https://leetcode.cn/problems/zi-fu-chuan-de-pai-lie-lcof/) | — |
| [338 把数字翻译成字符串](#338-把数字翻译成字符串) | 第 338 名 · 12 次 | [力扣 LCR 165](https://leetcode.cn/problems/ba-shu-zi-fan-yi-cheng-zi-fu-chuan-lcof/) | — |
| [339 八皇后](#339-八皇后) | 第 339 名 · 12 次 | [力扣 面试题 08.12](https://leetcode.cn/problems/eight-queens-lcci/) | — |
| [340 Excel表列序号](#340-excel表列序号) | 第 340 名 · 12 次 | [力扣 171](https://leetcode.cn/problems/excel-sheet-column-number/) | — |
| [341 旋转矩阵](#341-旋转矩阵) | 第 341 名 · 11 次 | [力扣 面试题 01.07](https://leetcode.cn/problems/rotate-matrix-lcci/) | [关联题](https://programmercarl.com/hot100/0048.rotate-image.html) |
| [342 填充每个节点的下一个右侧节点指针 II](#342-填充每个节点的下一个右侧节点指针-ii) | 第 342 名 · 11 次 | [力扣 117](https://leetcode.cn/problems/populating-next-right-pointers-in-each-node-ii/) | [题解](https://programmercarl.com/algo/binary-tree/0102-binary-tree-level-order-traversal.html#_117-%E5%A1%AB%E5%85%85%E6%AF%8F%E4%B8%AA%E8%8A%82%E7%82%B9%E7%9A%84%E4%B8%8B%E4%B8%80%E4%B8%AA%E5%8F%B3%E4%BE%A7%E8%8A%82%E7%82%B9%E6%8C%87%E9%92%88ii) |
| [343 设计跳表](#343-设计跳表) | 第 343 名 · 11 次 | [力扣 1206](https://leetcode.cn/problems/design-skiplist/) | — |
| [344 克隆图](#344-克隆图) | 第 344 名 · 11 次 | [力扣 133](https://leetcode.cn/problems/clone-graph/) | — |
| [345 区间列表的交集](#345-区间列表的交集) | 第 345 名 · 11 次 | [力扣 986](https://leetcode.cn/problems/interval-list-intersections/) | — |
| [346 和为s的连续正数序列](#346-和为s的连续正数序列) | 第 346 名 · 11 次 | [力扣 LCR 180](https://leetcode.cn/problems/he-wei-sde-lian-xu-zheng-shu-xu-lie-lcof/) | — |
| [347 按奇偶排序数组](#347-按奇偶排序数组) | 第 347 名 · 11 次 | [力扣 905](https://leetcode.cn/problems/sort-array-by-parity/) | — |
| [348 有效的数独](#348-有效的数独) | 第 348 名 · 11 次 | [力扣 36](https://leetcode.cn/problems/valid-sudoku/) | — |
| [349 杨辉三角](#349-杨辉三角) | 第 349 名 · 11 次 | [力扣 118](https://leetcode.cn/problems/pascals-triangle/) | [题解](https://programmercarl.com/hot100/0118.pascals-triangle.html) |
| [350 矩阵置零](#350-矩阵置零) | 第 350 名 · 11 次 | [力扣 73](https://leetcode.cn/problems/set-matrix-zeroes/) | [题解](https://programmercarl.com/hot100/0073.set-matrix-zeroes.html) |
| [351 132模式](#351-132模式) | 第 351 名 · 11 次 | [力扣 456](https://leetcode.cn/problems/132-pattern/) | — |
| [352 子数组的最小值之和](#352-子数组的最小值之和) | 第 352 名 · 11 次 | [力扣 907](https://leetcode.cn/problems/sum-of-subarray-minimums/) | — |
| [353 直线上最多的点数](#353-直线上最多的点数) | 第 353 名 · 11 次 | [力扣 149](https://leetcode.cn/problems/max-points-on-a-line/) | — |
| [354 N叉树的层序遍历](#354-n叉树的层序遍历) | 第 354 名 · 11 次 | [力扣 429](https://leetcode.cn/problems/n-ary-tree-level-order-traversal/) | [题解](https://programmercarl.com/algo/binary-tree/0102-binary-tree-level-order-traversal.html#_429-n%E5%8F%89%E6%A0%91%E7%9A%84%E5%B1%82%E5%BA%8F%E9%81%8D%E5%8E%86) |
| [355 根据前序和后序遍历构造二叉树](#355-根据前序和后序遍历构造二叉树) | 第 355 名 · 10 次 | [力扣 889](https://leetcode.cn/problems/construct-binary-tree-from-preorder-and-postorder-traversal/) | — |
| [356 串联所有单词的子串](#356-串联所有单词的子串) | 第 356 名 · 10 次 | [力扣 30](https://leetcode.cn/problems/substring-with-concatenation-of-all-words/) | — |
| [357 单词拆分 II](#357-单词拆分-ii) | 第 357 名 · 10 次 | [力扣 140](https://leetcode.cn/problems/word-break-ii/) | — |
| [358 元素和为目标值的子矩阵数量](#358-元素和为目标值的子矩阵数量) | 第 358 名 · 10 次 | [力扣 1074](https://leetcode.cn/problems/number-of-submatrices-that-sum-to-target/) | — |
| [359 重构字符串](#359-重构字符串) | 第 359 名 · 10 次 | [力扣 767](https://leetcode.cn/problems/reorganize-string/) | — |
| [360 n个骰子的点数](#360-n个骰子的点数) | 第 360 名 · 10 次 | [力扣 LCR 185](https://leetcode.cn/problems/nge-tou-zi-de-dian-shu-lcof/) | — |
| [361 会议室](#361-会议室) | 第 361 名 · 10 次 | [力扣 252](https://leetcode.cn/problems/meeting-rooms/) | — |
| [362 爱吃香蕉的珂珂](#362-爱吃香蕉的珂珂) | 第 362 名 · 10 次 | [力扣 875](https://leetcode.cn/problems/koko-eating-bananas/) | — |
| [363 插入区间](#363-插入区间) | 第 363 名 · 10 次 | [力扣 57](https://leetcode.cn/problems/insert-interval/) | — |
| [364 判断子序列](#364-判断子序列) | 第 364 名 · 10 次 | [力扣 392](https://leetcode.cn/problems/is-subsequence/) | [题解](https://programmercarl.com/algo/dynamic-programming/0392-is-subsequence.html) |
| [365 最长回文串](#365-最长回文串) | 第 365 名 · 10 次 | [力扣 409](https://leetcode.cn/problems/longest-palindrome/) | — |
| [366 根据字符出现频率排序](#366-根据字符出现频率排序) | 第 366 名 · 10 次 | [力扣 451](https://leetcode.cn/problems/sort-characters-by-frequency/) | — |
| [367 1～n整数中1出现的次数](#367-1n整数中1出现的次数) | 第 367 名 · 10 次 | [力扣 LCR 162](https://leetcode.cn/problems/1nzheng-shu-zhong-1chu-xian-de-ci-shu-lcof/) | — |
| [368 矩形面积](#368-矩形面积) | 第 368 名 · 10 次 | [力扣 223](https://leetcode.cn/problems/rectangle-area/) | — |
| [369 二进制求和](#369-二进制求和) | 第 369 名 · 10 次 | [力扣 67](https://leetcode.cn/problems/add-binary/) | — |
| [370 矩阵中的路径](#370-矩阵中的路径) | 第 370 名 · 10 次 | [力扣 LCR 129](https://leetcode.cn/problems/ju-zhen-zhong-de-lu-jing-lcof/) | [关联题](https://programmercarl.com/hot100/0079.word-search.html) |
| [371 剪绳子](#371-剪绳子) | 第 371 名 · 10 次 | [力扣 LCR 131](https://leetcode.cn/problems/jian-sheng-zi-lcof/) | [关联题](https://programmercarl.com/algo/dynamic-programming/0343-integer-break.html) |
| [372 数字转换为十六进制数](#372-数字转换为十六进制数) | 第 372 名 · 10 次 | [力扣 405](https://leetcode.cn/problems/convert-a-number-to-hexadecimal/) | — |
| [373 计算数组的小和](#373-计算数组的小和) | 第 373 名 · 10 次 · 补充题8 | [力扣练习 315](https://leetcode.cn/problems/count-of-smaller-numbers-after-self/) | — |
| [374 二叉搜索树的最小绝对差](#374-二叉搜索树的最小绝对差) | 第 374 名 · 9 次 | [力扣 530](https://leetcode.cn/problems/minimum-absolute-difference-in-bst/) | [题解](https://programmercarl.com/algo/binary-tree/0530-minimum-absolute-difference-in-bst.html) |
| [375 原子的数量](#375-原子的数量) | 第 375 名 · 9 次 | [力扣 726](https://leetcode.cn/problems/number-of-atoms/) | — |
| [376 2的幂](#376-2的幂) | 第 376 名 · 9 次 | [力扣 231](https://leetcode.cn/problems/power-of-two/) | — |
| [377 整数转换英文表示](#377-整数转换英文表示) | 第 377 名 · 9 次 | [力扣 273](https://leetcode.cn/problems/integer-to-english-words/) | — |
| [378 拼接最大数](#378-拼接最大数) | 第 378 名 · 9 次 | [力扣 321](https://leetcode.cn/problems/create-maximum-number/) | — |
| [379 O(1) 时间插入、删除和获取随机元素 - 允许重复](#379-o1-时间插入删除和获取随机元素---允许重复) | 第 379 名 · 9 次 | [力扣 381](https://leetcode.cn/problems/insert-delete-getrandom-o1-duplicates-allowed/) | — |
| [380 中文数字转阿拉伯数字](#380-中文数字转阿拉伯数字) | 第 380 名 · 9 次 · 补充题13 | [力扣练习 273](https://leetcode.cn/problems/integer-to-english-words/) | — |
| [381 删除注释](#381-删除注释) | 第 381 名 · 9 次 | [力扣 722](https://leetcode.cn/problems/remove-comments/) | — |
| [382 最大频率栈](#382-最大频率栈) | 第 382 名 · 9 次 | [力扣 895](https://leetcode.cn/problems/maximum-frequency-stack/) | — |
| [383 山脉数组的峰顶索引](#383-山脉数组的峰顶索引) | 第 383 名 · 9 次 | [力扣 852](https://leetcode.cn/problems/peak-index-in-a-mountain-array/) | — |
| [384 两个有序数组第k小的数](#384-两个有序数组第k小的数) | 第 384 名 · 9 次 · 补充题17 | [力扣练习 4](https://leetcode.cn/problems/median-of-two-sorted-arrays/) | — |
| [385 网格中的最短路径](#385-网格中的最短路径) | 第 385 名 · 9 次 | [力扣 1293](https://leetcode.cn/problems/shortest-path-in-a-grid-with-obstacles-elimination/) | — |
| [386 从链表中删去总和值为零的连续节点](#386-从链表中删去总和值为零的连续节点) | 第 386 名 · 9 次 | [力扣 1171](https://leetcode.cn/problems/remove-zero-sum-consecutive-nodes-from-linked-list/) | — |
| [387 至多包含两个不同字符的最长子串](#387-至多包含两个不同字符的最长子串) | 第 387 名 · 9 次 | [力扣 159](https://leetcode.cn/problems/longest-substring-with-at-most-two-distinct-characters/) | — |
| [388 不用加减乘除做加法](#388-不用加减乘除做加法) | 第 388 名 · 9 次 | [力扣 LCR 190](https://leetcode.cn/problems/bu-yong-jia-jian-cheng-chu-zuo-jia-fa-lcof/) | — |
| [389 二叉搜索树中的插入操作](#389-二叉搜索树中的插入操作) | 第 389 名 · 9 次 | [力扣 701](https://leetcode.cn/problems/insert-into-a-binary-search-tree/) | [题解](https://programmercarl.com/algo/binary-tree/0701-insert-into-a-binary-search-tree.html) |
| [390 替换后的最长重复字符](#390-替换后的最长重复字符) | 第 390 名 · 8 次 | [力扣 424](https://leetcode.cn/problems/longest-repeating-character-replacement/) | — |
| [391 查找和最小的K对数字](#391-查找和最小的k对数字) | 第 391 名 · 8 次 | [力扣 373](https://leetcode.cn/problems/find-k-pairs-with-smallest-sums/) | — |
| [392 森林中的兔子](#392-森林中的兔子) | 第 392 名 · 8 次 | [力扣 781](https://leetcode.cn/problems/rabbits-in-forest/) | — |
| [393 将 x 减到 0 的最小操作数](#393-将-x-减到-0-的最小操作数) | 第 393 名 · 8 次 | [力扣 1658](https://leetcode.cn/problems/minimum-operations-to-reduce-x-to-zero/) | — |
| [394 将数组分成和相等的三个部分](#394-将数组分成和相等的三个部分) | 第 394 名 · 8 次 | [力扣 1013](https://leetcode.cn/problems/partition-array-into-three-parts-with-equal-sum/) | — |
| [395 滑动窗口中位数](#395-滑动窗口中位数) | 第 395 名 · 8 次 | [力扣 480](https://leetcode.cn/problems/sliding-window-median/) | — |
| [396 快照数组](#396-快照数组) | 第 396 名 · 8 次 | [力扣 1146](https://leetcode.cn/problems/snapshot-array/) | — |
| [397 最大栈](#397-最大栈) | 第 397 名 · 8 次 | [力扣 716](https://leetcode.cn/problems/max-stack/) | — |
| [398 四数相加 II](#398-四数相加-ii) | 第 398 名 · 8 次 | [力扣 454](https://leetcode.cn/problems/4sum-ii/) | [题解](https://programmercarl.com/algo/hash-table/0454-4sum-ii.html) |
| [399 环形子数组的最大和](#399-环形子数组的最大和) | 第 399 名 · 8 次 | [力扣 918](https://leetcode.cn/problems/maximum-sum-circular-subarray/) | — |
| [400 搜索插入位置](#400-搜索插入位置) | 第 400 名 · 8 次 | [力扣 35](https://leetcode.cn/problems/search-insert-position/) | [题解](https://programmercarl.com/algo/other/0035-search-insert-position.html) |
| [401 立方根](#401-立方根) | 第 401 名 · 8 次 · 补充题20 | [力扣练习 69](https://leetcode.cn/problems/sqrtx/) | — |
| [402 最短回文串](#402-最短回文串) | 第 402 名 · 8 次 | [力扣 214](https://leetcode.cn/problems/shortest-palindrome/) | — |
| [403 N叉树的最大深度](#403-n叉树的最大深度) | 第 403 名 · 8 次 | [力扣 559](https://leetcode.cn/problems/maximum-depth-of-n-ary-tree/) | [题解](https://programmercarl.com/algo/binary-tree/0104-maximum-depth-of-binary-tree.html#_559-n%E5%8F%89%E6%A0%91%E7%9A%84%E6%9C%80%E5%A4%A7%E6%B7%B1%E5%BA%A6) |
| [404 二叉搜索树迭代器](#404-二叉搜索树迭代器) | 第 404 名 · 8 次 | [力扣 173](https://leetcode.cn/problems/binary-search-tree-iterator/) | — |
| [405 双栈排序](#405-双栈排序) | 第 405 名 · 8 次 · 补充题24 | [力扣练习 面试题 03.05](https://leetcode.cn/problems/sort-of-stacks-lcci/) | — |
| [406 滑动窗口的最大值](#406-滑动窗口的最大值) | 第 406 名 · 8 次 | [力扣 LCR 183](https://leetcode.cn/problems/hua-dong-chuang-kou-de-zui-da-zhi-lcof/) | [关联题](https://programmercarl.com/algo/stack-queue/0239-sliding-window-maximum.html) |
| [407 有效的正方形](#407-有效的正方形) | 第 407 名 · 7 次 | [力扣 593](https://leetcode.cn/problems/valid-square/) | — |
| [408 和等于 k 的最长子数组长度](#408-和等于-k-的最长子数组长度) | 第 408 名 · 7 次 | [力扣 325](https://leetcode.cn/problems/maximum-size-subarray-sum-equals-k/) | — |
| [409 在 D 天内送达包裹的能力](#409-在-d-天内送达包裹的能力) | 第 409 名 · 7 次 | [力扣 1011](https://leetcode.cn/problems/capacity-to-ship-packages-within-d-days/) | — |
| [410 最后一块石头的重量 II](#410-最后一块石头的重量-ii) | 第 410 名 · 7 次 | [力扣 1049](https://leetcode.cn/problems/last-stone-weight-ii/) | [题解](https://programmercarl.com/algo/dynamic-programming/1049-last-stone-weight-ii.html) |
| [411 删除被覆盖区间](#411-删除被覆盖区间) | 第 411 名 · 7 次 | [力扣 1288](https://leetcode.cn/problems/remove-covered-intervals/) | — |
| [412 买卖股票的最佳时机含手续费](#412-买卖股票的最佳时机含手续费) | 第 412 名 · 7 次 | [力扣 714](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-with-transaction-fee/) | [题解](https://programmercarl.com/algo/dynamic-programming/0714-best-time-to-buy-and-sell-stock-with-transaction-fee-dynamic-programming.html) |
| [413 删除链表中的节点](#413-删除链表中的节点) | 第 413 名 · 7 次 | [力扣 237](https://leetcode.cn/problems/delete-node-in-a-linked-list/) | — |
| [414 最小差](#414-最小差) | 第 414 名 · 7 次 | [力扣 面试题 16.06](https://leetcode.cn/problems/smallest-difference-lcci/) | — |
| [415 最长等差数列](#415-最长等差数列) | 第 415 名 · 7 次 | [力扣 1027](https://leetcode.cn/problems/longest-arithmetic-subsequence/) | — |
| [416 打印从1到最大的n位数](#416-打印从1到最大的n位数) | 第 416 名 · 7 次 | [力扣 LCR 135](https://leetcode.cn/problems/da-yin-cong-1dao-zui-da-de-nwei-shu-lcof/) | — |
| [417 数组中两个数的最大异或值](#417-数组中两个数的最大异或值) | 第 417 名 · 7 次 | [力扣 421](https://leetcode.cn/problems/maximum-xor-of-two-numbers-in-an-array/) | — |
| [418 木头切割问题](#418-木头切割问题) | 第 418 名 · 7 次 · 补充题7 | [力扣练习 2226](https://leetcode.cn/problems/maximum-candies-allocated-to-k-children/) | — |
| [419 删除子文件夹](#419-删除子文件夹) | 第 419 名 · 7 次 | [力扣 1233](https://leetcode.cn/problems/remove-sub-folders-from-the-filesystem/) | — |
| [420 返回倒数第 k 个节点](#420-返回倒数第-k-个节点) | 第 420 名 · 7 次 | [力扣 面试题 02.02](https://leetcode.cn/problems/kth-node-from-end-of-list-lcci/) | — |
| [421 学生们参加各科测试的次数](#421-学生们参加各科测试的次数) | 第 421 名 · 7 次 | [力扣 1280](https://leetcode.cn/problems/students-and-examinations/) | — |
| [422 两个数组的交集 II](#422-两个数组的交集-ii) | 第 422 名 · 7 次 | [力扣 350](https://leetcode.cn/problems/intersection-of-two-arrays-ii/) | [关联题](https://programmercarl.com/algo/hash-table/0349-intersection-of-two-arrays.html) |
| [423 杨辉三角 II](#423-杨辉三角-ii) | 第 423 名 · 7 次 | [力扣 119](https://leetcode.cn/problems/pascals-triangle-ii/) | — |
| [424 求区间最小数乘区间和的最大值](#424-求区间最小数乘区间和的最大值) | 第 424 名 · 7 次 · 补充题3 | [力扣练习 1856](https://leetcode.cn/problems/maximum-subarray-min-product/) | — |
| [425 数据流中的第K大元素](#425-数据流中的第k大元素) | 第 425 名 · 7 次 | [力扣 703](https://leetcode.cn/problems/kth-largest-element-in-a-stream/) | — |
| [426 合并两个排序的链表](#426-合并两个排序的链表) | 第 426 名 · 7 次 | [力扣 LCR 142](https://leetcode.cn/problems/he-bing-liang-ge-pai-xu-de-lian-biao-lcof/) | [关联题](https://programmercarl.com/hot100/0021.merge-two-sorted-lists.html) |
| [427 航班预订统计](#427-航班预订统计) | 第 427 名 · 7 次 | [力扣 1109](https://leetcode.cn/problems/corporate-flight-bookings/) | — |
| [428 数据流中的中位数](#428-数据流中的中位数) | 第 428 名 · 7 次 | [力扣 LCR 160](https://leetcode.cn/problems/shu-ju-liu-zhong-de-zhong-wei-shu-lcof/) | [关联题](https://programmercarl.com/hot100/0295.find-median-from-data-stream.html) |
| [429 绝对差不超过限制的最长连续子数组](#429-绝对差不超过限制的最长连续子数组) | 第 429 名 · 7 次 | [力扣 1438](https://leetcode.cn/problems/longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit/) | — |
| [430 二叉树的下一个节点](#430-二叉树的下一个节点) | 第 430 名 · 7 次 · 补充题12 | [力扣练习 面试题 04.06](https://leetcode.cn/problems/successor-lcci/) | — |
| [431 K 个不同整数的子数组](#431-k-个不同整数的子数组) | 第 431 名 · 6 次 | [力扣 992](https://leetcode.cn/problems/subarrays-with-k-different-integers/) | — |
| [432 不同岛屿的数量](#432-不同岛屿的数量) | 第 432 名 · 6 次 | [力扣 694](https://leetcode.cn/problems/number-of-distinct-islands/) | — |
| [433 任务调度器](#433-任务调度器) | 第 433 名 · 6 次 | [力扣 621](https://leetcode.cn/problems/task-scheduler/) | — |
| [434 对链表进行插入排序](#434-对链表进行插入排序) | 第 434 名 · 6 次 | [力扣 147](https://leetcode.cn/problems/insertion-sort-list/) | — |
| [435 单词搜索 II](#435-单词搜索-ii) | 第 435 名 · 6 次 | [力扣 212](https://leetcode.cn/problems/word-search-ii/) | — |
| [436 删掉一个元素以后全为 1 的最长子数组](#436-删掉一个元素以后全为-1-的最长子数组) | 第 436 名 · 6 次 | [力扣 1493](https://leetcode.cn/problems/longest-subarray-of-1s-after-deleting-one-element/) | — |
| [437 最佳买卖股票时机含冷冻期](#437-最佳买卖股票时机含冷冻期) | 第 437 名 · 6 次 | [力扣 309](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-with-cooldown/) | [题解](https://programmercarl.com/algo/dynamic-programming/0309-best-time-to-buy-and-sell-stock-with-cooldown.html) |
| [438 格雷编码](#438-格雷编码) | 第 438 名 · 6 次 | [力扣 89](https://leetcode.cn/problems/gray-code/) | — |
| [439 分裂二叉树的最大乘积](#439-分裂二叉树的最大乘积) | 第 439 名 · 6 次 | [力扣 1339](https://leetcode.cn/problems/maximum-product-of-splitted-binary-tree/) | — |
| [440 重复的DNA序列](#440-重复的dna序列) | 第 440 名 · 6 次 | [力扣 187](https://leetcode.cn/problems/repeated-dna-sequences/) | — |
| [441 为运算表达式设计优先级](#441-为运算表达式设计优先级) | 第 441 名 · 6 次 | [力扣 241](https://leetcode.cn/problems/different-ways-to-add-parentheses/) | — |
| [442 验证二叉树的前序序列化](#442-验证二叉树的前序序列化) | 第 442 名 · 6 次 | [力扣 331](https://leetcode.cn/problems/verify-preorder-serialization-of-a-binary-tree/) | — |
| [443 最长的斐波那契子序列的长度](#443-最长的斐波那契子序列的长度) | 第 443 名 · 6 次 | [力扣 873](https://leetcode.cn/problems/length-of-longest-fibonacci-subsequence/) | — |
| [444 链表随机节点](#444-链表随机节点) | 第 444 名 · 6 次 | [力扣 382](https://leetcode.cn/problems/linked-list-random-node/) | — |
| [445 优势洗牌](#445-优势洗牌) | 第 445 名 · 6 次 | [力扣 870](https://leetcode.cn/problems/advantage-shuffle/) | — |
| [446 寻找重复的子树](#446-寻找重复的子树) | 第 446 名 · 6 次 | [力扣 652](https://leetcode.cn/problems/find-duplicate-subtrees/) | — |
| [447 摆动序列](#447-摆动序列) | 第 447 名 · 6 次 | [力扣 376](https://leetcode.cn/problems/wiggle-subsequence/) | [题解](https://programmercarl.com/algo/greedy/0376-wiggle-subsequence.html) |
| [448 石子游戏](#448-石子游戏) | 第 448 名 · 6 次 | [力扣 877](https://leetcode.cn/problems/stone-game/) | — |
| [449 水壶问题](#449-水壶问题) | 第 449 名 · 6 次 | [力扣 365](https://leetcode.cn/problems/water-and-jug-problem/) | — |
| [450 分割数组](#450-分割数组) | 第 450 名 · 6 次 | [力扣 915](https://leetcode.cn/problems/partition-array-into-disjoint-intervals/) | — |
| [451 第 K 个最小的素数分数](#451-第-k-个最小的素数分数) | 第 451 名 · 6 次 | [力扣 786](https://leetcode.cn/problems/k-th-smallest-prime-fraction/) | — |
| [452 股票的最大利润](#452-股票的最大利润) | 第 452 名 · 6 次 | [力扣 LCR 188](https://leetcode.cn/problems/gu-piao-de-zui-da-li-run-lcof/) | [关联题](https://programmercarl.com/algo/dynamic-programming/0121-best-time-to-buy-and-sell-stock.html) |
| [453 可获得的最大点数](#453-可获得的最大点数) | 第 453 名 · 5 次 | [力扣 1423](https://leetcode.cn/problems/maximum-points-you-can-obtain-from-cards/) | — |
| [454 粉刷房子](#454-粉刷房子) | 第 454 名 · 5 次 | [力扣 256](https://leetcode.cn/problems/paint-house/) | — |
| [455 子树的最大平均值](#455-子树的最大平均值) | 第 455 名 · 5 次 | [力扣 1120](https://leetcode.cn/problems/maximum-average-subtree/) | — |
| [456 H 指数](#456-h-指数) | 第 456 名 · 5 次 | [力扣 274](https://leetcode.cn/problems/h-index/) | — |
| [457 规划兼职工作](#457-规划兼职工作) | 第 457 名 · 5 次 | [力扣 1235](https://leetcode.cn/problems/maximum-profit-in-job-scheduling/) | — |
| [458 二进制矩阵中的最短路径](#458-二进制矩阵中的最短路径) | 第 458 名 · 5 次 | [力扣 1091](https://leetcode.cn/problems/shortest-path-in-binary-matrix/) | — |
| [459 查找常用字符](#459-查找常用字符) | 第 459 名 · 5 次 | [力扣 1002](https://leetcode.cn/problems/find-common-characters/) | [题解](https://programmercarl.com/algo/other/1002-find-common-characters.html) |
| [460 丑数](#460-丑数) | 第 460 名 · 5 次 | [力扣 263](https://leetcode.cn/problems/ugly-number/) | — |
| [461 移除无效的括号](#461-移除无效的括号) | 第 461 名 · 5 次 | [力扣 1249](https://leetcode.cn/problems/minimum-remove-to-make-valid-parentheses/) | — |
| [462 统计封闭岛屿的数目](#462-统计封闭岛屿的数目) | 第 462 名 · 5 次 | [力扣 1254](https://leetcode.cn/problems/number-of-closed-islands/) | [题解](https://programmercarl.com/algo/other/1254-number-of-closed-islands.html) |
| [463 子集 II](#463-子集-ii) | 第 463 名 · 5 次 | [力扣 90](https://leetcode.cn/problems/subsets-ii/) | [题解](https://programmercarl.com/algo/backtracking/0090-subsets-ii.html) |
| [464 三角形的最大周长](#464-三角形的最大周长) | 第 464 名 · 5 次 | [力扣 976](https://leetcode.cn/problems/largest-perimeter-triangle/) | — |
| [465 最低票价](#465-最低票价) | 第 465 名 · 5 次 | [力扣 983](https://leetcode.cn/problems/minimum-cost-for-tickets/) | — |
| [466 给单链表加一](#466-给单链表加一) | 第 466 名 · 5 次 | [力扣 369](https://leetcode.cn/problems/plus-one-linked-list/) | — |
| [467 单调递增的数字](#467-单调递增的数字) | 第 467 名 · 5 次 | [力扣 738](https://leetcode.cn/problems/monotone-increasing-digits/) | [题解](https://programmercarl.com/algo/greedy/0738-monotone-increasing-digits.html) |
| [468 岛屿的周长](#468-岛屿的周长) | 第 468 名 · 5 次 | [力扣 463](https://leetcode.cn/problems/island-perimeter/) | [题解](https://programmercarl.com/algo/other/0463-island-perimeter.html) |
| [469 最长同值路径](#469-最长同值路径) | 第 469 名 · 5 次 | [力扣 687](https://leetcode.cn/problems/longest-univalue-path/) | — |
| [470 最小区间](#470-最小区间) | 第 470 名 · 5 次 | [力扣 632](https://leetcode.cn/problems/smallest-range-covering-elements-from-k-lists/) | — |
| [471 二叉树剪枝](#471-二叉树剪枝) | 第 471 名 · 5 次 | [力扣 814](https://leetcode.cn/problems/binary-tree-pruning/) | — |
| [472 除法求值](#472-除法求值) | 第 472 名 · 5 次 | [力扣 399](https://leetcode.cn/problems/evaluate-division/) | — |
| [473 N皇后 II](#473-n皇后-ii) | 第 473 名 · 5 次 | [力扣 52](https://leetcode.cn/problems/n-queens-ii/) | [题解](https://programmercarl.com/algo/other/0052-n-queens-ii.html) |
| [474 平方数之和](#474-平方数之和) | 第 474 名 · 5 次 | [力扣 633](https://leetcode.cn/problems/sum-of-square-numbers/) | — |
| [475 单词的压缩编码](#475-单词的压缩编码) | 第 475 名 · 5 次 | [力扣 820](https://leetcode.cn/problems/short-encoding-of-words/) | — |
| [476 删除字符串中的所有相邻重复项 II](#476-删除字符串中的所有相邻重复项-ii) | 第 476 名 · 5 次 | [力扣 1209](https://leetcode.cn/problems/remove-all-adjacent-duplicates-in-string-ii/) | — |
| [477 翻转URL字符串里的单词](#477-翻转url字符串里的单词) | 第 477 名 · 5 次 · 补充题11 | [力扣练习 151](https://leetcode.cn/problems/reverse-words-in-a-string/) | [关联题](https://programmercarl.com/algo/string/0151-reverse-words-in-a-string.html) |
| [478 分割回文串 II](#478-分割回文串-ii) | 第 478 名 · 5 次 | [力扣 132](https://leetcode.cn/problems/palindrome-partitioning-ii/) | [题解](https://programmercarl.com/algo/other/0132-palindrome-partitioning-ii.html) |
| [479 同构字符串](#479-同构字符串) | 第 479 名 · 5 次 | [力扣 205](https://leetcode.cn/problems/isomorphic-strings/) | [题解](https://programmercarl.com/algo/other/0205-isomorphic-strings.html) |
| [480 字符串中的第一个唯一字符](#480-字符串中的第一个唯一字符) | 第 480 名 · 5 次 | [力扣 387](https://leetcode.cn/problems/first-unique-character-in-a-string/) | — |
| [481 最小时间差](#481-最小时间差) | 第 481 名 · 5 次 | [力扣 539](https://leetcode.cn/problems/minimum-time-difference/) | — |
| [482 稀疏矩阵的乘法](#482-稀疏矩阵的乘法) | 第 482 名 · 5 次 | [力扣 311](https://leetcode.cn/problems/sparse-matrix-multiplication/) | — |
| [483 火柴拼正方形](#483-火柴拼正方形) | 第 483 名 · 5 次 | [力扣 473](https://leetcode.cn/problems/matchsticks-to-square/) | — |
| [484 旋转字符串](#484-旋转字符串) | 第 484 名 · 5 次 | [力扣 796](https://leetcode.cn/problems/rotate-string/) | — |
| [485 迷路的机器人](#485-迷路的机器人) | 第 485 名 · 5 次 | [力扣 面试题 08.02](https://leetcode.cn/problems/robot-in-a-grid-lcci/) | — |
| [486 对角线遍历 II](#486-对角线遍历-ii) | 第 486 名 · 5 次 | [力扣 1424](https://leetcode.cn/problems/diagonal-traverse-ii/) | — |
| [487 移除元素](#487-移除元素) | 第 487 名 · 5 次 | [力扣 27](https://leetcode.cn/problems/remove-element/) | [题解](https://programmercarl.com/algo/array/0027-remove-element.html) |
| [488 删除给定值的叶子节点](#488-删除给定值的叶子节点) | 第 488 名 · 5 次 | [力扣 1325](https://leetcode.cn/problems/delete-leaves-with-a-given-value/) | — |
| [489 一次编辑](#489-一次编辑) | 第 489 名 · 5 次 | [力扣 面试题 01.05](https://leetcode.cn/problems/one-away-lcci/) | — |
| [490 区域和检索 - 数组不可变](#490-区域和检索---数组不可变) | 第 490 名 · 5 次 | [力扣 303](https://leetcode.cn/problems/range-sum-query-immutable/) | — |
| [491 UTF-8 编码验证](#491-utf-8-编码验证) | 第 491 名 · 5 次 | [力扣 393](https://leetcode.cn/problems/utf-8-validation/) | — |
| [492 递归乘法](#492-递归乘法) | 第 492 名 · 5 次 | [力扣 面试题 08.05](https://leetcode.cn/problems/recursive-mulitply-lcci/) | — |
| [493 找树左下角的值](#493-找树左下角的值) | 第 493 名 · 5 次 | [力扣 513](https://leetcode.cn/problems/find-bottom-left-tree-value/) | [题解](https://programmercarl.com/algo/binary-tree/0513-find-bottom-left-tree-value.html) |
| [494 判断二分图](#494-判断二分图) | 第 494 名 · 5 次 | [力扣 785](https://leetcode.cn/problems/is-graph-bipartite/) | — |
| [495 两个非重叠子数组的最大和](#495-两个非重叠子数组的最大和) | 第 495 名 · 5 次 | [力扣 1031](https://leetcode.cn/problems/maximum-sum-of-two-non-overlapping-subarrays/) | — |
| [496 二进制中1的个数](#496-二进制中1的个数) | 第 496 名 · 5 次 | [力扣 LCR 133](https://leetcode.cn/problems/er-jin-zhi-zhong-1de-ge-shu-lcof/) | — |
| [497 队列的最大值](#497-队列的最大值) | 第 497 名 · 5 次 | [力扣 LCR 184](https://leetcode.cn/problems/dui-lie-de-zui-da-zhi-lcof/) | — |
| [498 序列化和反序列化 N 叉树](#498-序列化和反序列化-n-叉树) | 第 498 名 · 5 次 | [力扣 428](https://leetcode.cn/problems/serialize-and-deserialize-n-ary-tree/) | — |
| [499 翻转单词顺序](#499-翻转单词顺序) | 第 499 名 · 5 次 | [力扣 LCR 181](https://leetcode.cn/problems/fan-zhuan-dan-ci-shun-xu-lcof/) | [关联题](https://programmercarl.com/algo/string/0151-reverse-words-in-a-string.html) |
| [500 左叶子之和](#500-左叶子之和) | 第 500 名 · 5 次 | [力扣 404](https://leetcode.cn/problems/sum-of-left-leaves/) | [题解](https://programmercarl.com/algo/binary-tree/0404-sum-of-left-leaves.html) |
| [501 序列化和反序列化二叉搜索树](#501-序列化和反序列化二叉搜索树) | 第 501 名 · 5 次 | [力扣 449](https://leetcode.cn/problems/serialize-and-deserialize-bst/) | [专题](https://programmercarl.com/algo/binary-tree/binary-tree-basics.html#%E4%BA%8C%E5%8F%89%E6%90%9C%E7%B4%A2%E6%A0%91) |
| [502 最多可以参加的会议数目](#502-最多可以参加的会议数目) | 第 502 名 · 5 次 | [力扣 1353](https://leetcode.cn/problems/maximum-number-of-events-that-can-be-attended/) | — |
| [503 正则表达式匹配](#503-正则表达式匹配) | 第 503 名 · 5 次 | [力扣 LCR 137](https://leetcode.cn/problems/zheng-ze-biao-da-shi-pi-pei-lcof/) | — |
| [504 0～n-1中缺失的数字](#504-0n-1中缺失的数字) | 第 504 名 · 5 次 | [力扣 LCR 173](https://leetcode.cn/problems/que-shi-de-shu-zi-lcof/) | [关联题](https://programmercarl.com/algo/array/0704-binary-search.html) |
| [505 求众数 II](#505-求众数-ii) | 第 505 名 · 4 次 | [力扣 229](https://leetcode.cn/problems/majority-element-ii/) | [关联题](https://programmercarl.com/hot100/0169.majority-element.html) |
| [506 删除一次得到子数组最大和](#506-删除一次得到子数组最大和) | 第 506 名 · 4 次 | [力扣 1186](https://leetcode.cn/problems/maximum-subarray-sum-with-one-deletion/) | [关联题](https://programmercarl.com/algo/greedy/0053-maximum-subarray.html) |
| [507 颜色交替的最短路径](#507-颜色交替的最短路径) | 第 507 名 · 4 次 | [力扣 1129](https://leetcode.cn/problems/shortest-path-with-alternating-colors/) | [专题](https://programmercarl.com/algo/graph/breadth-first-search-basics.html) |
| [508 乘积小于K的子数组](#508-乘积小于k的子数组) | 第 508 名 · 4 次 | [力扣 713](https://leetcode.cn/problems/subarray-product-less-than-k/) | [关联题](https://programmercarl.com/algo/array/0209-minimum-size-subarray-sum.html) |
| [509 最小高度树](#509-最小高度树) | 第 509 名 · 4 次 | [力扣 310](https://leetcode.cn/problems/minimum-height-trees/) | [专题](https://programmercarl.com/algo/graph/breadth-first-search-basics.html) |
| [510 从英文中重建数字](#510-从英文中重建数字) | 第 510 名 · 4 次 | [力扣 423](https://leetcode.cn/problems/reconstruct-original-digits-from-english/) | [关联题](https://programmercarl.com/algo/hash-table/0242-valid-anagram.html) |
| [511 最少交换次数来组合所有的 1](#511-最少交换次数来组合所有的-1) | 第 511 名 · 4 次 | [力扣 1151](https://leetcode.cn/problems/minimum-swaps-to-group-all-1s-together/) | — |
| [512 车队](#512-车队) | 第 512 名 · 4 次 | [力扣 853](https://leetcode.cn/problems/car-fleet/) | — |
| [513 把字符串转换成整数](#513-把字符串转换成整数) | 第 513 名 · 4 次 | [力扣 LCR 192](https://leetcode.cn/problems/ba-zi-fu-chuan-zhuan-huan-cheng-zheng-shu-lcof/) | — |
| [514 不同的子序列 II](#514-不同的子序列-ii) | 第 514 名 · 4 次 | [力扣 940](https://leetcode.cn/problems/distinct-subsequences-ii/) | — |
| [515 扁平化嵌套列表迭代器](#515-扁平化嵌套列表迭代器) | 第 515 名 · 4 次 | [力扣 341](https://leetcode.cn/problems/flatten-nested-list-iterator/) | — |
| [516 救生艇](#516-救生艇) | 第 516 名 · 4 次 | [力扣 881](https://leetcode.cn/problems/boats-to-save-people/) | — |
| [517 删除与获得点数](#517-删除与获得点数) | 第 517 名 · 4 次 | [力扣 740](https://leetcode.cn/problems/delete-and-earn/) | [关联题](https://programmercarl.com/algo/dynamic-programming/0198-house-robber.html) |
| [518 不相交的线](#518-不相交的线) | 第 518 名 · 4 次 | [力扣 1035](https://leetcode.cn/problems/uncrossed-lines/) | [题解](https://programmercarl.com/algo/dynamic-programming/1035-uncrossed-lines.html) |
| [519 分发饼干](#519-分发饼干) | 第 519 名 · 4 次 | [力扣 455](https://leetcode.cn/problems/assign-cookies/) | [题解](https://programmercarl.com/algo/greedy/0455-assign-cookies.html) |
| [520 反转每对括号间的子串](#520-反转每对括号间的子串) | 第 520 名 · 4 次 | [力扣 1190](https://leetcode.cn/problems/reverse-substrings-between-each-pair-of-parentheses/) | — |
| [521 合并两个链表](#521-合并两个链表) | 第 521 名 · 4 次 | [力扣 1669](https://leetcode.cn/problems/merge-in-between-linked-lists/) | — |
| [522 最小跳跃次数](#522-最小跳跃次数) | 第 522 名 · 4 次 | [力扣 LCP 09](https://leetcode.cn/problems/zui-xiao-tiao-yue-ci-shu/) | — |
| [523 第三大的数](#523-第三大的数) | 第 523 名 · 4 次 | [力扣 414](https://leetcode.cn/problems/third-maximum-number/) | — |
| [524 第 k 个缺失的正整数](#524-第-k-个缺失的正整数) | 第 524 名 · 4 次 | [力扣 1539](https://leetcode.cn/problems/kth-missing-positive-number/) | — |
| [525 有效数字](#525-有效数字) | 第 525 名 · 4 次 | [力扣 65](https://leetcode.cn/problems/valid-number/) | — |
| [526 翻转等价二叉树](#526-翻转等价二叉树) | 第 526 名 · 4 次 | [力扣 951](https://leetcode.cn/problems/flip-equivalent-binary-trees/) | — |
| [527 可能的二分法](#527-可能的二分法) | 第 527 名 · 4 次 | [力扣 886](https://leetcode.cn/problems/possible-bipartition/) | — |
| [528 给定数字能组成的最大时间](#528-给定数字能组成的最大时间) | 第 528 名 · 4 次 | [力扣 949](https://leetcode.cn/problems/largest-time-for-given-digits/) | — |
| [529 链表相交](#529-链表相交) | 第 529 名 · 4 次 | [力扣 面试题 02.07](https://leetcode.cn/problems/intersection-of-two-linked-lists-lcci/) | [关联题](https://programmercarl.com/hot100/0160.intersection-of-two-linked-lists.html) |
| [530 使用最小花费爬楼梯](#530-使用最小花费爬楼梯) | 第 530 名 · 4 次 | [力扣 746](https://leetcode.cn/problems/min-cost-climbing-stairs/) | [题解](https://programmercarl.com/algo/dynamic-programming/0746-min-cost-climbing-stairs.html) |
| [531 随机数索引](#531-随机数索引) | 第 531 名 · 4 次 | [力扣 398](https://leetcode.cn/problems/random-pick-index/) | — |
| [532 交替打印字符串](#532-交替打印字符串) | 第 532 名 · 4 次 | [力扣 1195](https://leetcode.cn/problems/fizz-buzz-multithreaded/) | — |
| [533 节点与其祖先之间的最大差值](#533-节点与其祖先之间的最大差值) | 第 533 名 · 4 次 | [力扣 1026](https://leetcode.cn/problems/maximum-difference-between-node-and-ancestor/) | — |
| [534 Nim 游戏](#534-nim-游戏) | 第 534 名 · 4 次 | [力扣 292](https://leetcode.cn/problems/nim-game/) | — |
| [535 最后一个单词的长度](#535-最后一个单词的长度) | 第 535 名 · 4 次 | [力扣 58](https://leetcode.cn/problems/length-of-last-word/) | — |
| [536 二叉树的垂序遍历](#536-二叉树的垂序遍历) | 第 536 名 · 4 次 | [力扣 987](https://leetcode.cn/problems/vertical-order-traversal-of-a-binary-tree/) | — |
| [537 连续整数求和](#537-连续整数求和) | 第 537 名 · 4 次 | [力扣 829](https://leetcode.cn/problems/consecutive-numbers-sum/) | — |
| [538 计算器](#538-计算器) | 第 538 名 · 4 次 | [力扣 面试题 16.26](https://leetcode.cn/problems/calculator-lcci/) | — |
| [539 交替打印FooBar](#539-交替打印foobar) | 第 539 名 · 4 次 | [力扣 1115](https://leetcode.cn/problems/print-foobar-alternately/) | — |
| [540 火星词典](#540-火星词典) | 第 540 名 · 4 次 | [力扣 269](https://leetcode.cn/problems/alien-dictionary/) | — |
| [541 最长单词](#541-最长单词) | 第 541 名 · 4 次 | [力扣 面试题 17.15](https://leetcode.cn/problems/longest-word-lcci/) | — |
| [542 飞机座位分配概率](#542-飞机座位分配概率) | 第 542 名 · 4 次 | [力扣 1227](https://leetcode.cn/problems/airplane-seat-assignment-probability/) | — |
| [543 自定义字符串排序](#543-自定义字符串排序) | 第 543 名 · 4 次 | [力扣 791](https://leetcode.cn/problems/custom-sort-string/) | — |
| [544 填充每个节点的下一个右侧节点指针](#544-填充每个节点的下一个右侧节点指针) | 第 544 名 · 4 次 | [力扣 116](https://leetcode.cn/problems/populating-next-right-pointers-in-each-node/) | [题解](https://programmercarl.com/algo/other/0116-populating-next-right-pointers-in-each-node.html) |
| [545 数组的度](#545-数组的度) | 第 545 名 · 4 次 | [力扣 697](https://leetcode.cn/problems/degree-of-an-array/) | — |
| [546 数组的均值分割](#546-数组的均值分割) | 第 546 名 · 4 次 | [力扣 805](https://leetcode.cn/problems/split-array-with-same-average/) | — |
| [547 把二叉搜索树转换为累加树](#547-把二叉搜索树转换为累加树) | 第 547 名 · 4 次 | [力扣 538](https://leetcode.cn/problems/convert-bst-to-greater-tree/) | [题解](https://programmercarl.com/algo/binary-tree/0538-convert-bst-to-greater-tree.html) |
| [548 机器人的运动范围](#548-机器人的运动范围) | 第 548 名 · 4 次 | [力扣 LCR 130](https://leetcode.cn/problems/ji-qi-ren-de-yun-dong-fan-wei-lcof/) | — |
| [549 连续差相同的数字](#549-连续差相同的数字) | 第 549 名 · 4 次 | [力扣 967](https://leetcode.cn/problems/numbers-with-same-consecutive-differences/) | — |
| [550 3的幂](#550-3的幂) | 第 550 名 · 4 次 | [力扣 326](https://leetcode.cn/problems/power-of-three/) | — |
| [551 视频拼接](#551-视频拼接) | 第 551 名 · 4 次 | [力扣 1024](https://leetcode.cn/problems/video-stitching/) | — |
| [552 硬币](#552-硬币) | 第 552 名 · 4 次 | [力扣 面试题 08.11](https://leetcode.cn/problems/coin-lcci/) | — |
| [553 单字符重复子串的最大长度](#553-单字符重复子串的最大长度) | 第 553 名 · 4 次 | [力扣 1156](https://leetcode.cn/problems/swap-for-longest-repeated-character-substring/) | — |
| [554 存在重复元素](#554-存在重复元素) | 第 554 名 · 4 次 | [力扣 217](https://leetcode.cn/problems/contains-duplicate/) | — |
| [555 保持城市天际线](#555-保持城市天际线) | 第 555 名 · 4 次 | [力扣 807](https://leetcode.cn/problems/max-increase-to-keep-city-skyline/) | — |
| [556 不同路径 III](#556-不同路径-iii) | 第 556 名 · 4 次 | [力扣 980](https://leetcode.cn/problems/unique-paths-iii/) | — |
| [557 部分排序](#557-部分排序) | 第 557 名 · 4 次 | [力扣 面试题 16.16](https://leetcode.cn/problems/sub-sort-lcci/) | — |
| [558 监控二叉树](#558-监控二叉树) | 第 558 名 · 4 次 | [力扣 968](https://leetcode.cn/problems/binary-tree-cameras/) | [题解](https://programmercarl.com/algo/greedy/0968-binary-tree-cameras.html) |
| [559 按奇偶排序数组 II](#559-按奇偶排序数组-ii) | 第 559 名 · 4 次 | [力扣 922](https://leetcode.cn/problems/sort-array-by-parity-ii/) | [题解](https://programmercarl.com/algo/other/0922-sort-array-by-parity-ii.html) |
| [560 杀死进程](#560-杀死进程) | 第 560 名 · 4 次 | [力扣 582](https://leetcode.cn/problems/kill-process/) | — |
| [561 判断一个点是否在三角形内](#561-判断一个点是否在三角形内) | 第 561 名 · 4 次 · 补充题19 | [力扣练习 812](https://leetcode.cn/problems/largest-triangle-area/) | — |
| [562 摆动排序](#562-摆动排序) | 第 562 名 · 4 次 | [力扣 280](https://leetcode.cn/problems/wiggle-sort/) | — |
| [563 网络延迟时间](#563-网络延迟时间) | 第 563 名 · 4 次 | [力扣 743](https://leetcode.cn/problems/network-delay-time/) | [题解](https://programmercarl.com/algo/other/0743-network-delay-time.html) |
| [564 二叉搜索树中的搜索](#564-二叉搜索树中的搜索) | 第 564 名 · 4 次 | [力扣 700](https://leetcode.cn/problems/search-in-a-binary-search-tree/) | [题解](https://programmercarl.com/algo/binary-tree/0700-search-in-a-binary-search-tree.html) |
| [565 摆动排序 II](#565-摆动排序-ii) | 第 565 名 · 4 次 | [力扣 324](https://leetcode.cn/problems/wiggle-sort-ii/) | — |
| [566 移除链表元素](#566-移除链表元素) | 第 566 名 · 4 次 | [力扣 203](https://leetcode.cn/problems/remove-linked-list-elements/) | [题解](https://programmercarl.com/algo/linked-list/0203-remove-linked-list-elements.html) |
| [567 删除链表的节点](#567-删除链表的节点) | 第 567 名 · 4 次 | [力扣 LCR 136](https://leetcode.cn/problems/shan-chu-lian-biao-de-jie-dian-lcof/) | — |
| [568 不同字符的最小子序列](#568-不同字符的最小子序列) | 第 568 名 · 3 次 | [力扣 1081](https://leetcode.cn/problems/smallest-subsequence-of-distinct-characters/) | — |
| [569 最大人工岛](#569-最大人工岛) | 第 569 名 · 3 次 | [力扣 827](https://leetcode.cn/problems/making-a-large-island/) | [题解](https://programmercarl.com/algo/other/0827-making-a-large-island.html) |
| [570 日期之间隔几天](#570-日期之间隔几天) | 第 570 名 · 3 次 | [力扣 1360](https://leetcode.cn/problems/number-of-days-between-two-dates/) | — |
| [571 消失的两个数字](#571-消失的两个数字) | 第 571 名 · 3 次 | [力扣 面试题 17.19](https://leetcode.cn/problems/missing-two-lcci/) | — |
| [572 最长重复子串](#572-最长重复子串) | 第 572 名 · 3 次 | [力扣 1062](https://leetcode.cn/problems/longest-repeating-substring/) | — |
| [573 搜索推荐系统](#573-搜索推荐系统) | 第 573 名 · 3 次 | [力扣 1268](https://leetcode.cn/problems/search-suggestions-system/) | — |
| [574 一年中的第几天](#574-一年中的第几天) | 第 574 名 · 3 次 | [力扣 1154](https://leetcode.cn/problems/day-of-the-year/) | — |
| [575 二叉搜索树节点最小距离](#575-二叉搜索树节点最小距离) | 第 575 名 · 3 次 | [力扣 783](https://leetcode.cn/problems/minimum-distance-between-bst-nodes/) | — |
| [576 猜数字游戏](#576-猜数字游戏) | 第 576 名 · 3 次 | [力扣 299](https://leetcode.cn/problems/bulls-and-cows/) | — |
| [577 小于 K 的两数之和](#577-小于-k-的两数之和) | 第 577 名 · 3 次 | [力扣 1099](https://leetcode.cn/problems/two-sum-less-than-k/) | — |
| [578 最小体力消耗路径](#578-最小体力消耗路径) | 第 578 名 · 3 次 | [力扣 1631](https://leetcode.cn/problems/path-with-minimum-effort/) | — |
| [579 不含 AAA 或 BBB 的字符串](#579-不含-aaa-或-bbb-的字符串) | 第 579 名 · 3 次 | [力扣 984](https://leetcode.cn/problems/string-without-aaa-or-bbb/) | — |
| [580 搜索旋转排序数组 II](#580-搜索旋转排序数组-ii) | 第 580 名 · 3 次 | [力扣 81](https://leetcode.cn/problems/search-in-rotated-sorted-array-ii/) | — |
| [581 01 矩阵](#581-01-矩阵) | 第 581 名 · 3 次 | [力扣 542](https://leetcode.cn/problems/01-matrix/) | — |
| [582 合并石头的最低成本](#582-合并石头的最低成本) | 第 582 名 · 3 次 | [力扣 1000](https://leetcode.cn/problems/minimum-cost-to-merge-stones/) | — |
| [583 账户合并](#583-账户合并) | 第 583 名 · 3 次 | [力扣 721](https://leetcode.cn/problems/accounts-merge/) | — |
| [584 字母大小写全排列](#584-字母大小写全排列) | 第 584 名 · 3 次 | [力扣 784](https://leetcode.cn/problems/letter-case-permutation/) | — |
| [585 堆箱子](#585-堆箱子) | 第 585 名 · 3 次 | [力扣 面试题 08.13](https://leetcode.cn/problems/pile-box-lcci/) | — |
| [586 灯泡开关](#586-灯泡开关) | 第 586 名 · 3 次 | [力扣 319](https://leetcode.cn/problems/bulb-switcher/) | — |
| [587 矩阵的最大非负积](#587-矩阵的最大非负积) | 第 587 名 · 3 次 | [力扣 1594](https://leetcode.cn/problems/maximum-non-negative-product-in-a-matrix/) | — |
| [588 钥匙和房间](#588-钥匙和房间) | 第 588 名 · 3 次 | [力扣 841](https://leetcode.cn/problems/keys-and-rooms/) | [题解](https://programmercarl.com/algo/other/0841-keys-and-rooms.html) |
| [589 地图分析](#589-地图分析) | 第 589 名 · 3 次 | [力扣 1162](https://leetcode.cn/problems/as-far-from-land-as-possible/) | — |
| [590 K个逆序对数组](#590-k个逆序对数组) | 第 590 名 · 3 次 | [力扣 629](https://leetcode.cn/problems/k-inverse-pairs-array/) | — |
| [591 链表中的下一个更大节点](#591-链表中的下一个更大节点) | 第 591 名 · 3 次 | [力扣 1019](https://leetcode.cn/problems/next-greater-node-in-linked-list/) | [关联题](https://programmercarl.com/algo/monotonic-stack/0496-next-greater-element-i.html) |
| [592 括号的分数](#592-括号的分数) | 第 592 名 · 3 次 | [力扣 856](https://leetcode.cn/problems/score-of-parentheses/) | — |
| [593 下一个更大元素 I](#593-下一个更大元素-i) | 第 593 名 · 3 次 | [力扣 496](https://leetcode.cn/problems/next-greater-element-i/) | [题解](https://programmercarl.com/algo/monotonic-stack/0496-next-greater-element-i.html) |
| [594 统计全为 1 的正方形子矩阵](#594-统计全为-1-的正方形子矩阵) | 第 594 名 · 3 次 | [力扣 1277](https://leetcode.cn/problems/count-square-submatrices-with-all-ones/) | — |
| [595 数字序列中某一位的数字](#595-数字序列中某一位的数字) | 第 595 名 · 3 次 | [力扣 LCR 163](https://leetcode.cn/problems/shu-zi-xu-lie-zhong-mou-yi-wei-de-shu-zi-lcof/) | — |
| [596 最大单词长度乘积](#596-最大单词长度乘积) | 第 596 名 · 3 次 | [力扣 318](https://leetcode.cn/problems/maximum-product-of-word-lengths/) | — |
| [597 解析布尔表达式](#597-解析布尔表达式) | 第 597 名 · 3 次 | [力扣 1106](https://leetcode.cn/problems/parsing-a-boolean-expression/) | — |
| [598 最短的桥](#598-最短的桥) | 第 598 名 · 3 次 | [力扣 934](https://leetcode.cn/problems/shortest-bridge/) | — |
| [599 太平洋大西洋水流问题](#599-太平洋大西洋水流问题) | 第 599 名 · 3 次 | [力扣 417](https://leetcode.cn/problems/pacific-atlantic-water-flow/) | [题解](https://programmercarl.com/algo/other/0417-pacific-atlantic-water-flow.html) |
| [600 找到小镇的法官](#600-找到小镇的法官) | 第 600 名 · 3 次 | [力扣 997](https://leetcode.cn/problems/find-the-town-judge/) | — |
| [601 丑数](#601-丑数) | 第 601 名 · 3 次 | [力扣 LCR 168](https://leetcode.cn/problems/chou-shu-lcof/) | — |
| [602 拼车](#602-拼车) | 第 602 名 · 3 次 | [力扣 1094](https://leetcode.cn/problems/car-pooling/) | — |
| [603 两数之和 IV - 输入 BST](#603-两数之和-iv---输入-bst) | 第 603 名 · 3 次 | [力扣 653](https://leetcode.cn/problems/two-sum-iv-input-is-a-bst/) | — |
| [604 滑动谜题](#604-滑动谜题) | 第 604 名 · 3 次 | [力扣 773](https://leetcode.cn/problems/sliding-puzzle/) | — |
| [605 组合总和 III](#605-组合总和-iii) | 第 605 名 · 3 次 | [力扣 216](https://leetcode.cn/problems/combination-sum-iii/) | [题解](https://programmercarl.com/algo/backtracking/0216-combination-sum-iii.html) |
| [606 最大平均值和的分组](#606-最大平均值和的分组) | 第 606 名 · 3 次 | [力扣 813](https://leetcode.cn/problems/largest-sum-of-averages/) | — |
| [607 反转字符串 II](#607-反转字符串-ii) | 第 607 名 · 3 次 | [力扣 541](https://leetcode.cn/problems/reverse-string-ii/) | [题解](https://programmercarl.com/algo/string/0541-reverse-string-ii.html) |
| [608 两个字符串的删除操作](#608-两个字符串的删除操作) | 第 608 名 · 3 次 | [力扣 583](https://leetcode.cn/problems/delete-operation-for-two-strings/) | [题解](https://programmercarl.com/algo/dynamic-programming/0583-delete-operation-for-two-strings.html) |
| [609 匹配子序列的单词数](#609-匹配子序列的单词数) | 第 609 名 · 3 次 | [力扣 792](https://leetcode.cn/problems/number-of-matching-subsequences/) | — |
| [610 设计哈希集合](#610-设计哈希集合) | 第 610 名 · 3 次 | [力扣 705](https://leetcode.cn/problems/design-hashset/) | — |
| [611 水果成篮](#611-水果成篮) | 第 611 名 · 3 次 | [力扣 904](https://leetcode.cn/problems/fruit-into-baskets/) | — |
| [612 二叉树的垂直遍历](#612-二叉树的垂直遍历) | 第 612 名 · 3 次 | [力扣 314](https://leetcode.cn/problems/binary-tree-vertical-order-traversal/) | — |
| [613 完美矩形](#613-完美矩形) | 第 613 名 · 3 次 | [力扣 391](https://leetcode.cn/problems/perfect-rectangle/) | — |
| [614 迷宫](#614-迷宫) | 第 614 名 · 3 次 | [力扣 490](https://leetcode.cn/problems/the-maze/) | — |
| [615 一和零](#615-一和零) | 第 615 名 · 3 次 | [力扣 474](https://leetcode.cn/problems/ones-and-zeroes/) | [题解](https://programmercarl.com/algo/dynamic-programming/0474-ones-and-zeroes.html) |
| [616 迷宫 II](#616-迷宫-ii) | 第 616 名 · 3 次 | [力扣 505](https://leetcode.cn/problems/the-maze-ii/) | — |
| [617 通过删除字母匹配到字典里最长单词](#617-通过删除字母匹配到字典里最长单词) | 第 617 名 · 3 次 | [力扣 524](https://leetcode.cn/problems/longest-word-in-dictionary-through-deleting/) | — |
| [618 最长字符串链](#618-最长字符串链) | 第 618 名 · 3 次 | [力扣 1048](https://leetcode.cn/problems/longest-string-chain/) | — |
| [619 HTML 实体解析器](#619-html-实体解析器) | 第 619 名 · 3 次 | [力扣 1410](https://leetcode.cn/problems/html-entity-parser/) | — |
| [620 包含所有三种字符的子字符串数目](#620-包含所有三种字符的子字符串数目) | 第 620 名 · 3 次 | [力扣 1358](https://leetcode.cn/problems/number-of-substrings-containing-all-three-characters/) | — |
| [621 单词规律](#621-单词规律) | 第 621 名 · 3 次 | [力扣 290](https://leetcode.cn/problems/word-pattern/) | — |
| [622 克隆 N 叉树](#622-克隆-n-叉树) | 第 622 名 · 3 次 | [力扣 1490](https://leetcode.cn/problems/clone-n-ary-tree/) | — |
| [623 递增子序列](#623-递增子序列) | 第 623 名 · 3 次 | [力扣 491](https://leetcode.cn/problems/non-decreasing-subsequences/) | [题解](https://programmercarl.com/algo/backtracking/0491-non-decreasing-subsequences.html) |
| [624 寻找数组的中心索引](#624-寻找数组的中心索引) | 第 624 名 · 3 次 | [力扣 724](https://leetcode.cn/problems/find-pivot-index/) | [题解](https://programmercarl.com/algo/other/0724-find-pivot-index.html) |
| [625 从上到下打印二叉树 II](#625-从上到下打印二叉树-ii) | 第 625 名 · 3 次 | [力扣 LCR 150](https://leetcode.cn/problems/cong-shang-dao-xia-da-yin-er-cha-shu-ii-lcof/) | — |
| [626 反转字符串中的元音字母](#626-反转字符串中的元音字母) | 第 626 名 · 3 次 | [力扣 345](https://leetcode.cn/problems/reverse-vowels-of-a-string/) | — |
| [627 按序打印](#627-按序打印) | 第 627 名 · 3 次 | [力扣 1114](https://leetcode.cn/problems/print-in-order/) | — |
| [628 最短公共超序列](#628-最短公共超序列) | 第 628 名 · 3 次 | [力扣 1092](https://leetcode.cn/problems/shortest-common-supersequence/) | — |
| [629 最长和谐子序列](#629-最长和谐子序列) | 第 629 名 · 3 次 | [力扣 594](https://leetcode.cn/problems/longest-harmonious-subsequence/) | — |
| [630 重新安排行程](#630-重新安排行程) | 第 630 名 · 3 次 | [力扣 332](https://leetcode.cn/problems/reconstruct-itinerary/) | [题解](https://programmercarl.com/algo/other/0332-reconstruct-itinerary.html) |
| [631 前缀和后缀搜索](#631-前缀和后缀搜索) | 第 631 名 · 3 次 | [力扣 745](https://leetcode.cn/problems/prefix-and-suffix-search/) | — |
| [632 礼物的最大价值](#632-礼物的最大价值) | 第 632 名 · 3 次 | [力扣 LCR 166](https://leetcode.cn/problems/li-wu-de-zui-da-jie-zhi-lcof/) | — |
| [633 可以到达的最远建筑](#633-可以到达的最远建筑) | 第 633 名 · 3 次 | [力扣 1642](https://leetcode.cn/problems/furthest-building-you-can-reach/) | — |
| [634 拼写单词](#634-拼写单词) | 第 634 名 · 3 次 | [力扣 1160](https://leetcode.cn/problems/find-words-that-can-be-formed-by-characters/) | — |
| [635 供暖器](#635-供暖器) | 第 635 名 · 3 次 | [力扣 475](https://leetcode.cn/problems/heaters/) | — |
| [636 到家的最少跳跃次数](#636-到家的最少跳跃次数) | 第 636 名 · 3 次 | [力扣 1654](https://leetcode.cn/problems/minimum-jumps-to-reach-home/) | — |
| [637 树的直径](#637-树的直径) | 第 637 名 · 3 次 | [力扣 1245](https://leetcode.cn/problems/tree-diameter/) | — |
| [638 组合总和 Ⅳ](#638-组合总和-ⅳ) | 第 638 名 · 3 次 | [力扣 377](https://leetcode.cn/problems/combination-sum-iv/) | [题解](https://programmercarl.com/algo/dynamic-programming/0377-combination-sum-iv.html) |
| [639 图像渲染](#639-图像渲染) | 第 639 名 · 3 次 | [力扣 733](https://leetcode.cn/problems/flood-fill/) | — |
| [640 所有可能的路径](#640-所有可能的路径) | 第 640 名 · 3 次 | [力扣 797](https://leetcode.cn/problems/all-paths-from-source-to-target/) | [题解](https://programmercarl.com/algo/other/0797-all-paths-from-source-to-target.html) |
| [641 等差数列划分 II - 子序列](#641-等差数列划分-ii---子序列) | 第 641 名 · 3 次 | [力扣 446](https://leetcode.cn/problems/arithmetic-slices-ii-subsequence/) | — |
| [642 数值的整数次方](#642-数值的整数次方) | 第 642 名 · 3 次 | [力扣 LCR 134](https://leetcode.cn/problems/shu-zhi-de-zheng-shu-ci-fang-lcof/) | — |
| [643 根据身高重建队列](#643-根据身高重建队列) | 第 643 名 · 3 次 | [力扣 406](https://leetcode.cn/problems/queue-reconstruction-by-height/) | [题解](https://programmercarl.com/algo/greedy/0406-queue-reconstruction-by-height.html) |
| [644 在圆内随机生成点](#644-在圆内随机生成点) | 第 644 名 · 3 次 | [力扣 478](https://leetcode.cn/problems/generate-random-point-in-a-circle/) | — |
| [645 最大二叉树](#645-最大二叉树) | 第 645 名 · 3 次 | [力扣 654](https://leetcode.cn/problems/maximum-binary-tree/) | [题解](https://programmercarl.com/algo/binary-tree/0654-maximum-binary-tree.html) |
| [646 员工空闲时间](#646-员工空闲时间) | 第 646 名 · 3 次 | [力扣 759](https://leetcode.cn/problems/employee-free-time/) | — |
| [647 加一](#647-加一) | 第 647 名 · 3 次 | [力扣 66](https://leetcode.cn/problems/plus-one/) | — |
| [648 二维区域和检索 - 矩阵不可变](#648-二维区域和检索---矩阵不可变) | 第 648 名 · 3 次 | [力扣 304](https://leetcode.cn/problems/range-sum-query-2d-immutable/) | — |
| [649 数组中数字出现的次数 II](#649-数组中数字出现的次数-ii) | 第 649 名 · 3 次 | [力扣 LCR 178](https://leetcode.cn/problems/shu-zu-zhong-shu-zi-chu-xian-de-ci-shu-ii-lcof/) | — |
| [650 检查数组对是否可以被 k 整除](#650-检查数组对是否可以被-k-整除) | 第 650 名 · 3 次 | [力扣 1497](https://leetcode.cn/problems/check-if-array-pairs-are-divisible-by-k/) | — |
| [651 构建乘积数组](#651-构建乘积数组) | 第 651 名 · 3 次 | [力扣 LCR 191](https://leetcode.cn/problems/gou-jian-cheng-ji-shu-zu-lcof/) | — |
| [652 字母移位](#652-字母移位) | 第 652 名 · 3 次 | [力扣 848](https://leetcode.cn/problems/shifting-letters/) | — |
| [653 掷骰子的N种方法](#653-掷骰子的n种方法) | 第 653 名 · 3 次 | [力扣 1155](https://leetcode.cn/problems/number-of-dice-rolls-with-target-sum/) | — |
| [654 最接近原点的 K 个点](#654-最接近原点的-k-个点) | 第 654 名 · 3 次 | [力扣 973](https://leetcode.cn/problems/k-closest-points-to-origin/) | — |
| [655 层数最深叶子节点的和](#655-层数最深叶子节点的和) | 第 655 名 · 3 次 | [力扣 1302](https://leetcode.cn/problems/deepest-leaves-sum/) | — |
| [656 36进制减法](#656-36进制减法) | 第 656 名 · 3 次 · 补充题10 | [力扣练习 415](https://leetcode.cn/problems/add-strings/) | — |
| [657 有序数组中的缺失元素](#657-有序数组中的缺失元素) | 第 657 名 · 3 次 | [力扣 1060](https://leetcode.cn/problems/missing-element-in-sorted-array/) | — |
| [658 形成三的最大倍数](#658-形成三的最大倍数) | 第 658 名 · 3 次 | [力扣 1363](https://leetcode.cn/problems/largest-multiple-of-three/) | — |
| [659 寻找最近的回文数](#659-寻找最近的回文数) | 第 659 名 · 3 次 | [力扣 564](https://leetcode.cn/problems/find-the-closest-palindrome/) | — |
| [660 岛屿数量 II](#660-岛屿数量-ii) | 第 660 名 · 3 次 | [力扣 305](https://leetcode.cn/problems/number-of-islands-ii/) | — |
| [661 找到所有数组中消失的数字](#661-找到所有数组中消失的数字) | 第 661 名 · 3 次 | [力扣 448](https://leetcode.cn/problems/find-all-numbers-disappeared-in-an-array/) | — |
| [662 替换空格](#662-替换空格) | 第 662 名 · 3 次 | [力扣 LCR 122](https://leetcode.cn/problems/ti-huan-kong-ge-lcof/) | — |
| [663 颠倒二进制位](#663-颠倒二进制位) | 第 663 名 · 3 次 | [力扣 190](https://leetcode.cn/problems/reverse-bits/) | — |
| [664 反转双向链表](#664-反转双向链表) | 第 664 名 · 3 次 · 补充题18 | [力扣练习 206](https://leetcode.cn/problems/reverse-linked-list/) | [关联题](https://programmercarl.com/algo/linked-list/0206-reverse-linked-list.html) |
| [665 将数组拆分成斐波那契序列](#665-将数组拆分成斐波那契序列) | 第 665 名 · 3 次 | [力扣 842](https://leetcode.cn/problems/split-array-into-fibonacci-sequence/) | — |
| [666 从二叉搜索树到更大和树](#666-从二叉搜索树到更大和树) | 第 666 名 · 3 次 | [力扣 1038](https://leetcode.cn/problems/binary-search-tree-to-greater-sum-tree/) | [关联题](https://programmercarl.com/algo/binary-tree/0538-convert-bst-to-greater-tree.html) |
| [667 字符的最短距离](#667-字符的最短距离) | 第 667 名 · 3 次 | [力扣 821](https://leetcode.cn/problems/shortest-distance-to-a-character/) | — |
| [668 移除重复节点](#668-移除重复节点) | 第 668 名 · 3 次 | [力扣 面试题 02.01](https://leetcode.cn/problems/remove-duplicate-node-lcci/) | — |
| [669 乘法表中第k小的数](#669-乘法表中第k小的数) | 第 669 名 · 3 次 | [力扣 668](https://leetcode.cn/problems/kth-smallest-number-in-multiplication-table/) | — |
| [670 二叉树的深度](#670-二叉树的深度) | 第 670 名 · 3 次 | [力扣 LCR 175](https://leetcode.cn/problems/er-cha-shu-de-shen-du-lcof/) | [关联题](https://programmercarl.com/algo/binary-tree/0104-maximum-depth-of-binary-tree.html) |
| [671 超级次方](#671-超级次方) | 第 671 名 · 2 次 | [力扣 372](https://leetcode.cn/problems/super-pow/) | — |
| [672 比较字符串最小字母出现频次](#672-比较字符串最小字母出现频次) | 第 672 名 · 2 次 | [力扣 1170](https://leetcode.cn/problems/compare-strings-by-frequency-of-the-smallest-character/) | — |
| [673 找出最具竞争力的子序列](#673-找出最具竞争力的子序列) | 第 673 名 · 2 次 | [力扣 1673](https://leetcode.cn/problems/find-the-most-competitive-subsequence/) | — |
| [674 合并排序的数组](#674-合并排序的数组) | 第 674 名 · 2 次 | [力扣 面试题 10.01](https://leetcode.cn/problems/sorted-merge-lcci/) | — |
| [675 完美数](#675-完美数) | 第 675 名 · 2 次 | [力扣 507](https://leetcode.cn/problems/perfect-number/) | — |
| [676 换酒问题](#676-换酒问题) | 第 676 名 · 2 次 | [力扣 1518](https://leetcode.cn/problems/water-bottles/) | — |
| [677 K 站中转内最便宜的航班](#677-k-站中转内最便宜的航班) | 第 677 名 · 2 次 | [力扣 787](https://leetcode.cn/problems/cheapest-flights-within-k-stops/) | [题解](https://programmercarl.com/algo/other/0787-cheapest-flights-within-k-stops.html) |
| [678 寻宝](#678-寻宝) | 第 678 名 · 2 次 | [力扣 LCP 13](https://leetcode.cn/problems/xun-bao/) | — |
| [679 存在重复元素 II](#679-存在重复元素-ii) | 第 679 名 · 2 次 | [力扣 219](https://leetcode.cn/problems/contains-duplicate-ii/) | — |
| [680 翻转子数组得到最大的数组值](#680-翻转子数组得到最大的数组值) | 第 680 名 · 2 次 | [力扣 1330](https://leetcode.cn/problems/reverse-subarray-to-maximize-array-value/) | — |
| [681 圆和矩形是否有重叠](#681-圆和矩形是否有重叠) | 第 681 名 · 2 次 | [力扣 1401](https://leetcode.cn/problems/circle-and-rectangle-overlapping/) | — |
| [682 在每个树行中找最大值](#682-在每个树行中找最大值) | 第 682 名 · 2 次 | [力扣 515](https://leetcode.cn/problems/find-largest-value-in-each-tree-row/) | — |
| [683 扰乱字符串](#683-扰乱字符串) | 第 683 名 · 2 次 | [力扣 87](https://leetcode.cn/problems/scramble-string/) | — |
| [684 角矩形的数量](#684-角矩形的数量) | 第 684 名 · 2 次 | [力扣 750](https://leetcode.cn/problems/number-of-corner-rectangles/) | — |
| [685 满足条件的子序列数目](#685-满足条件的子序列数目) | 第 685 名 · 2 次 | [力扣 1498](https://leetcode.cn/problems/number-of-subsequences-that-satisfy-the-given-sum-condition/) | — |
| [686 阈值距离内邻居最少的城市](#686-阈值距离内邻居最少的城市) | 第 686 名 · 2 次 | [力扣 1334](https://leetcode.cn/problems/find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance/) | [题解](https://programmercarl.com/algo/other/1334-find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance.html) |
| [687 路径和 IV](#687-路径和-iv) | 第 687 名 · 2 次 | [力扣 666](https://leetcode.cn/problems/path-sum-iv/) | — |
| [688 设计一个支持增量操作的栈](#688-设计一个支持增量操作的栈) | 第 688 名 · 2 次 | [力扣 1381](https://leetcode.cn/problems/design-a-stack-with-increment-operation/) | — |
| [689 公平的糖果交换](#689-公平的糖果交换) | 第 689 名 · 2 次 | [力扣 888](https://leetcode.cn/problems/fair-candy-swap/) | — |
| [690 有序数组中出现次数超过25%的元素](#690-有序数组中出现次数超过25的元素) | 第 690 名 · 2 次 | [力扣 1287](https://leetcode.cn/problems/element-appearing-more-than-25-in-sorted-array/) | — |
| [691 最深叶节点的最近公共祖先](#691-最深叶节点的最近公共祖先) | 第 691 名 · 2 次 | [力扣 1123](https://leetcode.cn/problems/lowest-common-ancestor-of-deepest-leaves/) | — |
| [692 制作 m 束花所需的最少天数](#692-制作-m-束花所需的最少天数) | 第 692 名 · 2 次 | [力扣 1482](https://leetcode.cn/problems/minimum-number-of-days-to-make-m-bouquets/) | — |
| [693 优美的排列 II](#693-优美的排列-ii) | 第 693 名 · 2 次 | [力扣 667](https://leetcode.cn/problems/beautiful-arrangement-ii/) | — |
| [694 模拟行走机器人](#694-模拟行走机器人) | 第 694 名 · 2 次 | [力扣 874](https://leetcode.cn/problems/walking-robot-simulation/) | — |
| [695 乘积为正数的最长子数组长度](#695-乘积为正数的最长子数组长度) | 第 695 名 · 2 次 | [力扣 1567](https://leetcode.cn/problems/maximum-length-of-subarray-with-positive-product/) | — |
| [696 验证前序遍历序列二叉搜索树](#696-验证前序遍历序列二叉搜索树) | 第 696 名 · 2 次 | [力扣 255](https://leetcode.cn/problems/verify-preorder-sequence-in-binary-search-tree/) | — |
| [697 大小为 K 且平均值大于等于阈值的子数组数目](#697-大小为-k-且平均值大于等于阈值的子数组数目) | 第 697 名 · 2 次 | [力扣 1343](https://leetcode.cn/problems/number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold/) | — |
| [698 不同的二叉搜索树 II](#698-不同的二叉搜索树-ii) | 第 698 名 · 2 次 | [力扣 95](https://leetcode.cn/problems/unique-binary-search-trees-ii/) | — |
| [699 负二进制数相加](#699-负二进制数相加) | 第 699 名 · 2 次 | [力扣 1073](https://leetcode.cn/problems/adding-two-negabinary-numbers/) | — |
| [700 区间和的个数](#700-区间和的个数) | 第 700 名 · 2 次 | [力扣 327](https://leetcode.cn/problems/count-of-range-sum/) | — |
| [701 交换数字](#701-交换数字) | 第 701 名 · 2 次 | [力扣 面试题 16.01](https://leetcode.cn/problems/swap-numbers-lcci/) | — |
| [702 找出第 k 小的距离对](#702-找出第-k-小的距离对) | 第 702 名 · 2 次 | [力扣 719](https://leetcode.cn/problems/find-k-th-smallest-pair-distance/) | — |
| [703 早餐组合](#703-早餐组合) | 第 703 名 · 2 次 | [力扣 LCP 18](https://leetcode.cn/problems/2vYnGI/) | — |
| [704 最小差值 II](#704-最小差值-ii) | 第 704 名 · 2 次 | [力扣 910](https://leetcode.cn/problems/smallest-range-ii/) | — |
| [705 最大重复子字符串](#705-最大重复子字符串) | 第 705 名 · 2 次 | [力扣 1668](https://leetcode.cn/problems/maximum-repeating-substring/) | — |
| [706 超级丑数](#706-超级丑数) | 第 706 名 · 2 次 | [力扣 313](https://leetcode.cn/problems/super-ugly-number/) | — |
| [707 整数替换](#707-整数替换) | 第 707 名 · 2 次 | [力扣 397](https://leetcode.cn/problems/integer-replacement/) | — |
| [708 二进制链表转整数](#708-二进制链表转整数) | 第 708 名 · 2 次 | [力扣 1290](https://leetcode.cn/problems/convert-binary-number-in-a-linked-list-to-integer/) | — |
| [709 最多能完成排序的块](#709-最多能完成排序的块) | 第 709 名 · 2 次 | [力扣 769](https://leetcode.cn/problems/max-chunks-to-make-sorted/) | — |
| [710 分割链表](#710-分割链表) | 第 710 名 · 2 次 | [力扣 面试题 02.04](https://leetcode.cn/problems/partition-list-lcci/) | — |
| [711 H指数 II](#711-h指数-ii) | 第 711 名 · 2 次 | [力扣 275](https://leetcode.cn/problems/h-index-ii/) | — |
| [712 计算各个位数不同的数字个数](#712-计算各个位数不同的数字个数) | 第 712 名 · 2 次 | [力扣 357](https://leetcode.cn/problems/count-numbers-with-unique-digits/) | — |
| [713 Lisp 语法解析](#713-lisp-语法解析) | 第 713 名 · 2 次 | [力扣 736](https://leetcode.cn/problems/parse-lisp-expression/) | — |
| [714 汉明距离总和](#714-汉明距离总和) | 第 714 名 · 2 次 | [力扣 477](https://leetcode.cn/problems/total-hamming-distance/) | — |
| [715 判断三角形](#715-判断三角形) | 第 715 名 · 2 次 | [力扣 610](https://leetcode.cn/problems/triangle-judgement/) | — |
| [716 马戏团人塔](#716-马戏团人塔) | 第 716 名 · 2 次 | [力扣 面试题 17.08](https://leetcode.cn/problems/circus-tower-lcci/) | — |
| [717 二叉树中的列表](#717-二叉树中的列表) | 第 717 名 · 2 次 | [力扣 1367](https://leetcode.cn/problems/linked-list-in-binary-tree/) | — |
| [718 推箱子](#718-推箱子) | 第 718 名 · 2 次 | [力扣 1263](https://leetcode.cn/problems/minimum-moves-to-move-a-box-to-their-target-location/) | — |
| [719 二叉树最长连续序列](#719-二叉树最长连续序列) | 第 719 名 · 2 次 | [力扣 298](https://leetcode.cn/problems/binary-tree-longest-consecutive-sequence/) | — |
| [720 最低成本联通所有城市](#720-最低成本联通所有城市) | 第 720 名 · 2 次 | [力扣 1135](https://leetcode.cn/problems/connecting-cities-with-minimum-cost/) | — |
| [721 亲密字符串](#721-亲密字符串) | 第 721 名 · 2 次 | [力扣 859](https://leetcode.cn/problems/buddy-strings/) | — |
| [722 打印零与奇偶数](#722-打印零与奇偶数) | 第 722 名 · 2 次 | [力扣 1116](https://leetcode.cn/problems/print-zero-even-odd/) | — |
| [723 字母切换](#723-字母切换) | 第 723 名 · 2 次 | [力扣 1087](https://leetcode.cn/problems/brace-expansion/) | — |
| [724 文件的最长绝对路径](#724-文件的最长绝对路径) | 第 724 名 · 2 次 | [力扣 388](https://leetcode.cn/problems/longest-absolute-file-path/) | — |
| [725 先序遍历构造二叉树](#725-先序遍历构造二叉树) | 第 725 名 · 2 次 | [力扣 1008](https://leetcode.cn/problems/construct-binary-search-tree-from-preorder-traversal/) | — |
| [726 最大三角形面积](#726-最大三角形面积) | 第 726 名 · 2 次 | [力扣 812](https://leetcode.cn/problems/largest-triangle-area/) | — |
| [727 环路检测](#727-环路检测) | 第 727 名 · 2 次 | [力扣 面试题 02.08](https://leetcode.cn/problems/linked-list-cycle-lcci/) | — |
| [728 避免洪水泛滥](#728-避免洪水泛滥) | 第 728 名 · 2 次 | [力扣 1488](https://leetcode.cn/problems/avoid-flood-in-the-city/) | — |
| [729 最短单词距离 II](#729-最短单词距离-ii) | 第 729 名 · 2 次 | [力扣 244](https://leetcode.cn/problems/shortest-word-distance-ii/) | — |
| [730 设计 Excel 求和公式](#730-设计-excel-求和公式) | 第 730 名 · 2 次 | [力扣 631](https://leetcode.cn/problems/design-excel-sum-formula/) | — |
| [731 矩形面积 II](#731-矩形面积-ii) | 第 731 名 · 2 次 | [力扣 850](https://leetcode.cn/problems/rectangle-area-ii/) | — |
| [732 区间子数组个数](#732-区间子数组个数) | 第 732 名 · 2 次 | [力扣 795](https://leetcode.cn/problems/number-of-subarrays-with-bounded-maximum/) | — |
| [733 有多少小于当前数字的数字](#733-有多少小于当前数字的数字) | 第 733 名 · 2 次 | [力扣 1365](https://leetcode.cn/problems/how-many-numbers-are-smaller-than-the-current-number/) | [题解](https://programmercarl.com/algo/other/1365-how-many-numbers-are-smaller-than-the-current-number.html) |
| [734 统计「优美子数组」](#734-统计优美子数组) | 第 734 名 · 2 次 | [力扣 1248](https://leetcode.cn/problems/count-number-of-nice-subarrays/) | — |
| [735 飞地的数量](#735-飞地的数量) | 第 735 名 · 2 次 | [力扣 1020](https://leetcode.cn/problems/number-of-enclaves/) | [题解](https://programmercarl.com/algo/other/1020-number-of-enclaves.html) |
| [736 股票价格跨度](#736-股票价格跨度) | 第 736 名 · 2 次 | [力扣 901](https://leetcode.cn/problems/online-stock-span/) | — |
| [737 N叉树的前序遍历](#737-n叉树的前序遍历) | 第 737 名 · 2 次 | [力扣 589](https://leetcode.cn/problems/n-ary-tree-preorder-traversal/) | — |
| [738 二叉搜索子树的最大键值和](#738-二叉搜索子树的最大键值和) | 第 738 名 · 2 次 | [力扣 1373](https://leetcode.cn/problems/maximum-sum-bst-in-binary-tree/) | — |
| [739 部门工资最高的员工](#739-部门工资最高的员工) | 第 739 名 · 2 次 | [力扣 184](https://leetcode.cn/problems/department-highest-salary/) | — |
| [740 构造 K 个回文字符串](#740-构造-k-个回文字符串) | 第 740 名 · 2 次 | [力扣 1400](https://leetcode.cn/problems/construct-k-palindrome-strings/) | — |
| [741 哲学家进餐](#741-哲学家进餐) | 第 741 名 · 2 次 | [力扣 1226](https://leetcode.cn/problems/the-dining-philosophers/) | — |
| [742 数组中两元素的最大乘积](#742-数组中两元素的最大乘积) | 第 742 名 · 2 次 | [力扣 1464](https://leetcode.cn/problems/maximum-product-of-two-elements-in-an-array/) | — |
| [743 比特位计数](#743-比特位计数) | 第 743 名 · 2 次 | [力扣 338](https://leetcode.cn/problems/counting-bits/) | — |
| [744 最短超串](#744-最短超串) | 第 744 名 · 2 次 | [力扣 面试题 17.18](https://leetcode.cn/problems/shortest-supersequence-lcci/) | — |
| [745 困于环中的机器人](#745-困于环中的机器人) | 第 745 名 · 2 次 | [力扣 1041](https://leetcode.cn/problems/robot-bounded-in-circle/) | — |
| [746 IP 到 CIDR](#746-ip-到-cidr) | 第 746 名 · 2 次 | [力扣 751](https://leetcode.cn/problems/ip-to-cidr/) | — |
| [747 汉明距离](#747-汉明距离) | 第 747 名 · 2 次 | [力扣 461](https://leetcode.cn/problems/hamming-distance/) | — |
| [748 搜寻名人](#748-搜寻名人) | 第 748 名 · 2 次 | [力扣 277](https://leetcode.cn/problems/find-the-celebrity/) | — |
| [749 第二高的薪水](#749-第二高的薪水) | 第 749 名 · 2 次 | [力扣 176](https://leetcode.cn/problems/second-highest-salary/) | — |
| [750 分糖果](#750-分糖果) | 第 750 名 · 2 次 | [力扣 575](https://leetcode.cn/problems/distribute-candies/) | — |
| [751 使数组唯一的最小增量](#751-使数组唯一的最小增量) | 第 751 名 · 2 次 | [力扣 945](https://leetcode.cn/problems/minimum-increment-to-make-array-unique/) | — |
| [752 连续出现的数字](#752-连续出现的数字) | 第 752 名 · 2 次 | [力扣 180](https://leetcode.cn/problems/consecutive-numbers/) | — |
| [753 黄金矿工](#753-黄金矿工) | 第 753 名 · 2 次 | [力扣 1219](https://leetcode.cn/problems/path-with-maximum-gold/) | — |
| [754 两个字符串的最小ASCII删除和](#754-两个字符串的最小ascii删除和) | 第 754 名 · 2 次 | [力扣 712](https://leetcode.cn/problems/minimum-ascii-delete-sum-for-two-strings/) | — |
| [755 扁平化多级双向链表](#755-扁平化多级双向链表) | 第 755 名 · 2 次 | [力扣 430](https://leetcode.cn/problems/flatten-a-multilevel-doubly-linked-list/) | — |
| [756 统计参与通信的服务器](#756-统计参与通信的服务器) | 第 756 名 · 2 次 | [力扣 1267](https://leetcode.cn/problems/count-servers-that-communicate/) | — |
| [757 分享巧克力](#757-分享巧克力) | 第 757 名 · 2 次 | [力扣 1231](https://leetcode.cn/problems/divide-chocolate/) | — |
| [758 外观数列](#758-外观数列) | 第 758 名 · 2 次 | [力扣 38](https://leetcode.cn/problems/count-and-say/) | — |
| [759 判定字符是否唯一](#759-判定字符是否唯一) | 第 759 名 · 2 次 | [力扣 面试题 01.01](https://leetcode.cn/problems/is-unique-lcci/) | — |
| [760 翻转字符串里的单词 II](#760-翻转字符串里的单词-ii) | 第 760 名 · 2 次 | [力扣 186](https://leetcode.cn/problems/reverse-words-in-a-string-ii/) | — |
| [761 受标签影响的最大值](#761-受标签影响的最大值) | 第 761 名 · 2 次 | [力扣 1090](https://leetcode.cn/problems/largest-values-from-labels/) | — |
| [762 煎饼排序](#762-煎饼排序) | 第 762 名 · 2 次 | [力扣 969](https://leetcode.cn/problems/pancake-sorting/) | — |
| [763 粉刷房子 II](#763-粉刷房子-ii) | 第 763 名 · 2 次 | [力扣 265](https://leetcode.cn/problems/paint-house-ii/) | — |
| [764 最少移动次数使数组元素相等 II](#764-最少移动次数使数组元素相等-ii) | 第 764 名 · 2 次 | [力扣 462](https://leetcode.cn/problems/minimum-moves-to-equal-array-elements-ii/) | — |
| [765 删列造序 III](#765-删列造序-iii) | 第 765 名 · 2 次 | [力扣 960](https://leetcode.cn/problems/delete-columns-to-make-sorted-iii/) | — |
| [766 括号的最大嵌套深度](#766-括号的最大嵌套深度) | 第 766 名 · 2 次 | [力扣 1614](https://leetcode.cn/problems/maximum-nesting-depth-of-the-parentheses/) | — |
| [767 餐盘栈](#767-餐盘栈) | 第 767 名 · 2 次 | [力扣 1172](https://leetcode.cn/problems/dinner-plate-stacks/) | — |
| [768 设计链表](#768-设计链表) | 第 768 名 · 2 次 | [力扣 707](https://leetcode.cn/problems/design-linked-list/) | [题解](https://programmercarl.com/algo/linked-list/0707-design-linked-list.html) |
| [769 贪吃蛇](#769-贪吃蛇) | 第 769 名 · 2 次 | [力扣 353](https://leetcode.cn/problems/design-snake-game/) | — |
| [770 表现良好的最长时间段](#770-表现良好的最长时间段) | 第 770 名 · 2 次 | [力扣 1124](https://leetcode.cn/problems/longest-well-performing-interval/) | — |
| [771 跳跃游戏 IV](#771-跳跃游戏-iv) | 第 771 名 · 2 次 | [力扣 1345](https://leetcode.cn/problems/jump-game-iv/) | — |
| [772 灯泡开关 III](#772-灯泡开关-iii) | 第 772 名 · 2 次 | [力扣 1375](https://leetcode.cn/problems/number-of-times-binary-string-is-prefix-aligned/) | — |
| [773 树节点的第 K 个祖先](#773-树节点的第-k-个祖先) | 第 773 名 · 2 次 | [力扣 1483](https://leetcode.cn/problems/kth-ancestor-of-a-tree-node/) | — |
| [774 到达终点数字](#774-到达终点数字) | 第 774 名 · 2 次 | [力扣 754](https://leetcode.cn/problems/reach-a-number/) | — |
| [775 强密码检验器](#775-强密码检验器) | 第 775 名 · 2 次 | [力扣 420](https://leetcode.cn/problems/strong-password-checker/) | — |
| [776 二叉树的最近公共祖先](#776-二叉树的最近公共祖先) | 第 776 名 · 2 次 | [力扣 LCR 194](https://leetcode.cn/problems/er-cha-shu-de-zui-jin-gong-gong-zu-xian-lcof/) | — |
| [777 添加与搜索单词 - 数据结构设计](#777-添加与搜索单词---数据结构设计) | 第 777 名 · 2 次 | [力扣 211](https://leetcode.cn/problems/design-add-and-search-words-data-structure/) | — |
| [778 青蛙过河](#778-青蛙过河) | 第 778 名 · 2 次 | [力扣 403](https://leetcode.cn/problems/frog-jump/) | — |
| [779 复写零](#779-复写零) | 第 779 名 · 2 次 | [力扣 1089](https://leetcode.cn/problems/duplicate-zeros/) | — |
| [780 铺瓷砖](#780-铺瓷砖) | 第 780 名 · 2 次 | [力扣 1240](https://leetcode.cn/problems/tiling-a-rectangle-with-the-fewest-squares/) | — |
| [781 计数二进制子串](#781-计数二进制子串) | 第 781 名 · 2 次 | [力扣 696](https://leetcode.cn/problems/count-binary-substrings/) | — |
| [782 安卓系统手势解锁](#782-安卓系统手势解锁) | 第 782 名 · 2 次 | [力扣 351](https://leetcode.cn/problems/android-unlock-patterns/) | — |
| [783 全 O(1) 的数据结构](#783-全-o1-的数据结构) | 第 783 名 · 2 次 | [力扣 432](https://leetcode.cn/problems/all-oone-data-structure/) | — |
| [784 尽可能使字符串相等](#784-尽可能使字符串相等) | 第 784 名 · 2 次 | [力扣 1208](https://leetcode.cn/problems/get-equal-substrings-within-budget/) | — |
| [785 最多 K 次交换相邻数位后得到的最小整数](#785-最多-k-次交换相邻数位后得到的最小整数) | 第 785 名 · 2 次 | [力扣 1505](https://leetcode.cn/problems/minimum-possible-integer-after-at-most-k-adjacent-swaps-on-digits/) | — |
| [786 坏了的计算器](#786-坏了的计算器) | 第 786 名 · 2 次 | [力扣 991](https://leetcode.cn/problems/broken-calculator/) | — |
| [787 婴儿名字](#787-婴儿名字) | 第 787 名 · 2 次 | [力扣 面试题 17.07](https://leetcode.cn/problems/baby-names-lcci/) | — |
| [788 二叉搜索树中的众数](#788-二叉搜索树中的众数) | 第 788 名 · 2 次 | [力扣 501](https://leetcode.cn/problems/find-mode-in-binary-search-tree/) | [题解](https://programmercarl.com/algo/binary-tree/0501-find-mode-in-binary-search-tree.html) |
| [789 剪绳子 II](#789-剪绳子-ii) | 第 789 名 · 2 次 | [力扣 LCR 132](https://leetcode.cn/problems/jian-sheng-zi-ii-lcof/) | — |
| [790 三步问题](#790-三步问题) | 第 790 名 · 2 次 | [力扣 面试题 08.01](https://leetcode.cn/problems/three-steps-problem-lcci/) | — |
| [791 较小的三数之和](#791-较小的三数之和) | 第 791 名 · 2 次 | [力扣 259](https://leetcode.cn/problems/3sum-smaller/) | — |
| [792 第K个语法符号](#792-第k个语法符号) | 第 792 名 · 2 次 | [力扣 779](https://leetcode.cn/problems/k-th-symbol-in-grammar/) | — |
| [793 等差数列划分](#793-等差数列划分) | 第 793 名 · 2 次 | [力扣 413](https://leetcode.cn/problems/arithmetic-slices/) | — |
| [794 删点成林](#794-删点成林) | 第 794 名 · 2 次 | [力扣 1110](https://leetcode.cn/problems/delete-nodes-and-return-forest/) | — |
| [795 “马”在棋盘上的概率](#795-马在棋盘上的概率) | 第 795 名 · 2 次 | [力扣 688](https://leetcode.cn/problems/knight-probability-in-chessboard/) | — |
| [796 并行课程 II](#796-并行课程-ii) | 第 796 名 · 2 次 | [力扣 1494](https://leetcode.cn/problems/parallel-courses-ii/) | — |
| [797 密钥格式化](#797-密钥格式化) | 第 797 名 · 2 次 | [力扣 482](https://leetcode.cn/problems/license-key-formatting/) | — |
| [798 表示数值的字符串](#798-表示数值的字符串) | 第 798 名 · 2 次 | [力扣 LCR 138](https://leetcode.cn/problems/biao-shi-shu-zhi-de-zi-fu-chuan-lcof/) | — |
| [799 旋转函数](#799-旋转函数) | 第 799 名 · 2 次 | [力扣 396](https://leetcode.cn/problems/rotate-function/) | — |
| [800 最大连续1的个数](#800-最大连续1的个数) | 第 800 名 · 2 次 | [力扣 485](https://leetcode.cn/problems/max-consecutive-ones/) | — |
| [801 二叉搜索树的最近公共祖先](#801-二叉搜索树的最近公共祖先) | 第 801 名 · 2 次 | [力扣 LCR 193](https://leetcode.cn/problems/er-cha-sou-suo-shu-de-zui-jin-gong-gong-zu-xian-lcof/) | — |
| [802 赎金信](#802-赎金信) | 第 802 名 · 2 次 | [力扣 383](https://leetcode.cn/problems/ransom-note/) | [题解](https://programmercarl.com/algo/hash-table/0383-ransom-note.html) |
| [803 字母与数字](#803-字母与数字) | 第 803 名 · 2 次 | [力扣 面试题 17.05](https://leetcode.cn/problems/find-longest-subarray-lcci/) | — |
| [804 从上到下打印二叉树](#804-从上到下打印二叉树) | 第 804 名 · 2 次 | [力扣 LCR 149](https://leetcode.cn/problems/cong-shang-dao-xia-da-yin-er-cha-shu-lcof/) | — |
| [805 从始点到终点的所有路径](#805-从始点到终点的所有路径) | 第 805 名 · 2 次 | [力扣 1059](https://leetcode.cn/problems/all-paths-from-source-lead-to-destination/) | — |
| [806 平衡二叉树](#806-平衡二叉树) | 第 806 名 · 2 次 | [力扣 LCR 176](https://leetcode.cn/problems/ping-heng-er-cha-shu-lcof/) | — |
| [807 香槟塔](#807-香槟塔) | 第 807 名 · 2 次 | [力扣 799](https://leetcode.cn/problems/champagne-tower/) | — |
| [808 删除最短的子数组使剩余数组有序](#808-删除最短的子数组使剩余数组有序) | 第 808 名 · 2 次 | [力扣 1574](https://leetcode.cn/problems/shortest-subarray-to-be-removed-to-make-array-sorted/) | — |
| [809 修剪二叉搜索树](#809-修剪二叉搜索树) | 第 809 名 · 2 次 | [力扣 669](https://leetcode.cn/problems/trim-a-binary-search-tree/) | [题解](https://programmercarl.com/algo/binary-tree/0669-trim-a-binary-search-tree.html) |
| [810 二叉搜索树中的中序后继 II](#810-二叉搜索树中的中序后继-ii) | 第 810 名 · 2 次 | [力扣 510](https://leetcode.cn/problems/inorder-successor-in-bst-ii/) | — |
| [811 从尾到头打印链表](#811-从尾到头打印链表) | 第 811 名 · 2 次 | [力扣 LCR 123](https://leetcode.cn/problems/cong-wei-dao-tou-da-yin-lian-biao-lcof/) | — |
| [812 索引处的解码字符串](#812-索引处的解码字符串) | 第 812 名 · 2 次 | [力扣 880](https://leetcode.cn/problems/decoded-string-at-index/) | — |
| [813 最小窗口子序列](#813-最小窗口子序列) | 第 813 名 · 2 次 | [力扣 727](https://leetcode.cn/problems/minimum-window-subsequence/) | — |
| [814 4的幂](#814-4的幂) | 第 814 名 · 2 次 | [力扣 342](https://leetcode.cn/problems/power-of-four/) | — |
| [815 数组形式的整数加法](#815-数组形式的整数加法) | 第 815 名 · 2 次 | [力扣 989](https://leetcode.cn/problems/add-to-array-form-of-integer/) | — |
| [816 数字范围按位与](#816-数字范围按位与) | 第 816 名 · 2 次 | [力扣 201](https://leetcode.cn/problems/bitwise-and-of-numbers-range/) | — |
| [817 长度为 K 的无重复字符子串](#817-长度为-k-的无重复字符子串) | 第 817 名 · 2 次 | [力扣 1100](https://leetcode.cn/problems/find-k-length-substrings-with-no-repeated-characters/) | — |
| [818 和为s的两个数字](#818-和为s的两个数字) | 第 818 名 · 2 次 | [力扣 LCR 179](https://leetcode.cn/problems/he-wei-sde-liang-ge-shu-zi-lcof/) | — |
| [819 访问所有节点的最短路径](#819-访问所有节点的最短路径) | 第 819 名 · 2 次 | [力扣 847](https://leetcode.cn/problems/shortest-path-visiting-all-nodes/) | — |
| [820 树中距离之和](#820-树中距离之和) | 第 820 名 · 2 次 | [力扣 834](https://leetcode.cn/problems/sum-of-distances-in-tree/) | — |
| [821 求1+2+…+n](#821-求12n) | 第 821 名 · 2 次 | [力扣 LCR 189](https://leetcode.cn/problems/qiu-12n-lcof/) | — |
| [822 最大的以 1 为边界的正方形](#822-最大的以-1-为边界的正方形) | 第 822 名 · 2 次 | [力扣 1139](https://leetcode.cn/problems/largest-1-bordered-square/) | — |
| [823 单词转换](#823-单词转换) | 第 823 名 · 2 次 | [力扣 面试题 17.22](https://leetcode.cn/problems/word-transformer-lcci/) | — |
| [824 扫雷游戏](#824-扫雷游戏) | 第 824 名 · 2 次 | [力扣 529](https://leetcode.cn/problems/minesweeper/) | — |
| [825 基本计算器 IV](#825-基本计算器-iv) | 第 825 名 · 2 次 | [力扣 770](https://leetcode.cn/problems/basic-calculator-iv/) | — |
| [826 最大 BST 子树](#826-最大-bst-子树) | 第 826 名 · 2 次 | [力扣 333](https://leetcode.cn/problems/largest-bst-subtree/) | — |
| [827 等式方程的可满足性](#827-等式方程的可满足性) | 第 827 名 · 2 次 | [力扣 990](https://leetcode.cn/problems/satisfiability-of-equality-equations/) | — |
| [828 盈利计划](#828-盈利计划) | 第 828 名 · 2 次 | [力扣 879](https://leetcode.cn/problems/profitable-schemes/) | — |
| [829 下降路径最小和](#829-下降路径最小和) | 第 829 名 · 2 次 | [力扣 931](https://leetcode.cn/problems/minimum-falling-path-sum/) | — |
| [830 非递减数列](#830-非递减数列) | 第 830 名 · 2 次 | [力扣 665](https://leetcode.cn/problems/non-decreasing-array/) | — |
| [831 转置矩阵](#831-转置矩阵) | 第 831 名 · 2 次 | [力扣 867](https://leetcode.cn/problems/transpose-matrix/) | — |
| [832 对称的二叉树](#832-对称的二叉树) | 第 832 名 · 2 次 | [力扣 LCR 145](https://leetcode.cn/problems/dui-cheng-de-er-cha-shu-lcof/) | — |
| [833 环形数组循环](#833-环形数组循环) | 第 833 名 · 2 次 | [力扣 457](https://leetcode.cn/problems/circular-array-loop/) | — |
| [834 二叉树的层平均值](#834-二叉树的层平均值) | 第 834 名 · 2 次 | [力扣 637](https://leetcode.cn/problems/average-of-levels-in-binary-tree/) | — |
| [835 根据数字二进制下 1 的数目排序](#835-根据数字二进制下-1-的数目排序) | 第 835 名 · 2 次 | [力扣 1356](https://leetcode.cn/problems/sort-integers-by-the-number-of-1-bits/) | [题解](https://programmercarl.com/algo/other/1356-sort-integers-by-the-number-of-1-bits.html) |
| [836 最低加油次数](#836-最低加油次数) | 第 836 名 · 2 次 | [力扣 871](https://leetcode.cn/problems/minimum-number-of-refueling-stops/) | — |
| [837 将每个元素替换为右侧最大元素](#837-将每个元素替换为右侧最大元素) | 第 837 名 · 2 次 | [力扣 1299](https://leetcode.cn/problems/replace-elements-with-greatest-element-on-right-side/) | — |
| [838 数组中数字出现的次数](#838-数组中数字出现的次数) | 第 838 名 · 2 次 | [力扣 LCR 177](https://leetcode.cn/problems/shu-zu-zhong-shu-zi-chu-xian-de-ci-shu-lcof/) | — |
| [839 第一个错误的版本](#839-第一个错误的版本) | 第 839 名 · 2 次 | [力扣 278](https://leetcode.cn/problems/first-bad-version/) | — |
| [840 公交路线](#840-公交路线) | 第 840 名 · 2 次 | [力扣 815](https://leetcode.cn/problems/bus-routes/) | — |
| [841 给 N x 3 网格图涂色的方案数](#841-给-n-x-3-网格图涂色的方案数) | 第 841 名 · 2 次 | [力扣 1411](https://leetcode.cn/problems/number-of-ways-to-paint-n-3-grid/) | — |
| [842 敲击计数器](#842-敲击计数器) | 第 842 名 · 2 次 | [力扣 362](https://leetcode.cn/problems/design-hit-counter/) | — |
| [843 交点](#843-交点) | 第 843 名 · 2 次 | [力扣 面试题 16.03](https://leetcode.cn/problems/intersection-lcci/) | — |
| [844 存在重复元素 III](#844-存在重复元素-iii) | 第 844 名 · 2 次 | [力扣 220](https://leetcode.cn/problems/contains-duplicate-iii/) | — |
| [845 左旋转字符串](#845-左旋转字符串) | 第 845 名 · 2 次 | [力扣 LCR 182](https://leetcode.cn/problems/zuo-xuan-zhuan-zi-fu-chuan-lcof/) | — |
| [846 丑数 III](#846-丑数-iii) | 第 846 名 · 2 次 | [力扣 1201](https://leetcode.cn/problems/ugly-number-iii/) | — |
| [847 三次操作后最大值与最小值的最小差](#847-三次操作后最大值与最小值的最小差) | 第 847 名 · 1 次 | [力扣 1509](https://leetcode.cn/problems/minimum-difference-between-largest-and-smallest-value-in-three-moves/) | — |
| [848 交替位二进制数](#848-交替位二进制数) | 第 848 名 · 1 次 | [力扣 693](https://leetcode.cn/problems/binary-number-with-alternating-bits/) | — |
| [849 最小的必要团队](#849-最小的必要团队) | 第 849 名 · 1 次 | [力扣 1125](https://leetcode.cn/problems/smallest-sufficient-team/) | — |
| [850 一周中的第几天](#850-一周中的第几天) | 第 850 名 · 1 次 | [力扣 1185](https://leetcode.cn/problems/day-of-the-week/) | — |
| [851 绝对值表达式的最大值](#851-绝对值表达式的最大值) | 第 851 名 · 1 次 | [力扣 1131](https://leetcode.cn/problems/maximum-of-absolute-value-expression/) | — |
| [852 化栈为队](#852-化栈为队) | 第 852 名 · 1 次 | [力扣 面试题 03.04](https://leetcode.cn/problems/implement-queue-using-stacks-lcci/) | — |
| [853 找两个和为目标值且不重叠的子数组](#853-找两个和为目标值且不重叠的子数组) | 第 853 名 · 1 次 | [力扣 1477](https://leetcode.cn/problems/find-two-non-overlapping-sub-arrays-each-with-target-sum/) | — |
| [854 最大数值](#854-最大数值) | 第 854 名 · 1 次 | [力扣 面试题 16.07](https://leetcode.cn/problems/maximum-lcci/) | — |
| [855 整理字符串](#855-整理字符串) | 第 855 名 · 1 次 | [力扣 1544](https://leetcode.cn/problems/make-the-string-great/) | — |
| [856 稀疏数组搜索](#856-稀疏数组搜索) | 第 856 名 · 1 次 | [力扣 面试题 10.05](https://leetcode.cn/problems/sparse-array-search-lcci/) | — |
| [857 安排会议日程](#857-安排会议日程) | 第 857 名 · 1 次 | [力扣 1229](https://leetcode.cn/problems/meeting-scheduler/) | — |
| [858 阶乘函数后K个零](#858-阶乘函数后k个零) | 第 858 名 · 1 次 | [力扣 793](https://leetcode.cn/problems/preimage-size-of-factorial-zeroes-function/) | — |
| [859 使数组互补的最少操作次数](#859-使数组互补的最少操作次数) | 第 859 名 · 1 次 | [力扣 1674](https://leetcode.cn/problems/minimum-moves-to-make-array-complementary/) | — |
| [860 超级洗衣机](#860-超级洗衣机) | 第 860 名 · 1 次 | [力扣 517](https://leetcode.cn/problems/super-washing-machines/) | — |
| [861 数组拆分 I](#861-数组拆分-i) | 第 861 名 · 1 次 | [力扣 561](https://leetcode.cn/problems/array-partition/) | — |
| [862 迷宫 III](#862-迷宫-iii) | 第 862 名 · 1 次 | [力扣 499](https://leetcode.cn/problems/the-maze-iii/) | — |
| [863 每台机器的进程平均运行时间](#863-每台机器的进程平均运行时间) | 第 863 名 · 1 次 | [力扣 1661](https://leetcode.cn/problems/average-time-of-process-per-machine/) | — |
| [864 魔术索引](#864-魔术索引) | 第 864 名 · 1 次 | [力扣 面试题 08.03](https://leetcode.cn/problems/magic-index-lcci/) | — |
| [865 形成目标数组的子数组最少增加次数](#865-形成目标数组的子数组最少增加次数) | 第 865 名 · 1 次 | [力扣 1526](https://leetcode.cn/problems/minimum-number-of-increments-on-subarrays-to-form-a-target-array/) | — |
| [866 数组列表中的最大距离](#866-数组列表中的最大距离) | 第 866 名 · 1 次 | [力扣 624](https://leetcode.cn/problems/maximum-distance-in-arrays/) | — |
| [867 长按键入](#867-长按键入) | 第 867 名 · 1 次 | [力扣 925](https://leetcode.cn/problems/long-pressed-name/) | [题解](https://programmercarl.com/algo/other/0925-long-pressed-name.html) |
| [868 兰顿蚂蚁](#868-兰顿蚂蚁) | 第 868 名 · 1 次 | [力扣 面试题 16.22](https://leetcode.cn/problems/langtons-ant-lcci/) | — |
| [869 好数对的数目](#869-好数对的数目) | 第 869 名 · 1 次 | [力扣 1512](https://leetcode.cn/problems/number-of-good-pairs/) | — |
| [870 最大休假天数](#870-最大休假天数) | 第 870 名 · 1 次 | [力扣 568](https://leetcode.cn/problems/maximum-vacation-days/) | — |
| [871 你能从盒子里获得的最大糖果数](#871-你能从盒子里获得的最大糖果数) | 第 871 名 · 1 次 | [力扣 1298](https://leetcode.cn/problems/maximum-candies-you-can-get-from-boxes/) | — |
| [872 你可以获得的最大硬币数目](#872-你可以获得的最大硬币数目) | 第 872 名 · 1 次 | [力扣 1561](https://leetcode.cn/problems/maximum-number-of-coins-you-can-get/) | — |
| [873 将二叉搜索树变平衡](#873-将二叉搜索树变平衡) | 第 873 名 · 1 次 | [力扣 1382](https://leetcode.cn/problems/balance-a-binary-search-tree/) | [题解](https://programmercarl.com/algo/other/1382-balance-a-binary-search-tree.html) |
| [874 边框着色](#874-边框着色) | 第 874 名 · 1 次 | [力扣 1034](https://leetcode.cn/problems/coloring-a-border/) | — |
| [875 根据二叉树创建字符串](#875-根据二叉树创建字符串) | 第 875 名 · 1 次 | [力扣 606](https://leetcode.cn/problems/construct-string-from-binary-tree/) | — |
| [876 编码最短长度的字符串](#876-编码最短长度的字符串) | 第 876 名 · 1 次 | [力扣 471](https://leetcode.cn/problems/encode-string-with-shortest-length/) | — |
| [877 播放列表的数量](#877-播放列表的数量) | 第 877 名 · 1 次 | [力扣 920](https://leetcode.cn/problems/number-of-music-playlists/) | — |
| [878 我能赢吗](#878-我能赢吗) | 第 878 名 · 1 次 | [力扣 464](https://leetcode.cn/problems/can-i-win/) | — |
| [879 大样本统计](#879-大样本统计) | 第 879 名 · 1 次 | [力扣 1093](https://leetcode.cn/problems/statistics-from-a-large-sample/) | — |
| [880 小张刷题计划](#880-小张刷题计划) | 第 880 名 · 1 次 | [力扣 LCP 12](https://leetcode.cn/problems/xiao-zhang-shua-ti-ji-hua/) | — |
| [881 两整数之和](#881-两整数之和) | 第 881 名 · 1 次 | [力扣 371](https://leetcode.cn/problems/sum-of-two-integers/) | — |
| [882 验证外星语词典](#882-验证外星语词典) | 第 882 名 · 1 次 | [力扣 953](https://leetcode.cn/problems/verifying-an-alien-dictionary/) | — |
| [883 单词频率](#883-单词频率) | 第 883 名 · 1 次 | [力扣 面试题 16.02](https://leetcode.cn/problems/words-frequency-lcci/) | — |
| [884 K 次串联后最大子数组之和](#884-k-次串联后最大子数组之和) | 第 884 名 · 1 次 | [力扣 1191](https://leetcode.cn/problems/k-concatenation-maximum-sum/) | — |
| [885 部门工资前三高的所有员工](#885-部门工资前三高的所有员工) | 第 885 名 · 1 次 | [力扣 185](https://leetcode.cn/problems/department-top-three-salaries/) | — |
| [886 二叉树的最近公共祖先 II](#886-二叉树的最近公共祖先-ii) | 第 886 名 · 1 次 | [力扣 1644](https://leetcode.cn/problems/lowest-common-ancestor-of-a-binary-tree-ii/) | — |
| [887 二叉树的最近公共祖先 III](#887-二叉树的最近公共祖先-iii) | 第 887 名 · 1 次 | [力扣 1650](https://leetcode.cn/problems/lowest-common-ancestor-of-a-binary-tree-iii/) | — |
| [888 二叉树的最近公共祖先 IV](#888-二叉树的最近公共祖先-iv) | 第 888 名 · 1 次 | [力扣 1676](https://leetcode.cn/problems/lowest-common-ancestor-of-a-binary-tree-iv/) | — |
| [889 二叉树中的最长交错路径](#889-二叉树中的最长交错路径) | 第 889 名 · 1 次 | [力扣 1372](https://leetcode.cn/problems/longest-zigzag-path-in-a-binary-tree/) | — |
| [890 网络爬虫](#890-网络爬虫) | 第 890 名 · 1 次 | [力扣 1236](https://leetcode.cn/problems/web-crawler/) | — |
| [891 重新格式化字符串](#891-重新格式化字符串) | 第 891 名 · 1 次 | [力扣 1417](https://leetcode.cn/problems/reformat-the-string/) | — |
| [892 安排电影院座位](#892-安排电影院座位) | 第 892 名 · 1 次 | [力扣 1386](https://leetcode.cn/problems/cinema-seat-allocation/) | — |
| [893 路径交叉](#893-路径交叉) | 第 893 名 · 1 次 | [力扣 335](https://leetcode.cn/problems/self-crossing/) | — |
| [894 TinyURL 的加密与解密](#894-tinyurl-的加密与解密) | 第 894 名 · 1 次 | [力扣 535](https://leetcode.cn/problems/encode-and-decode-tinyurl/) | — |
| [895 吃掉 N 个橘子的最少天数](#895-吃掉-n-个橘子的最少天数) | 第 895 名 · 1 次 | [力扣 1553](https://leetcode.cn/problems/minimum-number-of-days-to-eat-n-oranges/) | — |
| [896 一月有多少天](#896-一月有多少天) | 第 896 名 · 1 次 | [力扣 1118](https://leetcode.cn/problems/number-of-days-in-a-month/) | — |
| [897 得到山形数组的最少删除次数](#897-得到山形数组的最少删除次数) | 第 897 名 · 1 次 | [力扣 1671](https://leetcode.cn/problems/minimum-number-of-removals-to-make-mountain-array/) | — |
| [898 数组中的字符串匹配](#898-数组中的字符串匹配) | 第 898 名 · 1 次 | [力扣 1408](https://leetcode.cn/problems/string-matching-in-an-array/) | — |
| [899 n 的第 k 个因子](#899-n-的第-k-个因子) | 第 899 名 · 1 次 | [力扣 1492](https://leetcode.cn/problems/the-kth-factor-of-n/) | — |
| [900 用 Read4 读取 N 个字符](#900-用-read4-读取-n-个字符) | 第 900 名 · 1 次 | [力扣 157](https://leetcode.cn/problems/read-n-characters-given-read4/) | — |
| [901 字符串中的查找与替换](#901-字符串中的查找与替换) | 第 901 名 · 1 次 | [力扣 833](https://leetcode.cn/problems/find-and-replace-in-string/) | — |
| [902 带因子的二叉树](#902-带因子的二叉树) | 第 902 名 · 1 次 | [力扣 823](https://leetcode.cn/problems/binary-trees-with-factors/) | — |
| [903 多线程网页爬虫](#903-多线程网页爬虫) | 第 903 名 · 1 次 | [力扣 1242](https://leetcode.cn/problems/web-crawler-multithreaded/) | — |
| [904 中心对称数](#904-中心对称数) | 第 904 名 · 1 次 | [力扣 246](https://leetcode.cn/problems/strobogrammatic-number/) | — |
| [905 回旋镖的数量](#905-回旋镖的数量) | 第 905 名 · 1 次 | [力扣 447](https://leetcode.cn/problems/number-of-boomerangs/) | — |
| [906 课程表 III](#906-课程表-iii) | 第 906 名 · 1 次 | [力扣 630](https://leetcode.cn/problems/course-schedule-iii/) | — |
| [907 查询活跃业务](#907-查询活跃业务) | 第 907 名 · 1 次 | [力扣 1126](https://leetcode.cn/problems/active-businesses/) | — |
| [908 按日期分组销售产品](#908-按日期分组销售产品) | 第 908 名 · 1 次 | [力扣 1484](https://leetcode.cn/problems/group-sold-products-by-the-date/) | — |
| [909 非重叠矩形中的随机点](#909-非重叠矩形中的随机点) | 第 909 名 · 1 次 | [力扣 497](https://leetcode.cn/problems/random-point-in-non-overlapping-rectangles/) | — |
| [910 字符串的最大公因子](#910-字符串的最大公因子) | 第 910 名 · 1 次 | [力扣 1071](https://leetcode.cn/problems/greatest-common-divisor-of-strings/) | — |
| [911 拥有最多糖果的孩子](#911-拥有最多糖果的孩子) | 第 911 名 · 1 次 | [力扣 1431](https://leetcode.cn/problems/kids-with-the-greatest-number-of-candies/) | — |
| [912 我的日程安排表 III](#912-我的日程安排表-iii) | 第 912 名 · 1 次 | [力扣 732](https://leetcode.cn/problems/my-calendar-iii/) | — |
| [913 按照频率将数组升序排序](#913-按照频率将数组升序排序) | 第 913 名 · 1 次 | [力扣 1636](https://leetcode.cn/problems/sort-array-by-increasing-frequency/) | — |
| [914 检查「好数组」](#914-检查好数组) | 第 914 名 · 1 次 | [力扣 1250](https://leetcode.cn/problems/check-if-it-is-a-good-array/) | — |
| [915 墙与门](#915-墙与门) | 第 915 名 · 1 次 | [力扣 286](https://leetcode.cn/problems/walls-and-gates/) | — |
| [916 使数组和能被 P 整除](#916-使数组和能被-p-整除) | 第 916 名 · 1 次 | [力扣 1590](https://leetcode.cn/problems/make-sum-divisible-by-p/) | — |
| [917 最小绝对差](#917-最小绝对差) | 第 917 名 · 1 次 | [力扣 1200](https://leetcode.cn/problems/minimum-absolute-difference/) | — |
| [918 能否连接形成数组](#918-能否连接形成数组) | 第 918 名 · 1 次 | [力扣 1640](https://leetcode.cn/problems/check-array-formation-through-concatenation/) | — |
| [919 模式匹配](#919-模式匹配) | 第 919 名 · 1 次 | [力扣 面试题 16.18](https://leetcode.cn/problems/pattern-matching-lcci/) | — |
| [920 替换子串得到平衡字符串](#920-替换子串得到平衡字符串) | 第 920 名 · 1 次 | [力扣 1234](https://leetcode.cn/problems/replace-the-substring-for-balanced-string/) | — |
| [921 构建回文串检测](#921-构建回文串检测) | 第 921 名 · 1 次 | [力扣 1177](https://leetcode.cn/problems/can-make-palindrome-from-substring/) | — |
| [922 不动点](#922-不动点) | 第 922 名 · 1 次 | [力扣 1064](https://leetcode.cn/problems/fixed-point/) | — |
| [923 按位与为零的三元组](#923-按位与为零的三元组) | 第 923 名 · 1 次 | [力扣 982](https://leetcode.cn/problems/triples-with-bitwise-and-equal-to-zero/) | — |
| [924 按字典序排在最后的子串](#924-按字典序排在最后的子串) | 第 924 名 · 1 次 | [力扣 1163](https://leetcode.cn/problems/last-substring-in-lexicographical-order/) | — |
| [925 设计浏览器历史记录](#925-设计浏览器历史记录) | 第 925 名 · 1 次 | [力扣 1472](https://leetcode.cn/problems/design-browser-history/) | — |
| [926 串联字符串的最大长度](#926-串联字符串的最大长度) | 第 926 名 · 1 次 | [力扣 1239](https://leetcode.cn/problems/maximum-length-of-a-concatenated-string-with-unique-characters/) | — |
| [927 笨阶乘](#927-笨阶乘) | 第 927 名 · 1 次 | [力扣 1006](https://leetcode.cn/problems/clumsy-factorial/) | — |
| [928 设计地铁系统](#928-设计地铁系统) | 第 928 名 · 1 次 | [力扣 1396](https://leetcode.cn/problems/design-underground-system/) | — |
| [929 两个相同字符之间的最长子字符串](#929-两个相同字符之间的最长子字符串) | 第 929 名 · 1 次 | [力扣 1624](https://leetcode.cn/problems/largest-substring-between-two-equal-characters/) | — |
| [930 销售价值减少的颜色球](#930-销售价值减少的颜色球) | 第 930 名 · 1 次 | [力扣 1648](https://leetcode.cn/problems/sell-diminishing-valued-colored-balls/) | — |
| [931 总持续时间可被 60 整除的歌曲](#931-总持续时间可被-60-整除的歌曲) | 第 931 名 · 1 次 | [力扣 1010](https://leetcode.cn/problems/pairs-of-songs-with-total-durations-divisible-by-60/) | — |
| [932 填充书架](#932-填充书架) | 第 932 名 · 1 次 | [力扣 1105](https://leetcode.cn/problems/filling-bookcase-shelves/) | — |
| [933 分糖果 II](#933-分糖果-ii) | 第 933 名 · 1 次 | [力扣 1103](https://leetcode.cn/problems/distribute-candies-to-people/) | — |
| [934 最长湍流子数组](#934-最长湍流子数组) | 第 934 名 · 1 次 | [力扣 978](https://leetcode.cn/problems/longest-turbulent-subarray/) | — |
| [935 给房子涂色 III](#935-给房子涂色-iii) | 第 935 名 · 1 次 | [力扣 1473](https://leetcode.cn/problems/paint-house-iii/) | — |
| [936 输出二叉树](#936-输出二叉树) | 第 936 名 · 1 次 | [力扣 655](https://leetcode.cn/problems/print-binary-tree/) | — |
| [937 最大整除子集](#937-最大整除子集) | 第 937 名 · 1 次 | [力扣 368](https://leetcode.cn/problems/largest-divisible-subset/) | — |
| [938 区间加法](#938-区间加法) | 第 938 名 · 1 次 | [力扣 370](https://leetcode.cn/problems/range-addition/) | — |
| [939 使数组中所有元素相等的最小操作数](#939-使数组中所有元素相等的最小操作数) | 第 939 名 · 1 次 | [力扣 1551](https://leetcode.cn/problems/minimum-operations-to-make-array-equal/) | — |
| [940 最小移动次数使数组元素相等](#940-最小移动次数使数组元素相等) | 第 940 名 · 1 次 | [力扣 453](https://leetcode.cn/problems/minimum-moves-to-equal-array-elements/) | — |
| [941 删列造序](#941-删列造序) | 第 941 名 · 1 次 | [力扣 944](https://leetcode.cn/problems/delete-columns-to-make-sorted/) | — |
| [942 打砖块](#942-打砖块) | 第 942 名 · 1 次 | [力扣 803](https://leetcode.cn/problems/bricks-falling-when-hit/) | — |
| [943 交换字符串中的元素](#943-交换字符串中的元素) | 第 943 名 · 1 次 | [力扣 1202](https://leetcode.cn/problems/smallest-string-with-swaps/) | — |
| [944 找到最小生成树里的关键边和伪关键边](#944-找到最小生成树里的关键边和伪关键边) | 第 944 名 · 1 次 | [力扣 1489](https://leetcode.cn/problems/find-critical-and-pseudo-critical-edges-in-minimum-spanning-tree/) | — |
| [945 连通网络的操作次数](#945-连通网络的操作次数) | 第 945 名 · 1 次 | [力扣 1319](https://leetcode.cn/problems/number-of-operations-to-make-network-connected/) | — |
| [946 水位上升的泳池中游泳](#946-水位上升的泳池中游泳) | 第 946 名 · 1 次 | [力扣 778](https://leetcode.cn/problems/swim-in-rising-water/) | — |
| [947 K 连续位的最小翻转次数](#947-k-连续位的最小翻转次数) | 第 947 名 · 1 次 | [力扣 995](https://leetcode.cn/problems/minimum-number-of-k-consecutive-bit-flips/) | — |
| [948 所有奇数长度子数组的和](#948-所有奇数长度子数组的和) | 第 948 名 · 1 次 | [力扣 1588](https://leetcode.cn/problems/sum-of-all-odd-length-subarrays/) | — |
| [949 两数之和 III - 数据结构设计](#949-两数之和-iii---数据结构设计) | 第 949 名 · 1 次 | [力扣 170](https://leetcode.cn/problems/two-sum-iii-data-structure-design/) | — |
| [950 子数组异或查询](#950-子数组异或查询) | 第 950 名 · 1 次 | [力扣 1310](https://leetcode.cn/problems/xor-queries-of-a-subarray/) | — |
| [951 形成两个异或相等数组的三元组数目](#951-形成两个异或相等数组的三元组数目) | 第 951 名 · 1 次 | [力扣 1442](https://leetcode.cn/problems/count-triplets-that-can-form-two-arrays-of-equal-xor/) | — |
| [952 至少有 1 位重复的数字](#952-至少有-1-位重复的数字) | 第 952 名 · 1 次 | [力扣 1012](https://leetcode.cn/problems/numbers-with-repeated-digits/) | — |
| [953 分隔数组以得到最大和](#953-分隔数组以得到最大和) | 第 953 名 · 1 次 | [力扣 1043](https://leetcode.cn/problems/partition-array-for-maximum-sum/) | — |
| [954 可见点的最大数目](#954-可见点的最大数目) | 第 954 名 · 1 次 | [力扣 1610](https://leetcode.cn/problems/maximum-number-of-visible-points/) | — |
| [955 爱生气的书店老板](#955-爱生气的书店老板) | 第 955 名 · 1 次 | [力扣 1052](https://leetcode.cn/problems/grumpy-bookstore-owner/) | — |
| [956 最大平均子段和 II](#956-最大平均子段和-ii) | 第 956 名 · 1 次 | [力扣 644](https://leetcode.cn/problems/maximum-average-subarray-ii/) | — |
| [957 猜字谜](#957-猜字谜) | 第 957 名 · 1 次 | [力扣 1178](https://leetcode.cn/problems/number-of-valid-words-for-each-puzzle/) | — |
| [958 矩形区域不超过 K 的最大数值和](#958-矩形区域不超过-k-的最大数值和) | 第 958 名 · 1 次 | [力扣 363](https://leetcode.cn/problems/max-sum-of-rectangle-no-larger-than-k/) | — |
| [959 最后一块石头的重量](#959-最后一块石头的重量) | 第 959 名 · 1 次 | [力扣 1046](https://leetcode.cn/problems/last-stone-weight/) | — |
| [960 统计所有可行路径](#960-统计所有可行路径) | 第 960 名 · 1 次 | [力扣 1575](https://leetcode.cn/problems/count-all-possible-routes/) | — |
| [961 出界的路径数](#961-出界的路径数) | 第 961 名 · 1 次 | [力扣 576](https://leetcode.cn/problems/out-of-boundary-paths/) | — |
| [962 下降路径最小和  II](#962-下降路径最小和--ii) | 第 962 名 · 1 次 | [力扣 1289](https://leetcode.cn/problems/minimum-falling-path-sum-ii/) | — |
| [963 最大得分的路径数目](#963-最大得分的路径数目) | 第 963 名 · 1 次 | [力扣 1301](https://leetcode.cn/problems/number-of-paths-with-max-score/) | — |
| [964 数位成本和为目标值的最大数字](#964-数位成本和为目标值的最大数字) | 第 964 名 · 1 次 | [力扣 1449](https://leetcode.cn/problems/form-largest-integer-with-digits-that-add-up-to-target/) | — |
| [965 寻找数组的错位排列](#965-寻找数组的错位排列) | 第 965 名 · 1 次 | [力扣 634](https://leetcode.cn/problems/find-the-derangement-of-an-array/) | — |
| [966 统计子串中的唯一字符](#966-统计子串中的唯一字符) | 第 966 名 · 1 次 | [力扣 828](https://leetcode.cn/problems/count-unique-characters-of-all-substrings-of-a-given-string/) | — |
| [967 字符串轮转](#967-字符串轮转) | 第 967 名 · 1 次 | [力扣 面试题 01.09](https://leetcode.cn/problems/string-rotation-lcci/) | — |
| [968 错误的集合](#968-错误的集合) | 第 968 名 · 1 次 | [力扣 645](https://leetcode.cn/problems/set-mismatch/) | — |
| [969 IPO 项目选择](#969-ipo-项目选择) | 第 969 名 · 1 次 | [力扣 502](https://leetcode.cn/problems/ipo/) | — |
| [970 合法二叉搜索树](#970-合法二叉搜索树) | 第 970 名 · 1 次 | [力扣 面试题 04.05](https://leetcode.cn/problems/legal-binary-search-tree-lcci/) | — |
| [971 重新排列日志文件](#971-重新排列日志文件) | 第 971 名 · 1 次 | [力扣 937](https://leetcode.cn/problems/reorder-data-in-log-files/) | — |
| [972 最后一个能上公交车的人](#972-最后一个能上公交车的人) | 第 972 名 · 1 次 | [力扣 1204](https://leetcode.cn/problems/last-person-to-fit-in-the-bus/) | — |
| [973 元素和小于等于阈值的正方形的最大边长](#973-元素和小于等于阈值的正方形的最大边长) | 第 973 名 · 1 次 | [力扣 1292](https://leetcode.cn/problems/maximum-side-length-of-a-square-with-sum-less-than-or-equal-to-threshold/) | — |
| [974 缺失的区间](#974-缺失的区间) | 第 974 名 · 1 次 | [力扣 163](https://leetcode.cn/problems/missing-ranges/) | — |
| [975 员工的重要性](#975-员工的重要性) | 第 975 名 · 1 次 | [力扣 690](https://leetcode.cn/problems/employee-importance/) | — |
| [976 两地调度](#976-两地调度) | 第 976 名 · 1 次 | [力扣 1029](https://leetcode.cn/problems/two-city-scheduling/) | — |
| [977 词典中最长的单词](#977-词典中最长的单词) | 第 977 名 · 1 次 | [力扣 720](https://leetcode.cn/problems/longest-word-in-dictionary/) | — |
| [978 N叉树的后序遍历](#978-n叉树的后序遍历) | 第 978 名 · 1 次 | [力扣 590](https://leetcode.cn/problems/n-ary-tree-postorder-traversal/) | — |
| [979 序列重建](#979-序列重建) | 第 979 名 · 1 次 | [力扣 444](https://leetcode.cn/problems/sequence-reconstruction/) | — |
| [980 冗余连接](#980-冗余连接) | 第 980 名 · 1 次 | [力扣 684](https://leetcode.cn/problems/redundant-connection/) | [题解](https://programmercarl.com/algo/other/0684-redundant-connection.html) |
| [981 相似字符串组](#981-相似字符串组) | 第 981 名 · 1 次 | [力扣 839](https://leetcode.cn/problems/similar-string-groups/) | — |
| [982 将字符串翻转到单调递增](#982-将字符串翻转到单调递增) | 第 982 名 · 1 次 | [力扣 926](https://leetcode.cn/problems/flip-string-to-monotone-increasing/) | — |
| [983 从字符串生成二叉树](#983-从字符串生成二叉树) | 第 983 名 · 1 次 | [力扣 536](https://leetcode.cn/problems/construct-binary-tree-from-string/) | — |
| [984 K 次取反后最大化的数组和](#984-k-次取反后最大化的数组和) | 第 984 名 · 1 次 | [力扣 1005](https://leetcode.cn/problems/maximize-sum-of-array-after-k-negations/) | [题解](https://programmercarl.com/algo/greedy/1005-maximize-sum-of-array-after-k-negations.html) |
| [985 实现一个魔法字典](#985-实现一个魔法字典) | 第 985 名 · 1 次 | [力扣 676](https://leetcode.cn/problems/implement-magic-dictionary/) | — |
| [986 甲板上的战舰](#986-甲板上的战舰) | 第 986 名 · 1 次 | [力扣 419](https://leetcode.cn/problems/battleships-in-a-board/) | — |
| [987 我的日程安排表 I](#987-我的日程安排表-i) | 第 987 名 · 1 次 | [力扣 729](https://leetcode.cn/problems/my-calendar-i/) | — |
| [988 等差数列中缺失的数字](#988-等差数列中缺失的数字) | 第 988 名 · 1 次 | [力扣 1228](https://leetcode.cn/problems/missing-number-in-arithmetic-progression/) | — |
| [989 最小不兼容性](#989-最小不兼容性) | 第 989 名 · 1 次 | [力扣 1681](https://leetcode.cn/problems/minimum-incompatibility/) | — |
| [990 设置交集大小至少为2](#990-设置交集大小至少为2) | 第 990 名 · 1 次 | [力扣 757](https://leetcode.cn/problems/set-intersection-size-at-least-two/) | — |
| [991 四因数](#991-四因数) | 第 991 名 · 1 次 | [力扣 1390](https://leetcode.cn/problems/four-divisors/) | — |
| [992 抛掷硬币](#992-抛掷硬币) | 第 992 名 · 1 次 | [力扣 1230](https://leetcode.cn/problems/toss-strange-coins/) | — |
| [993 查询球队积分](#993-查询球队积分) | 第 993 名 · 1 次 | [力扣 1212](https://leetcode.cn/problems/team-scores-in-football-tournament/) | — |
| [994 生命游戏](#994-生命游戏) | 第 994 名 · 1 次 | [力扣 289](https://leetcode.cn/problems/game-of-life/) | — |
| [995 摘樱桃](#995-摘樱桃) | 第 995 名 · 1 次 | [力扣 741](https://leetcode.cn/problems/cherry-pickup/) | — |
| [996 栅栏涂色](#996-栅栏涂色) | 第 996 名 · 1 次 | [力扣 276](https://leetcode.cn/problems/paint-fence/) | — |
| [997 回文排列 II](#997-回文排列-ii) | 第 997 名 · 1 次 | [力扣 267](https://leetcode.cn/problems/palindrome-permutation-ii/) | — |
| [998 时钟指针的夹角](#998-时钟指针的夹角) | 第 998 名 · 1 次 | [力扣 1344](https://leetcode.cn/problems/angle-between-hands-of-a-clock/) | — |
| [999 地下城游戏](#999-地下城游戏) | 第 999 名 · 1 次 | [力扣 174](https://leetcode.cn/problems/dungeon-game/) | — |
| [1000 数组的相对排序](#1000-数组的相对排序) | 第 1000 名 · 1 次 | [力扣 1122](https://leetcode.cn/problems/relative-sort-array/) | — |
| [1001 统计重复个数](#1001-统计重复个数) | 第 1001 名 · 1 次 | [力扣 466](https://leetcode.cn/problems/count-the-repetitions/) | — |
| [1002 课程安排 IV](#1002-课程安排-iv) | 第 1002 名 · 1 次 | [力扣 1462](https://leetcode.cn/problems/course-schedule-iv/) | — |
| [1003 传递信息](#1003-传递信息) | 第 1003 名 · 1 次 | [力扣 LCP 07](https://leetcode.cn/problems/chuan-di-xin-xi/) | — |
| [1004 节点间通路](#1004-节点间通路) | 第 1004 名 · 1 次 | [力扣 面试题 04.01](https://leetcode.cn/problems/route-between-nodes-lcci/) | — |
| [1005 按字典序排列最小的等效字符串](#1005-按字典序排列最小的等效字符串) | 第 1005 名 · 1 次 | [力扣 1061](https://leetcode.cn/problems/lexicographically-smallest-equivalent-string/) | — |
| [1006 柠檬水找零](#1006-柠檬水找零) | 第 1006 名 · 1 次 | [力扣 860](https://leetcode.cn/problems/lemonade-change/) | [题解](https://programmercarl.com/algo/greedy/0860-lemonade-change.html) |
| [1007 最大宽度坡](#1007-最大宽度坡) | 第 1007 名 · 1 次 | [力扣 962](https://leetcode.cn/problems/maximum-width-ramp/) | — |
| [1008 从根到叶的二进制数之和](#1008-从根到叶的二进制数之和) | 第 1008 名 · 1 次 | [力扣 1022](https://leetcode.cn/problems/sum-of-root-to-leaf-binary-numbers/) | — |
| [1009 从叶结点开始的最小字符串](#1009-从叶结点开始的最小字符串) | 第 1009 名 · 1 次 | [力扣 988](https://leetcode.cn/problems/smallest-string-starting-from-leaf/) | — |
| [1010 在区间范围内统计奇数数目](#1010-在区间范围内统计奇数数目) | 第 1010 名 · 1 次 | [力扣 1523](https://leetcode.cn/problems/count-odd-numbers-in-an-interval-range/) | — |
| [1011 重复至少 K 次且长度为 M 的模式](#1011-重复至少-k-次且长度为-m-的模式) | 第 1011 名 · 1 次 | [力扣 1566](https://leetcode.cn/problems/detect-pattern-of-length-m-repeated-k-or-more-times/) | — |
| [1012 设计有限阻塞队列](#1012-设计有限阻塞队列) | 第 1012 名 · 1 次 | [力扣 1188](https://leetcode.cn/problems/design-bounded-blocking-queue/) | — |
| [1013 分割数组为连续子序列](#1013-分割数组为连续子序列) | 第 1013 名 · 1 次 | [力扣 659](https://leetcode.cn/problems/split-array-into-consecutive-subsequences/) | — |
| [1014 N 天后的牢房](#1014-n-天后的牢房) | 第 1014 名 · 1 次 | [力扣 957](https://leetcode.cn/problems/prison-cells-after-n-days/) | — |
| [1015 栈的最小值](#1015-栈的最小值) | 第 1015 名 · 1 次 | [力扣 面试题 03.02](https://leetcode.cn/problems/min-stack-lcci/) | — |
| [1016 URL化](#1016-url化) | 第 1016 名 · 1 次 | [力扣 面试题 01.03](https://leetcode.cn/problems/string-to-url-lcci/) | — |
| [1017 迷你语法分析器](#1017-迷你语法分析器) | 第 1017 名 · 1 次 | [力扣 385](https://leetcode.cn/problems/mini-parser/) | — |
| [1018 使序列递增的最小交换次数](#1018-使序列递增的最小交换次数) | 第 1018 名 · 1 次 | [力扣 801](https://leetcode.cn/problems/minimum-swaps-to-make-sequences-increasing/) | — |
| [1019 使网格图至少有一条有效路径的最小代价](#1019-使网格图至少有一条有效路径的最小代价) | 第 1019 名 · 1 次 | [力扣 1368](https://leetcode.cn/problems/minimum-cost-to-make-at-least-one-valid-path-in-a-grid/) | — |
| [1020 只有两个键的键盘](#1020-只有两个键的键盘) | 第 1020 名 · 1 次 | [力扣 650](https://leetcode.cn/problems/2-keys-keyboard/) | — |
| [1021 根到叶路径上的不足节点](#1021-根到叶路径上的不足节点) | 第 1021 名 · 1 次 | [力扣 1080](https://leetcode.cn/problems/insufficient-nodes-in-root-to-leaf-paths/) | — |
| [1022 不相交的握手](#1022-不相交的握手) | 第 1022 名 · 1 次 | [力扣 1259](https://leetcode.cn/problems/handshakes-that-dont-cross/) | — |
| [1023 二叉树着色游戏](#1023-二叉树着色游戏) | 第 1023 名 · 1 次 | [力扣 1145](https://leetcode.cn/problems/binary-tree-coloring-game/) | — |
| [1024 寻找右区间](#1024-寻找右区间) | 第 1024 名 · 1 次 | [力扣 436](https://leetcode.cn/problems/find-right-interval/) | — |
| [1025 金币路径](#1025-金币路径) | 第 1025 名 · 1 次 | [力扣 656](https://leetcode.cn/problems/coin-path/) | — |
| [1026 连接所有点的最小费用](#1026-连接所有点的最小费用) | 第 1026 名 · 1 次 | [力扣 1584](https://leetcode.cn/problems/min-cost-to-connect-all-points/) | — |
| [1027 统计不同回文子序列](#1027-统计不同回文子序列) | 第 1027 名 · 1 次 | [力扣 730](https://leetcode.cn/problems/count-different-palindromic-subsequences/) | — |
| [1028 分隔链表](#1028-分隔链表) | 第 1028 名 · 1 次 | [力扣 725](https://leetcode.cn/problems/split-linked-list-in-parts/) | — |
| [1029 第 N 个神奇数字](#1029-第-n-个神奇数字) | 第 1029 名 · 1 次 | [力扣 878](https://leetcode.cn/problems/nth-magical-number/) | — |
| [1030 在受污染的二叉树中查找元素](#1030-在受污染的二叉树中查找元素) | 第 1030 名 · 1 次 | [力扣 1261](https://leetcode.cn/problems/find-elements-in-a-contaminated-binary-tree/) | — |
| [1031 猜数字大小](#1031-猜数字大小) | 第 1031 名 · 1 次 | [力扣 374](https://leetcode.cn/problems/guess-number-higher-or-lower/) | — |
| [1032 最小高度树](#1032-最小高度树) | 第 1032 名 · 1 次 | [力扣 面试题 04.02](https://leetcode.cn/problems/minimum-height-tree-lcci/) | — |
| [1033 仅仅反转字母](#1033-仅仅反转字母) | 第 1033 名 · 1 次 | [力扣 917](https://leetcode.cn/problems/reverse-only-letters/) | — |
| [1034 通知所有员工所需的时间](#1034-通知所有员工所需的时间) | 第 1034 名 · 1 次 | [力扣 1376](https://leetcode.cn/problems/time-needed-to-inform-all-employees/) | — |
| [1035 排列硬币](#1035-排列硬币) | 第 1035 名 · 1 次 | [力扣 441](https://leetcode.cn/problems/arranging-coins/) | — |
| [1036 两个子序列的最大点积](#1036-两个子序列的最大点积) | 第 1036 名 · 1 次 | [力扣 1458](https://leetcode.cn/problems/max-dot-product-of-two-subsequences/) | — |
| [1037 猜猜这个单词](#1037-猜猜这个单词) | 第 1037 名 · 1 次 | [力扣 843](https://leetcode.cn/problems/guess-the-word/) | — |
| [1038 保证文件名唯一](#1038-保证文件名唯一) | 第 1038 名 · 1 次 | [力扣 1487](https://leetcode.cn/problems/making-file-names-unique/) | — |
| [1039 有序数组中差绝对值之和](#1039-有序数组中差绝对值之和) | 第 1039 名 · 1 次 | [力扣 1685](https://leetcode.cn/problems/sum-of-absolute-differences-in-a-sorted-array/) | — |
| [1040 全局倒置与局部倒置](#1040-全局倒置与局部倒置) | 第 1040 名 · 1 次 | [力扣 775](https://leetcode.cn/problems/global-and-local-inversions/) | — |
| [1041 在二叉树中分配硬币](#1041-在二叉树中分配硬币) | 第 1041 名 · 1 次 | [力扣 979](https://leetcode.cn/problems/distribute-coins-in-binary-tree/) | — |
| [1042 最小化去加油站的最大距离](#1042-最小化去加油站的最大距离) | 第 1042 名 · 1 次 | [力扣 774](https://leetcode.cn/problems/minimize-max-distance-to-gas-station/) | — |
| [1043 有序转化数组](#1043-有序转化数组) | 第 1043 名 · 1 次 | [力扣 360](https://leetcode.cn/problems/sort-transformed-array/) | — |
| [1044 最小化舍入误差以满足目标](#1044-最小化舍入误差以满足目标) | 第 1044 名 · 1 次 | [力扣 1058](https://leetcode.cn/problems/minimize-rounding-error-to-meet-target/) | — |
| [1045 锯齿迭代器](#1045-锯齿迭代器) | 第 1045 名 · 1 次 | [力扣 281](https://leetcode.cn/problems/zigzag-iterator/) | — |
| [1046 二倍数对数组](#1046-二倍数对数组) | 第 1046 名 · 1 次 | [力扣 954](https://leetcode.cn/problems/array-of-doubled-pairs/) | — |
| [1047 删列造序 II](#1047-删列造序-ii) | 第 1047 名 · 1 次 | [力扣 955](https://leetcode.cn/problems/delete-columns-to-make-sorted-ii/) | — |
| [1048 最长定差子序列](#1048-最长定差子序列) | 第 1048 名 · 1 次 | [力扣 1218](https://leetcode.cn/problems/longest-arithmetic-subsequence-of-given-difference/) | — |
| [1049 二叉树的堂兄弟节点](#1049-二叉树的堂兄弟节点) | 第 1049 名 · 1 次 | [力扣 993](https://leetcode.cn/problems/cousins-in-binary-tree/) | — |
| [1050 删除重复的电子邮箱](#1050-删除重复的电子邮箱) | 第 1050 名 · 1 次 | [力扣 196](https://leetcode.cn/problems/delete-duplicate-emails/) | — |
| [1051 消除游戏](#1051-消除游戏) | 第 1051 名 · 1 次 | [力扣 390](https://leetcode.cn/problems/elimination-game/) | — |
| [1052 字符串中的单词数](#1052-字符串中的单词数) | 第 1052 名 · 1 次 | [力扣 434](https://leetcode.cn/problems/number-of-segments-in-a-string/) | — |
| [1053 上升的温度](#1053-上升的温度) | 第 1053 名 · 1 次 | [力扣 197](https://leetcode.cn/problems/rising-temperature/) | — |
| [1054 找出最长的超赞子字符串](#1054-找出最长的超赞子字符串) | 第 1054 名 · 1 次 | [力扣 1542](https://leetcode.cn/problems/find-longest-awesome-substring/) | — |
| [1055 分数排名](#1055-分数排名) | 第 1055 名 · 1 次 | [力扣 178](https://leetcode.cn/problems/rank-scores/) | — |
| [1056 第N高的薪水](#1056-第n高的薪水) | 第 1056 名 · 1 次 | [力扣 177](https://leetcode.cn/problems/nth-highest-salary/) | — |
| [1057 超过经理收入的员工](#1057-超过经理收入的员工) | 第 1057 名 · 1 次 | [力扣 181](https://leetcode.cn/problems/employees-earning-more-than-their-managers/) | — |
| [1058 花括号展开 II](#1058-花括号展开-ii) | 第 1058 名 · 1 次 | [力扣 1096](https://leetcode.cn/problems/brace-expansion-ii/) | — |
| [1059 BiNode](#1059-binode) | 第 1059 名 · 1 次 | [力扣 面试题 17.12](https://leetcode.cn/problems/binode-lcci/) | — |
| [1060 种花问题](#1060-种花问题) | 第 1060 名 · 1 次 | [力扣 605](https://leetcode.cn/problems/can-place-flowers/) | — |
| [1061 一维数组的动态和](#1061-一维数组的动态和) | 第 1061 名 · 1 次 | [力扣 1480](https://leetcode.cn/problems/running-sum-of-1d-array/) | — |
| [1062 二叉搜索树的范围和](#1062-二叉搜索树的范围和) | 第 1062 名 · 1 次 | [力扣 938](https://leetcode.cn/problems/range-sum-of-bst/) | — |
| [1063 二维区域和检索 - 可变](#1063-二维区域和检索---可变) | 第 1063 名 · 1 次 | [力扣 308](https://leetcode.cn/problems/range-sum-query-2d-mutable/) | — |
| [1064 栈排序](#1064-栈排序) | 第 1064 名 · 1 次 | [力扣 面试题 03.05](https://leetcode.cn/problems/sort-of-stacks-lcci/) | — |
| [1065 石子游戏 VII](#1065-石子游戏-vii) | 第 1065 名 · 1 次 | [力扣 1690](https://leetcode.cn/problems/stone-game-vii/) | — |
| [1066 连接词](#1066-连接词) | 第 1066 名 · 1 次 | [力扣 472](https://leetcode.cn/problems/concatenated-words/) | — |
| [1067 找不同](#1067-找不同) | 第 1067 名 · 1 次 | [力扣 389](https://leetcode.cn/problems/find-the-difference/) | — |
| [1068 汇总区间](#1068-汇总区间) | 第 1068 名 · 1 次 | [力扣 228](https://leetcode.cn/problems/summary-ranges/) | — |
| [1069 和相同的二元子数组](#1069-和相同的二元子数组) | 第 1069 名 · 1 次 | [力扣 930](https://leetcode.cn/problems/binary-subarrays-with-sum/) | — |
| [1070 查找两棵二叉搜索树之和](#1070-查找两棵二叉搜索树之和) | 第 1070 名 · 1 次 | [力扣 1214](https://leetcode.cn/problems/two-sum-bsts/) | — |
| [1071 T9键盘](#1071-t9键盘) | 第 1071 名 · 1 次 | [力扣 面试题 16.20](https://leetcode.cn/problems/t9-lcci/) | — |
| [1072 完成所有任务的最少初始能量](#1072-完成所有任务的最少初始能量) | 第 1072 名 · 1 次 | [力扣 1665](https://leetcode.cn/problems/minimum-initial-energy-to-finish-tasks/) | — |
| [1073 重新排列句子中的单词](#1073-重新排列句子中的单词) | 第 1073 名 · 1 次 | [力扣 1451](https://leetcode.cn/problems/rearrange-words-in-a-sentence/) | — |
| [1074 和为奇数的子数组数目](#1074-和为奇数的子数组数目) | 第 1074 名 · 1 次 | [力扣 1524](https://leetcode.cn/problems/number-of-sub-arrays-with-odd-sum/) | — |
| [1075 到最近的人的最大距离](#1075-到最近的人的最大距离) | 第 1075 名 · 1 次 | [力扣 849](https://leetcode.cn/problems/maximize-distance-to-closest-person/) | — |
| [1076 键值映射](#1076-键值映射) | 第 1076 名 · 1 次 | [力扣 677](https://leetcode.cn/problems/map-sum-pairs/) | — |
| [1077 验证二叉树](#1077-验证二叉树) | 第 1077 名 · 1 次 | [力扣 1361](https://leetcode.cn/problems/validate-binary-tree-nodes/) | — |
| [1078 包含min函数的栈](#1078-包含min函数的栈) | 第 1078 名 · 1 次 | [力扣 LCR 147](https://leetcode.cn/problems/bao-han-minhan-shu-de-zhan-lcof/) | — |
| [1079 最多能完成排序的块 II](#1079-最多能完成排序的块-ii) | 第 1079 名 · 1 次 | [力扣 768](https://leetcode.cn/problems/max-chunks-to-make-sorted-ii/) | — |
| [1080 图像重叠](#1080-图像重叠) | 第 1080 名 · 1 次 | [力扣 835](https://leetcode.cn/problems/image-overlap/) | — |
| [1081 分割连接字符串](#1081-分割连接字符串) | 第 1081 名 · 1 次 | [力扣 555](https://leetcode.cn/problems/split-concatenated-strings/) | — |
| [1082 用户分组](#1082-用户分组) | 第 1082 名 · 1 次 | [力扣 1282](https://leetcode.cn/problems/group-the-people-given-the-group-size-they-belong-to/) | — |
| [1083 二叉树寻路](#1083-二叉树寻路) | 第 1083 名 · 1 次 | [力扣 1104](https://leetcode.cn/problems/path-in-zigzag-labelled-binary-tree/) | — |
| [1084 生存人数](#1084-生存人数) | 第 1084 名 · 1 次 | [力扣 面试题 16.10](https://leetcode.cn/problems/living-people-lcci/) | — |
| [1085 两球之间的磁力](#1085-两球之间的磁力) | 第 1085 名 · 1 次 | [力扣 1552](https://leetcode.cn/problems/magnetic-force-between-two-balls/) | — |
| [1086 平面上的最近距离](#1086-平面上的最近距离) | 第 1086 名 · 1 次 | [力扣 612](https://leetcode.cn/problems/shortest-distance-in-a-plane/) | — |
| [1087 统计全 1 子矩形](#1087-统计全-1-子矩形) | 第 1087 名 · 1 次 | [力扣 1504](https://leetcode.cn/problems/count-submatrices-with-all-ones/) | — |
| [1088 可以攻击国王的皇后](#1088-可以攻击国王的皇后) | 第 1088 名 · 1 次 | [力扣 1222](https://leetcode.cn/problems/queens-that-can-attack-the-king/) | — |
| [1089 字符频次唯一的最小删除次数](#1089-字符频次唯一的最小删除次数) | 第 1089 名 · 1 次 | [力扣 1647](https://leetcode.cn/problems/minimum-deletions-to-make-character-frequencies-unique/) | — |
| [1090 黑名单中的随机数](#1090-黑名单中的随机数) | 第 1090 名 · 1 次 | [力扣 710](https://leetcode.cn/problems/random-pick-with-blacklist/) | — |
| [1091 天际线问题](#1091-天际线问题) | 第 1091 名 · 1 次 | [力扣 218](https://leetcode.cn/problems/the-skyline-problem/) | — |
| [1092 缀点成线](#1092-缀点成线) | 第 1092 名 · 1 次 | [力扣 1232](https://leetcode.cn/problems/check-if-it-is-a-straight-line/) | — |
| [1093 重塑矩阵](#1093-重塑矩阵) | 第 1093 名 · 1 次 | [力扣 566](https://leetcode.cn/problems/reshape-the-matrix/) | — |
| [1094 自然数数组的排序](#1094-自然数数组的排序) | 第 1094 名 · 1 次 · 补充题15 | [力扣练习 912](https://leetcode.cn/problems/sort-an-array/) | — |
| [1095 删除中间节点](#1095-删除中间节点) | 第 1095 名 · 1 次 | [力扣 面试题 02.03](https://leetcode.cn/problems/delete-middle-node-lcci/) | — |
| [1096 后继者](#1096-后继者) | 第 1096 名 · 1 次 | [力扣 面试题 04.06](https://leetcode.cn/problems/successor-lcci/) | — |
| [1097 检查替换后的词是否有效](#1097-检查替换后的词是否有效) | 第 1097 名 · 1 次 | [力扣 1003](https://leetcode.cn/problems/check-if-word-is-valid-after-substitutions/) | — |
| [1098 设计文件系统](#1098-设计文件系统) | 第 1098 名 · 1 次 | [力扣 1166](https://leetcode.cn/problems/design-file-system/) | — |
| [1099 单词替换](#1099-单词替换) | 第 1099 名 · 1 次 | [力扣 648](https://leetcode.cn/problems/replace-words/) | — |
| [1100 无向图中连通分量的数目](#1100-无向图中连通分量的数目) | 第 1100 名 · 1 次 | [力扣 323](https://leetcode.cn/problems/number-of-connected-components-in-an-undirected-graph/) | [专题](https://programmercarl.com/algo/graph/union-find-basics.html) |
| [1101 漂亮数组](#1101-漂亮数组) | 第 1101 名 · 1 次 | [力扣 932](https://leetcode.cn/problems/beautiful-array/) | — |
| [1102 三个无重叠子数组的最大和](#1102-三个无重叠子数组的最大和) | 第 1102 名 · 1 次 | [力扣 689](https://leetcode.cn/problems/maximum-sum-of-3-non-overlapping-subarrays/) | — |
| [1103 单词接龙 II](#1103-单词接龙-ii) | 第 1103 名 · 1 次 | [力扣 126](https://leetcode.cn/problems/word-ladder-ii/) | — |
| [1104 定长子串中元音的最大数目](#1104-定长子串中元音的最大数目) | 第 1104 名 · 1 次 | [力扣 1456](https://leetcode.cn/problems/maximum-number-of-vowels-in-a-substring-of-given-length/) | — |
| [1105 在LR字符串中交换相邻字符](#1105-在lr字符串中交换相邻字符) | 第 1105 名 · 1 次 | [力扣 777](https://leetcode.cn/problems/swap-adjacent-in-lr-string/) | — |
| [1106 可怜的小猪](#1106-可怜的小猪) | 第 1106 名 · 1 次 | [力扣 458](https://leetcode.cn/problems/poor-pigs/) | — |
| [1107 交换字符使得字符串相同](#1107-交换字符使得字符串相同) | 第 1107 名 · 1 次 | [力扣 1247](https://leetcode.cn/problems/minimum-swaps-to-make-strings-equal/) | — |
| [1108 最佳的碰头地点](#1108-最佳的碰头地点) | 第 1108 名 · 1 次 | [力扣 296](https://leetcode.cn/problems/best-meeting-point/) | — |
| [1109 最长数对链](#1109-最长数对链) | 第 1109 名 · 1 次 | [力扣 646](https://leetcode.cn/problems/maximum-length-of-pair-chain/) | — |
| [1110 相似度为 K 的字符串](#1110-相似度为-k-的字符串) | 第 1110 名 · 1 次 | [力扣 854](https://leetcode.cn/problems/k-similar-strings/) | — |
| [1111 破坏回文串](#1111-破坏回文串) | 第 1111 名 · 1 次 | [力扣 1328](https://leetcode.cn/problems/break-a-palindrome/) | — |
| [1112 递增顺序查找树](#1112-递增顺序查找树) | 第 1112 名 · 1 次 | [力扣 897](https://leetcode.cn/problems/increasing-order-search-tree/) | — |
| [1113 翻转矩阵后的得分](#1113-翻转矩阵后的得分) | 第 1113 名 · 1 次 | [力扣 861](https://leetcode.cn/problems/score-after-flipping-matrix/) | — |
| [1114 连续字符](#1114-连续字符) | 第 1114 名 · 1 次 | [力扣 1446](https://leetcode.cn/problems/consecutive-characters/) | — |
| [1115 有效的山脉数组](#1115-有效的山脉数组) | 第 1115 名 · 1 次 | [力扣 941](https://leetcode.cn/problems/valid-mountain-array/) | [题解](https://programmercarl.com/algo/other/0941-valid-mountain-array.html) |
| [1116 比较含退格的字符串](#1116-比较含退格的字符串) | 第 1116 名 · 1 次 | [力扣 844](https://leetcode.cn/problems/backspace-string-compare/) | [题解](https://programmercarl.com/algo/other/0844-backspace-string-compare.html) |
| [1117 数组的最小偏移量](#1117-数组的最小偏移量) | 第 1117 名 · 1 次 | [力扣 1675](https://leetcode.cn/problems/minimize-deviation-in-array/) | — |
| [1118 可以被一步捕获的棋子数](#1118-可以被一步捕获的棋子数) | 第 1118 名 · 1 次 | [力扣 999](https://leetcode.cn/problems/available-captures-for-rook/) | — |
| [1119 按递增顺序显示卡牌](#1119-按递增顺序显示卡牌) | 第 1119 名 · 1 次 | [力扣 950](https://leetcode.cn/problems/reveal-cards-in-increasing-order/) | — |
| [1120 至少有5名直接下属的经理](#1120-至少有5名直接下属的经理) | 第 1120 名 · 1 次 | [力扣 570](https://leetcode.cn/problems/managers-with-at-least-5-direct-reports/) | — |
| [1121 设计推特](#1121-设计推特) | 第 1121 名 · 1 次 | [力扣 355](https://leetcode.cn/problems/design-twitter/) | — |
| [1122 商品折扣后的最终价格](#1122-商品折扣后的最终价格) | 第 1122 名 · 1 次 | [力扣 1475](https://leetcode.cn/problems/final-prices-with-a-special-discount-in-a-shop/) | — |
| [1123 翻转对](#1123-翻转对) | 第 1123 名 · 1 次 | [力扣 493](https://leetcode.cn/problems/reverse-pairs/) | — |
| [1124 速算机器人](#1124-速算机器人) | 第 1124 名 · 1 次 | [力扣 LCP 17](https://leetcode.cn/problems/nGK0Fy/) | — |
| [1125 三等分](#1125-三等分) | 第 1125 名 · 1 次 | [力扣 927](https://leetcode.cn/problems/three-equal-parts/) | — |
| [1126 最长快乐字符串](#1126-最长快乐字符串) | 第 1126 名 · 1 次 | [力扣 1405](https://leetcode.cn/problems/longest-happy-string/) | — |
| [1127 跳跃游戏 III](#1127-跳跃游戏-iii) | 第 1127 名 · 1 次 | [力扣 1306](https://leetcode.cn/problems/jump-game-iii/) | — |
| [1128 有效的完全平方数](#1128-有效的完全平方数) | 第 1128 名 · 1 次 | [力扣 367](https://leetcode.cn/problems/valid-perfect-square/) | — |
| [1129 堆盘子](#1129-堆盘子) | 第 1129 名 · 1 次 | [力扣 面试题 03.03](https://leetcode.cn/problems/stack-of-plates-lcci/) | — |
| [1130 覆盖](#1130-覆盖) | 第 1130 名 · 1 次 | [力扣 LCP 04](https://leetcode.cn/problems/broken-board-dominoes/) | — |
| [1131 水资源分配优化](#1131-水资源分配优化) | 第 1131 名 · 1 次 | [力扣 1168](https://leetcode.cn/problems/optimize-water-distribution-in-a-village/) | — |
| [1132 电影评分](#1132-电影评分) | 第 1132 名 · 1 次 | [力扣 1341](https://leetcode.cn/problems/movie-rating/) | — |
| [1133 自由之路](#1133-自由之路) | 第 1133 名 · 1 次 | [力扣 514](https://leetcode.cn/problems/freedom-trail/) | — |
| [1134 两个稀疏向量的点积](#1134-两个稀疏向量的点积) | 第 1134 名 · 1 次 | [力扣 1570](https://leetcode.cn/problems/dot-product-of-two-sparse-vectors/) | — |
| [1135 最大网络秩](#1135-最大网络秩) | 第 1135 名 · 1 次 | [力扣 1615](https://leetcode.cn/problems/maximal-network-rank/) | — |
| [1136 子数组最大平均数 I](#1136-子数组最大平均数-i) | 第 1136 名 · 1 次 | [力扣 643](https://leetcode.cn/problems/maximum-average-subarray-i/) | — |
| [1137 各位相加](#1137-各位相加) | 第 1137 名 · 1 次 | [力扣 258](https://leetcode.cn/problems/add-digits/) | — |
| [1138 范围求和 II](#1138-范围求和-ii) | 第 1138 名 · 1 次 | [力扣 598](https://leetcode.cn/problems/range-addition-ii/) | — |
| [1139 情侣牵手](#1139-情侣牵手) | 第 1139 名 · 1 次 | [力扣 765](https://leetcode.cn/problems/couples-holding-hands/) | — |
| [1140 自除数](#1140-自除数) | 第 1140 名 · 1 次 | [力扣 728](https://leetcode.cn/problems/self-dividing-numbers/) | — |
| [1141 每日新用户统计](#1141-每日新用户统计) | 第 1141 名 · 1 次 | [力扣 1107](https://leetcode.cn/problems/new-users-daily-count/) | — |
| [1142 生成数组](#1142-生成数组) | 第 1142 名 · 1 次 | [力扣 1420](https://leetcode.cn/problems/build-array-where-you-can-find-the-maximum-exactly-k-comparisons/) | — |
| [1143 1比特与2比特字符](#1143-1比特与2比特字符) | 第 1143 名 · 1 次 | [力扣 717](https://leetcode.cn/problems/1-bit-and-2-bit-characters/) | — |
| [1144 石子游戏 V](#1144-石子游戏-v) | 第 1144 名 · 1 次 | [力扣 1563](https://leetcode.cn/problems/stone-game-v/) | — |
| [1145 设计内存文件系统](#1145-设计内存文件系统) | 第 1145 名 · 1 次 | [力扣 588](https://leetcode.cn/problems/design-in-memory-file-system/) | — |
| [1146 轰炸敌人](#1146-轰炸敌人) | 第 1146 名 · 1 次 | [力扣 361](https://leetcode.cn/problems/bomb-enemy/) | — |
| [1147 二叉树中最长的连续序列](#1147-二叉树中最长的连续序列) | 第 1147 名 · 1 次 | [力扣 549](https://leetcode.cn/problems/binary-tree-longest-consecutive-sequence-ii/) | — |
| [1148 在系统中查找重复文件](#1148-在系统中查找重复文件) | 第 1148 名 · 1 次 | [力扣 609](https://leetcode.cn/problems/find-duplicate-file-in-system/) | — |
| [1149 直方图的水量](#1149-直方图的水量) | 第 1149 名 · 1 次 | [力扣 面试题 17.21](https://leetcode.cn/problems/volume-of-histogram-lcci/) | — |
| [1150 员工薪水中位数](#1150-员工薪水中位数) | 第 1150 名 · 1 次 | [力扣 569](https://leetcode.cn/problems/median-employee-salary/) | — |
| [1151 区域和检索 - 数组可修改](#1151-区域和检索---数组可修改) | 第 1151 名 · 1 次 | [力扣 307](https://leetcode.cn/problems/range-sum-query-mutable/) | — |
| [1152 独特的电子邮件地址](#1152-独特的电子邮件地址) | 第 1152 名 · 1 次 | [力扣 929](https://leetcode.cn/problems/unique-email-addresses/) | — |
| [1153 矩阵区域和](#1153-矩阵区域和) | 第 1153 名 · 1 次 | [力扣 1314](https://leetcode.cn/problems/matrix-block-sum/) | — |
| [1154 完全二叉树插入器](#1154-完全二叉树插入器) | 第 1154 名 · 1 次 | [力扣 919](https://leetcode.cn/problems/complete-binary-tree-inserter/) | — |
| [1155 具有所有最深结点的最小子树](#1155-具有所有最深结点的最小子树) | 第 1155 名 · 1 次 | [力扣 865](https://leetcode.cn/problems/smallest-subtree-with-all-the-deepest-nodes/) | — |
| [1156 最高的广告牌](#1156-最高的广告牌) | 第 1156 名 · 1 次 | [力扣 956](https://leetcode.cn/problems/tallest-billboard/) | — |
| [1157 矩阵中最长的连续1线段](#1157-矩阵中最长的连续1线段) | 第 1157 名 · 1 次 | [力扣 562](https://leetcode.cn/problems/longest-line-of-consecutive-one-in-matrix/) | — |
| [1158 段式回文](#1158-段式回文) | 第 1158 名 · 1 次 | [力扣 1147](https://leetcode.cn/problems/longest-chunked-palindrome-decomposition/) | — |
| [1159 函数的独占时间](#1159-函数的独占时间) | 第 1159 名 · 1 次 | [力扣 636](https://leetcode.cn/problems/exclusive-time-of-functions/) | — |
| [1160 将 N 叉树编码为二叉树](#1160-将-n-叉树编码为二叉树) | 第 1160 名 · 1 次 | [力扣 431](https://leetcode.cn/problems/encode-n-ary-tree-to-binary-tree/) | — |
| [1161 顺序查找](#1161-顺序查找) | 关联「二分查找」 · 153 次 | [力扣练习 704](https://leetcode.cn/problems/binary-search/) | — |
| [1162 upperBound · 右边界](#1162-upperbound--右边界) | 关联「在排序数组中查找元素的第一个和最后一个位置」 · 104 次 | [力扣练习 34](https://leetcode.cn/problems/find-first-and-last-position-of-element-in-sorted-array/) | [关联题](https://programmercarl.com/algo/other/0034-find-first-and-last-position-of-element-in-sorted-array.html) |
| [1163 普通栈操作](#1163-普通栈操作) | 关联「用队列实现栈」 · 36 次 | [力扣练习 225](https://leetcode.cn/problems/implement-stack-using-queues/) | [专题](https://programmercarl.com/algo/stack-queue/stack-and-queue-basics.html) |
| [1164 普通队列操作](#1164-普通队列操作) | 关联「设计循环队列」 · 18 次 | [力扣练习 622](https://leetcode.cn/problems/design-circular-queue/) | [专题](https://programmercarl.com/algo/stack-queue/stack-and-queue-basics.html) |
| [1165 哈希表与冲突链](#1165-哈希表与冲突链) | 关联「设计哈希映射」 · 15 次 | [力扣练习 706](https://leetcode.cn/problems/design-hashmap/) | [专题](https://programmercarl.com/algo/hash-table/hash-table-basics.html#%E6%8B%89%E9%93%BE%E6%B3%95) |
| [1166 冒泡排序](#1166-冒泡排序) | 关联「排序数组」 · 14 次 | [力扣练习 912](https://leetcode.cn/problems/sort-an-array/) | — |
| [1167 大根堆与小根堆](#1167-大根堆与小根堆) | 关联「排序数组」 · 14 次 | [力扣练习 912](https://leetcode.cn/problems/sort-an-array/) | — |
| [1168 插入排序](#1168-插入排序) | 关联「排序数组」 · 14 次 | [力扣练习 912](https://leetcode.cn/problems/sort-an-array/) | — |
| [1169 选择排序](#1169-选择排序) | 关联「排序数组」 · 14 次 | [力扣练习 912](https://leetcode.cn/problems/sort-an-array/) | — |
| [1170 递归求阶乘](#1170-递归求阶乘) | 关联「阶乘后的零」 · 13 次 | [力扣练习 172](https://leetcode.cn/problems/factorial-trailing-zeroes/) | — |
| [1171 lowerBound · 左边界](#1171-lowerbound--左边界) | 关联「搜索插入位置」 · 8 次 | [力扣练习 35](https://leetcode.cn/problems/search-insert-position/) | [关联题](https://programmercarl.com/algo/other/0035-search-insert-position.html) |
| [1172 差分数组](#1172-差分数组) | 关联「航班预订统计」 · 7 次 | [力扣练习 1109](https://leetcode.cn/problems/corporate-flight-bookings/) | — |
| [1173 数组插入与删除](#1173-数组插入与删除) | 关联「移除元素」 · 5 次 | [力扣练习 27](https://leetcode.cn/problems/remove-element/) | [专题](https://programmercarl.com/algo/array/array-basics.html) |
| [1174 前缀和](#1174-前缀和) | 关联「区域和检索 - 数组不可变」 · 5 次 | [力扣练习 303](https://leetcode.cn/problems/range-sum-query-immutable/) | [专题](https://programmercarl.com/algo/array/kamacoder-0058-range-sum.html) |
| [1175 Dijkstra 最短路径](#1175-dijkstra-最短路径) | 关联「网络延迟时间」 · 4 次 | [力扣练习 743](https://leetcode.cn/problems/network-delay-time/) | [专题](https://programmercarl.com/algo/graph/kamacoder-0047-meeting-dijkstra-heap.html) |
| [1176 二叉搜索树 · 插入、查找与删除](#1176-二叉搜索树--插入查找与删除) | 关联「二叉搜索树中的搜索」 · 4 次 | [力扣练习 700](https://leetcode.cn/problems/search-in-a-binary-search-tree/) | [专题](https://programmercarl.com/algo/binary-tree/binary-tree-basics.html#%E4%BA%8C%E5%8F%89%E6%90%9C%E7%B4%A2%E6%A0%91) |
| [1177 0-1 背包](#1177-0-1-背包) | 关联「一和零」 · 3 次 | [力扣练习 474](https://leetcode.cn/problems/ones-and-zeroes/) | [专题](https://programmercarl.com/algo/dynamic-programming/zero-one-knapsack-basics-part-1.html) |
| [1178 完全背包](#1178-完全背包) | 关联「组合总和 Ⅳ」 · 3 次 | [力扣练习 377](https://leetcode.cn/problems/combination-sum-iv/) | [专题](https://programmercarl.com/algo/other/complete-knapsack-one-dimensional.html) |
| [1179 二维前缀和](#1179-二维前缀和) | 关联「二维区域和检索 - 矩阵不可变」 · 3 次 | [力扣练习 304](https://leetcode.cn/problems/range-sum-query-2d-immutable/) | — |
| [1180 Bellman-Ford 最短路径](#1180-bellman-ford-最短路径) | 关联「K 站中转内最便宜的航班」 · 2 次 | [力扣练习 787](https://leetcode.cn/problems/cheapest-flights-within-k-stops/) | [专题](https://programmercarl.com/algo/graph/kamacoder-0094-city-goods-transportation-i.html) |
| [1181 Floyd 全源最短路径](#1181-floyd-全源最短路径) | 关联「阈值距离内邻居最少的城市」 · 2 次 | [力扣练习 1334](https://leetcode.cn/problems/find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance/) | [专题](https://programmercarl.com/algo/graph/kamacoder-0097-xiaoming-visits-park.html) |
| [1182 单链表操作](#1182-单链表操作) | 关联「设计链表」 · 2 次 | [力扣练习 707](https://leetcode.cn/problems/design-linked-list/) | [专题](https://programmercarl.com/algo/linked-list/linked-list-basics.html#%E9%93%BE%E8%A1%A8%E7%9A%84%E6%93%8D%E4%BD%9C) |
| [1183 双向链表操作](#1183-双向链表操作) | 关联「设计链表」 · 2 次 | [力扣练习 707](https://leetcode.cn/problems/design-linked-list/) | [专题](https://programmercarl.com/algo/linked-list/linked-list-basics.html#%E5%8F%8C%E9%93%BE%E8%A1%A8) |
| [1184 循环单链表操作](#1184-循环单链表操作) | 关联「设计链表」 · 2 次 | [力扣练习 707](https://leetcode.cn/problems/design-linked-list/) | [专题](https://programmercarl.com/algo/linked-list/linked-list-basics.html#%E5%BE%AA%E7%8E%AF%E9%93%BE%E8%A1%A8) |
| [1185 红黑树基础操作 · 左倾红黑树](#1185-红黑树基础操作--左倾红黑树) | 关联「存在重复元素 III」 · 2 次 | [力扣练习 220](https://leetcode.cn/problems/contains-duplicate-iii/) | — |
| [1186 AVL 树 · 高度平衡与旋转](#1186-avl-树--高度平衡与旋转) | 关联「将二叉搜索树变平衡」 · 1 次 | [力扣练习 1382](https://leetcode.cn/problems/balance-a-binary-search-tree/) | [专题](https://programmercarl.com/algo/binary-tree/binary-tree-basics.html#%E5%B9%B3%E8%A1%A1%E4%BA%8C%E5%8F%89%E6%90%9C%E7%B4%A2%E6%A0%91) |
| [1187 Kruskal 最小生成树](#1187-kruskal-最小生成树) | 关联「连接所有点的最小费用」 · 1 次 | [力扣练习 1584](https://leetcode.cn/problems/min-cost-to-connect-all-points/) | [专题](https://programmercarl.com/algo/graph/kamacoder-0053-treasure-kruskal.html) |
| [1188 Prim 最小生成树](#1188-prim-最小生成树) | 关联「连接所有点的最小费用」 · 1 次 | [力扣练习 1584](https://leetcode.cn/problems/min-cost-to-connect-all-points/) | [专题](https://programmercarl.com/algo/graph/kamacoder-0053-treasure-prim.html) |
| [1189 双端队列操作](#1189-双端队列操作) | 未收录 | [力扣练习 641](https://leetcode.cn/problems/design-circular-deque/) | — |
| [1190 图的广度优先搜索 BFS](#1190-图的广度优先搜索-bfs) | 未收录 | [力扣练习 1971](https://leetcode.cn/problems/find-if-path-exists-in-graph/) | [专题](https://programmercarl.com/algo/graph/breadth-first-search-basics.html) |
| [1191 图的深度优先搜索 DFS](#1191-图的深度优先搜索-dfs) | 未收录 | [力扣练习 1971](https://leetcode.cn/problems/find-if-path-exists-in-graph/) | [专题](https://programmercarl.com/algo/graph/depth-first-search-basics.html) |
| [1192 并查集路径压缩](#1192-并查集路径压缩) | 未收录 | [力扣练习 1971](https://leetcode.cn/problems/find-if-path-exists-in-graph/) | [专题](https://programmercarl.com/algo/graph/union-find-basics.html#%E8%B7%AF%E5%BE%84%E5%8E%8B%E7%BC%A9) |
| [1193 离散化](#1193-离散化) | 未收录 | [力扣练习 1331](https://leetcode.cn/problems/rank-transform-of-an-array/) | — |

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

**第 9 名 · 361 次 · 补充题4**　·　[力扣 912](https://leetcode.cn/problems/sort-an-array/)　·　[返回索引](#题目索引)

补充题4。力扣链接用于相关练习，输入和任务可能与本题不同。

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

### 077 最大数

**第 77 名 · 86 次**　·　[力扣 179](https://leetcode.cn/problems/largest-number/)　·　[返回索引](#题目索引)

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

### 078 和为 K 的子数组

**第 78 名 · 85 次**　·　[力扣 560](https://leetcode.cn/problems/subarray-sum-equals-k/)　·　[返回索引](#题目索引)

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

## CodeTop 第 101 至 300 名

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

### 102 手撕堆排序

**第 102 名 · 64 次 · 补充题6**　·　[力扣 912](https://leetcode.cn/problems/sort-an-array/)　·　[返回索引](#题目索引)

补充题6。力扣链接用于相关练习，输入和任务可能与本题不同。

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

### 103 验证IP地址

**第 103 名 · 62 次**　·　[力扣 468](https://leetcode.cn/problems/validate-ip-address/)　·　[返回索引](#题目索引)

判断给定的地址文本属于 IPv4、IPv6 还是两者都不符合。IPv4 要求四段十进制数，每段在 0 到 255 之间且不能有多余的前导零。IPv6 要求八段一至四位的十六进制数，不接受压缩写法。

#### 输入与输出

输入一行地址，输出 IPv4、IPv6 或 Neither。允许测试空段、混合分隔符和非法字符。

#### 数据范围与约定

输入至多 64 个可打印 ASCII 字符。英文十六进制字母可大写或小写。不省略任何一段。

#### 示例 1

输入

~~~text
172.16.254.1
~~~

输出

~~~text
IPv4
~~~

四个十进制段分别是 172、16、254、1，均在允许范围内，也没有多余的前导零。

### 104 单词搜索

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

### 105 二叉树的序列化与反序列化

**第 105 名 · 60 次**　·　[力扣 297](https://leetcode.cn/problems/serialize-and-deserialize-binary-tree/)　·　[返回索引](#题目索引)

把一棵整数二叉树编码成文本，再仅根据这份文本重建一棵新树。重建结果要保留每个节点的值以及左右孩子的位置，允许有相同的节点值。

#### 输入与输出

输入紧凑层序，空孩子写 null，空树用 []。输出重建树的层序，省略末尾连续的 null。编码内容可在画布中查看。

#### 数据范围与约定

层序最多 63 个位置，非空节点使用 32 位整数。内部编码用逗号分隔并以 # 表示一个空指针。

#### 示例 1

输入

~~~text
1 2 3 null null 4 5
~~~

输出

~~~text
[1, 2, 3, null, null, 4, 5]
~~~

节点 2 没有孩子，节点 3 拥有 4 和 5 两个孩子。保存空位才能在读回时把它们接到正确的父节点。

### 106 盛最多水的容器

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

### 107 寻找旋转排序数组中的最小值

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

### 108 复制带随机指针的链表

**第 108 名 · 59 次**　·　[力扣 138](https://leetcode.cn/problems/copy-list-with-random-pointer/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 随机链表的复制](https://programmercarl.com/hot100/0138.copy-list-with-random-pointer.html)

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

### 109 基本计算器

**第 109 名 · 58 次**　·　[力扣 224](https://leetcode.cn/problems/basic-calculator/)　·　[返回索引](#题目索引)

计算含加号、减号、圆括号和十进制整数的合法表达式。允许空格和一元负号，不调用语言自带的表达式求值函数。

#### 输入与输出

输入一行算式，输出一个整数。允许括号嵌套，例如 -(2 - 5)。

#### 数据范围与约定

算式长度不超过 100，每个非负数字块不超过七位。可包含一元负号，输入必须符合题目语法。

#### 示例 1

输入

~~~text
1-(2-3)+4
~~~

输出

~~~text
6
~~~

括号中 2−3 得到 −1，外层的减号作用在整个括号上，因此结果为 1−(−1)+4，即 6。

### 110 全排列 II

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

### 111 LFU缓存

**第 111 名 · 58 次**　·　[力扣 460](https://leetcode.cn/problems/lfu-cache/)　·　[返回索引](#题目索引)

实现固定容量的 LFU 缓存。读取已存在的键或更新它的值都会增加一次使用次数。新键初始次数为一。空间不足时，先淘汰频次最低的键，并列时淘汰其中最久未访问的键。

#### 输入与输出

首行容量，次行操作矩阵。1 k v 表示写入，0 k 0 表示读取，操作间用英文分号。输出所有读取的结果，未命中记 −1。

#### 数据范围与约定

容量为 0 到 12，最多 40 次操作，键值取非负 32 位整数。空操作表用 [] 表示。

#### 示例 1

输入

~~~text
2
1 1 10;1 2 20;0 1 0;1 3 30;0 2 0;0 3 0
~~~

输出

~~~text
[10, -1, 30]
~~~

前两个键频次均为一。读取键 1 后它升到两次，写入键 3 时淘汰键 2。因此接下来读不到 2，读 3 得到 30。

### 112 跳跃游戏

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

### 113 树的子结构

**第 113 名 · 56 次**　·　[力扣 LCR 143](https://leetcode.cn/problems/shu-de-zi-jie-gou-lcof/)　·　[返回索引](#题目索引)

给定两棵二叉树，判断能否从第一棵树的某个节点开始，按第二棵树的左右孩子关系找到所有对应节点。值必须相同，第一棵树可以有多余分支。约定空树不是任何树的子结构。

#### 输入与输出

输入两行紧凑层序，分别是原树和模式树。null 表示空孩子，[] 表示空树。输出 true 或 false。

#### 数据范围与约定

每棵树最多输入 63 个位置，允许同一数值在树中重复出现。必须按父子方向逐层匹配。

#### 示例 1

输入

~~~text
3 4 5 1 2
4 1
~~~

输出

~~~text
true
~~~

原树中的节点 4 有左孩子 1，已覆盖模式的全部节点。原树中额外存在的右孩子 2 不影响匹配。

### 114 买卖股票的最佳时机 III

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

### 115 移掉K位数字

**第 115 名 · 55 次**　·　[力扣 402](https://leetcode.cn/problems/remove-k-digits/)　·　[返回索引](#题目索引)

从非负十进制整数的字符串中删掉恰好 k 位，保留其他数字的先后顺序。让剩下的数尽可能小，去掉多余前导零。如果没有剩余数字或剩下的全是零，返回 0。

#### 输入与输出

第一行数字串，第二行删除位数。输出不含多余前导零的最小数字串。

#### 数据范围与约定

数字串含 1 至 64 个十进制数字，0 ≤ k ≤ 长度。空结果统一输出一个字符 0。

#### 示例 1

输入

~~~text
1432219
3
~~~

输出

~~~text
1219
~~~

从 1432219 中删去 4、3 和一个 2，留下 1219。这比保留较大的高位、只删除末尾三位更小。

### 116 最接近的三数之和

**第 116 名 · 55 次**　·　[力扣 16](https://leetcode.cn/problems/3sum-closest/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 三数之和](https://programmercarl.com/algo/hash-table/0015-3sum.html)

给定整数数组与目标值，从不同下标取三个数，使三数之和与目标的距离最小。输出这个和。距离相同时，本课选择数值较小的和。

#### 输入与输出

第一行输入至少三个整数，第二行给目标值。输出最接近目标的三数之和。

#### 数据范围与约定

3 至 18 项，每项绝对值不超过 10000，目标绝对值不超过 100000。允许重复值，不能重复使用下标。

#### 示例 1

输入

~~~text
-1 2 1 -4
1
~~~

输出

~~~text
2
~~~

−1、2、1 的和是 2，距离目标 1 只有 1。其余三个组合的距离都更大。

### 117 组合总和 II

**第 117 名 · 55 次**　·　[力扣 40](https://leetcode.cn/problems/combination-sum-ii/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 组合总和 II](https://programmercarl.com/algo/backtracking/0040-combination-sum-ii.html)

从一组可能有重复值的正整数中挑选若干项，使它们的和恰好为目标。每个输入位置最多选一次，按数值组成去重，组合内部从小到大排列。

#### 输入与输出

第一行输入候选数组，第二行输入目标和。按字典序输出不重复的组合列表。

#### 数据范围与约定

至多 10 个候选值，取值 1 到 100，目标为 0 到 100。目标为零时只有空组合。

#### 示例 1

输入

~~~text
10 1 2 7 6 1 5
8
~~~

输出

~~~text
[[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]]
~~~

目标为 8，可以选择 1、1、6，也能选择 1、2、5 或 1、7 或 2、6。两个不同位置上的 1 可以同时使用。

### 118 数组中的逆序对

**第 118 名 · 54 次**　·　[力扣 LCR 170](https://leetcode.cn/problems/shu-zu-zhong-de-ni-xu-dui-lcof/)　·　[返回索引](#题目索引)

统计数组中满足前一个下标更小、该处数值却严格更大的下标对数。相等的数字不构成逆序对。

#### 输入与输出

输入一行整数，输出所有逆序对的数量。允许空数组和重复值。

#### 数据范围与约定

0 至 64 个整数，绝对值不超过一百万。逆序关系依据原始位置，重复值按不同位置计数。

#### 示例 1

输入

~~~text
7 5 6 4
~~~

输出

~~~text
5
~~~

7 大于后面的 5、6、4，5 大于 4，6 也大于 4，因此共有五个逆序对。

### 119 只出现一次的数字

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

### 120 旋转链表

**第 120 名 · 51 次**　·　[力扣 61](https://leetcode.cn/problems/rotate-list/)　·　[返回索引](#题目索引)

给定一条单链表，把末尾节点移动到开头，重复执行共 k 次。返回旋转后的链表，要求保留节点之间的相对顺序。

#### 输入与输出

第一行链表节点值，第二行非负整数 k。输出旋转后从新头到尾的节点值。

#### 数据范围与约定

不超过 100 个节点，允许空链。k 在非负 32 位整数范围内，超过长度时允许绕多圈。

#### 示例 1

输入

~~~text
1 2 3 4 5
2
~~~

输出

~~~text
[4, 5, 1, 2, 3]
~~~

长度为 5，右移两位时末尾的 4、5 来到原头之前，原来的 3 变为新尾。

### 121 手撕归并排序

**第 121 名 · 50 次 · 补充题5**　·　[力扣 912](https://leetcode.cn/problems/sort-an-array/)　·　[返回索引](#题目索引)

补充题5。力扣链接用于相关练习，输入和任务可能与本题不同。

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

### 122 搜索二维矩阵

**第 122 名 · 49 次**　·　[力扣 74](https://leetcode.cn/problems/search-a-2d-matrix/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 搜索二维矩阵](https://programmercarl.com/hot100/0074.search-a-2d-matrix.html)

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

### 123 矩阵中的最长递增路径

**第 123 名 · 49 次**　·　[力扣 329](https://leetcode.cn/problems/longest-increasing-path-in-a-matrix/)　·　[返回索引](#题目索引)

给定一个整数矩阵。每一步只能在上、下、左、右四个相邻位置中选一个数值更大的格子，不能走出边界。可从任意格出发，求最多能经过多少个格子。

#### 输入与输出

输入一行矩阵，每行用分号隔开，行内数字用空格隔开。输出最大路径长度。

#### 数据范围与约定

矩阵行列均为 1 到 7，格值在 −1000 至 1000 之间。相等的相邻格不能连成一步。

#### 示例 1

输入

~~~text
9 9 4;6 6 8;2 1 1
~~~

输出

~~~text
4
~~~

从左下角右侧的 1 向左走到 2，再向上经 6 到 9。经过了四格，没有更长的严格递增路径。

### 124 颜色分类

**第 124 名 · 49 次**　·　[力扣 75](https://leetcode.cn/problems/sort-colors/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 颜色分类](https://programmercarl.com/hot100/0075.sort-colors.html)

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

### 125 用两个栈实现队列

**第 125 名 · 48 次**　·　[力扣 LCR 125](https://leetcode.cn/problems/yong-liang-ge-zhan-shi-xian-dui-lie-lcof/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 用栈实现队列](https://programmercarl.com/algo/stack-queue/0232-implement-queue-using-stacks.html)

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

### 126 数组中重复的数据

**第 126 名 · 48 次**　·　[力扣 442](https://leetcode.cn/problems/find-all-duplicates-in-an-array/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 缺失的第一个正数](https://programmercarl.com/hot100/0041.first-missing-positive.html)

有 n 个整数，取值均在 1 到 n 之间，每个数出现一次、两次或没有出现。请找出所有出现两次的数，按第二次遇见的先后顺序列出。

#### 输入与输出

输入一行数组，输出重复值列表。若不存在重复值，结果为空列表。

#### 数据范围与约定

数组长度不超过 64，每项在 1 至 n 范围内，每个值至多出现两次。允许临时修改输入。

#### 示例 1

输入

~~~text
4 3 2 7 8 2 3 1
~~~

输出

~~~text
[2, 3]
~~~

读到末尾的第二个 2 和第二个 3 时，它们对应的标记均已生效，所以依次输出 2、3。

### 127 零钱兑换 II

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

### 128 对角线遍历

**第 128 名 · 48 次**　·　[力扣 498](https://leetcode.cn/problems/diagonal-traverse/)　·　[返回索引](#题目索引)

从矩阵左上角出发，按斜线依次访问所有格子。先沿右上方向走一条斜线，再沿左下方向走下一条，如此交替。输出经过的数值。

#### 输入与输出

输入一行矩阵，分号分行，行内用空格分隔。输出斜向遍历所得的一维数组。

#### 数据范围与约定

行数和列数各为 1 到 8，每项为 −1000 至 1000 的整数。矩阵不必是正方形。

#### 示例 1

输入

~~~text
1 2 3;4 5 6;7 8 9
~~~

输出

~~~text
[1, 2, 4, 7, 5, 3, 6, 8, 9]
~~~

第一条斜线只有 1，第二条向左下经过 2、4，第三条向右上经过 7、5、3，然后是 6、8 和 9。

### 129 排序奇升偶降链表

**第 129 名 · 47 次 · 补充题1**　·　[力扣练习 148](https://leetcode.cn/problems/sort-list/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 排序链表](https://programmercarl.com/hot100/0148.sort-list.html)

补充题1。力扣链接用于相关练习，输入和任务可能与本题不同。

从 1 开始为单链表编号，所有奇数位置的值按非递减排列，偶数位置的值按非递增排列。请重新连接节点，使整条链表按非递减顺序排列。

#### 输入与输出

输入一行节点值，首项位于奇数位置。输出排序后的链表，允许重复值和空链。

#### 数据范围与约定

最多 100 个节点。第 1、3、5… 项非递减，第 2、4、6… 项非递增。按位置分组，与节点值的奇偶性无关。

#### 示例 1

输入

~~~text
1 8 3 6 5 4 7 2
~~~

输出

~~~text
[1, 2, 3, 4, 5, 6, 7, 8]
~~~

奇数位给出 1、3、5、7，偶数位给出 8、6、4、2。把后者翻转，两条递增链即可合并成 1 到 8。

### 130 检测循环依赖

**第 130 名 · 47 次 · 补充题23**　·　[力扣练习 207](https://leetcode.cn/problems/course-schedule/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 课程表](https://programmercarl.com/algo/other/0207-course-schedule.html)

补充题23。力扣链接用于相关练习，输入和任务可能与本题不同。

若任务 a 必须先完成才能执行 b，就有一条 a 指向 b 的有向边。已知任务数量和全部依赖关系，判断其中有没有循环依赖，存在则返回真。

#### 输入与输出

第一行是任务数 n，第二行是边 a b，边之间用分号分隔，空边集输入 []。编号从 0 到 n−1。

#### 数据范围与约定

1 到 30 项任务，不超过 64 条边。允许自依赖、重复边、孤立任务和多个互不连通的分量。

#### 示例 1

输入

~~~text
4
0 1;1 2;2 0;1 3
~~~

输出

~~~text
true
~~~

任务 1 依赖 0，2 依赖 1，而 0 又依赖 2。即使任务 3 不参与这个环，也应报告存在循环依赖。

### 131 前 K 个高频元素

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

### 132 二叉树展开为链表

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

### 133 删除排序数组中的重复项

**第 133 名 · 47 次**　·　[力扣 26](https://leetcode.cn/problems/remove-duplicates-from-sorted-array/)　·　[返回索引](#题目索引)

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

### 134 二叉搜索树与双向链表

**第 134 名 · 47 次**　·　[力扣 LCR 155](https://leetcode.cn/problems/er-cha-sou-suo-shu-yu-shuang-xiang-lian-biao-lcof/)　·　[返回索引](#题目索引)

把严格二叉搜索树原地改造成按值递增的循环双向链表。用 left 指向前驱、right 指向后继，首尾互连，返回最小值所在的原节点。

#### 输入与输出

输入一行层序节点，空位置写 null。输出从最小节点向右走一圈得到的值，并校验反向连接。

#### 数据范围与约定

层序输入最多 63 个位置，空树写 []。键为不重复的 32 位整数。单节点的前驱和后继都指向自身。

#### 示例 1

输入

~~~text
4 2 5 1 3
~~~

输出

~~~text
[1, 2, 3, 4, 5]
~~~

中序访问顺序为 1、2、3、4、5。在相邻节点之间建立双向连接后，还需把 5 和 1 首尾相接。

### 135 二叉树的完全性检验

**第 135 名 · 47 次**　·　[力扣 958](https://leetcode.cn/problems/check-completeness-of-a-binary-tree/)　·　[返回索引](#题目索引)

判断给定二叉树是否完全。除最后一层外每一层都应填满，最后一层的节点必须从左向右紧密排列，中间不能有空位。

#### 输入与输出

输入一行按层序排列的节点，缺失节点写 null。输出 true 或 false。

#### 数据范围与约定

层序输入最多 63 个位置。空树视为完全二叉树，尾部连续的空位可以省略。

#### 示例 1

输入

~~~text
1 2 3 4 5 6
~~~

输出

~~~text
true
~~~

最后一层在左侧依次排着 4、5、6，只有最右一个位置为空，因此是完全二叉树。

### 136 分发糖果

**第 136 名 · 45 次**　·　[力扣 135](https://leetcode.cn/problems/candy/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 分发糖果](https://programmercarl.com/algo/greedy/0135-candy.html)

孩子们排成一行，每人至少分一颗糖果。若某个孩子的评分高于相邻的孩子，分到的糖果也必须更多。求满足全部相邻限制所需的最少糖果总数。

#### 输入与输出

输入一行整数评分，输出最少的糖果总数。相同评分之间没有大小要求。

#### 数据范围与约定

最多 64 个评分，每项为 0 至 10000 的整数。空队列不需要糖果，连续等分可以各得一颗。

#### 示例 1

输入

~~~text
1 0 2
~~~

输出

~~~text
5
~~~

给评分 1、0、2 分别分配 2、1、2 颗糖。中间的孩子至少要一颗，左右必须各比他多一颗。

### 137 整数反转

**第 137 名 · 45 次**　·　[力扣 7](https://leetcode.cn/problems/reverse-integer/)　·　[返回索引](#题目索引)

给出一个有符号 32 位整数，在保留正负号的同时反转其十进制数字，去除反转后的前导零。若反转结果超出有符号 32 位整数范围则返回 0。

#### 输入与输出

输入一个十进制整数，输出反转结果或表示溢出的 0。

#### 数据范围与约定

输入范围为 −2147483648 至 2147483647。正负边界不对称，最优解在乘法前完成越界判断。

#### 示例 1

输入

~~~text
-120
~~~

输出

~~~text
-21
~~~

−120 的个位是 0，反转得到的数字依次为 0、2、1，去除前导零并带回负号，得到 −21。

### 138 验证回文串

**第 138 名 · 44 次**　·　[力扣 125](https://leetcode.cn/problems/valid-palindrome/)　·　[返回索引](#题目索引)

忽略字符串里除英文字母和数字之外的字符，并将字母统一视作小写。判断剩余字符从左读和从右读是否完全相同。

#### 输入与输出

输入一行可打印 ASCII 字符，空串写 ""。若清洗后的字符串是回文则输出 true。

#### 数据范围与约定

输入不超过 100 个可打印 ASCII 字符。数字保留，符号略过，清洗后为空时也属于回文。

#### 示例 1

输入

~~~text
A man, a plan, a canal: Panama
~~~

输出

~~~text
true
~~~

去掉空格、标点并转为小写后得到 amanaplanacanalpanama，两侧字符依次相同。

### 139 另一个树的子树

**第 139 名 · 43 次**　·　[力扣 572](https://leetcode.cn/problems/subtree-of-another-tree/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 对称二叉树](https://programmercarl.com/algo/binary-tree/0101-symmetric-tree.html)

判断非空二叉树 target 能否作为 root 的一棵完整子树。需要找到一个节点，使它及其全部后代与 target 的形状和对应值完全相同。

#### 输入与输出

第一行输入大树，第二行输入目标树。都按层序排列，缺失位置用 null。输出布尔值。

#### 数据范围与约定

每棵树最多 63 个层序位置。目标树非空，值可以重复。多出任意一个后代都会导致对应根的匹配失败。

#### 示例 1

输入

~~~text
3 4 5 1 2
4 1 2
~~~

输出

~~~text
true
~~~

以值为 4 的节点为根，左右孩子为 1、2，两棵小树下面都没有别的节点，所以可以匹配。

### 140 实现 Trie (前缀树)

**第 140 名 · 43 次**　·　[力扣练习 208](https://leetcode.cn/problems/implement-trie-prefix-tree/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · Trie 前缀树](https://programmercarl.com/hot100/0208.implement-trie-prefix-tree.html)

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

### 141 解码方法

**第 141 名 · 43 次**　·　[力扣 91](https://leetcode.cn/problems/decode-ways/)　·　[返回索引](#题目索引)

将 A 到 Z 依次编码为 1 到 26。给出一个非空数字串，求有多少种切分方式可以还原为字母序列。每段都必须是合法且没有前导零的编码。

#### 输入与输出

输入一行十进制数字串，输出合法解码的总数。零不能单独解码。

#### 数据范围与约定

数字串长度为 1 到 44，保证结果可用 32 位整数保存。10 与 20 合法，01 和 30 不合法。

#### 示例 1

输入

~~~text
226
~~~

输出

~~~text
3
~~~

226 可以切成 2、2、6，或者 22、6，或者 2、26，对应 BBF、VF 和 BZ，共有三种。

### 142 Pow(x, n)

**第 142 名 · 43 次**　·　[力扣 50](https://leetcode.cn/problems/powx-n/)　·　[返回索引](#题目索引)

给定实数 x 和有符号整数 n，求 x 的 n 次幂。负指数要求先把底数替换为倒数，零指数返回乘法单位元 1。

#### 输入与输出

第一行输入实数 x，第二行输入整数 n。输出双精度运算得到的幂。

#### 数据范围与约定

底数绝对值在 0.01 到 100 之间时，指数限制为 −100 到 100。±1 接受任意 32 位指数，零只接受正指数。

#### 示例 1

输入

~~~text
2
-2
~~~

输出

~~~text
0.25
~~~

2 的 −2 次幂等于 1/2 的平方，两次折半后剩余指数为零，结果为 0.25。

### 143 打家劫舍 II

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

### 144 字典序的第K小数字

**第 144 名 · 42 次**　·　[力扣 440](https://leetcode.cn/problems/k-th-smallest-in-lexicographical-order/)　·　[返回索引](#题目索引)

把 1 到 n 的全部整数按十进制写法的字典序排列，求从 1 开始计数的第 k 个数字。数字不带前导零，前缀本身排在所有扩展之前。

#### 输入与输出

第一行是上界 n，第二行是排名 k。输出该位置上的整数。

#### 数据范围与约定

1 ≤ k ≤ n ≤ 10⁹。按文本字典序排名，例如 10 先于 2。中间的区间端点要用宽整数。

#### 示例 1

输入

~~~text
13
2
~~~

输出

~~~text
10
~~~

1 至 13 的排列以 1、10、11、12、13、2 开始，因此第 2 个整数是 10。

### 145 螺旋矩阵 II

**第 145 名 · 42 次**　·　[力扣 59](https://leetcode.cn/problems/spiral-matrix-ii/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 螺旋矩阵 II](https://programmercarl.com/algo/array/0059-spiral-matrix-ii.html)

给定正整数 n，构造 n 行 n 列的方阵。从左上角开始先向右走，沿顺时针螺旋路线把 1 到 n² 依次填入每个位置。

#### 输入与输出

输入一行正整数 n，输出按行展示的完整二维方阵。

#### 数据范围与约定

n 为 1 至 10 的正整数。应恰好写入 n² 个数，每个格子只填写一次。

#### 示例 1

输入

~~~text
3
~~~

输出

~~~text
[[1, 2, 3], [8, 9, 4], [7, 6, 5]]
~~~

先沿最外圈顺时针写入 1 到 8，四条边都向中心缩进，最后把 9 写到中心格。

### 146 二叉树的后序遍历

**第 146 名 · 42 次**　·　[力扣 145](https://leetcode.cn/problems/binary-tree-postorder-traversal/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 二叉树的后序遍历](https://programmercarl.com/algo/binary-tree/recursive-binary-tree-traversal.html)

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

### 147 跳跃游戏 II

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

### 148 两数相加 II

**第 148 名 · 40 次**　·　[力扣 445](https://leetcode.cn/problems/add-two-numbers-ii/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 两数相加](https://programmercarl.com/hot100/0002.add-two-numbers.html)

两个非空链表各表示一个非负整数，最高位在链表开头。每个节点保存一位十进制数字，请将它们相加，返回同样按高位在前排列的结果链表。

#### 输入与输出

分两行输入两个链表，每位数字用空格隔开。输出和的各位组成的链表。

#### 数据范围与约定

每个输入链表包含 1 至 100 位数字，除零本身外不含前导零。推荐解法保留输入链表不变。

#### 示例 1

输入

~~~text
7 2 4 3
5 6 4
~~~

输出

~~~text
[7, 8, 0, 7]
~~~

7243 加 564 得 7807，从低位向左计算时 4 加 6 产生一个进位，最终得到 7、8、0、7。

### 149 正则表达式匹配

**第 149 名 · 40 次**　·　[力扣 10](https://leetcode.cn/problems/regular-expression-matching/)　·　[返回索引](#题目索引)

判断模式串能否匹配整个小写字母串。模式中的点号能匹配一个任意字母，星号让紧挨在它前面的字母或点号重复零次或多次。

#### 输入与输出

第一行输入文本，第二行输入模式，空串用 "" 表示。输出是否完全匹配。

#### 数据范围与约定

文本最多 18 个小写字母，模式最多 20 位。星号不能在开头或紧跟另一个星号。匹配必须覆盖整个文本。

#### 示例 1

输入

~~~text
aab
c*a*b
~~~

输出

~~~text
true
~~~

模式 c*a*b 可以让 c 出现零次，让 a 匹配两次，再由 b 匹配最后一位，恰好消耗全部文本。

### 150 最小的k个数

**第 150 名 · 40 次**　·　[力扣 LCR 159](https://leetcode.cn/problems/zui-xiao-de-kge-shu-lcof/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 数组中的第 K 个最大元素](https://programmercarl.com/hot100/0215.kth-largest-element-in-an-array.html)

从一个无序整数数组中取出最小的 k 个元素。重复出现的值分别占一个名额，返回次序不限。本课在输出时统一排序，便于横向比较。

#### 输入与输出

第一行输入整数数组，第二行给出 k。输出 k 个最小值，k 为 0 时返回空数组。

#### 数据范围与约定

数组长度最多 48，值在 −10000 至 10000，0 ≤ k ≤ n。复杂度不含展示时统一排序的开销。

#### 示例 1

输入

~~~text
1 3 5 7 2 4 6 8
4
~~~

输出

~~~text
[1, 2, 3, 4]
~~~

排序后前三位是 1、2、3，第四位是 4，后面的 5、6、7、8 都无需保留。

### 151 寻找重复数

**第 151 名 · 39 次**　·　[力扣 287](https://leetcode.cn/problems/find-the-duplicate-number/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 寻找重复数](https://programmercarl.com/hot100/0287.find-the-duplicate-number.html)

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

### 152 删除二叉搜索树中的节点

**第 152 名 · 39 次**　·　[力扣 450](https://leetcode.cn/problems/delete-node-in-a-bst/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 删除二叉搜索树中的节点](https://programmercarl.com/algo/binary-tree/0450-delete-node-in-a-bst.html)

给定一棵键值互异的二叉搜索树和一个键 key，若该键存在就删除对应节点，并保持搜索树的有序性质。返回删除后的根，未找到时保持原树。

#### 输入与输出

第一行按层序输入搜索树，第二行给出待删除的键。按层序输出新树，删除双子节点时选用中序后继。

#### 数据范围与约定

最多 63 个层序位置，所有键互异。删除根后根可能改变。输出省去尾部连续的 null。

#### 示例 1

输入

~~~text
5 3 6 2 4 null 7
3
~~~

输出

~~~text
[5, 4, 6, 2, null, null, 7]
~~~

键 3 有两个孩子，右子树最小的键 4 是它的中序后继。把 4 提到原位置，保留左孩子 2。

### 153 二叉搜索树的第k大节点

**第 153 名 · 39 次**　·　[力扣 LCR 174](https://leetcode.cn/problems/er-cha-sou-suo-shu-de-di-kda-jie-dian-lcof/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 二叉搜索树中第 K 小的元素](https://programmercarl.com/hot100/0230.kth-smallest-element-in-a-bst.html)

给定一棵键互不相同的二叉搜索树，请返回按键值从大到小排列时第 k 个节点的值，排名从 1 开始。

#### 输入与输出

第一行输入二叉搜索树的层序序列，第二行输入 k，输出一个整数。

#### 数据范围与约定

树非空，层序最多 63 个位置，键值互异，k 必须在 1 和节点总数之间。

#### 示例 1

输入

~~~text
5 3 6 2 4 null null 1
3
~~~

输出

~~~text
4
~~~

从右到左的中序次序为 6、5、4、3、2、1，走到第 3 个节点就能确定答案是 4。

### 154 数据流的中位数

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

### 155 连续子数组的最大和

**第 155 名 · 38 次**　·　[力扣 LCR 161](https://leetcode.cn/problems/lian-xu-zi-shu-zu-de-zui-da-he-lcof/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 最大子数组和](https://programmercarl.com/algo/greedy/0053-maximum-subarray.html)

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

### 156 有效的括号字符串

**第 156 名 · 37 次**　·　[力扣 678](https://leetcode.cn/problems/valid-parenthesis-string/)　·　[返回索引](#题目索引)

字符串只包含左括号、右括号和星号。每个星号可以单独解释为左括号、右括号或空串。判断能否得到一个所有括号都按顺序配对的合法串。

#### 输入与输出

输入一行由 (、) 和 * 组成的字符串。空串用 "" 表示，输出是否存在合法解释。

#### 数据范围与约定

长度为 0 至 64。星号之间相互独立。任何前缀都不能出现右括号多于左括号的情况。

#### 示例 1

输入

~~~text
(*))
~~~

输出

~~~text
true
~~~

对 (*))，把星号解释为左括号，得到两对正确嵌套的括号，因此可行。

### 157 斐波那契数列

**第 157 名 · 37 次**　·　[力扣 LCR 126](https://leetcode.cn/problems/fei-bo-na-qi-shu-lie-lcof/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 斐波那契数列](https://programmercarl.com/algo/dynamic-programming/0509-fibonacci-number.html)

数列第 0 项为 0，第 1 项为 1。此后的每一项都等于前两项之和。求第 n 项对 1000000007 取余的结果。

#### 输入与输出

输入一个非负整数 n。输出对 1000000007 取余后的非负整数。

#### 数据范围与约定

n 在 0 至 100 之间。中间乘法使用宽整数，差值要先规范到非负余数。第 0 项为 0。

#### 示例 1

输入

~~~text
10
~~~

输出

~~~text
55
~~~

从 0、1 开始不断相加得到 1、2、3、5、8、13、21、34、55，因此第 10 项是 55。

### 158 最长回文子序列

**第 158 名 · 37 次**　·　[力扣 516](https://leetcode.cn/problems/longest-palindromic-subsequence/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 最长回文子序列](https://programmercarl.com/algo/dynamic-programming/0516-longest-palindromic-subsequence.html)

从一个字符串中删掉任意多个字符，保留其余字符的原相对顺序。求能够得到的最长回文子序列长度，选出的字符不要求连续。

#### 输入与输出

输入一行小写字母，空串写 ""。输出最长回文子序列的长度。

#### 数据范围与约定

最多 28 个小写英文字母。空串结果为 0。删去中间字符后，剩余字符不能自行换序。

#### 示例 1

输入

~~~text
bbbab
~~~

输出

~~~text
4
~~~

从 bbbab 中去掉 a，保留四个 b，就得到长度为 4 的回文。因为原串本身并不回文，所以无法更长。

### 159 青蛙跳台阶问题

**第 159 名 · 37 次**　·　[力扣 LCR 127](https://leetcode.cn/problems/qing-wa-tiao-tai-jie-wen-ti-lcof/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 爬楼梯](https://programmercarl.com/algo/dynamic-programming/0070-climbing-stairs.html)

青蛙每次可以向上跳一级或两级，问从第 0 级恰好到达第 n 级有多少种不同的跳法。跳跃顺序不同算不同方案，结果对 1000000007 取余。

#### 输入与输出

输入一个非负整数 n。输出对 1000000007 取余后的非负整数。

#### 数据范围与约定

n 在 0 至 100 之间。中间乘法使用宽整数，差值要先规范到非负余数。零级台阶对应一种空走法。

#### 示例 1

输入

~~~text
4
~~~

输出

~~~text
5
~~~

四级台阶可以四次跳一级，也能把一次两级放在三个不同位置，或两次跳两级，共五种。

### 160 用队列实现栈

**第 160 名 · 36 次**　·　[力扣 225](https://leetcode.cn/problems/implement-stack-using-queues/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 用队列实现栈](https://programmercarl.com/algo/stack-queue/0225-implement-stack-using-queues.html)

只使用普通队列的入队、出队、查看队首、判空和长度操作实现后进先出的栈。按给出的操作顺序模拟入栈、出栈、取栈顶和判断是否为空。

#### 输入与输出

一行指令以空格隔开。push x 入栈，pop 弹出，top 读取栈顶，empty 判空。按顺序输出后三类指令的返回值。

#### 数据范围与约定

最多 64 个指令词元，元素是 32 位整数。不会在空栈上执行 pop 或 top。空操作用 [] 表示。

#### 示例 1

输入

~~~text
push 1 push 2 top pop empty pop empty
~~~

输出

~~~text
[2, 2, false, 1, true]
~~~

依次压入 1、2 后，栈顶是 2。弹出 2 后栈仍非空，接着弹出 1，最后的判空返回 true。

### 161 课程表 II

**第 161 名 · 35 次**　·　[力扣 210](https://leetcode.cn/problems/course-schedule-ii/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 课程表 II](https://programmercarl.com/algo/other/0210-course-schedule-ii.html)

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

### 162 三角形最小路径和

**第 162 名 · 35 次**　·　[力扣 120](https://leetcode.cn/problems/triangle/)　·　[返回索引](#题目索引)

三角形的第一行有一个数，以后每行多一个。从顶端走到底部，每次从下标 j 移到下一行下标 j 或 j+1，求沿途所选数字的最小总和。

#### 输入与输出

用分号分隔各行，行内用空格分隔数字。输出从顶端到任意底边位置的最小路径和。

#### 数据范围与约定

1 至 12 行，每项绝对值不超过 10000，允许负数。第 i 行必须恰好有 i 个数，行号从 1 开始。

#### 示例 1

输入

~~~text
2;3 4;6 5 7;4 1 8 3
~~~

输出

~~~text
11
~~~

从顶部的 2 走到 3、5 和 1，路径和为 11。底部的 1 同时连接上一行的 6 和 5。

### 163 奇偶链表

**第 163 名 · 35 次**　·　[力扣 328](https://leetcode.cn/problems/odd-even-linked-list/)　·　[返回索引](#题目索引)

将单链表中编号为奇数的节点全部放在编号为偶数的节点之前。第一项的编号是 1，两组内部都要保留输入时的相对次序。

#### 输入与输出

输入一行链表节点值，输出重排后的链表。判断依据是节点下标，节点值可以重复。

#### 数据范围与约定

最多 100 个节点，空链或单节点无需移动。组内顺序必须保持稳定，奇偶依据是从 1 开始的位置。

#### 示例 1

输入

~~~text
1 2 3 4 5
~~~

输出

~~~text
[1, 3, 5, 2, 4]
~~~

原链的第 1、3、5 项形成 1、3、5，第 2、4 项形成 2、4。把这两条子链接起来即可。

### 164 圆环回原点问题

**第 164 名 · 35 次 · 补充题2**　·　[力扣练习 1269](https://leetcode.cn/problems/number-of-ways-to-stay-in-the-same-place-after-some-steps/)　·　[返回索引](#题目索引)

补充题2。力扣链接用于相关练习，输入和任务可能与本题不同。

十个位置按 0 到 9 排成一个首尾相连的圆环。从 0 出发，每步向相邻的左边或右边移动一格。求恰好走完 n 步时回到 0 的不同走法总数。

#### 输入与输出

输入步数 n，输出满足要求的走法数。走动过程中可以多次经过起点，不能停在原地。

#### 数据范围与约定

步数在 0 至 50 之间，按精确整数计数。走零步也算一种，位置 0 的左邻居为 9，右邻居为 1。

#### 示例 1

输入

~~~text
10
~~~

输出

~~~text
254
~~~

走十步时，向左、向右各五次有 252 种走法。还可以一直向左或一直向右绕完整圈，所以总数为 254。

### 165 二维数组中的查找

**第 165 名 · 35 次**　·　[力扣 LCR 121](https://leetcode.cn/problems/er-wei-shu-zu-zhong-de-cha-zhao-lcof/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 搜索二维矩阵 II](https://programmercarl.com/hot100/0240.search-a-2d-matrix-ii.html)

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

### 166 交错字符串

**第 166 名 · 34 次**　·　[力扣 97](https://leetcode.cn/problems/interleaving-string/)　·　[返回索引](#题目索引)

给定三个字符串，判断能否把前两个字符串的字符交错放入第三个字符串。每个字符恰用一次，两个来源各自的内部相对顺序都不能改变。

#### 输入与输出

依次输入三个字符串，每行一个，空串写 ""。输出第三个串能否由前两个交错构成。

#### 数据范围与约定

两个来源各最多 20 个可打印 ASCII 字符，目标最多 40 个。若长度之和不符，可以立即判为不可行。

#### 示例 1

输入

~~~text
aabcc
dbbca
aadbbcbcac
~~~

输出

~~~text
true
~~~

从 aabcc 与 dbbca 中依次取出 aa、db、bc、bca、c，可得到 aadbbcbcac。每个来源内部的读取顺序未变。

### 167 轮转数组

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

### 168 从中序与后序遍历序列构造二叉树

**第 168 名 · 34 次**　·　[力扣 106](https://leetcode.cn/problems/construct-binary-tree-from-inorder-and-postorder-traversal/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 从中序与后序遍历序列构造二叉树](https://programmercarl.com/algo/binary-tree/0106-construct-binary-tree-from-inorder-and-postorder-traversal.html)

已知一棵二叉树的中序和后序遍历序列，所有节点的值互不相同。请重建原来的左右子树连接并返回根节点。

#### 输入与输出

第一行输入中序，第二行输入后序，按层序输出重建结果。缺失位置写 null，省略末尾空位。

#### 数据范围与约定

两序列长度相等，不超过 30 项。节点值绝对值不超过一百万，要求不重复，且两次遍历来自同一棵树。

#### 示例 1

输入

~~~text
9 3 15 20 7
9 15 7 20 3
~~~

输出

~~~text
[3, 9, 20, null, null, 15, 7]
~~~

后序末项 3 是根。它把中序划分为左侧的 9 和右侧的 15、20、7，再由右侧后序末项 20 确定右子树根。

### 169 打乱数组

**第 169 名 · 33 次**　·　[力扣 384](https://leetcode.cn/problems/shuffle-an-array/)　·　[返回索引](#题目索引)

给定一组互不相同的整数。实现等概率打乱，并能恢复原始顺序。本课将各次均匀抽取的下标作为输入保存，以便在三种语言中复现同一次洗牌和重置。

#### 输入与输出

第一行输入原数组，第二行给出抽签表 draws，下标 i 的值须在 0 到 i 之间。先输出打乱后的数组，再输出重置结果。

#### 数据范围与约定

0 至 40 个不同元素，绝对值不超过 10000。点击随机输入可生成相互独立的均匀抽签，手动固定签值用于回放。

#### 示例 1

输入

~~~text
1 2 3
0 1 0
~~~

输出

~~~text
[[3, 2, 1], [1, 2, 3]]
~~~

处理末位时在 0 至 2 中抽到 0，先确定末位为 1。随后在 0 至 1 中抽到 1，于是得到 3、2、1。重置后仍是 1、2、3。

### 170 回文数

**第 170 名 · 33 次**　·　[力扣 9](https://leetcode.cn/problems/palindrome-number/)　·　[返回索引](#题目索引)

判断一个有符号 32 位整数的十进制写法从左向右读，与从右向左读是否完全相同。负号也参与判断，数字本身不带多余的前导零。

#### 输入与输出

输入一行十进制整数，输出 true 或 false。

#### 数据范围与约定

输入为 32 位有符号整数。零是回文数，负数以及末位为零的非零整数都不是回文数。

#### 示例 1

输入

~~~text
1221
~~~

输出

~~~text
true
~~~

将 1221 的低两位逐个取出并反向拼成 12，剩下的高两位也是 12，所以它是回文数。

### 171 二叉搜索树中第K小的元素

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

### 172 通配符匹配

**第 172 名 · 32 次**　·　[力扣 44](https://leetcode.cn/problems/wildcard-matching/)　·　[返回索引](#题目索引)

给定小写字母串和通配符模式，问能否完整匹配。问号只匹配一个字符，星号可以匹配任意多个字符，也可以匹配空串。

#### 输入与输出

第一行输入文本，第二行输入由小写字母、? 和 * 组成的模式。空串写 ""，输出匹配结果。

#### 数据范围与约定

文本长度最多 32，模式最多 24 位。星号可以独立出现，也允许相邻多个星号。问号不能匹配空串。

#### 示例 1

输入

~~~text
adceb
*a*b
~~~

输出

~~~text
true
~~~

对 adceb，首个星号取空，字母 a 正好匹配第一位，第二个星号吞掉 dce，最后 b 与 b 对齐。

### 173 不同的二叉搜索树

**第 173 名 · 32 次**　·　[力扣 96](https://leetcode.cn/problems/unique-binary-search-trees/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 不同的二叉搜索树](https://programmercarl.com/algo/dynamic-programming/0096-unique-binary-search-trees.html)

将从 1 到 n 的不同整数各使用一次构造二叉搜索树。两棵树只要左右结构不同就算不同，求所有可能结构的总数。

#### 输入与输出

输入整数 n，输出能构成的不同二叉搜索树数量。空树也作为一种结构。

#### 数据范围与约定

0 ≤ n ≤ 19。每个键必须且只使用一次。中间乘法使用 64 位整数，最终结果在 32 位整数内。

#### 示例 1

输入

~~~text
3
~~~

输出

~~~text
5
~~~

n 为 3 时，分别以 1、2、3 为根。左右子树的组合数依次为 2、1、2，相加得到 5。

### 174 圆圈中最后剩下的数字

**第 174 名 · 32 次**　·　[力扣 LCR 187](https://leetcode.cn/problems/yuan-quan-zhong-zui-hou-sheng-xia-de-shu-zi-lcof/)　·　[返回索引](#题目索引)

将编号为 0 到 n−1 的人围成一圈，从 0 开始报数。每次数到 m 的人离开，从他的下一个人重新从 1 开始报数。求最后留下的编号。

#### 输入与输出

第一行输入总人数 n，第二行输入正整数 m，输出最初编号。

#### 数据范围与约定

1 至 96 人，m 为 1 到 10000000 的正整数。下标从 0 开始，报数从 1 开始。

#### 示例 1

输入

~~~text
5
3
~~~

输出

~~~text
3
~~~

5 个人从 0 开始报到 3，依次离开的是 2、0、4、1，最后剩下原来编号为 3 的人。

### 175 最大矩形

**第 175 名 · 31 次**　·　[力扣 85](https://leetcode.cn/problems/maximal-rectangle/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 柱状图中最大的矩形](https://programmercarl.com/algo/monotonic-stack/0084-largest-rectangle-in-histogram.html)

给定只含 0、1 的矩阵，选择连续的若干行与连续的若干列构成一个矩形，要求覆盖区域全是 1。返回能得到的最大面积。

#### 输入与输出

一行内每个 01 串代表一行矩阵，多行以空格分开。空矩阵写 []。输出最大面积。

#### 数据范围与约定

至多 10 行、12 列，行宽相同。字符 1 表示可用格子，矩形不能跨过 0，空矩阵面积为零。

#### 示例 1

输入

~~~text
10100 10111 11111 10010
~~~

输出

~~~text
6
~~~

中间两行的最后三列均为 1，能组成高为 2、宽为 3 的矩形，面积为 6。这是能覆盖的最大连续全 1 区域。

### 176 分割等和子集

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

### 177 24 点游戏

**第 177 名 · 30 次**　·　[力扣 679](https://leetcode.cn/problems/24-game/)　·　[返回索引](#题目索引)

四张牌各写有一个 1 至 9 的数字。每张牌必须恰好使用一次，只能做二元加减乘除和加括号，不能拼接数字。判断是否能得到 24，除法可以产生非整数。

#### 输入与输出

在一行输入四个数字，输出 true 或 false。牌面相同的两张牌仍然各用一次。

#### 数据范围与约定

恰好四张牌，牌面为 1 到 9 的整数。允许负数和分数中间值，不得除零。误差小于 10⁻⁷ 时视作相等。

#### 示例 1

输入

~~~text
4 1 8 7
~~~

输出

~~~text
true
~~~

4、1、8、7 可以先求出 8−4 和 7−1，再把 4 与 6 相乘得到 24。

### 178 有效三角形的个数

**第 178 名 · 30 次**　·　[力扣 611](https://leetcode.cn/problems/valid-triangle-number/)　·　[返回索引](#题目索引)

数组每一项代表一根线段的长度。选出三个不同位置的线段，问有多少组三条边可以组成面积大于零的三角形。相等长度的不同下标分别计数。

#### 输入与输出

输入一行非负整数，输出合法下标三元组的数量，三个下标的排列不重复计数。

#### 数据范围与约定

最多 32 根线段，每个长度为 0 到 100000 的整数。退化的三角形不计入答案。

#### 示例 1

输入

~~~text
2 2 3 4
~~~

输出

~~~text
3
~~~

两根长度为 2 的边各能和 3、4 组成一组，再加上 2、2、3 共三组。2、2、4 只能拼成直线。

### 179 鸡蛋掉落

**第 179 名 · 30 次**　·　[力扣 887](https://leetcode.cn/problems/super-egg-drop/)　·　[返回索引](#题目索引)

有 k 枚性能相同的鸡蛋和 n 层楼。存在楼层 f，使从不超过 f 的楼层丢下鸡蛋都不会碎，更高处则必碎。碎蛋不能复用。求保证确定 f 所需的最少最坏试验次数。

#### 输入与输出

第一行输入鸡蛋数 k，第二行输入楼层数 n。临界层 f 可能为 0 到 n 的任意整数。输出最少次数。

#### 数据范围与约定

1 到 20 枚鸡蛋，楼层数为 0 至 100000。求最坏情况下的保证次数，碎与未碎两种分支都要覆盖。

#### 示例 1

输入

~~~text
2
6
~~~

输出

~~~text
3
~~~

两枚蛋、六层楼时，三次能覆盖 1+3+2 层。例如先试第 3 层，碎了用剩下一枚试下面两层，否则用两枚处理上面三层。

### 180 调整数组顺序使奇数位于偶数前面

**第 180 名 · 30 次**　·　[力扣 LCR 139](https://leetcode.cn/problems/diao-zheng-shu-zu-shun-xu-shi-qi-shu-wei-yu-ou-shu-qian-mian-lcof/)　·　[返回索引](#题目索引)

给定整数数组，重新排列元素，使每一个奇数都在每一个偶数之前。只要求分组正确，不要求奇数组或偶数组内部一定保留原顺序。

#### 输入与输出

输入一行整数，输出重新分组后的数组。不同解法在每组内部可以给出不同顺序。

#### 数据范围与约定

最多 64 项，绝对值不超过一百万。允许负数、重复值和零。判断奇偶时只观察最低二进制位。

#### 示例 1

输入

~~~text
1 2 3 4
~~~

输出

~~~text
[1, 3, 2, 4]
~~~

对 1、2、3、4，把中间的 2 与 3 交换，就得到奇数在前的 1、3、2、4。

### 181 最大连续1的个数 III

**第 181 名 · 29 次**　·　[力扣 1004](https://leetcode.cn/problems/max-consecutive-ones-iii/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 长度最小的子数组](https://programmercarl.com/algo/array/0209-minimum-size-subarray-sum.html)

给出只含 0 和 1 的数组，最多可把 k 个零改成一。求完成任意合法修改后，最长连续全一片段可以达到的长度。

#### 输入与输出

第一行输入二进制数组，第二行给出可用次数 k，输出最大连续长度。

#### 数据范围与约定

最多 80 个二进制数字，k 在 0 到数组长度之间。允许不使用全部修改次数，也允许空数组。

#### 示例 1

输入

~~~text
1 1 1 0 0 0 1 1 1 1 0
2
~~~

输出

~~~text
6
~~~

把下标 5 到 10 的片段里的两个零都改为一，就能得到长度为 6 的连续段。更长的任何片段都至少有三个零。

### 182 第N个数字

**第 182 名 · 29 次**　·　[力扣 400](https://leetcode.cn/problems/nth-digit/)　·　[返回索引](#题目索引)

从正整数 1 开始按顺序写出所有十进制数字，得到不断延长的序列 123456789101112…。位置从 1 开始计数，求序列中的第 n 位数字。

#### 输入与输出

输入一行正整数 n，输出这一位上的单个数字，范围为 0 到 9。

#### 数据范围与约定

位置 n 在 1 与 2147483647 之间，包括两端。计算整个位数段的容量时使用 64 位整数。

#### 示例 1

输入

~~~text
11
~~~

输出

~~~text
0
~~~

前 9 位来自 1 到 9，第 10、11 位分别是数字 10 的十位和个位，所以第 11 位是 0。

### 183 去除重复字母

**第 183 名 · 28 次**　·　[力扣 316](https://leetcode.cn/problems/remove-duplicate-letters/)　·　[返回索引](#题目索引)

给定只包含小写英文字母的字符串，删去若干字符，要求每个出现过的字母恰好保留一次，且保留的字符仍按原有顺序排列。求所有结果中字典序最小的一项。

#### 输入与输出

输入一行小写字母，输出字典序最小的不重复子序列。空串用 "" 表示。

#### 数据范围与约定

输入最多 60 个小写英文字母。结果必须是原串子序列，不能跳过仅出现一次的字符。

#### 示例 1

输入

~~~text
cbacdcbc
~~~

输出

~~~text
acdb
~~~

cbacdcbc 中的 a 必须留下。它之前的 c、b 在后面还能出现，因此可以先选 a，接着保留 c、d、b，得到 acdb。

### 184 电话号码的字母组合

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

### 185 至少有K个重复字符的最长子串

**第 185 名 · 28 次**　·　[力扣 395](https://leetcode.cn/problems/longest-substring-with-at-least-k-repeating-characters/)　·　[返回索引](#题目索引)

给定小写字母串以及正整数 k，求最长连续子串的长度，使该子串内每一种实际出现的字母都至少出现 k 次。没有合法非空子串时返回 0。

#### 输入与输出

第一行输入小写字母串，第二行输入 k。输出最长满足条件的连续片段长度。

#### 数据范围与约定

输入长度不超过 36，字母为 a 至 z，k 在 1 至 1000 之间。不能跳过子串中间的字符。

#### 示例 1

输入

~~~text
ababbc
2
~~~

输出

~~~text
5
~~~

ababbc 中前五个字母含两个 a 和三个 b，满足 k=2。最后的 c 只有一次，整个字符串不符合条件。

### 186 会议室 II

**第 186 名 · 28 次**　·　[力扣 253](https://leetcode.cn/problems/meeting-rooms-ii/)　·　[返回索引](#题目索引)

给出多场会议的开始与结束时间，每间会议室同一时刻只能举行一场会议。若一场会议结束时另一场恰好开始，可以复用同一房间。求所需会议室的最少数量。

#### 输入与输出

每个区间输入两个整数，区间用分号隔开。输出最少房间数。无会议时输入 []。

#### 数据范围与约定

最多 48 个左闭右开区间。时间为非负 32 位整数，开始必须早于结束，允许会议完全重合。

#### 示例 1

输入

~~~text
0 30;5 10;15 20
~~~

输出

~~~text
2
~~~

0 至 30 的长会议占用一间。5 至 10 和 15 至 20 不重叠，可以共用另一间，所以共需要两间。

### 187 不同路径 II

**第 187 名 · 28 次**　·　[力扣 63](https://leetcode.cn/problems/unique-paths-ii/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 不同路径 II](https://programmercarl.com/algo/dynamic-programming/0063-unique-paths-ii.html)

机器人从网格左上角走到右下角，每步只能向右或向下走一格。值为 1 的格子是不可进入的障碍，0 表示可通行。求不同路径的总数。

#### 输入与输出

输入一行矩阵，行与行用分号分隔，每行的 0、1 用空格分隔。输出可达路径数。

#### 数据范围与约定

矩阵行列均为 1 至 10，每格只能是 0 或 1。若起点或终点被阻挡，路径总数为零。

#### 示例 1

输入

~~~text
0 0 0;0 1 0;0 0 0
~~~

输出

~~~text
2
~~~

三行三列网格的中心有障碍，只能沿上边和右边到达终点，或者沿左边和下边到达，共两条。

### 188 最长递增子序列的个数

**第 188 名 · 28 次**　·　[力扣 673](https://leetcode.cn/problems/number-of-longest-increasing-subsequence/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 最长递增子序列的个数](https://programmercarl.com/algo/other/0673-number-of-longest-increasing-subsequence.html)

给定整数序列，求最长严格递增子序列共有多少条。只要所选下标序列不同，即使数值完全相同也按不同方案计数，子序列可以不连续。

#### 输入与输出

输入一行整数，输出达到全局最大长度的不同下标序列个数。空数组输出 0。

#### 数据范围与约定

最多 32 项，绝对值不超过一百万。递增要求严格大于，同值项不能直接相接。

#### 示例 1

输入

~~~text
1 3 5 4 7
~~~

输出

~~~text
2
~~~

长度为 4 的递增序列可以选 1、3、5、7，也能选 1、3、4、7。因此最长长度为 4，条数为 2。

### 189 有序矩阵中第K小的元素

**第 189 名 · 27 次**　·　[力扣 378](https://leetcode.cn/problems/kth-smallest-element-in-a-sorted-matrix/)　·　[返回索引](#题目索引)

一个 n×n 矩阵的每一行与每一列都按非递减顺序排列。将所有格子的数值合在一起排序，求第 k 小的元素，重复值按实际格子数计入。

#### 输入与输出

第一行输入矩阵，行间用分号分隔。第二行输入排名 k，输出第 k 小的数。

#### 数据范围与约定

1 至 9 阶方阵，数值为 −10⁹ 至 10⁹。每行每列均非递减，排名从 1 到 n²。

#### 示例 1

输入

~~~text
1 5 9;10 11 13;12 13 15
8
~~~

输出

~~~text
13
~~~

矩阵中前八项依次是 1、5、9、10、11、12、13、13。两个 13 占据两个不同名次，所以第八小仍为 13。

### 190 N皇后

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

### 191 加油站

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

### 192 前K个高频单词

**第 192 名 · 26 次**　·　[力扣 692](https://leetcode.cn/problems/top-k-frequent-words/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 前 K 个高频元素](https://programmercarl.com/algo/stack-queue/0347-top-k-frequent-elements.html)

给出一列小写英文单词，找出出现频率最高的 k 个不同单词。输出按出现次数从多到少排列，同频时字典序较小的排在前面。

#### 输入与输出

第一行输入空格分隔的单词，第二行给出 k。输出有序单词列表。

#### 数据范围与约定

最多 45 个单词，每词至多 16 个小写字母。0 ≤ k ≤ 不同单词数。空列表的 k 允许为零。

#### 示例 1

输入

~~~text
i love leetcode i love coding
2
~~~

输出

~~~text
[i, love]
~~~

i 和 love 都出现两次，其他单词只出现一次。并列时 i 的字典序更小，因此结果按 i、love 排列。

### 193 柱状图中最大的矩形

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

### 194 反转字符串

**第 194 名 · 25 次**　·　[力扣 344](https://leetcode.cn/problems/reverse-string/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 反转字符串](https://programmercarl.com/algo/string/0344-reverse-string.html)

给定一个可写字符数组，把它的字符顺序完全反转，原来的最后一项成为第一项。要求在输入数组中完成操作，并展示反转得到的字符串。

#### 输入与输出

输入一行可打印 ASCII 字符，输出反转后的整行内容。空串用 "" 输入。

#### 数据范围与约定

最多 80 个可打印 ASCII 字符，区分大小写，内部空格也参与反转。返回展示用文本不计入原地算法的工作空间。

#### 示例 1

输入

~~~text
hello
~~~

输出

~~~text
olleh
~~~

将 hello 的首尾 h、o 互换，再将 e、l 互换，中间的 l 不移动，最终变为 olleh。

### 195 目标和

**第 195 名 · 25 次**　·　[力扣 494](https://leetcode.cn/problems/target-sum/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 目标和](https://programmercarl.com/algo/dynamic-programming/0494-target-sum.html)

给一组非负整数，每个数前必须独立添加一个加号或减号。统计有多少种符号分配能得到目标和 target。不同下标上的相同数仍分别选择，正负零也算两种选择。

#### 输入与输出

第一行输入非负整数数组，第二行输入目标和。输出得到该和的表达式数。

#### 数据范围与约定

最多 15 个 0 至 40 的整数，数组和不超过 96，目标绝对值不超过 10000。允许零与重复数字。

#### 示例 1

输入

~~~text
1 1 1 1 1
3
~~~

输出

~~~text
5
~~~

五个 1 想凑出 3，只需要让其中一个取负号。负号可以放在五个不同位置，所以有五种方案。

### 196 丑数 II

**第 196 名 · 25 次**　·　[力扣 264](https://leetcode.cn/problems/ugly-number-ii/)　·　[返回索引](#题目索引)

丑数是只含质因子 2、3、5 的正整数，1 也计入。把这些数从小到大排列并去重，求从 1 开始计数的第 n 个丑数。

#### 输入与输出

输入排名 n，输出对应的正整数。可以重复使用因子 2、3、5。

#### 数据范围与约定

演示使用 1 至 180 的排名。1 是第一个丑数，相同数字无论有多少种生成方式都只出现一次。

#### 示例 1

输入

~~~text
10
~~~

输出

~~~text
12
~~~

最初十个丑数是 1、2、3、4、5、6、8、9、10、12。6 可以由两种乘法得到，却只能占一个名次。

### 197 36进制加法

**第 197 名 · 25 次 · 补充题9**　·　[力扣练习 415](https://leetcode.cn/problems/add-strings/)　·　[返回索引](#题目索引)

补充题9。力扣链接用于相关练习，输入和任务可能与本题不同。

两个非负整数按三十六进制写成字符串，数字 0 到 9 表示前十个值，小写 a 到 z 依次表示 10 至 35。直接按位相加，返回没有多余前导零的三十六进制和。

#### 输入与输出

分两行输入数字串。输出小写三十六进制数字串，零统一表示为 0。

#### 数据范围与约定

两个操作数的长度各为 1 至 80，仅使用 0 至 9 和 a 至 z。允许前导零，不能把完整输入转为机器整数。

#### 示例 1

输入

~~~text
z
1
~~~

输出

~~~text
10
~~~

z 代表 35，加 1 后满 36 向前进一位，当前位留下 0，因此结果为 10。

### 198 顺时针打印矩阵

**第 198 名 · 25 次**　·　[力扣 LCR 146](https://leetcode.cn/problems/shun-shi-zhen-da-yin-ju-zhen-lcof/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 螺旋矩阵](https://programmercarl.com/algo/other/0054-spiral-matrix.html)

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

### 199 二叉树的镜像

**第 199 名 · 25 次**　·　[力扣 LCR 144](https://leetcode.cn/problems/er-cha-shu-de-jing-xiang-lcof/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 翻转二叉树](https://programmercarl.com/algo/binary-tree/0226-invert-binary-tree.html)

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

### 200 按权重随机选择

**第 200 名 · 24 次**　·　[力扣 528](https://leetcode.cn/problems/random-pick-with-weight/)　·　[返回索引](#题目索引)

给定正整数权重数组，随机返回一个下标，其概率等于该下标权重除以总权重。为便于逐步重放，输入中列出从 1 到总权重均匀抽得的一批签号，依次计算对应下标。

#### 输入与输出

第一行输入各项正权重，第二行输入一个或多个签号。返回每次抽到的下标，编号从 0 开始。

#### 数据范围与约定

1 至 32 项权重，每项 1 到 100000。支持 0 至 64 个签号，随机输入按总权重均匀抽签，同一组签号可重复回放。

#### 示例 1

输入

~~~text
1 3
1 2 3 4
~~~

输出

~~~text
[0, 1, 1, 1]
~~~

权重为 1 和 3，总共四张签。签号 1 分给下标 0，签号 2、3、4 分给下标 1，因此下标 1 的概率为四分之三。

### 201 最长重复子串

**第 201 名 · 24 次**　·　[力扣 1044](https://leetcode.cn/problems/longest-duplicate-substring/)　·　[返回索引](#题目索引)

在给定字符串中找一个至少出现两次的最长连续子串，两次出现的区间允许重叠。没有重复时返回空串。若有多个等长答案，本课选择首次出现位置最靠前的一个。

#### 输入与输出

输入一行小写字母，空串写 ""。输出符合要求的最长重复子串。

#### 数据范围与约定

输入最多 24 个小写字母。至少两次出现要求起点不同，可以重叠。并列时按最早起点决定展示结果。

#### 示例 1

输入

~~~text
banana
~~~

输出

~~~text
ana
~~~

banana 在下标 1 和 3 都包含 ana，这两个片段共享中间的 a。没有长度超过 3 的子串能重复出现。

### 202 整数转罗马数字

**第 202 名 · 24 次**　·　[力扣 12](https://leetcode.cn/problems/integer-to-roman/)　·　[返回索引](#题目索引)

将 1 至 3999 的整数写成规范罗马数字。I、V、X、L、C、D、M 分别表示 1、5、10、50、100、500、1000，4、9、40、90、400、900 使用减法组合。

#### 输入与输出

输入一行十进制正整数，输出只含大写罗马数字的字符串。

#### 数据范围与约定

整数范围为 1 至 3999，不使用上划线。只允许 IV、IX、XL、XC、CD 和 CM 六种减法组合。

#### 示例 1

输入

~~~text
1994
~~~

输出

~~~text
MCMXCIV
~~~

1994 可拆为 1000、900、90、4，对应 M、CM、XC、IV，按顺序连接得到 MCMXCIV。

### 203 回文子串

**第 203 名 · 24 次**　·　[力扣 647](https://leetcode.cn/problems/palindromic-substrings/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 回文子串](https://programmercarl.com/algo/dynamic-programming/0647-palindromic-substrings.html)

统计一个字符串中有多少个连续子串正着读与倒着读相同。只要起点或终点不同，就算不同的出现，即使对应文本完全一样。

#### 输入与输出

输入一行小写英文字母，空串写 ""。输出非空回文子串总数。

#### 数据范围与约定

字符串不超过 48 个小写英文字母，计数按不同区间区分，空串不含非空回文子串。

#### 示例 1

输入

~~~text
aaa
~~~

输出

~~~text
6
~~~

aaa 有三个单字符、两个长度为 2 的 aa 和一个长度为 3 的 aaa，合计六次回文出现。

### 204 完全平方数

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

### 205 简化路径

**第 205 名 · 24 次**　·　[力扣 71](https://leetcode.cn/problems/simplify-path/)　·　[返回索引](#题目索引)

将一个 Unix 风格的绝对路径化为规范形式。多个连续斜杠等效于一个，单点表示当前目录，两点表示返回上一级。超过根目录时留在根，其他名称按普通目录处理。

#### 输入与输出

输入以 / 开头的绝对路径。输出规范路径，除根目录外末尾不带斜杠。

#### 数据范围与约定

最多 96 个字符，目录名允许英文字母、数字、空格、点、下划线和短横线。三个点是普通名称，只有两个点表示上一级。

#### 示例 1

输入

~~~text
/a/./b/../../c/
~~~

输出

~~~text
/c
~~~

依次进入 a，忽略表示当前目录的单点，进入 b，连续两次回到父目录，再进入 c，规范结果为 /c。

### 206 最大交换

**第 206 名 · 24 次**　·　[力扣 670](https://leetcode.cn/problems/maximum-swap/)　·　[返回索引](#题目索引)

给定一个非负十进制整数，可以交换其中任意两个位置的数字至多一次，也可以保持原样。求操作后能得到的最大整数。

#### 输入与输出

输入一个非负整数，输出经过至多一次数位交换后可得到的最大整数。

#### 数据范围与约定

输入在 0 到 10⁸ 之间。交换次数最多一次，因此已经最优的数字可以直接保留。

#### 示例 1

输入

~~~text
2736
~~~

输出

~~~text
7236
~~~

把 2736 的第一位 2 与第二位 7 交换，得到 7236。首位已经能取到最大的 7，且交换次数已用完。

### 207 链表求和

**第 207 名 · 24 次**　·　[力扣 面试题 02.05](https://leetcode.cn/problems/sum-lists-lcci/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 两数相加](https://programmercarl.com/hot100/0002.add-two-numbers.html)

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

### 208 两个数组的交集

**第 208 名 · 24 次**　·　[力扣 349](https://leetcode.cn/problems/intersection-of-two-arrays/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 两个数组的交集](https://programmercarl.com/algo/hash-table/0349-intersection-of-two-arrays.html)

给出两个整数数组，找出同时在两边出现过的所有不同值。每个公共元素只返回一次，无论它在任一数组中出现了多少次。

#### 输入与输出

输入两行整数数组。结果顺序不限，本课统一以升序展示交集。

#### 数据范围与约定

每组最多 64 个整数，绝对值不超过一百万，允许重复值和空数组。结果排序仅供展示，不计入解法复杂度。

#### 示例 1

输入

~~~text
1 2 2 1
2 2
~~~

输出

~~~text
[2]
~~~

第一个数组的不同数字为 1 和 2，第二个数组的两个位置都是 2，所以交集只保留一个 2。

### 209 数组中出现次数超过一半的数字

**第 209 名 · 24 次**　·　[力扣 LCR 158](https://leetcode.cn/problems/shu-zu-zhong-chu-xian-ci-shu-chao-guo-yi-ban-de-shu-zi-lcof/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 多数元素](https://programmercarl.com/hot100/0169.majority-element.html)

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

### 210 阿拉伯数字转中文数字

**第 210 名 · 24 次 · 补充题14**　·　[力扣练习 273](https://leetcode.cn/problems/integer-to-english-words/)　·　[返回索引](#题目索引)

补充题14。力扣链接用于相关练习，输入和任务可能与本题不同。

把一个十进制整数转换成日常书写的中文数字。按四位分节，用十、百、千和万、亿表示位权。跨过空缺数位时补一个零，连续的零合并，末尾不读零。

#### 输入与输出

输入一行十进制整数。输出中文小写数字，使用二，负数前加负，最高位是一十时省去开头的一。

#### 数据范围与约定

输入绝对值不超过 999999999999。仅处理整数，采用零、一、二等日常数字，分节单位最大到亿，不使用大写金额字形。

#### 示例 1

输入

~~~text
100010001
~~~

输出

~~~text
一亿零一万零一
~~~

100010001 按四位分成 1、0001、0001，三节分别代表亿、万和个位。后两节都不足四位，因此读作一亿零一万零一。

### 211 四数之和

**第 211 名 · 23 次**　·　[力扣 18](https://leetcode.cn/problems/4sum/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 四数之和](https://programmercarl.com/algo/hash-table/0018-4sum.html)

从整数数组选出四个互不相同的下标，要求四个数的和恰好等于目标。返回所有按值去重的四元组，每个组内部从小到大排列。

#### 输入与输出

第一行输入数组，第二行输入目标和。按字典序输出所有不重复四元组。

#### 数据范围与约定

至多 16 个数，数值和目标的绝对值不超过 10⁹。相同值允许选多次，但必须来自不同下标。

#### 示例 1

输入

~~~text
1 0 -1 0 -2 2
0
~~~

输出

~~~text
[[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]
~~~

对 1、0、−1、0、−2、2，有三组和为 0 的不同值组合。两个零来自不同位置，可以同时被选中。

### 212 整数拆分

**第 212 名 · 23 次**　·　[力扣 343](https://leetcode.cn/problems/integer-break/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 整数拆分](https://programmercarl.com/algo/dynamic-programming/0343-integer-break.html)

将正整数 n 拆成至少两个正整数之和，求这些整数的乘积能达到的最大值。拆分个数可以自行决定，每个拆分项都必须是整数。

#### 输入与输出

输入一个整数 n，输出最大可能乘积。

#### 数据范围与约定

2 ≤ n ≤ 58，最终乘积可以放入 32 位有符号整数。不能直接保留 n 而完全不拆分。

#### 示例 1

输入

~~~text
10
~~~

输出

~~~text
36
~~~

10 拆成 3、3、4 可得乘积 36。若拆成 3、3、3、1，最后的 1 没有增益，乘积反而只有 27。

### 213 二叉树的最小深度

**第 213 名 · 23 次**　·　[力扣 111](https://leetcode.cn/problems/minimum-depth-of-binary-tree/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 二叉树的最小深度](https://programmercarl.com/algo/binary-tree/0111-minimum-depth-of-binary-tree.html)

求二叉树根节点到最近叶子节点的路径上共有多少个节点。叶子节点没有左孩子也没有右孩子，只有一个孩子的节点不能作为终点。

#### 输入与输出

输入二叉树的层序序列，缺失节点用 null，空树写 []。输出最小深度。

#### 数据范围与约定

最多 63 个层序位置。空树深度为 0，单个根为 1。路径长度按节点数计。

#### 示例 1

输入

~~~text
3 9 20 null null 15 7
~~~

输出

~~~text
2
~~~

根为 3，左孩子 9 没有任何子节点，因此到它只需经过两个节点，右侧的路径都更深。

### 214 压缩字符串

**第 214 名 · 23 次**　·　[力扣 443](https://leetcode.cn/problems/string-compression/)　·　[返回索引](#题目索引)

把字符数组中每一段连续相同字符压缩成字符本身和十进制重复次数。只出现一次就省去次数，次数中的各个数字分别占一格。把结果写回数组开头，返回有效长度。

#### 输入与输出

输入一行非空可打印 ASCII 字符。输出有效长度和压缩后数组的有效前缀。

#### 数据范围与约定

输入长度为 1 到 100。原始字符也可以是数字，按相邻字符是否相同分段。写指针之后的内容无须清空。

#### 示例 1

输入

~~~text
aabbccc
~~~

输出

~~~text
[6, a2b2c3]
~~~

aabbccc，连续段为 aa、bb、ccc，压缩前缀为 a2b2c3，有效长度为 6。

### 215 下一个更大元素 II

**第 215 名 · 22 次**　·　[力扣 503](https://leetcode.cn/problems/next-greater-element-ii/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 下一个更大元素 II](https://programmercarl.com/algo/monotonic-stack/0503-next-greater-element-ii.html)

把整数数组的尾端与开头相接。从每个位置向右沿环走，找第一个严格大于当前位置值的元素。若绕完一圈仍不存在，填入 −1。

#### 输入与输出

输入一行整数数组，输出按原下标顺序排列的下一个更大值数组。

#### 数据范围与约定

最多 64 个整数，绝对值不超过一百万。相同值不算更大，每个位置最多查看其余 n−1 个位置。

#### 示例 1

输入

~~~text
1 2 1
~~~

输出

~~~text
[2, -1, 2]
~~~

第一个 1 右边紧接着 2，最大值 2 没有更大项，末尾的 1 绕回开头后也会遇到 2。

### 216 最小K个数

**第 216 名 · 22 次**　·　[力扣 面试题 17.14](https://leetcode.cn/problems/smallest-k-lcci/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 数组中的第 K 个最大元素](https://programmercarl.com/hot100/0215.kth-largest-element-in-an-array.html)

从一个无序整数数组中取出最小的 k 个元素。重复出现的值分别占一个名额，返回次序不限。本课在输出时统一排序，便于横向比较。

#### 输入与输出

第一行输入整数数组，第二行给出 k。输出 k 个最小值，k 为 0 时返回空数组。

#### 数据范围与约定

数组长度最多 48，值在 −10000 至 10000，0 ≤ k ≤ n。复杂度不含展示时统一排序的开销。

#### 示例 1

输入

~~~text
1 3 5 7 2 4 6 8
4
~~~

输出

~~~text
[1, 2, 3, 4]
~~~

排序后前三位是 1、2、3，第四位是 4，后面的 5、6、7、8 都无需保留。

### 217 分隔链表

**第 217 名 · 22 次**　·　[力扣 86](https://leetcode.cn/problems/partition-list/)　·　[返回索引](#题目索引)

给定单链表和数值 x，把值严格小于 x 的全部节点移动到其余节点之前。重排要保留每一组内的原始相对次序，等于 x 的节点归到第二组。

#### 输入与输出

输入两行，依次为链表节点值和分界值 x。输出分隔后的链表，空链写 []。

#### 数据范围与约定

最多 100 个节点，x 与节点值均为 32 位整数。两组内部均须保序，任一组都可以为空。

#### 示例 1

输入

~~~text
1 4 3 2 5 2
3
~~~

输出

~~~text
[1, 2, 2, 4, 3, 5]
~~~

在原链 1、4、3、2、5、2 中，较小的节点按原顺序为 1、2、2，其他节点为 4、3、5，把两组相接即可。

### 218 划分字母区间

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

### 219 扑克牌中的顺子

**第 219 名 · 22 次**　·　[力扣 LCR 186](https://leetcode.cn/problems/bu-ke-pai-zhong-de-shun-zi-lcof/)　·　[返回索引](#题目索引)

从一副牌中拿到五张，A 记作 1，J、Q、K 记作 11、12、13，大小王都记作 0 且可以替代任意需要的点数。判断五张能否排成点数连续的顺子。

#### 输入与输出

一行输入五个 0 到 13 的数字。输出是否能排成连续的五个不同点数。

#### 数据范围与约定

恰好五个点数，0 最多两个。A 只作为 1，不能接在 K 后面。非零点数重复时无法组成顺子。

#### 示例 1

输入

~~~text
0 0 1 2 5
~~~

输出

~~~text
true
~~~

两个 0 可以分别补成 3、4，让 1、2、5 组成完整的 1 至 5，故可以排成顺子。

### 220 两个链表的第一个公共节点

**第 220 名 · 22 次**　·　[力扣 LCR 171](https://leetcode.cn/problems/liang-ge-lian-biao-de-di-yi-ge-gong-gong-jie-dian-lcof/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 相交链表](https://programmercarl.com/hot100/0160.intersection-of-two-linked-lists.html)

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

### 221 删除排序数组中的重复项 II

**第 221 名 · 21 次**　·　[力扣 80](https://leetcode.cn/problems/remove-duplicates-from-sorted-array-ii/)　·　[返回索引](#题目索引)

给定非递减整数数组，原地移除过量的重复项，使每个不同值最多出现两次。保留元素仍按原顺序排列，返回有效前缀长度。

#### 输入与输出

一行输入有序数组。方法返回 k，画布与输出展示前 k 个有效元素，后面的格子无须清空。

#### 数据范围与约定

数组有序，最多 64 项，每项绝对值不超过十万。函数返回新长度，课程显示被保留的有效前缀。

#### 示例 1

输入

~~~text
1 1 1 2 2 3
~~~

输出

~~~text
[1, 1, 2, 2, 3]
~~~

原数组中 1 出现三次，保留前两次即可。2 刚好出现两次，3 出现一次，最终前缀有五项。

### 222 不同的子序列

**第 222 名 · 21 次**　·　[力扣 115](https://leetcode.cn/problems/distinct-subsequences/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 不同的子序列](https://programmercarl.com/algo/dynamic-programming/0115-distinct-subsequences.html)

在源串中按顺序选出若干个下标，使取出的字符恰好组成目标串。只要下标选择不同就分别计数，即使得到的字符串相同。求一共有多少种选择。

#### 输入与输出

第一行输入源串，第二行输入目标串，空串用 "" 表示。输出不同下标序列的总数。

#### 数据范围与约定

两个字符串各不超过 32 个可打印 ASCII 字符。空目标有一种选择，即一个下标也不取。

#### 示例 1

输入

~~~text
rabbbit
rabbit
~~~

输出

~~~text
3
~~~

从 rabbbit 中选出 rabbit，需要在连续的三个 b 里选两个，其余位置固定，因此共有三种选择。

### 223 数组中重复的数字

**第 223 名 · 21 次**　·　[力扣 LCR 120](https://leetcode.cn/problems/shu-zu-zhong-zhong-fu-de-shu-zi-lcof/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 寻找重复数](https://programmercarl.com/hot100/0287.find-the-duplicate-number.html)

长度为 n 的数组包含 0 到 n−1 之间的整数，至少有一个值重复。请找出任意一个重复值。本课按从左向右最先重复出现的值展示答案。

#### 输入与输出

输入一行整数，输出第一个第二次出现的值。原数组会在最优方法结束前还原。

#### 数据范围与约定

2 至 64 项，下标和值都在 0 到 n−1。至少有一个数重复，数值 0 也可以重复。

#### 示例 1

输入

~~~text
2 3 1 0 2 5 3
~~~

输出

~~~text
2
~~~

依次读入 2、3、1、0 后，再遇到 2 时已能确定它重复。虽然 3 后来也出现两次，这里先返回 2。

### 224 常数时间插入、删除和获取随机元素

**第 224 名 · 21 次**　·　[力扣 380](https://leetcode.cn/problems/insert-delete-getrandom-o1/)　·　[返回索引](#题目索引)

设计一个保存不同整数的随机集合。插入新值与删除已存在的值返回真，否则返回假。随机查询应等概率返回当前任一元素。为复现操作，查询附带当次从有效下标中均匀抽到的签号。

#### 输入与输出

输入一行操作，每项由指令和整数构成。insert x 插入，remove x 删除，getRandom i 用本次抽到的下标 i 取值。输出每项结果。

#### 数据范围与约定

最多 40 次操作。元素使用 32 位有符号整数，非空时才允许随机查询。随机输入会为查询生成范围内的均匀签号。

#### 示例 1

输入

~~~text
insert 1 remove 2 insert 2 getRandom 1 remove 1 insert 2 getRandom 0
~~~

输出

~~~text
[true, false, true, 2, true, false, 2]
~~~

插入 1 后删除不存在的 2 会失败。插入 2 后签号 1 抽到 2，接着删去 1，剩下的 2 会被移动到下标 0。

### 225 切披萨的方案数

**第 225 名 · 21 次**　·　[力扣 1444](https://leetcode.cn/problems/number-of-ways-of-cutting-a-pizza/)　·　[返回索引](#题目索引)

矩形披萨由有苹果的格子 A 和空格子 . 构成，要分给 k 个人。每刀沿格线横切或竖切，送出上方或左边，继续切剩余的右下部分。每份至少有一个苹果，求切法数并对 1000000007 取余。

#### 输入与输出

第一行输入由空格分隔的各行字符，第二行输入份数 k。输出不同切割方案数。

#### 数据范围与约定

行列均为 1 到 7，分成 1 至 7 份。每次都保留右下角所在的部分继续切，切割的先后顺序也计入方案。

#### 示例 1

输入

~~~text
A.. AAA ...
3
~~~

输出

~~~text
3
~~~

对 A..、AAA、... 分三份，可先横切出第一行，再在下一块竖切两种位置。也能先竖切一列再竖切一次，共三种。

### 226 斐波那契数

**第 226 名 · 21 次**　·　[力扣 509](https://leetcode.cn/problems/fibonacci-number/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 斐波那契数列](https://programmercarl.com/algo/dynamic-programming/0509-fibonacci-number.html)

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

### 227 重复的子字符串

**第 227 名 · 21 次**　·　[力扣 459](https://leetcode.cn/problems/repeated-substring-pattern/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 重复的子字符串](https://programmercarl.com/algo/string/0459-repeated-substring-pattern.html)

给定非空字符串，判断能否找到一个更短的非空字符串，将它连续重复至少两次，恰好拼出给定字符串。重复过程中不允许插入其他字符。

#### 输入与输出

输入一行小写字母。输出该串是否完全由同一个短串重复构成。

#### 数据范围与约定

1 至 80 个小写字母。重复至少两次，重复单元必须完整覆盖原串，不能只匹配部分前缀。

#### 示例 1

输入

~~~text
abab
~~~

输出

~~~text
true
~~~

abab 可以切成两个完全相同的 ab。它的长度为 4，最短完整重复单元长度为 2，可以重复两次。

### 228 Excel表列名称

**第 228 名 · 21 次**　·　[力扣 168](https://leetcode.cn/problems/excel-sheet-column-title/)　·　[返回索引](#题目索引)

电子表格的列按 A 到 Z、AA 到 AZ、BA 等顺序编号，A 是第 1 列，Z 是第 26 列。给定一个正整数列号，求对应的大写字母列名称。

#### 输入与输出

输入一行正整数列号，输出由 A 到 Z 组成的列名称。

#### 数据范围与约定

列号范围 1 到 2147483647。这套字母编号没有表示零的单独字符，最高位也不能空缺。

#### 示例 1

输入

~~~text
701
~~~

输出

~~~text
ZY
~~~

第 701 列可以写成 26×26+25。高位的 26 对应 Z，低位的 25 对应 Y，因此名称为 ZY。

### 229 删除字符串中的所有相邻重复项

**第 229 名 · 21 次**　·　[力扣 1047](https://leetcode.cn/problems/remove-all-adjacent-duplicates-in-string/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 删除字符串中的所有相邻重复项](https://programmercarl.com/algo/stack-queue/1047-remove-all-adjacent-duplicates-in-string.html)

每次选取一对相邻且相同的字符，将这一对同时删除，直到不能再删除。原本不相邻的字符可能在删除后相遇，求最终剩下的字符串。

#### 输入与输出

输入一行小写字母，输出所有相邻重复对消除后的字符串。空串用 "" 表示。

#### 数据范围与约定

输入最多 64 个小写字母，每次必须恰好删除两个相邻相同字符，可以连续触发多轮消除。

#### 示例 1

输入

~~~text
abbaca
~~~

输出

~~~text
ca
~~~

abbaca 先删除 bb 得到 aaca，再删除 aa，得到 ca。此时相邻字符不同，不能继续删除。

### 230 寻找旋转排序数组中的最小值 II

**第 230 名 · 20 次**　·　[力扣 154](https://leetcode.cn/problems/find-minimum-in-rotated-sorted-array-ii/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 寻找旋转排序数组中的最小值](https://programmercarl.com/hot100/0153.find-minimum-in-rotated-sorted-array.html)

一个非空非递减数组经过一次循环旋转，也可能保持原样。数组中的值可以重复。请直接在给出的旋转结果中找出最小元素。

#### 输入与输出

输入一行整数，输出最小的值。旋转可以把数组末尾的一段整体搬到开头。

#### 数据范围与约定

1 至 64 项，绝对值不超过一百万。允许相同数值出现在旋转点两侧。全相等时最小值可位于任意下标。

#### 示例 1

输入

~~~text
2 2 2 0 1
~~~

输出

~~~text
0
~~~

2、2、2、0、1 来自有序数组 0、1、2、2、2。最小元素位于旋转产生的下降处，其值是 0。

### 231 可被三整除的最大和

**第 231 名 · 20 次**　·　[力扣 1262](https://leetcode.cn/problems/greatest-sum-divisible-by-three/)　·　[返回索引](#题目索引)

从正整数数组中选择若干个不同下标的元素，使它们的和能被 3 整除，并让这个和尽可能大。允许一个也不选，此时和为 0。

#### 输入与输出

输入一行正整数数组，输出可被 3 整除的最大子集和，不要求元素连续。

#### 数据范围与约定

最多 64 个正整数，每项不超过 10000。可保留全部元素，也可取空集。所有输入均为正数是贪心策略的前提。

#### 示例 1

输入

~~~text
3 6 5 1 8
~~~

输出

~~~text
18
~~~

3、6、5、1、8 的和为 23，除以 3 余 2。去掉 5 比去掉 8 更好，保留 3、6、1、8，得到 18。

### 232 最大为 N 的数字组合

**第 232 名 · 20 次**　·　[力扣 902](https://leetcode.cn/problems/numbers-at-most-n-given-digit-set/)　·　[返回索引](#题目索引)

给定一组不同的非零十进制数字，每种可以重复选取任意次。把它们拼成正整数，求其中小于或等于 n 的不同整数数量。

#### 输入与输出

第一行按升序输入允许的数字，第二行输入上界 n。输出合法正整数的个数。

#### 数据范围与约定

数字集合非空，只能来自 1 到 9，按严格升序输入。上界 1 ≤ n ≤ 10⁹。数字可以重复使用。

#### 示例 1

输入

~~~text
1 3 5 7
100
~~~

输出

~~~text
20
~~~

数字 1、3、5、7 可形成 4 个一位数和 16 个两位数。最小的三位数 111 超过 100，因此答案为 20。

### 233 最大子矩阵

**第 233 名 · 20 次**　·　[力扣 面试题 17.24](https://leetcode.cn/problems/max-submatrix-lcci/)　·　[返回索引](#题目索引)

给出一个可能含负数的整数矩阵。请选取非空的连续行和连续列，使子矩阵内所有数的总和最大。返回左上角与右下角坐标，多个最优解按四个坐标字典序取最小者。

#### 输入与输出

输入一行矩阵，用分号分行。输出 [上行, 左列, 下行, 右列]，下标从零开始，两个端点都包含在内。

#### 数据范围与约定

行列分别为 1 至 7，每项为 −1000 到 1000 的整数。不能选空矩形，全为负数时也要选取一个格子。

#### 示例 1

输入

~~~text
1 -2;-3 1
~~~

输出

~~~text
[0, 0, 0, 0]
~~~

左上角单独的 1 和右下角单独的 1 都能达到最大和 1，按坐标字典序选择左上角的 [0, 0, 0, 0]。

### 234 只出现一次的数字 III

**第 234 名 · 20 次**　·　[力扣 260](https://leetcode.cn/problems/single-number-iii/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 只出现一次的数字](https://programmercarl.com/hot100/0136.single-number.html)

给定一个整数数组，恰好有两个不同的数分别出现一次，其余每个数都恰好出现两次。找出这两个只出现一次的数，返回顺序不限。

#### 输入与输出

输入一行整数，输出两个只出现一次的值。展示结果按从小到大排列。

#### 数据范围与约定

2 至 64 个有符号 32 位整数。两项只出现一次，其余每个值恰好出现两次。允许零和负数。

#### 示例 1

输入

~~~text
1 2 1 3 2 5
~~~

输出

~~~text
[3, 5]
~~~

1、2 分别出现两次会在异或中互相抵消，3 与 5 是两个只出现一次的数。它们在某个二进制位上一定不同。

### 235 位1的个数

**第 235 名 · 20 次**　·　[力扣 191](https://leetcode.cn/problems/number-of-1-bits/)　·　[返回索引](#题目索引)

给定一个以十进制输入的非负整数，将它看作 32 位无符号二进制数。请统计其中有多少个二进制位为 1，这个数目也叫汉明重量。

#### 输入与输出

输入一行十进制整数，输出其 32 位二进制表示中的 1 的个数。

#### 数据范围与约定

输入范围 0 至 4294967295。用宽整数承载无符号 32 位输入，前导零对结果没有影响。

#### 示例 1

输入

~~~text
11
~~~

输出

~~~text
3
~~~

11 的二进制末四位为 1011，前面全是零，共有三个 1，所以答案为 3。

### 236 打家劫舍 III

**第 236 名 · 20 次**　·　[力扣 337](https://leetcode.cn/problems/house-robber-iii/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 打家劫舍 III](https://programmercarl.com/algo/dynamic-programming/0337-house-robber-iii.html)

每个房屋保存一笔非负金额，房屋之间的连接形成一棵二叉树。若同时选择某个房屋及其直接孩子就会触发警报。求在没有相邻房屋同时被选择的情况下可以获得的最大总额。

#### 输入与输出

输入一行按层序表示的二叉树，缺失孩子写 null。输出满足约束的最大总额。

#### 数据范围与约定

层序最多 63 个位置，金额为 0 到 10000。空树的收益为零。相同金额的房屋仍是不同节点。

#### 示例 1

输入

~~~text
3 2 3 null 3 null 1
~~~

输出

~~~text
7
~~~

选金额为 3 的根，再选左右子树最下方的 3 和 1，三者之间没有直接父子关系，总额为 7。

### 237 把数组排成最小的数

**第 237 名 · 20 次**　·　[力扣 LCR 164](https://leetcode.cn/problems/ba-shu-zu-pai-cheng-zui-xiao-de-shu-lcof/)　·　[返回索引](#题目索引)

把一组非负整数分别转换为十进制字符串，重新排列后直接首尾相接。求所有排列中字典序最小的拼接结果，答案以字符串形式返回，保留拼接产生的前导零。

#### 输入与输出

输入一行非负整数。输出按最优顺序连接后的数字串，不添加空格或逗号。

#### 数据范围与约定

1 到 36 个非负 32 位整数。按字符串整体比较，拼接后的值可能超过任意常用整数类型。

#### 示例 1

输入

~~~text
3 30 34 5 9
~~~

输出

~~~text
3033459
~~~

比较 3 与 30 时，303 比 330 小，所以 30 应排在 3 前。最终顺序 30、3、34、5、9 组成 3033459。

### 238 Z 字形变换

**第 238 名 · 20 次**　·　[力扣 6](https://leetcode.cn/problems/zigzag-conversion/)　·　[返回索引](#题目索引)

把字符串按指定行数从上向下、再斜向上反复排列成 Z 字形。到最上行或最下行就改变方向。最后逐行从左到右读取，输出拼接后的字符串。

#### 输入与输出

第一行输入文本，第二行输入行数。输出按行重新读取的字符串。

#### 数据范围与约定

最多 72 个可打印 ASCII 字符，行数 1 至 72。行数为一或不少于字符数时，读取顺序不变。

#### 示例 1

输入

~~~text
PAYPALISHIRING
3
~~~

输出

~~~text
PAHNAPLSIIGYIR
~~~

PAYPALISHIRING 使用三行时，每行分别读作 PAHN、APLSIIG、YIR，依次连接得到 PAHNAPLSIIGYIR。

### 239 二叉树中和为某一值的路径

**第 239 名 · 20 次**　·　[力扣 LCR 153](https://leetcode.cn/problems/er-cha-shu-zhong-he-wei-mou-yi-zhi-de-lu-jing-lcof/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 路径总和 II](https://programmercarl.com/algo/binary-tree/0112-path-sum.html#_113-%E8%B7%AF%E5%BE%84%E6%80%BB%E5%92%8Cii)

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

### 240 解数独

**第 240 名 · 20 次**　·　[力扣 37](https://leetcode.cn/problems/sudoku-solver/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 解数独](https://programmercarl.com/algo/backtracking/0037-sudoku-solver.html)

补全九行九列的数独盘面。每个空格填入 1 到 9 的一个数字，使每行、每列和每个 3×3 宫内的九个数字各出现一次，已知数字不能修改。

#### 输入与输出

一行输入九个用空格隔开的九字符行，用点号代表空格。输出完整的九行列表，若不存在合法完成方式则输出 []。

#### 数据范围与约定

固定 9×9，初始数字不能冲突。标准题只有一个解，多解输入展示首先找到的一解。超过 16000 个细节步骤的重复搜索会折叠，保留返回及最终盘面。

#### 示例 1

输入

~~~text
53.67891. 672.95348 19834.567 859761423 426853791 713924856 961537284 287419635 345286179
~~~

输出

~~~text
[534678912, 672195348, 198342567, 859761423, 426853791, 713924856, 961537284, 287419635, 345286179]
~~~

首行只缺 2 和 4。第 3 列已有 2，所以首行第 3 格填 4，第 9 格填 2。再依次填入第 2 行的 1 和第 3 行的 2，即可补全盘面。

### 241 字符串的排列

**第 241 名 · 20 次**　·　[力扣 567](https://leetcode.cn/problems/permutation-in-string/)　·　[返回索引](#题目索引)

给出模式串和文本串。判断文本里是否存在一段连续子串，恰好可以通过重新排列模式串的全部字符得到。字符种类与每个字符的出现次数都必须相同。

#### 输入与输出

第一行输入模式串，第二行输入文本串。找到任意一个合法连续窗口就输出 true。

#### 数据范围与约定

模式长度为 1 至 24，文本长度为 1 至 64，均只含小写字母。子串必须连续，排列允许重复字母。

#### 示例 1

输入

~~~text
ab
eidbaooo
~~~

输出

~~~text
true
~~~

文本 eidbaooo 中包含 ba。它的字符频次与 ab 完全相同，因此含有模式串的一种排列。

### 242 下一个更大元素 III

**第 242 名 · 20 次**　·　[力扣 556](https://leetcode.cn/problems/next-greater-element-iii/)　·　[返回索引](#题目索引)

重新排列正整数 n 的十进制数字，找出严格大于 n 的最小整数。所有数字及其出现次数都必须保留。若不存在更大的排列或结果超过 32 位有符号整数上限，返回 −1。

#### 输入与输出

输入正整数 n，输出下一个更大的合法整数或 −1。

#### 数据范围与约定

输入为正的 32 位有符号整数。输出不得超过 2147483647。结果要求严格更大，完全相同的排列不算。

#### 示例 1

输入

~~~text
12443322
~~~

输出

~~~text
13222344
~~~

12443322 从右往左找到第一个可以增大的 2。将这一位改成刚好更大的 3，再把余下数字按升序放好，得到 13222344。

### 243 和至少为 K 的最短子数组

**第 243 名 · 19 次**　·　[力扣 862](https://leetcode.cn/problems/shortest-subarray-with-sum-at-least-k/)　·　[返回索引](#题目索引)

一个整数数组中既可以有正数也可以有负数。找出元素和大于或等于 k 的最短非空连续子数组，返回它的长度。若不存在这样的片段则返回 −1。

#### 输入与输出

第一行输入整数数组，第二行输入正整数 k。输出最短可行长度。

#### 数据范围与约定

数组最多 64 项，绝对值不超过 100000，目标 1 至 10⁹。负数会使普通滑动窗口求和的单调性失效。

#### 示例 1

输入

~~~text
84 -37 32 40 95
167
~~~

输出

~~~text
3
~~~

在 84、−37、32、40、95 中，最后三项之和为 167，任何一个或两个相邻数字都达不到 167，所以答案是 3。

### 244 在排序数组中查找数字 I

**第 244 名 · 19 次**　·　[力扣 LCR 172](https://leetcode.cn/problems/zai-pai-xu-shu-zu-zhong-cha-zhao-shu-zi-lcof/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 查找元素的第一个和最后一个位置](https://programmercarl.com/algo/other/0034-find-first-and-last-position-of-element-in-sorted-array.html)

给定一个已按非递减顺序排列的整数数组和一个目标整数，求该目标在数组中出现的次数。数组中可能存在多个相等元素，也可能没有目标。

#### 输入与输出

第一行输入有序数组，第二行给出目标值，输出非负出现次数。

#### 数据范围与约定

数组为非递减顺序，长度不超过 80，元素和目标都是 32 位整数。目标不存在时返回零。

#### 示例 1

输入

~~~text
5 7 7 8 8 10
8
~~~

输出

~~~text
2
~~~

5、7、7、8、8、10 中，下标 3 和 4 均为 8。第一处大于等于 8 的位置是 3，第一处大于 8 的位置是 5，相减得 2。

### 245 分割数组的最大值

**第 245 名 · 19 次**　·　[力扣 410](https://leetcode.cn/problems/split-array-largest-sum/)　·　[返回索引](#题目索引)

把非负整数数组切成恰好 k 个连续、非空的子数组，保持原有顺序。每段的代价是段内元素的总和，求所有切法中最大段和能达到的最小值。

#### 输入与输出

第一行输入非负数组，第二行输入段数 k。输出最小的最大段和。

#### 数据范围与约定

1 到 20 个元素，每项在 0 至 10⁶。1 ≤ k ≤ n。非负约束保证贪心判断成立。

#### 示例 1

输入

~~~text
7 2 5 10 8
2
~~~

输出

~~~text
18
~~~

分成 7、2、5 和 10、8 两段，段和分别是 14 和 18。最大段和若再降低，就不能只用两段装下所有数字。

### 246 连续数组

**第 246 名 · 18 次**　·　[力扣 525](https://leetcode.cn/problems/contiguous-array/)　·　[返回索引](#题目索引)

在只含 0 和 1 的数组中，找出零和一数量完全相等的最长连续片段，返回其长度。若不存在非空合法片段则返回零。

#### 输入与输出

输入一行由 0 和 1 组成的数组。输出一个非负的偶数长度。

#### 数据范围与约定

数组长度为 0 到 64，每项只能是 0 或 1。所选各项必须在原数组中连续。

#### 示例 1

输入

~~~text
0 1 0 1 1
~~~

输出

~~~text
4
~~~

前四个数字 0、1、0、1 正好有两个零和两个一，最后再加一个 1 就不平衡了，所以最大长度为 4。

### 247 IP地址与整数的转换

**第 247 名 · 18 次 · 补充题22**　·　[力扣练习 468](https://leetcode.cn/problems/validate-ip-address/)　·　[返回索引](#题目索引)

补充题22。力扣链接用于相关练习，输入和任务可能与本题不同。

将一个点分十进制 IPv4 地址按网络字节序合成无符号 32 位整数，再将给出的另一个无符号整数还原成 IPv4 地址。第一段对应最高八位，最后一段对应最低八位。

#### 输入与输出

第一行输入规范 IPv4，第二行输入无符号十进制整数。按顺序输出地址对应的整数和另一整数对应的地址。

#### 数据范围与约定

地址恰有四段，每段为 0 至 255 且不含多余前导零。整数范围 0 到 4294967295。两行可以彼此独立。

#### 示例 1

输入

~~~text
10.0.3.193
167969729
~~~

输出

~~~text
[167773121, 10.3.3.193]
~~~

10.0.3.193 按字节拼接得到 167773121，另一个整数 167969729 从高位到低位拆开得到 10.3.3.193。

### 248 将有序数组转换为二叉搜索树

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

### 249 有效的字母异位词

**第 249 名 · 18 次**　·　[力扣 242](https://leetcode.cn/problems/valid-anagram/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 有效的字母异位词](https://programmercarl.com/algo/hash-table/0242-valid-anagram.html)

给定两个仅由小写英文字母组成的字符串，判断是否能够只调整第一个字符串中字符的排列顺序得到第二个字符串，不能增加或删去字符。

#### 输入与输出

分两行输入两个字符串，空串用 "" 表示。输出两串是否互为字母异位词。

#### 数据范围与约定

两个字符串各最多 64 个小写字母。字符可以重复，要求每种字符的出现次数分别相同。

#### 示例 1

输入

~~~text
anagram
nagaram
~~~

输出

~~~text
true
~~~

anagram 与 nagaram 长度相同，a 均出现三次，n、g、r、m 各出现一次，所以可以通过重新排列得到。

### 250 设计循环队列

**第 250 名 · 18 次**　·　[力扣 622](https://leetcode.cn/problems/design-circular-queue/)　·　[返回索引](#题目索引)

[代码随想录 · 专题 · 栈与队列](https://programmercarl.com/algo/stack-queue/stack-and-queue-basics.html)

用固定容量的存储模拟先进先出的循环队列。尾部写到数组末端后应能绕回开头，复用已经出队的空间。支持入队、出队、查询首尾以及判断空或满。

#### 输入与输出

首行容量，次行指令以空格分隔。enQueue x 入队，deQueue 出队，Front 和 Rear 取首尾，isEmpty 和 isFull 判断状态。操作结果依次输出。

#### 数据范围与约定

容量 1 至 24，每组至多 64 个指令词元。满队入队和空队出队返回 false，空队取首尾返回 −1。

#### 示例 1

输入

~~~text
3
enQueue 1 enQueue 2 enQueue 3 enQueue 4 Rear isFull deQueue enQueue 4 Rear
~~~

输出

~~~text
[true, true, true, false, 3, true, true, true, 4]
~~~

容量为 3 时依次加入 1、2、3 后已满，加入 4 会失败。弹出 1 后可以从数组开头再次放入 4，此时队尾就是 4。

### 251 最长不含重复字符的子字符串

**第 251 名 · 18 次**　·　[力扣 LCR 167](https://leetcode.cn/problems/zui-chang-bu-han-zhong-fu-zi-fu-de-zi-zi-fu-chuan-lcof/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 无重复字符的最长子串](https://programmercarl.com/hot100/0003.longest-substring-without-repeating-characters.html)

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

### 252 删除无效的括号

**第 252 名 · 18 次**　·　[力扣 301](https://leetcode.cn/problems/remove-invalid-parentheses/)　·　[返回索引](#题目索引)

字符串由小写字母和圆括号组成。只能删除括号，要求所有保留下来的括号合法配对，且删除数最少。请返回所有不同的合法结果，字母必须保留原顺序。

#### 输入与输出

输入一行字符串，空串写 ""。按字典序输出去重后的答案列表。若唯一结果为空串，显示为 [空串]。

#### 数据范围与约定

最多 13 个字符，仅含小写字母及圆括号。删除后的括号必须完整且有序。超出 16000 个细节步骤时折叠重复搜索，保留完整答案。

#### 示例 1

输入

~~~text
()())()
~~~

输出

~~~text
[(())(), ()()()]
~~~

()())() 中有一个多余的右括号。删去不同位置可以得到 (())() 或 ()()()，两者都只需删除一个括号。

### 253 将二叉搜索树转化为排序的双向链表

**第 253 名 · 18 次**　·　[力扣 426](https://leetcode.cn/problems/convert-binary-search-tree-to-sorted-doubly-linked-list/)　·　[返回索引](#题目索引)

把严格二叉搜索树原地改造成按值递增的循环双向链表。用 left 指向前驱、right 指向后继，首尾互连，返回最小值所在的原节点。

#### 输入与输出

输入一行层序节点，空位置写 null。输出从最小节点向右走一圈得到的值，并校验反向连接。

#### 数据范围与约定

层序输入最多 63 个位置，空树写 []。键为不重复的 32 位整数。单节点的前驱和后继都指向自身。

#### 示例 1

输入

~~~text
4 2 5 1 3
~~~

输出

~~~text
[1, 2, 3, 4, 5]
~~~

中序访问顺序为 1、2、3、4、5。在相邻节点之间建立双向连接后，还需把 5 和 1 首尾相接。

### 254 完全二叉树的节点个数

**第 254 名 · 18 次**　·　[力扣 222](https://leetcode.cn/problems/count-complete-tree-nodes/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 完全二叉树的节点个数](https://programmercarl.com/algo/binary-tree/0222-count-complete-tree-nodes.html)

给出一棵完全二叉树，除最末层外每层都填满，最末层节点从左向右连续出现。请利用这个结构，计算实际存在的节点总数。

#### 输入与输出

输入非空节点按层序排列的完全二叉树，尾端缺失的空位置可以省略。空树写 []。输出节点个数。

#### 数据范围与约定

层序输入最多 63 个位置，只接受完全二叉树。值可重复。解法复杂度只统计树已构造后的计数过程。

#### 示例 1

输入

~~~text
1 2 3 4 5 6
~~~

输出

~~~text
6
~~~

前三层中前两层满，共有 3 个节点。最后一层从左往右有 3 个节点，因此整棵树共有 6 个节点。

### 255 旋转数组的最小数字

**第 255 名 · 18 次**　·　[力扣 LCR 128](https://leetcode.cn/problems/xuan-zhuan-shu-zu-de-zui-xiao-shu-zi-lcof/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 寻找旋转排序数组中的最小值](https://programmercarl.com/hot100/0153.find-minimum-in-rotated-sorted-array.html)

一个非空非递减数组经过一次循环旋转，也可能保持原样。数组中的值可以重复。请直接在给出的旋转结果中找出最小元素。

#### 输入与输出

输入一行整数，输出最小的值。旋转可以把数组末尾的一段整体搬到开头。

#### 数据范围与约定

1 至 64 项，绝对值不超过一百万。允许相同数值出现在旋转点两侧。全相等时最小值可位于任意下标。

#### 示例 1

输入

~~~text
2 2 2 0 1
~~~

输出

~~~text
0
~~~

2、2、2、0、1 来自有序数组 0、1、2、2、2。最小元素位于旋转产生的下降处，其值是 0。

### 256 字母异位词分组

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

### 257 二叉树的所有路径

**第 257 名 · 17 次**　·　[力扣 257](https://leetcode.cn/problems/binary-tree-paths/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 二叉树的所有路径](https://programmercarl.com/algo/binary-tree/0257-binary-tree-paths.html)

请列出二叉树根节点到每个叶子节点的完整路径。每条路径由沿途节点的整数值组成，用箭头连接。叶子指左右孩子均为空的节点。

#### 输入与输出

按层序输入一行节点，空位写 null。按先左后右的顺序输出路径字符串列表。

#### 数据范围与约定

最多 63 个层序位置。若不同叶子路径的节点值碰巧相同，仍分别输出，不按文本去重。

#### 示例 1

输入

~~~text
1 2 3 null 5
~~~

输出

~~~text
[1->2->5, 1->3]
~~~

根节点 1 的左子树经过 2 到达叶子 5，右子树直接到达叶子 3，因此共有 1->2->5 与 1->3 两条路径。

### 258 买卖股票的最佳时机 IV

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

### 259 被围绕的区域

**第 259 名 · 17 次**　·　[力扣 130](https://leetcode.cn/problems/surrounded-regions/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 被围绕的区域](https://programmercarl.com/algo/other/0130-surrounded-regions.html)

给出仅由 X 和 O 组成的矩形棋盘。上下左右相连的 O 属于同一区域，若区域内没有格子位于棋盘边缘，就把该区域所有 O 改成 X。保留其余区域不变。

#### 输入与输出

输入一行由空格分开的各行文本。按行输出处理后的棋盘，空棋盘写 []。

#### 数据范围与约定

棋盘最多 8 行 8 列，每行宽度一致。只允许上下左右连接，斜对角接触不构成连通。

#### 示例 1

输入

~~~text
XXXX XOOX XXOX XOXX
~~~

输出

~~~text
[XXXX, XXXX, XXXX, XOXX]
~~~

中间连通的三个 O 都无法沿上下左右走到边缘，因而被填成 X。底行那个 O 直接位于边缘，仍应保留。

### 260 二叉搜索树的后序遍历序列

**第 260 名 · 17 次**　·　[力扣 LCR 152](https://leetcode.cn/problems/er-cha-sou-suo-shu-de-hou-xu-bian-li-xu-lie-lcof/)　·　[返回索引](#题目索引)

给出一个没有重复值的整数序列，判断它是否可能是某棵严格二叉搜索树的后序遍历。后序的顺序为左子树、右子树、根，空序列也视为合法。

#### 输入与输出

输入一行互异的整数，输出 true 或 false。无需显式构造树。

#### 数据范围与约定

最多 48 个互不相同的 32 位有符号整数，允许空序列。左子树中所有键小于根，右子树中所有键大于根。

#### 示例 1

输入

~~~text
1 3 2 6 5
~~~

输出

~~~text
true
~~~

序列 1、3、2、6、5 中最后的 5 是根，前面分成左侧的 1、3、2 与右侧的 6，两个部分都满足搜索树的后序规则。

### 261 二叉树中所有距离为 K 的结点

**第 261 名 · 17 次**　·　[力扣 863](https://leetcode.cn/problems/all-nodes-distance-k-in-binary-tree/)　·　[返回索引](#题目索引)

已知二叉树中一个目标节点与非负整数 k，找出从目标节点沿父子连线走最短路径、距离恰为 k 条边的所有节点。向上与向下都可以走。

#### 输入与输出

第一行是层序二叉树，第二行输入目标值，第三行输入 k。节点值不重复，结果统一按数值升序展示。

#### 数据范围与约定

非空树，层序输入最多 63 个位置，目标值必须存在，距离为 0 至 100。结果排序为展示步骤，算法本身不依赖次序。

#### 示例 1

输入

~~~text
3 5 1 6 2 0 8 null null 7 4
5
2
~~~

输出

~~~text
[1, 4, 7]
~~~

从节点 5 出发，两步能向下经 2 到达 7 和 4，也能向上经 3 再向下到达 1，升序输出 1、4、7。

### 262 最长连续递增序列

**第 262 名 · 17 次**　·　[力扣 674](https://leetcode.cn/problems/longest-continuous-increasing-subsequence/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 最长连续递增序列](https://programmercarl.com/algo/dynamic-programming/0674-longest-continuous-increasing-subsequence.html)

在整数数组中找一段最长的连续严格递增序列，返回这段序列的长度。相邻位置必须满足后一项大于前一项，不能跳过中间元素。

#### 输入与输出

输入一行整数，输出最大连续上升长度。空数组结果为 0。

#### 数据范围与约定

最多 64 个整数，绝对值不超过一百万。相等元素会中断连续递增，单个元素构成长度一的序列。

#### 示例 1

输入

~~~text
1 3 5 4 7
~~~

输出

~~~text
3
~~~

1、3、5 连续递增，到了 4 必须重新开始。4、7 只有两个数，最长长度仍是 3。

### 263 两数之和 II - 输入有序数组

**第 263 名 · 17 次**　·　[力扣 167](https://leetcode.cn/problems/two-sum-ii-input-array-is-sorted/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 两数之和](https://programmercarl.com/algo/hash-table/0001-two-sum.html)

在非递减整数数组中找到两个不同位置，使相应数字之和刚好等于目标值。保证恰好有一对解，返回两个从 1 开始的下标，较小下标在前。

#### 输入与输出

第一行给出有序数组，第二行输入目标和。输出两个一基位置，不能使用同一位置两次。

#### 数据范围与约定

2 到 64 个整数，输入非递减，元素及目标绝对值不超过 10⁹。恰好有一对不同下标满足条件。

#### 示例 1

输入

~~~text
2 7 11 15
9
~~~

输出

~~~text
[1, 2]
~~~

2 和 7 的和为 9，它们在数组中分别是第一个与第二个数字。因此返回 [1, 2]。

### 264 相同的树

**第 264 名 · 17 次**　·　[力扣 100](https://leetcode.cn/problems/same-tree/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 相同的树](https://programmercarl.com/algo/other/0100-same-tree.html)

给定两棵二叉树，判断两者是否具有完全相同的左右结构，并且每对相同位置上的节点都保存相同值。

#### 输入与输出

输入两行层序节点，空位置写 null，空树写 []。输出两树是否完全相同。

#### 数据范围与约定

每棵树最多 63 个层序位置。允许两棵树都为空，左右孩子不可交换，重复值按所在位置比较。

#### 示例 1

输入

~~~text
1 2 3
1 2 3
~~~

输出

~~~text
true
~~~

两棵树的根均为 1，左右孩子也分别为 2 和 3，所有对应子树和空位置都相同。

### 265 反转字符串中的单词 III

**第 265 名 · 17 次**　·　[力扣 557](https://leetcode.cn/problems/reverse-words-in-a-string-iii/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 反转字符串中的单词](https://programmercarl.com/algo/string/0151-reverse-words-in-a-string.html)

对英文句子里的每个单词分别反转字符顺序，同时保留单词之间的先后顺序和原来的空格位置。标点与数字如果在单词内部，也一起反转。

#### 输入与输出

输入一行可打印 ASCII 文本，输出把每个非空格片段反转后的整行。

#### 数据范围与约定

最多 80 个可打印 ASCII 字符。按空格分段，内部连续多个空格按原样保留。

#### 示例 1

输入

~~~text
Let's take LeetCode contest
~~~

输出

~~~text
s'teL ekat edoCteeL tsetnoc
~~~

第一个片段 Let's 反转后为 s'teL，take 变为 ekat。两个单词的位置和中间的空格都不会改变。

### 266 找到字符串中所有字母异位词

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

### 267 二叉树的层次遍历 II

**第 267 名 · 16 次**　·　[力扣 107](https://leetcode.cn/problems/binary-tree-level-order-traversal-ii/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 二叉树的层序遍历 II](https://programmercarl.com/algo/binary-tree/0102-binary-tree-level-order-traversal.html#_107-%E4%BA%8C%E5%8F%89%E6%A0%91%E7%9A%84%E5%B1%82%E6%AC%A1%E9%81%8D%E5%8E%86-ii)

给定一棵二叉树，请从最底层逐层向上返回所有节点的值。每层内部仍保持从左到右的顺序，最末一组才是根节点。

#### 输入与输出

输入树的层序序列，缺失位置用 null。输出由各层节点值组成的嵌套列表。

#### 数据范围与约定

按层序最多输入 63 个位置。空树结果为空列表。层内以左侧节点优先，仅组间顺序颠倒。

#### 示例 1

输入

~~~text
3 9 20 null null 15 7
~~~

输出

~~~text
[[15, 7], [9, 20], [3]]
~~~

树最下层是 15 和 7，中间层是 9 和 20，最上层是 3。层内次序不变，只翻转层之间的顺序。

### 268 逆波兰表达式求值

**第 268 名 · 16 次**　·　[力扣 150](https://leetcode.cn/problems/evaluate-reverse-polish-notation/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 逆波兰表达式求值](https://programmercarl.com/algo/stack-queue/0150-evaluate-reverse-polish-notation.html)

计算一条合法的逆波兰表达式。整数写在操作符之前，每个操作符取最近的两个结果进行加、减、乘或除。整数除法向零截断，最后应只剩一个结果。

#### 输入与输出

一行输入用空格分隔的整数与 + - * / 操作符。输出最终的 32 位整数结果。

#### 数据范围与约定

1 到 63 个词元，输入与每个中间结果均在有符号 32 位范围内，除数非零，负数除法向零截断。

#### 示例 1

输入

~~~text
2 1 + 3 *
~~~

输出

~~~text
9
~~~

2 和 1 先相加得到 3，再读入 3 并相乘，整个表达式等价于 (2+1)×3，结果是 9。

### 269 二叉搜索树的最近公共祖先

**第 269 名 · 16 次**　·　[力扣 235](https://leetcode.cn/problems/lowest-common-ancestor-of-a-binary-search-tree/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 二叉搜索树的最近公共祖先](https://programmercarl.com/algo/binary-tree/0235-lowest-common-ancestor-of-a-binary-search-tree.html)

给定一棵严格二叉搜索树和两个确实存在的不同键值，求两个节点的最近公共祖先。一个节点可以是自己的祖先。输出这个祖先的键值。

#### 输入与输出

第一行输入搜索树层序，第二、三行分别输入两个目标键值。输出最近公共祖先的键。

#### 数据范围与约定

严格搜索树，层序不超过 63 个位置。两个目标键不同且均存在于树中，允许其中一方就是所求祖先。

#### 示例 1

输入

~~~text
6 2 8 0 4 7 9 null null 3 5
2
8
~~~

输出

~~~text
6
~~~

2 在根 6 的左侧，8 在右侧，两条搜索路径从根开始分开，因此最近公共祖先是 6。

### 270 有序数组的平方

**第 270 名 · 16 次**　·　[力扣 977](https://leetcode.cn/problems/squares-of-a-sorted-array/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 有序数组的平方](https://programmercarl.com/algo/array/0977-squares-of-a-sorted-array.html)

给定按非递减顺序排列的整数数组，其中可以同时包含负数、零和正数。请把每个数平方，再按非递减顺序输出全部平方值，重复值照常保留。

#### 输入与输出

输入一行有序整数，输出平方后的非递减数组。

#### 数据范围与约定

非递减数组，长度至多 64。每项绝对值不超过 46340，保证平方能放入 32 位整数。

#### 示例 1

输入

~~~text
-4 -1 0 3 10
~~~

输出

~~~text
[0, 1, 9, 16, 100]
~~~

−4、−1、0、3、10 的平方分别是 16、1、0、9、100，从小到大排列即 0、1、9、16、100。

### 271 组合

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

### 272 缺失数字

**第 272 名 · 16 次**　·　[力扣 268](https://leetcode.cn/problems/missing-number/)　·　[返回索引](#题目索引)

一个长度为 n 的数组由区间 0 至 n 中互不相同的 n 个整数构成，因此恰好缺少其中一个值。请找出没有出现在数组里的那个数字。

#### 输入与输出

输入一行互异整数，输出在 0 到 n 之间缺失的唯一数字，n 为数组长度。

#### 数据范围与约定

长度 0 至 80，所有值互不相同且位于 0 至 n 的闭区间，输入顺序没有要求。

#### 示例 1

输入

~~~text
3 0 1
~~~

输出

~~~text
2
~~~

三个位置中的值分别是 3、0、1。完整范围为 0、1、2、3，只有 2 没有出现。

### 273 路径总和 III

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

### 274 累加数

**第 274 名 · 15 次**　·　[力扣 306](https://leetcode.cn/problems/additive-number/)　·　[返回索引](#题目索引)

判断一个数字串能否切成至少三个非负整数，使从第三个数开始，每个数都等于前两个数之和。单独的零允许出现，多位数不能带前导零。

#### 输入与输出

输入一行十进制数字，输出是否存在完整的累加序列划分。

#### 数据范围与约定

长度 3 至 35，所有字符必须全部使用。首项和第二项可以是零。分支超过 16000 个细节步骤后折叠重复部分，最终答案按完整搜索计算。

#### 示例 1

输入

~~~text
112358
~~~

输出

~~~text
true
~~~

112358 可以依次取出 1、1、2、3、5、8。后面的每个数字都等于紧邻前面两项的和，且刚好用完全部字符。

### 275 俄罗斯套娃信封问题

**第 275 名 · 15 次**　·　[力扣 354](https://leetcode.cn/problems/russian-doll-envelopes/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 最长递增子序列](https://programmercarl.com/algo/dynamic-programming/0300-longest-increasing-subsequence.html)

每个信封有宽和高两个尺寸。只有一个信封的宽、高都严格小于另一个时，才能把它放入后者。信封不能旋转，求最多可以由小到大嵌套多少个。

#### 输入与输出

每个信封输入一对正整数，信封之间以分号隔开。输出最大嵌套层数。

#### 数据范围与约定

最多 40 个信封，每个尺寸为 1 至 1000000。宽度或高度相等都不能互相包含，允许没有信封。

#### 示例 1

输入

~~~text
5 4;6 4;6 7;2 3
~~~

输出

~~~text
3
~~~

2×3 可以放入 5×4，再一起放入 6×7。6×4 虽然够宽，但高度和 5×4 相同，不能多形成一层。

### 276 数字 1 的个数

**第 276 名 · 15 次**　·　[力扣 233](https://leetcode.cn/problems/number-of-digit-one/)　·　[返回索引](#题目索引)

统计从 0 到 n 的每一个十进制整数中，数字 1 合计出现了多少次。若一个数包含多位 1，每一个位置都要分别贡献一次。

#### 输入与输出

输入一行非负整数，输出所有十进制数位上 1 出现的总次数。

#### 数据范围与约定

0 ≤ n ≤ 10⁹，统计十进制数字出现的次数，不能只按含有 1 的整数个数计数。

#### 示例 1

输入

~~~text
13
~~~

输出

~~~text
6
~~~

不超过 13 的整数中，1、10、12、13 各贡献一次，11 自己贡献两次，因此答案是 6。

### 277 验证栈序列

**第 277 名 · 15 次**　·　[力扣 946](https://leetcode.cn/problems/validate-stack-sequences/)　·　[返回索引](#题目索引)

已知压入栈的顺序和希望得到的弹出顺序，元素各不相同。可以在任意两次压栈之间弹出若干项，判断能否在按顺序压完和弹完全部元素后恰好得到指定序列。

#### 输入与输出

输入两行等长且含相同元素的数组，分别为压栈次序和弹出次序。输出是否可以实现。

#### 数据范围与约定

每个序列最多 64 个 32 位整数。元素互异，两个序列必须是同一组数的排列。空序列可以合法完成。

#### 示例 1

输入

~~~text
1 2 3 4 5
4 5 3 2 1
~~~

输出

~~~text
true
~~~

压入 1、2、3、4 后弹出 4，再压入并弹出 5，此后依次弹出 3、2、1，恰好得到目标顺序。

### 278 字典序排数

**第 278 名 · 15 次**　·　[力扣 386](https://leetcode.cn/problems/lexicographical-numbers/)　·　[返回索引](#题目索引)

将从 1 到 n 的所有十进制正整数按字典序列出。比较时把它们视作没有前导零的字符串，共同前缀本身要排在这个前缀的所有延伸之前。

#### 输入与输出

输入一行正整数 n。返回字典序排列的整数列表。

#### 数据范围与约定

n 在 1 至 160 之间，应恰好输出 n 个整数。首位不允许为 0，后面的位可以取 0 至 9。

#### 示例 1

输入

~~~text
13
~~~

输出

~~~text
[1, 10, 11, 12, 13, 2, 3, 4, 5, 6, 7, 8, 9]
~~~

13 的范围内，以 1 开头的 1、10、11、12、13 先输出，接着才是 2 到 9。

### 279 连续的子数组和

**第 279 名 · 15 次**　·　[力扣 523](https://leetcode.cn/problems/continuous-subarray-sum/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 和为 K 的子数组](https://programmercarl.com/hot100/0560.subarray-sum-equals-k.html)

给定非负整数数组和一个正整数 k，判断是否存在一段长度至少为二的连续子数组，使它的元素和是 k 的整数倍。和为零也算 k 的倍数。

#### 输入与输出

第一行给出数组，第二行给出 k。如果存在合法区间则输出 true。

#### 数据范围与约定

最多 64 个非负整数，每项不超过一百万。k 为正的有符号 32 位整数。只含一个元素的区间不符合要求。

#### 示例 1

输入

~~~text
23 2 4 6 7
6
~~~

输出

~~~text
true
~~~

23、2、4、6、7 中的 2 与 4 相邻且和为 6，区间长度为二，满足 k 为 6 的要求。

### 280 腐烂的橘子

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

### 281 有序数组中的单一元素

**第 281 名 · 15 次**　·　[力扣 540](https://leetcode.cn/problems/single-element-in-a-sorted-array/)　·　[返回索引](#题目索引)

非递减数组中恰有一个数只出现一次，其余每个不同值都恰好出现两次。请利用有序性找出这个单独的值，目标是只查看对数数量的位置。

#### 输入与输出

输入一行非递减数组，输出唯一出现一次的数。

#### 数据范围与约定

数组非空且有序，最多 81 项，恰有一个单次值。输入检查不计入解法运行时间。

#### 示例 1

输入

~~~text
1 1 2 3 3 4 4 8 8
~~~

输出

~~~text
2
~~~

1、1 在下标 0 和 1 配成一对，单个 2 出现后，3、3 等所有后续数字对的起点都变成奇数下标。

### 282 除自身以外数组的乘积

**第 282 名 · 15 次**　·　[力扣 238](https://leetcode.cn/problems/product-of-array-except-self/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 除了自身以外数组的乘积](https://programmercarl.com/hot100/0238.product-of-array-except-self.html)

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

### 283 设计哈希映射

**第 283 名 · 15 次**　·　[力扣 706](https://leetcode.cn/problems/design-hashmap/)　·　[返回索引](#题目索引)

[代码随想录 · 专题 · 哈希冲突与拉链法](https://programmercarl.com/algo/hash-table/hash-table-basics.html#%E6%8B%89%E9%93%BE%E6%B3%95)

自行设计整数键到整数值的映射，不使用内置哈希表。写入已经存在的键要覆盖旧值，按键查询时不存在就返回 −1，删除不存在的键不产生影响。

#### 输入与输出

操作写成三列，分号分隔。1 键 值 表示写入，0 键 0 查询，2 键 0 删除。依次输出所有查询结果。

#### 数据范围与约定

最多 48 次操作，键和值都在 0 至 1000000。输出只包含查询结果。操作表为空时可输入 []。

#### 示例 1

输入

~~~text
1 1 10;1 18 20;0 1 0;1 1 30;0 1 0;2 1 0;0 1 0;0 18 0
~~~

输出

~~~text
[10, 30, -1, 20]
~~~

写入 1→10 和 18→20 后查询键 1 得 10，改写为 30 后再次查询得到 30。删除键 1 不会影响同桶的键 18。

### 284 计数质数

**第 284 名 · 15 次**　·　[力扣 204](https://leetcode.cn/problems/count-primes/)　·　[返回索引](#题目索引)

给定非负整数 n，统计严格小于 n 的质数有多少个。质数是大于一、除了 1 与自身外没有其他正因子的整数。不能把上界本身计入。

#### 输入与输出

输入一行非负整数 n，输出区间 [0,n) 中的质数总数。

#### 数据范围与约定

本课 n 范围为 0 至 256，以便观察完整筛表。区间右端不含 n，最小质数是 2。

#### 示例 1

输入

~~~text
10
~~~

输出

~~~text
4
~~~

小于 10 的质数有 2、3、5、7，共 4 个。0 与 1 不是质数，4、6、8、9 都有其他因子。

### 285 罗马数字转整数

**第 285 名 · 15 次**　·　[力扣 13](https://leetcode.cn/problems/roman-to-integer/)　·　[返回索引](#题目索引)

将规范罗马数字还原为整数。I、V、X、L、C、D、M 分别代表 1、5、10、50、100、500、1000。较小符号位于较大符号左侧的合法组合按差值计算。

#### 输入与输出

输入一行大写罗马数字，输出对应的十进制整数。

#### 数据范围与约定

输入使用 1 至 3999 的规范罗马数字写法。IV、IX、XL、XC、CD 和 CM 是允许的减法组合。

#### 示例 1

输入

~~~text
MCMXCIV
~~~

输出

~~~text
1994
~~~

MCMXCIV 中 M 为 1000，CM 为 900，XC 为 90，IV 为 4，总和正好为 1994。

### 286 分割回文串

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

### 287 从上到下打印二叉树 III

**第 287 名 · 15 次**　·　[力扣 LCR 151](https://leetcode.cn/problems/cong-shang-dao-xia-da-yin-er-cha-shu-iii-lcof/)　·　[返回索引](#题目索引)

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

### 288 链表的中间结点

**第 288 名 · 15 次**　·　[力扣 876](https://leetcode.cn/problems/middle-of-the-linked-list/)　·　[返回索引](#题目索引)

给定一条非空单链表，请返回中间节点。节点数为偶数时有两个中央位置，应当返回更靠后的那一个。为了检查返回位置，输出从该节点开始的整段后缀。

#### 输入与输出

输入一行链表节点值，输出中间节点及其全部后继组成的列表。

#### 数据范围与约定

链表长度为 1 至 100，节点值可以相同，返回的是原链表中的节点引用，不能只返回数值。

#### 示例 1

输入

~~~text
1 2 3 4 5
~~~

输出

~~~text
[3, 4, 5]
~~~

五个节点的中间位置是第 3 个，节点值为 3，因此从它出发读到链尾得到 3、4、5。

### 289 砖墙

**第 289 名 · 15 次**　·　[力扣 554](https://leetcode.cn/problems/brick-wall/)　·　[返回索引](#题目索引)

一堵砖墙的各行总宽相等，每行由若干正宽度的砖从左到右组成。画一条不沿墙外侧的竖线，经过砖缝不算穿砖。求最少需要穿过多少块砖。

#### 输入与输出

每行以空格分隔各砖宽度，行与行之间用分号。允许每行砖数不同。输出最少穿过的砖数。

#### 数据范围与约定

墙高为 1 至 12，每行 1 至 12 块砖，每块宽度为 1 至 1000000 的整数。竖线不能与墙的左右外侧重合。

#### 示例 1

输入

~~~text
1 2 2 1;3 1 2;1 3 2;2 4;3 1 2;1 3 1 1
~~~

输出

~~~text
2
~~~

墙宽为 6。在距离左边 4 的位置有四行恰好是砖缝，余下两行各穿过一块砖，因此最少是 2。

### 290 排序数组

**第 290 名 · 14 次**　·　[力扣 912](https://leetcode.cn/problems/sort-an-array/)　·　[返回索引](#题目索引)

给定整数数组，请将其中的全部元素按非递减顺序排列。不能遗漏、合并或重复任何元素。比较不同算法如何完成同一排序任务，以及它们的时间和额外空间开销。

#### 输入与输出

一行整数数组，输出从小到大的排列。支持重复值、负数和空数组。

#### 数据范围与约定

本题统一演示最多 80 个有符号 32 位整数，允许空数组与重复数。比较排序中优先选择有最坏时间保证且原地操作的堆排序。

#### 示例 1

输入

~~~text
5 2 3 1
~~~

输出

~~~text
[1, 2, 3, 5]
~~~

先建最大堆，每轮将堆顶最大项送到未排序区末尾。最终 5、2、3、1 变成 1、2、3、5。

### 291 和可被 K 整除的子数组

**第 291 名 · 14 次**　·　[力扣 974](https://leetcode.cn/problems/subarray-sums-divisible-by-k/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 和为 K 的子数组](https://programmercarl.com/hot100/0560.subarray-sum-equals-k.html)

统计数组里有多少个非空连续子数组，其元素和可以被正整数 k 整除。每对不同的起止下标都分别计数，负数和零同样参与求和。

#### 输入与输出

第一行输入整数数组，第二行输入正整数 k。输出所有可整除的连续区间数量。

#### 数据范围与约定

最多 64 个元素，绝对值不超过一百万，1 ≤ k ≤ 1000000。和为零的非空区间也应计数。

#### 示例 1

输入

~~~text
4 5 0 -2 -3 1
5
~~~

输出

~~~text
7
~~~

4、5、0、−2、−3、1 的前缀余数包含四次 4 和两次 0。相同余数组合得到 6+1 共 7 个区间。

### 292 字符串压缩

**第 292 名 · 14 次**　·　[力扣 面试题 01.06](https://leetcode.cn/problems/compress-string-lcci/)　·　[返回索引](#题目索引)

将字符串中每段连续相同的英文字母改写为字母和重复次数，出现一次也要写 1。如果拼接后的压缩串没有严格短于原串，则直接返回原串。

#### 输入与输出

输入一行大小写英文字母，空串写 ""。输出符合长度规则的压缩结果。

#### 数据范围与约定

长度 0 至 100，只含大小写英文字母，大小写不同视为不同字符。长度相等时必须返回原串。

#### 示例 1

输入

~~~text
aabcccccaaa
~~~

输出

~~~text
a2b1c5a3
~~~

aabcccccaaa 的相邻段依次是 aa、b、ccccc、aaa，变成 a2b1c5a3 后更短，所以返回压缩串。

### 293 无重叠区间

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

### 294 至多包含 K 个不同字符的最长子串

**第 294 名 · 14 次**　·　[力扣 340](https://leetcode.cn/problems/longest-substring-with-at-most-k-distinct-characters/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 无重复字符的最长子串](https://programmercarl.com/hot100/0003.longest-substring-without-repeating-characters.html)

给定一段文本和非负整数 k，请找出其中包含的不同字符数不超过 k 的最长连续子串。相同字符可以多次出现，求最大长度而非不同字符数量。

#### 输入与输出

第一行输入文本，第二行输入 k。空串写 ""，输出最长窗口的长度。

#### 数据范围与约定

文本长度最多 48 个 UTF-16 代码单元，可输入中文。三个语言均按 UTF-16 单元计数，k 在 0 至 100。

#### 示例 1

输入

~~~text
eceba
2
~~~

输出

~~~text
3
~~~

eceba 在 k=2 时可选择 ece，里面只有 e 和 c 两种字母。任何长度四的片段都含三种以上的字符。

### 295 验证回文字符串 Ⅱ

**第 295 名 · 14 次**　·　[力扣 680](https://leetcode.cn/problems/valid-palindrome-ii/)　·　[返回索引](#题目索引)

给定小写字母串，最多允许从任意位置删除一个字符。判断剩余字符串是否有可能成为回文。原字符串已经是回文时可以不删除。

#### 输入与输出

输入一行字符串，空串写 ""。如果删除零个或一个字符后能回文，输出 true。

#### 数据范围与约定

输入至多 60 个小写英文字母，只能删除一个或不删，不能修改字母，也不能交换位置。

#### 示例 1

输入

~~~text
abca
~~~

输出

~~~text
true
~~~

abca 首尾相同，中间的 b 与 c 不同。删掉 b 可得到 aca，删掉 c 也能得到 aba，所以答案为真。

### 296 有序链表转换二叉搜索树

**第 296 名 · 14 次**　·　[力扣 109](https://leetcode.cn/problems/convert-sorted-list-to-binary-search-tree/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 将有序数组转换为二叉搜索树](https://programmercarl.com/algo/binary-tree/0108-convert-sorted-array-to-binary-search-tree.html)

给定按严格递增顺序排列的单链表，构造一棵高度平衡的二叉搜索树。树的中序遍历要和原链表逐项一致，每个节点的左右子树高度差都不超过一。

#### 输入与输出

输入一行有序链表，输出树的层序序列，空位用 null 表示。偶数长度统一选择靠右的中点作根。

#### 数据范围与约定

最多 100 个严格递增的整数，允许空链。两种算法都不拆断原链表，返回节点是新构造的树节点。

#### 示例 1

输入

~~~text
-10 -3 0 5 9
~~~

输出

~~~text
[0, -3, 9, -10, null, 5]
~~~

−10、−3、0、5、9 的中点为 0，左右各有两个节点。两边继续取靠右中点，得到 −3 和 9 两个子树根。

### 297 合并二叉树

**第 297 名 · 14 次**　·　[力扣 617](https://leetcode.cn/problems/merge-two-binary-trees/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 合并二叉树](https://programmercarl.com/algo/binary-tree/0617-merge-two-binary-trees.html)

给定两棵二叉树，将它们的根对齐并合并。如果一个位置同时有两个节点，新值为两者之和。若只有一棵树在此处有节点，则保留那棵树对应的完整分支。

#### 输入与输出

分两行输入两棵树的层序序列，缺失位置用 null。输出合并后的层序节点值。

#### 数据范围与约定

两棵树分别最多 63 个层序位置，节点绝对值不超过一百万。结果复用第一棵树与第二棵树的独有分支。

#### 示例 1

输入

~~~text
1 3 2 5
2 1 3 null 4 null 7
~~~

输出

~~~text
[3, 4, 5, 5, 4, null, 7]
~~~

两根 1 和 2 相加得到 3，左侧 3 与 1 相加为 4，右侧 2 与 3 相加为 5。只有一侧存在的 5、4 和 7 保持原值。

### 298 反转链表

**第 298 名 · 14 次**　·　[力扣 LCR 141](https://leetcode.cn/problems/fan-zhuan-lian-biao-lcof/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 反转链表](https://programmercarl.com/algo/linked-list/0206-reverse-linked-list.html)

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

### 299 汉诺塔问题

**第 299 名 · 14 次**　·　[力扣 面试题 08.06](https://leetcode.cn/problems/hanota-lcci/)　·　[返回索引](#题目索引)

三根柱分别为 A、B、C，开始时所有圆盘在 A 柱，直径从底到顶严格递减。每次只能把一根柱最上面的一个圆盘移到另一根柱，不能把大盘放在小盘上。请以最少步数把所有圆盘移到 C。

#### 输入与输出

输入一行 A 柱从底到顶的盘号，数值越大盘越大，B 与 C 为空。输出完成后 C 柱从底到顶的盘号，逐步查看三柱变化。

#### 数据范围与约定

0 至 7 个圆盘。盘号为 0 至 100 的不同整数，从底到顶严格递减。每次只移动最上面一个盘，不能让大盘压在小盘上。

#### 示例 1

输入

~~~text
2 1 0
~~~

输出

~~~text
[2, 1, 0]
~~~

三个盘先把上面两个经 C 挪到 B，再把最大盘从 A 放到 C，最后把 B 上两个小盘经 A 挪到 C，共 7 次。

### 300 搜索旋转数组

**第 300 名 · 14 次**　·　[力扣 面试题 10.03](https://leetcode.cn/problems/search-rotate-array-lcci/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 搜索旋转排序数组](https://programmercarl.com/hot100/0033.search-in-rotated-sorted-array.html)

一个非递减数组经过循环旋转得到当前数组，其中可能有重复数字。请查找指定值在当前数组中最靠前的下标，若目标未出现则返回 −1。

#### 输入与输出

第一行输入旋转后的数组，第二行给出 target。下标从 0 开始，输出满足条件的最小下标。

#### 数据范围与约定

最多 80 个数，绝对值不超过一百万，目标为任意 32 位整数。允许空数组、重复值以及旋转零位，必须返回当前排列的最左命中位置。

#### 示例 1

输入

~~~text
5 5 1 2 3 3 3 4
3
~~~

输出

~~~text
4
~~~

目标 3 连续出现在下标 4、5、6。下标 4 虽然已经命中，仍需确认下标 0 到 3 没有更早的 3。左侧只有 5、5、1、2，所以返回 4。

## CodeTop 第 301 至 500 名

### 301 山脉数组中查找目标值

**第 301 名 · 14 次**　·　[力扣 1095](https://leetcode.cn/problems/find-in-mountain-array/)　·　[返回索引](#题目索引)

山脉数组先严格上升至唯一峰顶，再严格下降。给定目标值，找出目标值第一次出现的位置。如果两侧都出现目标，必须返回左侧位置；不存在时返回 −1。

#### 输入与输出

第一行是山脉数组，第二行是目标值。下标从 0 开始。用数组下标读取模拟 MountainArray.get。

#### 数据范围与约定

3 至 64 个非负整数，元素和目标都不超过十亿，峰顶不能位于端点。交互式题目的读取由本地数组模拟。

#### 示例 1

输入

~~~text
1 2 3 4 5 3 1
3
~~~

输出

~~~text
2
~~~

数值 3 在上坡的下标 2 和下坡的下标 5 都出现，返回更小的下标 2。

### 302 复杂链表的复制

**第 302 名 · 14 次**　·　[力扣 LCR 154](https://leetcode.cn/problems/fu-za-lian-biao-de-fu-zhi-lcof/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 随机链表的复制](https://programmercarl.com/hot100/0138.copy-list-with-random-pointer.html)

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

### 303 划分为k个相等的子集

**第 303 名 · 13 次**　·　[力扣 698](https://leetcode.cn/problems/partition-to-k-equal-sum-subsets/)　·　[返回索引](#题目索引)

将给定的正整数数组拆成恰好 k 个非空子集，每项只能使用一次，每个子集的和必须相同。判断是否存在这样的分法，重复的数对应不同的下标。

#### 输入与输出

第一行输入数组，第二行输入子集数 k。可以分组时输出 true。

#### 数据范围与约定

1 至 9 个正整数，每个数不超过一万，1 ≤ k ≤ 数组长度。区分索引，不允许有空组。

#### 示例 1

输入

~~~text
4 3 2 3 5 2 1
4
~~~

输出

~~~text
true
~~~

数组总和 20，分成四组后每组要有 5。可以取 [5]、[4,1]、[3,2] 和另一组 [3,2]。

### 304 两数相除

**第 304 名 · 13 次**　·　[力扣 29](https://leetcode.cn/problems/divide-two-integers/)　·　[返回索引](#题目索引)

给出两个有符号整数作为被除数和非零除数。不能使用乘法、除法或取余运算，求向零截断后的整数商。如果结果超过有符号 32 位范围，则截到相应边界。

#### 输入与输出

被除数、除数分两行输入，输出向零取整后的商。

#### 数据范围与约定

两项均为 32 位有符号整数，除数不为零。允许用 64 位整数接住最小负数的绝对值。

#### 示例 1

输入

~~~text
10
3
~~~

输出

~~~text
3
~~~

10 中能放进三个 3，余下的 1 不足一次。只保留商的整数部分得到 3。

### 305 三个数的最大乘积

**第 305 名 · 13 次**　·　[力扣 628](https://leetcode.cn/problems/maximum-product-of-three-numbers/)　·　[返回索引](#题目索引)

给定至少三个整数，请在不同位置上选三个数相乘，求可能的最大乘积。数值允许重复，也可能都是负数，不能假设最大的三个数一定给出最优答案。

#### 输入与输出

输入一行整数，输出任意三个位置的最大乘积。

#### 数据范围与约定

数组长度为 3 至 64，元素在 −1000 至 1000 之间。三个下标必须互异，允许选择数值相同的元素。

#### 示例 1

输入

~~~text
-10 -10 5 2
~~~

输出

~~~text
500
~~~

两个负数 −10 和 −10 相乘得到 100，配合最大值 5 可得 500，比只选择最大的三个数更好。

### 306 文本左右对齐

**第 306 名 · 13 次**　·　[力扣 68](https://leetcode.cn/problems/text-justification/)　·　[返回索引](#题目索引)

把单词按原顺序排到多行中，每行宽度恰为指定长度并容纳尽可能多的单词。普通行两端对齐，额外空格尽量均分，余数优先给靠左的间隔。最后一行或只有一个词的行左对齐。

#### 输入与输出

第一行输入空格分隔的英文单词，第二行是行宽。输出字符串列表，每项保留行末用来补足宽度的空格。

#### 数据范围与约定

1 至 20 个无空白的可打印 ASCII 单词，行宽为 1 至 36，每个词都能放进一行。所有空格按一个字符计。

#### 示例 1

输入

~~~text
a bb ccc d
8
~~~

输出

~~~text
[a bb ccc, d       ]
~~~

宽度 8 时 a、bb 和 ccc 的六个字母加两个间隔恰好用满一行。最后的 d 单独占行，在右边补七个空格。

### 307 分数到小数

**第 307 名 · 13 次**　·　[力扣 166](https://leetcode.cn/problems/fraction-to-recurring-decimal/)　·　[返回索引](#题目索引)

把一个整数分数写成精确的十进制字符串。有限小数不添加多余的零；如果小数部分无限循环，用圆括号只括住从第一次循环开始的最短重复段。

#### 输入与输出

分子和非零分母各占一行。输出带符号的十进制结果，整数不写小数点。

#### 数据范围与约定

分子可为任意 32 位有符号整数，分母绝对值为 1 至 500。按长除法生成精确小数，不使用浮点近似。

#### 示例 1

输入

~~~text
1
6
~~~

输出

~~~text
0.1(6)
~~~

1 除以 6，第一位商为 1，余数为 4。下一位商为 6，余数仍为 4，所以只把 6 括起来。

### 308 行星碰撞

**第 308 名 · 13 次**　·　[力扣 735](https://leetcode.cn/problems/asteroid-collision/)　·　[返回索引](#题目索引)

一排小行星按位置从左往右排列，正数向右运动，负数向左运动，速度大小相同，绝对值表示大小。相撞时较小的一颗消失，一样大则一起消失。求最后留下的序列。

#### 输入与输出

输入一行非零整数，输出最终小行星，保持原来的相对次序。

#### 数据范围与约定

至多 56 个非零整数，每项绝对值不超过 10000。同向以及背向运动的行星不会相撞。

#### 示例 1

输入

~~~text
5 10 -5
~~~

输出

~~~text
[5, 10]
~~~

前两颗向右，最后一颗向左。−5 先撞上 10，因为更小而消失，5 和 10 不会互撞。

### 309 最大间距

**第 309 名 · 13 次**　·　[力扣 164](https://leetcode.cn/problems/maximum-gap/)　·　[返回索引](#题目索引)

给出一组非负整数。若按非递减顺序排列，求相邻两项之差的最大值，元素少于两个时返回零。尝试用线性时间完成，允许使用额外的桶。

#### 输入与输出

输入一行非负整数，输出排序后的最大相邻差。

#### 数据范围与约定

可输入 0 至 64 个整数，取值为 0 至 10⁹，允许重复。相邻是指排好序以后的相邻位置。

#### 示例 1

输入

~~~text
3 6 9 1
~~~

输出

~~~text
3
~~~

排序后为 [1,3,6,9]，相邻差分别是 2、3 和 3，最大值为 3。

### 310 第k个排列

**第 310 名 · 13 次**　·　[力扣 60](https://leetcode.cn/problems/permutation-sequence/)　·　[返回索引](#题目索引)

把数字 1 至 n 每个恰用一次，所有排列按字典序从小到大编号，编号从 1 开始。给定合法的 k，请直接返回第 k 个排列拼接成的字符串。

#### 输入与输出

第一行是 n，第二行是 k。输出 n 个相邻的数字，不加空格。

#### 数据范围与约定

1 ≤ n ≤ 9，1 ≤ k ≤ n!。数字只有一位，输出无需分隔。字典序按第一个不同位置的数字决定。

#### 示例 1

输入

~~~text
3
3
~~~

输出

~~~text
213
~~~

三个元素的排列按首位分成三组，每组有两个。第 3 个是第二组的第一项，得到 213。

### 311 戳气球

**第 311 名 · 13 次**　·　[力扣 312](https://leetcode.cn/problems/burst-balloons/)　·　[返回索引](#题目索引)

每个气球有一个非负数字。戳破一个气球可获得它与左右最近仍在场气球的数字乘积，缺失的邻居按 1 算。戳破后两侧相邻，求戳完所有气球的最多金币。

#### 输入与输出

输入一行气球数字，输出可获得的最大金币总数。

#### 数据范围与约定

0 至 13 个气球，数字范围为 0 至 100。左右边界视为两个不可戳破的数值为 1 的气球。

#### 示例 1

输入

~~~text
3 1 5 8
~~~

输出

~~~text
167
~~~

对 3、1、5、8 依次戳掉数值 1、5、3、8，收益为 15、120、24 和 8，共 167。

### 312 递增的三元子序列

**第 312 名 · 13 次**　·　[力扣 334](https://leetcode.cn/problems/increasing-triplet-subsequence/)　·　[返回索引](#题目索引)

给定整数数组，判断能否找到三个严格递增的下标 i、j、k，使相应的三个数也严格递增。它们可以不相邻，相等的值不能作为上升的一步。

#### 输入与输出

输入一行数组，存在这样的三元子序列时输出 true。

#### 数据范围与约定

至多 64 个 32 位整数。只要求下标递增，三项之间允许夹有其他数字。

#### 示例 1

输入

~~~text
2 1 5 0 4 6
~~~

输出

~~~text
true
~~~

在 2、1、5、0、4、6 中，可以取下标 1、4、5，对应数值 1、4、6。

### 313 千位分隔数

**第 313 名 · 13 次**　·　[力扣 1556](https://leetcode.cn/problems/thousand-separator/)　·　[返回索引](#题目索引)

把一个非负整数写成便于阅读的十进制文本。从最右边数起，每满三位就在前面加一个英文句点，最左端不能多出句点或多余的零。

#### 输入与输出

输入非负整数，输出用英文句点分组后的字符串。

#### 数据范围与约定

输入范围 0 至 2147483647。输出只使用十进制数字和英文半角句点，不添加空格。

#### 示例 1

输入

~~~text
1234567
~~~

输出

~~~text
1.234.567
~~~

1234567 从右往左依次分出 567、234、1 三段，按原顺序用句点连接为 1.234.567。

### 314 阶乘后的零

**第 314 名 · 13 次**　·　[力扣 172](https://leetcode.cn/problems/factorial-trailing-zeroes/)　·　[返回索引](#题目索引)

给定非负整数 n，求 n 的阶乘在十进制表示下末尾连续零的个数。数字中间的零不计入答案，避免直接计算很大的阶乘。

#### 输入与输出

输入一个非负整数，输出十进制阶乘的末尾零数。

#### 数据范围与约定

0 ≤ n ≤ 10⁹。约定 0 的阶乘为 1，没有末尾零。只输出零的数量。

#### 示例 1

输入

~~~text
25
~~~

输出

~~~text
6
~~~

25 以内有五个 5 的倍数，其中 25 还多贡献一个因子 5。因此 25 的阶乘结尾共有六个零。

### 315 打开转盘锁

**第 315 名 · 13 次**　·　[力扣 752](https://leetcode.cn/problems/open-the-lock/)　·　[返回索引](#题目索引)

四个拨轮初始都为 0。一次可以让任一位向前或向后转一格，9 和 0 相邻。给定不能进入的密码集合和目标密码，求最少旋转次数；无路可达时返回 −1。

#### 输入与输出

第一行输入空格分隔的禁用密码，没有则填 []。第二行写目标密码。每个密码恰好有四位数字。

#### 数据范围与约定

密码均为 0000 至 9999，最多 48 个禁用密码，禁用起点和终点都算不可达。回放会标出同一搜索深度内折叠的重复扩展。

#### 示例 1

输入

~~~text
8888
0009
~~~

输出

~~~text
1
~~~

目标 0009 从 0000 的末位向后拨一格就能到达。禁用的 8888 不影响这一步。

### 316 省份数量（原朋友圈）

**第 316 名 · 13 次**　·　[力扣 547](https://leetcode.cn/problems/number-of-provinces/)　·　[返回索引](#题目索引)

有若干城市，它们之间的直接连接用一个对称矩阵给出。直接或间接连通的城市属于同一个省份，彼此不可达的城市属于不同省份。求省份个数。

#### 输入与输出

一行输入方阵，列用空格、行用分号隔开。1 表示直接相连，0 表示没有直接连接。输出连通分量数。

#### 数据范围与约定

1 至 12 阶的对称方阵，取值只有 0 和 1，对角线全部为 1。每个孤立的城市也自成一个省份。

#### 示例 1

输入

~~~text
1 1 0;1 1 0;0 0 1
~~~

输出

~~~text
2
~~~

城市 0 与 1 相连，城市 2 只能到达自身。前两个合并成一个省份，第三个独立，共两个。

### 317 找出字符串中第一个匹配项的下标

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

### 318 栈的压入、弹出序列

**第 318 名 · 13 次**　·　[力扣 LCR 148](https://leetcode.cn/problems/zhan-de-ya-ru-dan-chu-xu-lie-lcof/)　·　[返回索引](#题目索引)

已知压入栈的顺序和希望得到的弹出顺序，元素各不相同。可以在任意两次压栈之间弹出若干项，判断能否在按顺序压完和弹完全部元素后恰好得到指定序列。

#### 输入与输出

输入两行等长且含相同元素的数组，分别为压栈次序和弹出次序。输出是否可以实现。

#### 数据范围与约定

每个序列最多 64 个 32 位整数。元素互异，两个序列必须是同一组数的排列。空序列可以合法完成。

#### 示例 1

输入

~~~text
1 2 3 4 5
4 5 3 2 1
~~~

输出

~~~text
true
~~~

压入 1、2、3、4 后弹出 4，再压入并弹出 5，此后依次弹出 3、2、1，恰好得到目标顺序。

### 319 重建二叉树

**第 319 名 · 13 次**　·　[力扣 LCR 124](https://leetcode.cn/problems/zhong-jian-er-cha-shu-lcof/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 从前序与中序遍历序列构造二叉树](https://programmercarl.com/hot100/0105.construct-binary-tree-from-preorder-and-inorder-traversal.html)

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

### 320 第一个只出现一次的字符

**第 320 名 · 12 次**　·　[力扣 LCR 169](https://leetcode.cn/problems/di-yi-ge-zhi-chu-xian-yi-ci-de-zi-fu-lcof/)　·　[返回索引](#题目索引)

给定一段只含小写英文字母的字符串。按原文出现顺序寻找第一个恰好出现一次的字符。若没有这样的字符，需要返回一个空格。

#### 输入与输出

输入一行字符串，空串写 ""。输出该字符，若返回空格则显示 [空格]。

#### 数据范围与约定

输入最长 64 位，仅允许小写字母。空串和所有字符都重复的情况均返回一个空格。

#### 示例 1

输入

~~~text
abaccdeff
~~~

输出

~~~text
b
~~~

abaccdeff 中 a、c 和 f 都重复，b、d 和 e 仅出现一次，其中 b 位于最前。

### 321 用最少数量的箭引爆气球

**第 321 名 · 12 次**　·　[力扣 452](https://leetcode.cn/problems/minimum-number-of-arrows-to-burst-balloons/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 用最少数量的箭引爆气球](https://programmercarl.com/algo/greedy/0452-minimum-number-of-arrows-to-burst-balloons.html)

每个气球覆盖数轴上的一个闭区间。一支箭沿固定的横坐标射出，会击破所有覆盖这个坐标的气球。求击破全部气球所需的最少箭数。

#### 输入与输出

每个气球输入两个整数端点，多组用分号分开。没有气球用 []。输出最小箭数。

#### 数据范围与约定

至多 48 个闭区间。每个端点都是 32 位有符号整数，左端点严格小于右端点。从端点射入也能击破气球。

#### 示例 1

输入

~~~text
10 16;2 8;1 6;7 12
~~~

输出

~~~text
2
~~~

在 6 处能同时击破 [1,6] 和 [2,8]，在 11 处击破另外两组。首尾区间不相交，至少需要两支箭。

### 322 LRU缓存

**第 322 名 · 12 次**　·　[力扣 面试题 16.25](https://leetcode.cn/problems/lru-cache-lcci/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · LRU 缓存](https://programmercarl.com/hot100/0146.lru-cache.html)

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

### 323 单词接龙

**第 323 名 · 12 次**　·　[力扣 127](https://leetcode.cn/problems/word-ladder/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 单词接龙](https://programmercarl.com/algo/other/0127-word-ladder.html)

给定起点词、终点词和等长单词表。每次恰好修改一个字母，修改后的词必须在表中。寻找从起点到终点的最短序列长度，长度包含首尾两词，不可达时为零。

#### 输入与输出

起点、终点各一行。第三行以空格分隔词表，空表填 []。输出最短接龙中单词数量。

#### 数据范围与约定

起点和终点不同，所有词长相同，为 1 至 6 个小写字母。词表最多 18 项，终点也必须在表中才有解。

#### 示例 1

输入

~~~text
hit
cog
hot dot dog lot log cog
~~~

输出

~~~text
5
~~~

hit 可以变为 hot、dot、dog、cog，连同起点共五个词。词表中没有更短的连接方式。

### 324 最短无序连续子数组

**第 324 名 · 12 次**　·　[力扣 581](https://leetcode.cn/problems/shortest-unsorted-continuous-subarray/)　·　[返回索引](#题目索引)

选出数组中尽可能短的一段连续区间，只对这一段升序排序，就能使整个数组非递减。返回这段区间的长度，若输入本来有序则返回零。

#### 输入与输出

输入一行整数，输出需要排序的最短区间长度。

#### 数据范围与约定

0 至 64 个 32 位整数。允许相等的相邻元素，空数组和单个元素均视为已排序。

#### 示例 1

输入

~~~text
2 6 4 8 10 9 15
~~~

输出

~~~text
5
~~~

[2,6,4,8,10,9,15] 中把 6 至 9 的五个位置排序后，整个数组有序，最左的 2 和最右的 15 无需移动。

### 325 恢复二叉搜索树

**第 325 名 · 12 次**　·　[力扣 99](https://leetcode.cn/problems/recover-binary-search-tree/)　·　[返回索引](#题目索引)

一棵严格二叉搜索树中有两个不同节点的值被误交换，结构没有变化。请找出这两个节点并原地换回，使中序遍历恢复严格递增，所有左右指针都回到原来的连接。

#### 输入与输出

输入二叉树的层序序列，空位置写 null。输出修复后的层序序列，省略末尾空节点。

#### 数据范围与约定

输入层序至多 63 个位置，至少有两个非空节点。值为互不相同的 32 位整数，并且恰有两个值被交换。

#### 示例 1

输入

~~~text
1 3 null null 2
~~~

输出

~~~text
[3, 1, null, null, 2]
~~~

中序读到 3、2、1，出现两次下降。第一次下降的前一项 3 与最后一次下降的后一项 1 互换即可。

### 326 只出现一次的数字 II

**第 326 名 · 12 次**　·　[力扣 137](https://leetcode.cn/problems/single-number-ii/)　·　[返回索引](#题目索引)

一个整数数组中有且只有一个数字出现一次，其他数字都恰好出现三次。找出只出现一次的数字。需要正确处理零、负数以及有符号整数边界。

#### 输入与输出

输入一行整数，输出唯一没有重复的值。

#### 数据范围与约定

输入 1 至 64 个 32 位有符号整数，除了唯一值之外的每个数都必须正好出现三次。

#### 示例 1

输入

~~~text
2 2 3 2
~~~

输出

~~~text
3
~~~

2 在数组中出现三次，每一位对三取余都抵消，保留下来的只有 3。

### 327 数组中的最长山脉

**第 327 名 · 12 次**　·　[力扣 845](https://leetcode.cn/problems/longest-mountain-in-array/)　·　[返回索引](#题目索引)

数组中一个连续片段若先严格递增再严格递减，且上坡和下坡各至少含一条边，就称它为山脉。请找出最长山脉的元素个数，没有则返回零。

#### 输入与输出

输入一行整数，输出最长山脉的长度。相同高度不能算作上坡或下坡。

#### 数据范围与约定

0 至 64 个非负整数，每项不超过一百万。山脉由连续元素组成，峰顶不能位于片段两端。

#### 示例 1

输入

~~~text
2 1 4 7 3 2 5
~~~

输出

~~~text
5
~~~

2、1、4、7、3、2、5 的中间片段 1、4、7、3、2 先升后降，长度是 5。

### 328 基本计算器 III

**第 328 名 · 12 次**　·　[力扣 772](https://leetcode.cn/problems/basic-calculator-iii/)　·　[返回索引](#题目索引)

计算一个由非负整数、括号和加减乘除组成的合法表达式。括号优先，乘除优先于加减，同级从左向右计算，整数除法向零截断。不能调用现成的表达式求值函数。

#### 输入与输出

输入一行表达式，允许在词元间加入空格。输出计算结果。减号作为二元操作符，负数可写成 (0-x)。

#### 数据范围与约定

最多 64 个字符，数字字符总数不超过 9，以保证各项运算在整数范围内。仅支持二元运算，除数的值不能为零。

#### 示例 1

输入

~~~text
2*(5+5*2)/3+(6/2+8)
~~~

输出

~~~text
21
~~~

先计算两组括号得到 15 和 11，再算 2×15÷3 得到 10，最后加 11 得 21。

### 329 矩形重叠

**第 329 名 · 12 次**　·　[力扣 836](https://leetcode.cn/problems/rectangle-overlap/)　·　[返回索引](#题目索引)

两个矩形的边均与坐标轴平行，各自通过左下角和右上角确定。判断它们的相交部分是否具有严格为正的面积。仅在角上相遇或共用一条边都不算重叠。

#### 输入与输出

每个矩形占一行，顺序是左边、下边、右边、上边的坐标。输出 true 或 false。

#### 数据范围与约定

坐标均为绝对值不超过十亿的整数，左右和上下端点均严格递增。矩形本身的面积大于零。

#### 示例 1

输入

~~~text
0 0 2 2
1 1 3 3
~~~

输出

~~~text
true
~~~

两个矩形在横纵方向的公共区间都是 1 至 2，因此重叠面积为一。

### 330 预测赢家

**第 330 名 · 12 次**　·　[力扣 486](https://leetcode.cn/problems/predict-the-winner/)　·　[返回索引](#题目索引)

两人轮流从数组最左或最右端取走一个数并计入自己的分数。所有数取完后，若先手得分不低于后手则先手获胜。双方都做最有利的选择，判断先手能否获胜。

#### 输入与输出

输入一行非负整数。若先手至少能打平则输出 true。

#### 数据范围与约定

数组有 1 至 20 项，每项是 0 至一千万之间的整数。每轮只能从一端取一个数，平分时先手获胜。

#### 示例 1

输入

~~~text
1 5 2
~~~

输出

~~~text
false
~~~

先手取 1 或 2，后手都能拿到 5，先手总分最多为 3，小于 5，因此不能获胜。

### 331 找到 K 个最接近的元素

**第 331 名 · 12 次**　·　[力扣 658](https://leetcode.cn/problems/find-k-closest-elements/)　·　[返回索引](#题目索引)

从非递减数组中选出恰好 k 个与目标值距离最小的元素。绝对距离相等时优先取数值更小者。保留重复项，最终按非递减顺序返回所选元素。

#### 输入与输出

第一行输入有序数组，第二行输入 k，第三行是目标值 x。输出 k 个最近的元素。

#### 数据范围与约定

数组包含 1 至 80 项，按非递减顺序排列。元素与 x 的绝对值不超过一百万。1 ≤ k ≤ n。

#### 示例 1

输入

~~~text
1 2 3 4 5
4
3
~~~

输出

~~~text
[1, 2, 3, 4]
~~~

以 3 为中心，先选 3，再选 2 和 4。最后 1 与 5 等距离，优先取 1，排序后为 [1,2,3,4]。

### 332 快乐数

**第 332 名 · 12 次**　·　[力扣 202](https://leetcode.cn/problems/happy-number/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 快乐数](https://programmercarl.com/algo/hash-table/0202-happy-number.html)

从一个正整数开始，反复把它替换为各十进制数字的平方和。如果最终能够变成 1，称它为快乐数；若陷入不含 1 的循环，则不是。

#### 输入与输出

输入一个正整数，若为快乐数则输出 true。

#### 数据范围与约定

1 至 2147483647 的正整数。按十进制拆分，数字 0 的平方对总和没有贡献。

#### 示例 1

输入

~~~text
19
~~~

输出

~~~text
true
~~~

19 依次变成 82、68、100 和 1，因此是快乐数。

### 333 计算右侧小于当前元素的个数

**第 333 名 · 12 次**　·　[力扣 315](https://leetcode.cn/problems/count-of-smaller-numbers-after-self/)　·　[返回索引](#题目索引)

对于数组中的每个位置，统计从它的右边直到数组末尾有多少项严格小于该位置的数。按原数组的下标顺序返回全部计数结果，相等的元素不算更小。

#### 输入与输出

输入一行整数，输出每个位置对应的右侧较小项数。

#### 数据范围与约定

至多 48 个整数，每项的绝对值不超过一百万，重复的更小值按位置分别记入。

#### 示例 1

输入

~~~text
5 2 6 1
~~~

输出

~~~text
[2, 1, 1, 0]
~~~

5 的右侧有 2 和 1 两个更小值，2 与 6 的右边都只有 1 更小，末项后面没有数。

### 334 让字符串成为回文串的最少插入次数

**第 334 名 · 12 次**　·　[力扣 1312](https://leetcode.cn/problems/minimum-insertion-steps-to-make-a-string-palindrome/)　·　[返回索引](#题目索引)

只允许在字符串的任意位置插入一个字符，每次插入代价为一。求把原字符串变成回文串的最少操作次数，原有字符的相对顺序不能改变。

#### 输入与输出

输入一行小写字母，若为空则写 ""。输出最少插入字符数。

#### 数据范围与约定

0 至 32 个小写字母。原串已是回文时返回零，不能删除或替换现存字符。

#### 示例 1

输入

~~~text
mbadm
~~~

输出

~~~text
2
~~~

mbadm 的外侧 m 可以相互对应，把中间的 bad 补成 badab 需要两次，最终得到 mbadabm。

### 335 接雨水 II

**第 335 名 · 12 次**　·　[力扣 407](https://leetcode.cn/problems/trapping-rain-water-ii/)　·　[返回索引](#题目索引)

给定一个矩形高度图，每个格子的底面积为一。雨水可以向上下左右流动，从外边界流走。求下雨后整张图最多能留下多少单位的水。

#### 输入与输出

一行输入矩形，空格分列，分号分行。输出所有位置蓄水量之和。

#### 数据范围与约定

矩形长宽均为 1 至 7，非负高度至多为 20000。水从四个方向流动，不能沿对角直接流走。

#### 示例 1

输入

~~~text
1 4 3 1 3 2;3 2 1 3 2 4;2 3 3 2 3 1
~~~

输出

~~~text
4
~~~

中间一行内侧的低洼格分别可以存下 1、2 和 1 单位的水，合计 4。

### 336 字符串相减

**第 336 名 · 12 次 · 补充题21**　·　[力扣练习 415](https://leetcode.cn/problems/add-strings/)　·　[返回索引](#题目索引)

补充题21。力扣链接用于相关练习，输入和任务可能与本题不同。

两个非负整数按十进制文本给出，求第一个减去第二个的准确结果。不能把整个文本转换成整数或调用大整数类。允许结果为负，结果不得有多余前导零。

#### 输入与输出

两行各输入一串数字，允许前导零。输出差值文本，负数以减号开头，零只输出一个 0。

#### 数据范围与约定

每串包含 1 至 96 个十进制数字。输入只含非负整数，输出要正确处理负差、相等和连续借位。

#### 示例 1

输入

~~~text
1000
1
~~~

输出

~~~text
999
~~~

1000 减 1 时个位需要向左连续借位，三个低位依次得到 9，最高位变成零后去掉，得到 999。

### 337 字符串的排列

**第 337 名 · 12 次**　·　[力扣 LCR 157](https://leetcode.cn/problems/zi-fu-chuan-de-pai-lie-lcof/)　·　[返回索引](#题目索引)

给定一个可能包含重复字符的字符串，将全部字符重新排列，返回所有不同的排列。每种排列必须恰好用完原串中的字符，不能因为相同字符来自不同位置而重复输出。

#### 输入与输出

输入一行小写英文字母。输出去重的排列列表，本课统一按字典序展示。

#### 数据范围与约定

1 至 6 个小写字母。输入有重复字符时，输出列表只能保留一份完全相同的排列。

#### 示例 1

输入

~~~text
aab
~~~

输出

~~~text
[aab, aba, baa]
~~~

aab 有两个相同的 a。只需选择 b 出现在开头、中间或末尾，因此只有 aab、aba 和 baa 三种。

### 338 把数字翻译成字符串

**第 338 名 · 12 次**　·　[力扣 LCR 165](https://leetcode.cn/problems/ba-shu-zi-fan-yi-cheng-zi-fu-chuan-lcof/)　·　[返回索引](#题目索引)

整数的十进制表示可以按一位或两位切分。数字 0 至 25 分别对应字母 a 至 z，两位数不允许以 0 开头。求同一个整数能产生多少种不同的字母串。

#### 输入与输出

输入一行非负整数，输出合法翻译方案的数量。

#### 数据范围与约定

输入 0 至 2147483647。单独的零是合法字符，不允许将 06 当作两位编码。

#### 示例 1

输入

~~~text
12258
~~~

输出

~~~text
5
~~~

12258 可切分为 1/2/2/5/8、12/2/5/8、1/22/5/8、1/2/25/8、12/25/8，共五种。

### 339 八皇后

**第 339 名 · 12 次**　·　[力扣 面试题 08.12](https://leetcode.cn/problems/eight-queens-lcci/)　·　[返回索引](#题目索引)

在 n × n 的棋盘上放置 n 个皇后，任意两个不能同排、同列或共用一条斜线。输出所有合法布局，每行以 Q 表示皇后、以点号表示空格。经典八皇后取 n 为 8。

#### 输入与输出

输入一个整数 n。输出所有不冲突的棋盘，每个棋盘从上到下列出各行。

#### 数据范围与约定

输入一行整数 n，可取 1 至 8，按放置列号从小到大搜索。镜像方案分别计数。

#### 示例 1

输入

~~~text
4
~~~

输出

~~~text
[[.Q.., ...Q, Q..., ..Q.], [..Q., Q..., ...Q, .Q..]]
~~~

棋盘宽 4 时首行的皇后只能在第二列或第三列，分别得到一种合法布局，二者互为镜像。

### 340 Excel表列序号

**第 340 名 · 12 次**　·　[力扣 171](https://leetcode.cn/problems/excel-sheet-column-number/)　·　[返回索引](#题目索引)

电子表格以英文字母表示列。A 对应 1，Z 对应 26，AA 对应 27，后续依此递增。给出非空列名，请计算对应的十进制列序号。

#### 输入与输出

输入一行大写英文字母，输出从一开始的列序号。

#### 数据范围与约定

1 至 7 个大写字母，列名从 A 到 FXSHRXW，对应列号不超过 2147483647。

#### 示例 1

输入

~~~text
AB
~~~

输出

~~~text
28
~~~

AB 对应一组 26 再加字母 B 的 2，答案是 28。

### 341 旋转矩阵

**第 341 名 · 11 次**　·　[力扣 面试题 01.07](https://leetcode.cn/problems/rotate-matrix-lcci/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 旋转图像](https://programmercarl.com/hot100/0048.rotate-image.html)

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

### 342 填充每个节点的下一个右侧节点指针 II

**第 342 名 · 11 次**　·　[力扣 117](https://leetcode.cn/problems/populating-next-right-pointers-in-each-node-ii/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 填充每个节点的下一个右侧节点指针 II](https://programmercarl.com/algo/binary-tree/0102-binary-tree-level-order-traversal.html#_117-%E5%A1%AB%E5%85%85%E6%AF%8F%E4%B8%AA%E8%8A%82%E7%82%B9%E7%9A%84%E4%B8%8B%E4%B8%80%E4%B8%AA%E5%8F%B3%E4%BE%A7%E8%8A%82%E7%82%B9%E6%8C%87%E9%92%88ii)

给普通二叉树的每个节点补上 next 指针，指向它所在层中紧挨着的右侧节点。每层最右端的节点指向空。初始时所有 next 都为空，不能假定每个父节点都有两个孩子。

#### 输入与输出

层序输入一棵二叉树，缺位写 null。按层输出各个节点的值，用 # 表示本层结束。程序同时校验 next 指向的节点身份。

#### 数据范围与约定

至多输入 63 个层序位置。节点值可以重复，空树写 []。只填充 next，保留原左右孩子和节点值。

#### 示例 1

输入

~~~text
1 2 3 4 5 null 7
~~~

输出

~~~text
[1, #, 2, 3, #, 4, 5, 7, #]
~~~

第二层的 2 和 3 用 next 相连。在下一层，5 的右边虽然有空位，仍应跨过空位连向 7。

### 343 设计跳表

**第 343 名 · 11 次**　·　[力扣 1206](https://leetcode.cn/problems/design-skiplist/)　·　[返回索引](#题目索引)

设计一张允许重复整数的跳表，支持插入、判断是否存在、删除一个相同值。每次删除只移除一份，其他同值节点仍可访问。本课把插入时掷硬币得到的高度写在操作后，便于重新播放相同的索引层。

#### 输入与输出

一行输入操作。add x h 以高度 h 插入 x，search x 查询，erase x 删除一份。按顺序输出所有查询和删除的布尔结果，空操作写 []。

#### 数据范围与约定

最多 32 次操作。键为有符号 32 位整数，节点高度为 1 至 6。随机模式用独立抛硬币的方式逐层提升，任意给定高度不会改变搜索与删除的语义。

#### 示例 1

输入

~~~text
add 3 2 add 1 1 search 2 search 3 erase 3 erase 3
~~~

输出

~~~text
[false, true, true, false]
~~~

先插入 3 和 1，查询 2 失败，查询 3 成功。成功删除 3 后，第二次删除同一值将失败。

### 344 克隆图

**第 344 名 · 11 次**　·　[力扣 133](https://leetcode.cn/problems/clone-graph/)　·　[返回索引](#题目索引)

给定无向连通图的一个起始节点，构造它的深拷贝。新图要保留各节点的值、邻接关系和邻居顺序，不能共享原图中的节点。原图存在环时也只能为每个节点分配一个副本。

#### 输入与输出

第一行给出节点数 n，编号 1 至 n。第二行是分号分隔的无向边列表，无边写 []。从节点 1 复制，按编号依次输出各副本的邻居编号。

#### 数据范围与约定

0 至 12 个节点，非空图要求连通。不能出现自环或重复边。空图的起点为空，返回空副本。

#### 示例 1

输入

~~~text
4
1 2;1 4;2 3;3 4
~~~

输出

~~~text
[[2, 4], [1, 3], [2, 4], [1, 3]]
~~~

四条边构成一个环，节点 1 与 2 和 4 相邻。沿两个方向到达的节点 3 必须是同一个副本。

### 345 区间列表的交集

**第 345 名 · 11 次**　·　[力扣 986](https://leetcode.cn/problems/interval-list-intersections/)　·　[返回索引](#题目索引)

有两个已按左端点递增排列的闭区间列表，同一个列表内的区间互不相交。求两组区间所覆盖范围的全部交集片段，按位置从小到大输出，端点重合也要保留。

#### 输入与输出

每组占一行，区间的左右端点用空格分开，不同区间用分号分隔。空组写 []。

#### 数据范围与约定

每组最多 20 个闭区间。端点均为 32 位整数，同组中上一段的右端严格小于下一段的左端。

#### 示例 1

输入

~~~text
0 2;5 10
1 5;8 12
~~~

输出

~~~text
[[1, 2], [5, 5], [8, 10]]
~~~

[0,2] 与 [1,5] 的公共部分为 [1,2]。第二个区间 [5,10] 还会在 5 处相遇，并与 [8,12] 相交得到 [8,10]。

### 346 和为s的连续正数序列

**第 346 名 · 11 次**　·　[力扣 LCR 180](https://leetcode.cn/problems/he-wei-sde-lian-xu-zheng-shu-xu-lie-lcof/)　·　[返回索引](#题目索引)

寻找和为给定正整数的全部连续正整数序列。每个序列至少要包含两项，内部严格按相邻差为一的顺序递增。按照各序列的首项从小到大输出。

#### 输入与输出

输入目标和 target，输出由所有符合要求的整数序列组成的列表。

#### 数据范围与约定

目标和从 1 到 1200。每项均为正整数，不允许零、负数或单个数字组成序列。

#### 示例 1

输入

~~~text
9
~~~

输出

~~~text
[[2, 3, 4], [4, 5]]
~~~

目标 9 既可以写成 2+3+4，也可以写成 4+5。单独的 9 只有一项，不能算作答案。

### 347 按奇偶排序数组

**第 347 名 · 11 次**　·　[力扣 905](https://leetcode.cn/problems/sort-array-by-parity/)　·　[返回索引](#题目索引)

把整数数组按奇偶性分成前后两部分。所有偶数都要出现在奇数之前，数组中每个原有元素必须保留，组内顺序不作要求。

#### 输入与输出

输入一行非负整数，输出满足条件的排列。不同方法的组内次序可以不同。

#### 数据范围与约定

0 至 64 个非负整数，每项至多一百万。零是偶数，相同的数都要保留原来的出现次数。

#### 示例 1

输入

~~~text
3 1 2 4
~~~

输出

~~~text
[4, 2, 1, 3]
~~~

在 [3,1,2,4] 中，2 和 4 都要放在 3 和 1 前面，两组内部可以按不同顺序排列。

### 348 有效的数独

**第 348 名 · 11 次**　·　[力扣 36](https://leetcode.cn/problems/valid-sudoku/)　·　[返回索引](#题目索引)

判断一个部分填好的九宫格数独盘面是否有效。在每行、每列及每个 3×3 子宫内，已有的数字 1 到 9 都不能重复。只需要检查当前数字，不要求证明它有完整解。

#### 输入与输出

输入 9 个空格分隔的九字符行，每个位置写数字 1 至 9 或点号。若没有违反规则则输出 true。

#### 数据范围与约定

固定 9 行 9 列。点号是尚未填入的格子，可以重复。检查规则与判断可解性是两个不同任务。

#### 示例 1

输入

~~~text
83..7.... 6..195... .98....6. 8...6...3 4..8.3..1 7...2...6 .6....28. ...419..5 ....8..79
~~~

输出

~~~text
false
~~~

第 1 行和第 4 行的第 1 格都填了 8，同一列中已有数字重复，因此当前盘面无效。第 2 个示例将左上角换为 5，便可通过检查。

### 349 杨辉三角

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

### 350 矩阵置零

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

### 351 132模式

**第 351 名 · 11 次**　·　[力扣 456](https://leetcode.cn/problems/132-pattern/)　·　[返回索引](#题目索引)

给定一列整数，判断是否存在下标依次递增的三项，使第一项小于第三项且第三项小于第二项。对应数值的相对大小依次为最小、最大、中间，这就是 132 模式。

#### 输入与输出

输入一行整数，存在符合严格大小关系的三项则输出 true。

#### 数据范围与约定

可输入 0 至 48 个 32 位整数。三个位置互不相同，允许数组本身有重复值。

#### 示例 1

输入

~~~text
3 1 4 2
~~~

输出

~~~text
true
~~~

在 [3,1,4,2] 中，按下标顺序取 1、4、2 满足 1 小于 2 且 2 小于 4。

### 352 子数组的最小值之和

**第 352 名 · 11 次**　·　[力扣 907](https://leetcode.cn/problems/sum-of-subarray-minimums/)　·　[返回索引](#题目索引)

把数组所有非空连续子数组分别取最小值，然后求这些最小值的总和。由于答案可能很大，返回对 1000000007 取余的结果，重复元素按出现位置分别参与。

#### 输入与输出

输入一行正整数，输出最小值之和的余数。

#### 数据范围与约定

1 至 56 个正整数，元素不超过十亿。中间乘积以宽整数计算，最终对 10⁹+7 取余。

#### 示例 1

输入

~~~text
3 1 2 4
~~~

输出

~~~text
17
~~~

[3,1,2,4] 中长度一的子数组贡献 10，长度二贡献 4，长度三贡献 2，整段贡献 1，合计 17。

### 353 直线上最多的点数

**第 353 名 · 11 次**　·　[力扣 149](https://leetcode.cn/problems/max-points-on-a-line/)　·　[返回索引](#题目索引)

二维平面内有一组互不相同的整数坐标点。可以任意选择一条直线，求最多有多少个给定点同时落在这条直线上。要正确处理水平线、竖线和负斜率。

#### 输入与输出

每个点输入 x 和 y 两个整数，点与点之间用分号分隔。输出最大共线点数。

#### 数据范围与约定

1 至 18 个互不重复的点，每个坐标绝对值不超过 10000。直线可以沿任意方向，不要求经过原点。

#### 示例 1

输入

~~~text
1 1;2 2;3 3
~~~

输出

~~~text
3
~~~

(1,1)、(2,2)、(3,3) 均满足 y=x，因此最多有三个点共线。

### 354 N叉树的层序遍历

**第 354 名 · 11 次**　·　[力扣 429](https://leetcode.cn/problems/n-ary-tree-level-order-traversal/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · N叉树的层序遍历](https://programmercarl.com/algo/binary-tree/0102-binary-tree-level-order-traversal.html#_429-n%E5%8F%89%E6%A0%91%E7%9A%84%E5%B1%82%E5%BA%8F%E9%81%8D%E5%8E%86)

一棵有根树的节点可以有任意多个按先后顺序排列的孩子。请按从上到下、同一层从左到右的顺序访问所有节点，将同层的值放到同一个列表中返回。

#### 输入与输出

输入一行多叉树层序文本，使用 null 分隔孩子组。输出每层节点值组成的二维列表。

#### 数据范围与约定

层序文本至多 48 项。根节点后按父节点的层序依次列出各组孩子，每组以 null 开头。连续两个 null 表示前一组没有孩子，末尾的空组可省略，空树写 []。

#### 示例 1

输入

~~~text
1 null 3 2 4 null 5 6
~~~

输出

~~~text
[[1], [3, 2, 4], [5, 6]]
~~~

根 1 有三个孩子 3、2、4，下一组 5 和 6 都属于节点 3。三层的结果分别为 [1]、[3,2,4] 和 [5,6]。

### 355 根据前序和后序遍历构造二叉树

**第 355 名 · 10 次**　·　[力扣 889](https://leetcode.cn/problems/construct-binary-tree-from-preorder-and-postorder-traversal/)　·　[返回索引](#题目索引)

已知一棵节点值互不相同的二叉树的前序遍历和后序遍历。请构造一棵同时符合这两组序列的二叉树。结果可能不唯一，本课把唯一的孩子固定放在左边。

#### 输入与输出

第一行输入前序遍历，第二行输入后序遍历。按层输出重建的节点，内部空缺写 null。

#### 数据范围与约定

两行长度相同，至多 30 个互异节点，值的绝对值不超过一百万。空树两行均写 []。两种遍历必须来自同一棵树。

#### 示例 1

输入

~~~text
1 2 4 5 3 6 7
4 5 2 6 7 3 1
~~~

输出

~~~text
[1, 2, 3, 4, 5, 6, 7]
~~~

前序最先读到根 1，再读到 2。后序中 2 结束前有 4 和 5，因此左子树包含三个节点，另一侧同理由 3、6、7 组成。

### 356 串联所有单词的子串

**第 356 名 · 10 次**　·　[力扣 30](https://leetcode.cn/problems/substring-with-concatenation-of-all-words/)　·　[返回索引](#题目索引)

给定一段文字和一组等长的非空单词，寻找能把所有单词各用一次、不留空隙地拼接成的子串。单词可以任意排列，重复单词要使用相同次数。返回所有合法起始下标。

#### 输入与输出

第一行输入小写文本，第二行是用空格分隔的单词表。输出下标按升序排列，允许重叠。

#### 数据范围与约定

文本长度至多 58，空串写 ""。给出 1 至 8 个单词，每个长 1 至 8，所有单词等长，均只含小写字母。

#### 示例 1

输入

~~~text
barfoothefoobarman
foo bar
~~~

输出

~~~text
[0, 9]
~~~

barfoothefoobarman 的开头是 bar 加 foo，下标 9 则是 foo 加 bar，因此返回 [0,9]。

### 357 单词拆分 II

**第 357 名 · 10 次**　·　[力扣 140](https://leetcode.cn/problems/word-break-ii/)　·　[返回索引](#题目索引)

给出一个非空字符串和一组非空单词。可以在原串的若干字符之间插入空格，使分割出的每个单词都在词典中，同一单词可以重复使用。返回所有不同的完整句子。

#### 输入与输出

首行输入原串，第二行是词典，用空格分隔。按首个不同切分位置从早到晚输出句子，无解返回 []。

#### 数据范围与约定

文本长度从 1 至 10，词典有 1 至 14 个单词，每词长 1 至 12，只含小写字母。词典中的重复单词不能增加答案。

#### 示例 1

输入

~~~text
catsanddog
cat cats and sand dog
~~~

输出

~~~text
[cat sand dog, cats and dog]
~~~

catsanddog 可以先切 cat，再切 sand、dog，也可以先切 cats，再切 and、dog，两个句子都列出。

### 358 元素和为目标值的子矩阵数量

**第 358 名 · 10 次**　·　[力扣 1074](https://leetcode.cn/problems/number-of-submatrices-that-sum-to-target/)　·　[返回索引](#题目索引)

给定一个整数矩阵和目标值，统计所有元素之和恰好等于目标值的非空矩形子矩阵。子矩阵必须由连续行和连续列围成，位置不同的区域单独计数。

#### 输入与输出

第一行输入矩阵，列用空格、行用分号分隔。第二行输入目标值，输出区域个数。

#### 数据范围与约定

矩阵长宽均为 1 至 7。元素绝对值不超过 1000，目标绝对值不超过十万，可以为负数和零。

#### 示例 1

输入

~~~text
0 1 0;1 1 1;0 1 0
0
~~~

输出

~~~text
4
~~~

十字形矩阵有四个角上的零。其余单格以及任何更大的矩形都包含正数，因此恰好四块区域的和为零。

### 359 重构字符串

**第 359 名 · 10 次**　·　[力扣 767](https://leetcode.cn/problems/reorganize-string/)　·　[返回索引](#题目索引)

重新排列一串小写字母，使任意两个相邻字符都不同。所有字符都要用完，次数保持不变。若不存在这样的排列，返回空串；否则输出其中任意一种。

#### 输入与输出

一行输入非空小写字母串，输出重排后的字符串，无解用 "" 表示。

#### 数据范围与约定

字符串含 1 至 50 个小写字母。不同解法可能给出不同顺序，只要相邻不同且字符总量不变即可。

#### 示例 1

输入

~~~text
aab
~~~

输出

~~~text
aba
~~~

aab 的两个 a 必须隔开。先把它们放在下标 0 和 2，再把 b 补入中间，得到 aba。

### 360 n个骰子的点数

**第 360 名 · 10 次**　·　[力扣 LCR 185](https://leetcode.cn/problems/nge-tou-zi-de-dian-shu-lcof/)　·　[返回索引](#题目索引)

同时掷出 n 枚互相独立的公平六面骰子，记录所有朝上点数的总和。请从最小可能和 n 到最大可能和 6n 依次给出每个总和对应的概率。

#### 输入与输出

输入骰子数 n，输出按总和升序排列的概率数组，显示时保留小数点后八位。

#### 数据范围与约定

骰子数为 1 至 11。结果必须恰有 5n+1 项。计算过程中保留完整精度，仅在显示时四舍五入。

#### 示例 1

输入

~~~text
1
~~~

输出

~~~text
[0.16666667, 0.16666667, 0.16666667, 0.16666667, 0.16666667, 0.16666667]
~~~

一枚骰子共有 6 个等可能结果，点数和从 1 到 6 各有一种，所以每一项都是 1/6。

### 361 会议室

**第 361 名 · 10 次**　·　[力扣 252](https://leetcode.cn/problems/meeting-rooms/)　·　[返回索引](#题目索引)

给定若干场会议的开始和结束时间，判断一个人能否完整参加所有会议。每场会议包含开始时刻，不包含结束时刻。允许一场结束后立刻进入下一场。

#### 输入与输出

一行中每场会议写一对整数，用分号分隔各场。无会议写 []。返回 true 或 false。

#### 数据范围与约定

最多 42 场会议。时间为有符号 32 位整数，结束时刻严格晚于开始时刻。输入顺序任意。

#### 示例 1

输入

~~~text
0 30;5 10;15 20
~~~

输出

~~~text
false
~~~

第一场从 0 开到 30，第二场在 5 就开始了，因此无法完整参加全部会议。

### 362 爱吃香蕉的珂珂

**第 362 名 · 10 次**　·　[力扣 875](https://leetcode.cn/problems/koko-eating-bananas/)　·　[返回索引](#题目索引)

珂珂要在 h 小时内吃完若干堆香蕉。她选定一个正整数速度，每小时只吃一堆中的至多这么多根。若这堆提前吃完，剩余时间不能转吃其他堆。求足够快的最小速度。

#### 输入与输出

第一行输入各堆根数，第二行输入小时数 h，输出恰能按时完成的最小整数速度。

#### 数据范围与约定

1 至 32 堆，每堆 1 至十亿根。h 至少等于堆数，至多十亿。多堆用时相加时需要防止整数溢出。

#### 示例 1

输入

~~~text
3 6 7 11
8
~~~

输出

~~~text
4
~~~

速度 4 时四堆分别用 1、2、2、3 小时，合计 8 小时。速度 3 要用 10 小时，因此最小速度是 4。

### 363 插入区间

**第 363 名 · 10 次**　·　[力扣 57](https://leetcode.cn/problems/insert-interval/)　·　[返回索引](#题目索引)

一组按起点升序排列、互不相交的闭区间中需插入一个新区间。所有相交的部分都要合并，返回仍然有序且没有重叠的区间列表。仅在端点相接也算相交。

#### 输入与输出

首行每个闭区间写成两个整数，区间之间用分号，空列表写 []。第二行输入新区间的两个端点。

#### 数据范围与约定

至多 40 个按起点升序且彼此不相交的闭区间。每段有两个 32 位整数端点，允许长度为零的单点区间。

#### 示例 1

输入

~~~text
1 3;6 9
2 5
~~~

输出

~~~text
[[1, 5], [6, 9]]
~~~

[2,5] 与 [1,3] 重叠，合起来成为 [1,5]。它与后面的 [6,9] 已无交点，故保留两段。

### 364 判断子序列

**第 364 名 · 10 次**　·　[力扣 392](https://leetcode.cn/problems/is-subsequence/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 判断子序列](https://programmercarl.com/algo/dynamic-programming/0392-is-subsequence.html)

给定两个小写字符串，可以从第二个串中删除任意多个字符，但不能改变其余字符的相对顺序。判断能否通过这样的删除得到第一个串，允许一个字符都不删除。

#### 输入与输出

两行分别输入需要匹配的模式串、供选择的文本串。空行请写 ""，输出 true 或 false。

#### 数据范围与约定

两串分别由至多 48 个小写字母组成，允许重复和空串。匹配位置必须严格递增，但无需连续。

#### 示例 1

输入

~~~text
abc
ahbgdc
~~~

输出

~~~text
true
~~~

在 ahbgdc 中依次保留下标 0、2、5 的 a、b、c 即可得到 abc，所以返回 true。

### 365 最长回文串

**第 365 名 · 10 次**　·　[力扣 409](https://leetcode.cn/problems/longest-palindrome/)　·　[返回索引](#题目索引)

从给出的英文字母串中任意选择若干字符并重新排列，构造左右读法相同的字符串。每个字符最多用到原来出现的次数，大小写不同。求最长能构成的回文串长度。

#### 输入与输出

输入一行大小写字母，输出最长可构成的回文长度，空串写 ""。

#### 数据范围与约定

输入长度最多 64，仅包含大小写英文字母。只求长度，原串中字符之间的先后顺序不会限制排列。

#### 示例 1

输入

~~~text
abccccdd
~~~

输出

~~~text
7
~~~

abccccdd 可取四个 c、两个 d 组成三对，再取 a 放在中间，构成长度 7 的回文串。

### 366 根据字符出现频率排序

**第 366 名 · 10 次**　·　[力扣 451](https://leetcode.cn/problems/sort-characters-by-frequency/)　·　[返回索引](#题目索引)

将给定字符串中的字符按出现次数从多到少重新排列，同一字符的所有副本必须挨在一起。频次相同时可自由选择次序，本课固定把字符编码较小的一组放在前面。

#### 输入与输出

输入一行英文字母或数字，返回重排后的字符串。空串用 "" 表示。

#### 数据范围与约定

长度至多 60，允许大小写英文字母及十进制数字。同频按编码升序，数字在大写字母之前，大写又在小写之前。

#### 示例 1

输入

~~~text
tree
~~~

输出

~~~text
eert
~~~

tree 中 e 出现两次，应排在最前。r 与 t 各出现一次，按约定 r 在前，输出 eert。

### 367 1～n整数中1出现的次数

**第 367 名 · 10 次**　·　[力扣 LCR 162](https://leetcode.cn/problems/1nzheng-shu-zhong-1chu-xian-de-ci-shu-lcof/)　·　[返回索引](#题目索引)

统计从 0 到 n 的每一个十进制整数中，数字 1 合计出现了多少次。若一个数包含多位 1，每一个位置都要分别贡献一次。

#### 输入与输出

输入一行非负整数，输出所有十进制数位上 1 出现的总次数。

#### 数据范围与约定

0 ≤ n ≤ 10⁹，统计十进制数字出现的次数，不能只按含有 1 的整数个数计数。

#### 示例 1

输入

~~~text
13
~~~

输出

~~~text
6
~~~

不超过 13 的整数中，1、10、12、13 各贡献一次，11 自己贡献两次，因此答案是 6。

### 368 矩形面积

**第 368 名 · 10 次**　·　[力扣 223](https://leetcode.cn/problems/rectangle-area/)　·　[返回索引](#题目索引)

给定两个边与坐标轴平行的矩形，求它们合在一起覆盖的总面积。每个矩形由左下角和右上角给出，两者重叠的部分只计入一次。

#### 输入与输出

每个矩形输入一行，顺序为左、下、右、上四个整数坐标。输出总面积。

#### 数据范围与约定

每个坐标都是绝对值不超过十亿的整数，左端严格小于右端，下端严格小于上端。用 64 位整数计算面积。

#### 示例 1

输入

~~~text
-3 0 3 4
0 -1 9 2
~~~

输出

~~~text
45
~~~

两块矩形面积分别为 24 和 27，相交宽为 3、高为 2。总面积为 24 加 27 减 6，得到 45。

### 369 二进制求和

**第 369 名 · 10 次**　·　[力扣 67](https://leetcode.cn/problems/add-binary/)　·　[返回索引](#题目索引)

两个非负整数分别用二进制字符串表示。计算它们的和并用二进制字符串返回。输入和结果均不保留无意义的前导零，零单独表示为字符 0。

#### 输入与输出

两行各输入一个二进制数，不带 0b 前缀。输出它们相加后的二进制串。

#### 数据范围与约定

每行有 1 至 64 个二进制位，除单独一个 0 外首位必须为 1。结果可能需要第 65 位，不能直接转成带符号整数再相加。

#### 示例 1

输入

~~~text
11
1
~~~

输出

~~~text
100
~~~

11 表示三，1 表示一。最右两位连续发生进位，得到二进制 100，也就是十进制四。

### 370 矩阵中的路径

**第 370 名 · 10 次**　·　[力扣 LCR 129](https://leetcode.cn/problems/ju-zhen-zhong-de-lu-jing-lcof/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 单词搜索](https://programmercarl.com/hot100/0079.word-search.html)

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

### 371 剪绳子

**第 371 名 · 10 次**　·　[力扣 LCR 131](https://leetcode.cn/problems/jian-sheng-zi-lcof/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 整数拆分](https://programmercarl.com/algo/dynamic-programming/0343-integer-break.html)

一根长为 n 的绳子需要剪成至少两段，每段长度均为正整数。要求所有段长的乘积尽可能大，输出这个最大乘积。

#### 输入与输出

输入一个整数 n，输出最大可能乘积。

#### 数据范围与约定

2 ≤ n ≤ 58，最终乘积可以放入 32 位有符号整数。不能直接保留 n 而完全不拆分。

#### 示例 1

输入

~~~text
10
~~~

输出

~~~text
36
~~~

10 拆成 3、3、4 可得乘积 36。若拆成 3、3、3、1，最后的 1 没有增益，乘积反而只有 27。

### 372 数字转换为十六进制数

**第 372 名 · 10 次**　·　[力扣 405](https://leetcode.cn/problems/convert-a-number-to-hexadecimal/)　·　[返回索引](#题目索引)

把有符号 32 位整数写成小写十六进制字符串。负数按照 32 位补码解释，非负数省略所有多余的前导零。不能调用现成的进制格式化函数。

#### 输入与输出

输入一行有符号十进制整数，输出小写的十六进制表示，不带任何前缀。

#### 数据范围与约定

范围为 −2147483648 至 2147483647。结果使用数字和 a 至 f，零只写一位 0。

#### 示例 1

输入

~~~text
26
~~~

输出

~~~text
1a
~~~

26 的二进制低四位是 1010，写作 a。再高一组是 0001，得到 1a。

### 373 计算数组的小和

**第 373 名 · 10 次 · 补充题8**　·　[力扣练习 315](https://leetcode.cn/problems/count-of-smaller-numbers-after-self/)　·　[返回索引](#题目索引)

补充题8。力扣链接用于相关练习，输入和任务可能与本题不同。

对数组中的每一个位置，求其左侧所有严格小于该位置数值的元素之和。把每个位置得到的和再相加，称为这个数组的小和。相同的值彼此不贡献，求整个数组的小和。

#### 输入与输出

一行输入用空格分隔的整数，空数组写 []，输出一个整数。

#### 数据范围与约定

数组最多 36 项，每项绝对值不超过二十亿。采用严格小于的定义，允许负贡献。总和用 64 位有符号数保存。

#### 示例 1

输入

~~~text
1 3 4 2 5
~~~

输出

~~~text
16
~~~

1、3、4、2、5 这五个位置分别收到 0、1、4、1、10 的贡献，合计 16。

### 374 二叉搜索树的最小绝对差

**第 374 名 · 9 次**　·　[力扣 530](https://leetcode.cn/problems/minimum-absolute-difference-in-bst/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 二叉搜索树的最小绝对差](https://programmercarl.com/algo/binary-tree/0530-minimum-absolute-difference-in-bst.html)

给定一棵至少有两个节点的二叉搜索树。任选两个不同的节点，计算它们的值之差的绝对值。请从全部可能的节点对中找到最小的绝对差并返回。

#### 输入与输出

一行输入层序节点值，空孩子写 null，末尾空缺可以省略。输出最小差。

#### 数据范围与约定

至少两个节点，输入为合法二叉搜索树，各值在 32 位有符号整数范围内，中序遍历严格递增。结果用 64 位整数。

#### 示例 1

输入

~~~text
4 2 6 1 3
~~~

输出

~~~text
1
~~~

中序遍历得到 1、2、3、4、6，相邻差分别为 1、1、1、2，最小为 1。

### 375 原子的数量

**第 375 名 · 9 次**　·　[力扣 726](https://leetcode.cn/problems/number-of-atoms/)　·　[返回索引](#题目索引)

化学式由元素符号、下标数字和可嵌套的圆括号构成。元素首字母大写，后面可跟小写字母。下标表示元素或整个括号组重复的次数，省略时为一。按元素名字典序写出各元素总数，总数为一时不写数字。

#### 输入与输出

一行输入化学式，不使用空格。输出按元素名排序的统计串。

#### 数据范围与约定

化学式长 1 至 48，不含空括号，最多嵌套五层。显式倍数为 2 至 99，无前导零。按元素名区分大小写，计数使用 64 位整数。

#### 示例 1

输入

~~~text
K4(ON(SO3)2)2
~~~

输出

~~~text
K4N2O14S4
~~~

K4(ON(SO3)2)2 中内层贡献两份 SO3，外层又把 ON 和这两份一起翻倍，最终有 K4、N2、O14、S4。

### 376 2的幂

**第 376 名 · 9 次**　·　[力扣 231](https://leetcode.cn/problems/power-of-two/)　·　[返回索引](#题目索引)

给定一个有符号整型数 n，判断能否找到一个整数指数 k，使得二的 k 次幂恰好等于 n。正整数一是二的零次幂，也应当返回真。

#### 输入与输出

输入一行有符号十进制整数。输出 true 或 false。

#### 数据范围与约定

n 是 32 位有符号整数。非正数不是二的整数次幂，指数为零时对应一。

#### 示例 1

输入

~~~text
16
~~~

输出

~~~text
true
~~~

16 的二进制表示是 10000，恰有一位为一，对应二的四次幂。

### 377 整数转换英文表示

**第 377 名 · 9 次**　·　[力扣 273](https://leetcode.cn/problems/integer-to-english-words/)　·　[返回索引](#题目索引)

把非负整数读成美式英文单词。每一位数字按它所在的十进制位置确定读法，分组单位依次为 Thousand、Million 和 Billion。单词首字母大写，单词间只保留一个空格。

#### 输入与输出

输入一行非负整数，输出英文读法，不加逗号、连字符或 and。

#### 数据范围与约定

输入是 0 至 2147483647 之间的整数。整段为零时跳过该段和单位，只有输入本身为零才输出 Zero。

#### 示例 1

输入

~~~text
12345
~~~

输出

~~~text
Twelve Thousand Three Hundred Forty Five
~~~

12345 分成 12 个千和余下的 345，分别写成 Twelve Thousand 和 Three Hundred Forty Five。

### 378 拼接最大数

**第 378 名 · 9 次**　·　[力扣 321](https://leetcode.cn/problems/create-maximum-number/)　·　[返回索引](#题目索引)

给出两列由 0 至 9 构成的数字。从两列中共选出 k 个数字并穿插成一个序列。每列中被选数字的相对先后顺序不可改变。求字典序最大的长度为 k 的数字序列。

#### 输入与输出

前两行输入两列数字，空列写 []，第三行输入 k。输出长度恰好为 k 的数组，保留开头的零。

#### 数据范围与约定

每列最多 12 位，两列总长最多 16。数字在 0 至 9 之间，k 在零与总长之间，允许取空序列。

#### 示例 1

输入

~~~text
3 9
8 9
3
~~~

输出

~~~text
[9, 8, 9]
~~~

先从第一列保留 9，再用第二列的 8 和 9 接在后面，得到 989。若要以两个 9 开头，两个数组中都没有剩余的数字可供选择，便凑不够三位。

### 379 O(1) 时间插入、删除和获取随机元素 - 允许重复

**第 379 名 · 9 次**　·　[力扣 381](https://leetcode.cn/problems/insert-delete-getrandom-o1-duplicates-allowed/)　·　[返回索引](#题目索引)

设计允许重复元素的随机集合。插入总能成功，返回之前是否不存在该值。删除只移除一个副本并返回是否成功。随机抽取时每个副本等概率，因此同一个值的概率与它当前的数量成正比。

#### 输入与输出

输入一行指令与整数，insert x、remove x、getRandom i。i 是本次均匀抽到的下标，方便重放。约定删去最近插入的同值副本，末项填补空位。

#### 数据范围与约定

至多 36 项操作，值是 32 位整数。空操作写 []，空集合不能抽样。随机输入会对每次查询生成均匀的有效签号。

#### 示例 1

输入

~~~text
insert 1 insert 1 insert 2 getRandom 1 remove 1 getRandom 1
~~~

输出

~~~text
[true, false, true, 1, true, 2]
~~~

连续两次插入 1 都会保留，只是第二次返回 false。再插入 2 后，下标 0、1 都对应 1。删除较新的 1 后，末项 2 移到下标 1。

### 380 中文数字转阿拉伯数字

**第 380 名 · 9 次 · 补充题13**　·　[力扣练习 273](https://leetcode.cn/problems/integer-to-english-words/)　·　[返回索引](#题目索引)

补充题13。力扣链接用于相关练习，输入和任务可能与本题不同。

把带有位权的中文小写整数转换成十进制整数。十、百、千表示节内的位权，万和亿作用于它们前面的一整节。零标示中间空位，一十在开头可简写为十，负数以负字开头。

#### 输入与输出

输入一行中文数字，例如一亿零一万零一。输出十进制有符号整数，支持用两表示二。

#### 数据范围与约定

输入采用规范的带单位中文整数读法，最长 36 字，节内单位降序，每个大单位最多一次，绝对值不超过 999999999999。

#### 示例 1

输入

~~~text
一亿零一万零一
~~~

输出

~~~text
100010001
~~~

一亿零一万零一可分为一亿、一万和一。三个部分相加得到 100010001，两个零只表示缺位。

### 381 删除注释

**第 381 名 · 9 次**　·　[力扣 722](https://leetcode.cn/problems/remove-comments/)　·　[返回索引](#题目索引)

源代码按行给出。双斜线开启到本行结束的注释，斜线加星号开启直到首个星号加斜线的块注释，二者按先出现的标志生效，注释内的其他开始标志忽略。删除全部注释和因此变空的行，保留其他字符与空格。

#### 输入与输出

先写源代码行数，再逐行输入内容，空行写 ""。返回保留下来的行，跨行块注释两侧的内容拼接到同一行。

#### 数据范围与约定

1 至 12 行，总长度不超过 160 个可显示的 ASCII 字符。所有块注释必须闭合，输入不含需要识别引号或转义的字面量。只有空格的行仍需保留。

#### 示例 1

输入

~~~text
3
a/*comment
line
more*/b
~~~

输出

~~~text
[ab]
~~~

a 后面的块注释跨过第二行，直到第三行才闭合。去掉这段后，第一行的 a 与第三行的 b 直接相接成为 ab。

### 382 最大频率栈

**第 382 名 · 9 次**　·　[力扣 895](https://leetcode.cn/problems/maximum-frequency-stack/)　·　[返回索引](#题目索引)

设计一个频率栈。压入操作可以添加任意整数，弹出时取走当前出现次数最多的值。如果有多个值的次数并列最多，取其中最近一次被压入的值。返回每次弹出的结果。

#### 输入与输出

写一行操作，push 后跟一个数，pop 不带参数。输出所有 pop 的结果，空操作写 []。

#### 数据范围与约定

指令与参数合计最多 72 项，每个值为有符号 32 位整数。仅允许从非空栈弹出，压入操作不产生输出。

#### 示例 1

输入

~~~text
push 5 push 7 push 5 push 7 push 4 push 5 pop pop pop pop
~~~

输出

~~~text
[5, 7, 5, 4]
~~~

压入 5、7、5、7、4、5 后，5 的频率为三，先弹出它。此时 5 与 7 并列为二，较新的 7 先弹出。

### 383 山脉数组的峰顶索引

**第 383 名 · 9 次**　·　[力扣 852](https://leetcode.cn/problems/peak-index-in-a-mountain-array/)　·　[返回索引](#题目索引)

山脉数组有一个严格位于内部的峰顶。在它之前数字严格递增，在它之后数字严格递减。给出满足条件的数组，求唯一峰顶的下标，尽量做到对数时间。

#### 输入与输出

输入一行空格分隔的整数，输出峰顶下标，第一个位置从 0 开始。

#### 数据范围与约定

数组长度 3 至 64，元素为 32 位有符号整数。必须有上升和下降两部分，顶点唯一，不允许有相邻相等的元素。

#### 示例 1

输入

~~~text
0 2 1 0
~~~

输出

~~~text
1
~~~

0、2 先上升，2、1、0 再连续下降，最大值 2 位于下标 1。

### 384 两个有序数组第k小的数

**第 384 名 · 9 次 · 补充题17**　·　[力扣练习 4](https://leetcode.cn/problems/median-of-two-sorted-arrays/)　·　[返回索引](#题目索引)

补充题17。力扣链接用于相关练习，输入和任务可能与本题不同。

两个整数数组都已按非递减顺序排列。如果把它们合并排序，重复数也按出现次数保留，问第 k 小的数是多少。希望不必真正写出完整的合并数组。

#### 输入与输出

前两行分别输入两个有序数组，空数组写 []，第三行输入从 1 开始的排名 k。输出对应数值。

#### 数据范围与约定

每列至多 48 个有符号 32 位整数，均非递减，至少一列非空。k 从 1 开始，不能大于两列的元素总数。

#### 示例 1

输入

~~~text
1 3 5 8
2 4 6
4
~~~

输出

~~~text
4
~~~

两列交错合并后得到 1、2、3、4、5、6、8，第四小为 4。

### 385 网格中的最短路径

**第 385 名 · 9 次**　·　[力扣 1293](https://leetcode.cn/problems/shortest-path-in-a-grid-with-obstacles-elimination/)　·　[返回索引](#题目索引)

一个由零和一组成的网格中，零是空地，一是障碍物。从左上走到右下，每步只能向相邻的上、下、左、右一格移动。最多可以消除 k 个障碍物，求所需最少步数，不可达时返回 −1。

#### 输入与输出

第一行输入网格，各行以分号隔开，第二行输入可消除的障碍数 k。输出最短距离。

#### 数据范围与约定

网格行列数均为 1 至 6，起点终点均为零。k 从 0 到 36，进入一个障碍格会花掉一次机会。

#### 示例 1

输入

~~~text
0 0 0;1 1 0;0 0 0;0 1 1;0 0 0
1
~~~

输出

~~~text
6
~~~

走到第 2 行第 1 列时消除一个障碍，再一直沿最左列向下、向右走到终点，共六步，达到了曼哈顿距离下界。

### 386 从链表中删去总和值为零的连续节点

**第 386 名 · 9 次**　·　[力扣 1171](https://leetcode.cn/problems/remove-zero-sum-consecutive-nodes-from-linked-list/)　·　[返回索引](#题目索引)

给定整数单链表，只要还存在一段连续节点的值之和为零，就可以删除这一整段并重新连接两侧，直到再也无法删除。若有多种结果，本课从最左侧起点优先删去最长的零和段。

#### 输入与输出

输入一行按链表顺序排列的整数，空表写 []。输出处理后仍然可达的节点值序列。

#### 数据范围与约定

最多 40 个节点，值的绝对值至多一百万。删除后保留其余节点原有顺序，允许最终为空表。

#### 示例 1

输入

~~~text
1 2 -3 3 1
~~~

输出

~~~text
[3, 1]
~~~

1、2、−3 的和为零，从头删去这三项后只剩 3 和 1。剩余链表不存在零和段。

### 387 至多包含两个不同字符的最长子串

**第 387 名 · 9 次**　·　[力扣 159](https://leetcode.cn/problems/longest-substring-with-at-most-two-distinct-characters/)　·　[返回索引](#题目索引)

给定一个字符串，求仅含至多两种不同字符的最长连续子串的长度。子串必须来自原文的一段连续位置，允许只有一种字符，也允许原串为空。

#### 输入与输出

一行输入文本，空串写 ""。输出符合条件的最大长度。

#### 数据范围与约定

长度为 0 至 60 个 UTF-16 代码单元，可以输入中文。按 UTF-16 单元判断字符是否相同，大小写不同。

#### 示例 1

输入

~~~text
eceba
~~~

输出

~~~text
3
~~~

eceba 中的 ece 只使用 e 和 c，长度为 3。若向右再加入 b，窗口中会出现第三种字符。

### 388 不用加减乘除做加法

**第 388 名 · 9 次**　·　[力扣 LCR 190](https://leetcode.cn/problems/bu-yong-jia-jian-cheng-chu-zuo-jia-fa-lcof/)　·　[返回索引](#题目索引)

给出两个有符号 32 位整数，只通过位运算求出它们的和，计算过程不使用加、减、乘、除运算符。结果按 32 位补码解释，超出范围时保留低 32 位。

#### 输入与输出

两行各输入一个整数，输出它们在 32 位有符号运算下的和。

#### 数据范围与约定

两项都在有符号 32 位整数范围，按低 32 位计算结果。用更宽的非负数保存位模式，避免不同语言对负数移位的差异。

#### 示例 1

输入

~~~text
5
7
~~~

输出

~~~text
12
~~~

5 与 7 首轮异或得到 2，同为一的位产生进位 10。继续处理进位，最后得到 12。

### 389 二叉搜索树中的插入操作

**第 389 名 · 9 次**　·　[力扣 701](https://leetcode.cn/problems/insert-into-a-binary-search-tree/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 二叉搜索树中的插入操作](https://programmercarl.com/algo/binary-tree/0701-insert-into-a-binary-search-tree.html)

给定一棵二叉搜索树和一个原树中不存在的整数，将这个值插入树中并返回根。插入后仍须满足每个节点的左子树值更小、右子树值更大。本课沿搜索路径把新值作为叶节点接入。

#### 输入与输出

首行输入层序树，缺失孩子写 null，空树写 []。第二行输入要插入的值，返回新树层序。

#### 数据范围与约定

原树中序必须严格递增，输入至多 63 个层序位置。插入值为有符号整数且与原树中所有节点的值均不同。

#### 示例 1

输入

~~~text
4 2 7 1 3
5
~~~

输出

~~~text
[4, 2, 7, 1, 3, 5]
~~~

5 比根 4 大，向右走到 7。5 比 7 小，而其左侧为空，于是新节点 5 挂到 7 左侧。

### 390 替换后的最长重复字符

**第 390 名 · 8 次**　·　[力扣 424](https://leetcode.cn/problems/longest-repeating-character-replacement/)　·　[返回索引](#题目索引)

给定由大写字母组成的字符串，最多可选择 k 个位置，把这些字符分别替换为任意大写字母。求替换之后能够得到的、所有字符都相同的最长连续子串长度。

#### 输入与输出

第一行输入大写字符串，第二行输入允许替换的次数 k。空串写 ""。输出最大长度。

#### 数据范围与约定

长度至多 64，字符仅限大写英文字母。k 最小为零，最大为字符串长度。允许少用替换次数。

#### 示例 1

输入

~~~text
AABABBA
1
~~~

输出

~~~text
4
~~~

AABABBA 中前四个字符 AABA 只需把 B 替换成 A 即可变成 AAAA，长度为 4。没有长度五的窗口只需替换一次。

### 391 查找和最小的K对数字

**第 391 名 · 8 次**　·　[力扣 373](https://leetcode.cn/problems/find-k-pairs-with-smallest-sums/)　·　[返回索引](#题目索引)

分别从两个非递减数组中各取一个元素组成数对。求元素和最小的 k 个数对，同值但下标不同的组合可以重复出现。按和升序输出，和相同时按第一列原下标、第二列原下标依次升序。

#### 输入与输出

前两行分别输入两个有序数组，第三行给出 k。返回数对列表，k 不超过可选组合总数。

#### 数据范围与约定

两个数组长度均在 1 至 14，每项绝对值不超过一亿。1 ≤ k ≤ 50 且不能超过元素对的总数。

#### 示例 1

输入

~~~text
1 7 11
2 4 6
3
~~~

输出

~~~text
[[1, 2], [1, 4], [1, 6]]
~~~

第一列的 1 分别配 2、4、6，得到和 3、5、7。下一组最小和已经为 9，所以前三对都使用 1。

### 392 森林中的兔子

**第 392 名 · 8 次**　·　[力扣 781](https://leetcode.cn/problems/rabbits-in-forest/)　·　[返回索引](#题目索引)

森林里有若干颜色不同的兔子。只访问了其中一部分，每只被访问的兔子都如实说出除了自己之外还有几只兔子与自己同色。已知这些整数回答，求森林中兔子总数的最小可能值。

#### 输入与输出

一行输入每只被访兔子的回答，空列表写 []。输出足以解释所有回答的最小兔子数。

#### 数据范围与约定

最多给出 60 个回答，每个回答为零至一百万之间的整数。每只兔子至多被询问一次，可有未被访问的兔子。

#### 示例 1

输入

~~~text
1 1 2
~~~

输出

~~~text
5
~~~

两只回答 1 的兔子可以正好组成同一颜色的一组。回答 2 的兔子必须另成三只一组，故至少有五只。

### 393 将 x 减到 0 的最小操作数

**第 393 名 · 8 次**　·　[力扣 1658](https://leetcode.cn/problems/minimum-operations-to-reduce-x-to-zero/)　·　[返回索引](#题目索引)

给定一个正整数数组以及非负整数 x。每次只能移除当前数组最左或最右的一个元素，同时从 x 中减去这个值。请返回使 x 恰好变为零的最少移除次数，无法做到时返回 −1。

#### 输入与输出

第一行输入各项正整数，第二行输入目标 x。输出最少操作次数。

#### 数据范围与约定

数组包含 1 至 60 个正整数，每项至多一百万，目标在零至十亿之间。允许不移除，也允许把整个数组移除。

#### 示例 1

输入

~~~text
1 1 4 2 3
5
~~~

输出

~~~text
2
~~~

从数组右端依次移除 3 和 2，正好减去 5。没有一项可以直接从端点减去 5，所以至少需要两次。

### 394 将数组分成和相等的三个部分

**第 394 名 · 8 次**　·　[力扣 1013](https://leetcode.cn/problems/partition-array-into-three-parts-with-equal-sum/)　·　[返回索引](#题目索引)

请把给定整数数组从两个位置切开，形成三个相邻且非空的连续区间。每个元素都要属于其中一个区间，并且三个区间的元素和相等。判断是否存在满足条件的切法。

#### 输入与输出

输入一行整数，输出 true 或 false。允许负数和零，切分后的每段至少有一个元素。

#### 数据范围与约定

最多 60 个元素，每个元素绝对值不超过一百万。长度不足三时无解，空数组输入 []。

#### 示例 1

输入

~~~text
0 2 1 -6 6 -7 9 1 2 0 1
~~~

输出

~~~text
true
~~~

0、2、1 的和为 3，接下来 −6、6、−7、9、1 的和也为 3，最后 2、0、1 的和仍为 3，可以切成三段。

### 395 滑动窗口中位数

**第 395 名 · 8 次**　·　[力扣 480](https://leetcode.cn/problems/sliding-window-median/)　·　[返回索引](#题目索引)

长度固定为 k 的窗口在一个整数数组上逐格右移。对每个完整窗口，按非递减顺序取中间值作为中位数。若窗口长度为偶数，中位数为中间两个数的算术平均值。依次输出各窗口中位数。

#### 输入与输出

首行给出数组，第二行给出窗口宽度 k。中位数统一显示一位小数。

#### 数据范围与约定

数组含 1 至 40 个有符号 32 位整数，1 ≤ k ≤ 数组长度。中间两数的加法应先使用宽整数，防止取平均前发生溢出。

#### 示例 1

输入

~~~text
1 3 -1 -3 5 3 6 7
3
~~~

输出

~~~text
[1.0, -1.0, -1.0, 3.0, 5.0, 6.0]
~~~

第一个窗口含 1、3、−1，排序后中间是 1。右移一格换成 3、−1、−3，中间变为 −1。依此计算六个位置。

### 396 快照数组

**第 396 名 · 8 次**　·　[力扣 1146](https://leetcode.cn/problems/snapshot-array/)　·　[返回索引](#题目索引)

实现一个初始值全为零的快照数组。set 修改指定下标的当前值，snap 保存整个数组的当前状态并返回从零递增的快照号，get 读取指定下标在某次已经保存的快照中的值。之后的修改不能改变旧快照。

#### 输入与输出

第一行输入数组长度，第二行输入 set 下标 值、snap、get 下标 快照号。按顺序返回 snap 与 get 的结果。

#### 数据范围与约定

数组长度 1 至 24，指令及其参数合计至多 84 项，下标从零开始。值为 32 位整数，get 仅可读取已保存的版本。

#### 示例 1

输入

~~~text
3
set 0 5 snap set 0 6 get 0 0
~~~

输出

~~~text
[0, 5]
~~~

把 0 号位置改成 5 后保存快照 0。再改成 6 不会影响已经保存的版本，所以查询旧值仍然得到 5。

### 397 最大栈

**第 397 名 · 8 次**　·　[力扣 716](https://leetcode.cn/problems/max-stack/)　·　[返回索引](#题目索引)

设计可查看和删除最大值的栈。除压入、弹出栈顶、查看栈顶外，peekMax 返回最大值，popMax 删除并返回最大值。出现多个同样的最大值时，删除其中离栈顶最近的一个，其他元素顺序不变。

#### 输入与输出

一行输入 push 整数、pop、top、peekMax、popMax。按执行顺序返回除 push 以外各操作的结果。

#### 数据范围与约定

操作和参数合计不超过 72 项，元素取 32 位有符号整数。空操作写 []，查看和删除前栈须非空。

#### 示例 1

输入

~~~text
push 5 push 1 push 5 top popMax top peekMax pop top
~~~

输出

~~~text
[5, 5, 1, 5, 1, 5]
~~~

从下到上压入 5、1、5，先查看栈顶得到 5。popMax 删除较新的 5，栈顶随即变为 1，而剩余最大值仍是 5。

### 398 四数相加 II

**第 398 名 · 8 次**　·　[力扣 454](https://leetcode.cn/problems/4sum-ii/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 四数相加 II](https://programmercarl.com/algo/hash-table/0454-4sum-ii.html)

给定四个等长整数数组，从每个数组中各取一个元素。统计有多少个下标四元组使这四个值的和恰好为零。允许同一数组中不同下标的数值相同，每种下标选法都要计数。

#### 输入与输出

每个数组各占一行，元素用空格分开。输出满足条件的下标组合数。

#### 数据范围与约定

四行长度必须相同，每行 1 至 8 项，各项绝对值不超过十亿。两两和及其相反数均可由 32 位有符号数表示。

#### 示例 1

输入

~~~text
1 2
-2 -1
-1 2
0 2
~~~

输出

~~~text
2
~~~

第一组可取 1、−2、−1、2，第二组可取 2、−1、−1、0。其余组合都不能凑成零，因此答案是二。

### 399 环形子数组的最大和

**第 399 名 · 8 次**　·　[力扣 918](https://leetcode.cn/problems/maximum-sum-circular-subarray/)　·　[返回索引](#题目索引)

给出一个首尾相接的环形整数数组。从环上选取一段连续、非空的元素，每个原下标最多选一次。这一段可以跨过数组末尾回到开头。求所有可选段中最大的元素和。

#### 输入与输出

输入一行非空整数数组，返回最大环形子数组和。

#### 数据范围与约定

数组包含 1 至 48 个数，绝对值不超过一百万。子数组不能为空，最多取原数组的全部元素。

#### 示例 1

输入

~~~text
5 -3 5
~~~

输出

~~~text
10
~~~

末尾的 5 可以接到开头的 5，跳过中间的 −3，得到 10。任何不跨边界的选法最多只有 7。

### 400 搜索插入位置

**第 400 名 · 8 次**　·　[力扣 35](https://leetcode.cn/problems/search-insert-position/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 搜索插入位置](https://programmercarl.com/algo/other/0035-search-insert-position.html)

有一个元素互不相同的升序整数数组和一个目标值。若数组中含有该值，返回它的下标；否则返回按原顺序插入目标值时应使用的下标。要求在可能的情况下用对数次比较。

#### 输入与输出

第一行输入严格递增数组，空数组写 []。第二行输入目标整数，返回从 0 开始的下标。

#### 数据范围与约定

数组至多 64 项，严格递增。目标与元素均是有符号 32 位整数，返回范围为零至数组长度，包含两端。

#### 示例 1

输入

~~~text
1 3 5 6
2
~~~

输出

~~~text
1
~~~

2 位于 1 和 3 之间，应插在原下标 1，数组将变为 1、2、3、5、6。

### 401 立方根

**第 401 名 · 8 次 · 补充题20**　·　[力扣练习 69](https://leetcode.cn/problems/sqrtx/)　·　[返回索引](#题目索引)

补充题20。力扣链接用于相关练习，输入和任务可能与本题不同。

给出一个实数 x，不调用开立方根的现成函数，求一个实数 y，使 y 的三次方等于 x。输入允许为负或介于零和一之间，最终将结果保留到小数点后六位。

#### 输入与输出

输入一行十进制实数，输出实立方根，统一显示六位小数。

#### 数据范围与约定

输入是绝对值不超过十亿的有限实数。迭代采用双精度数，输出统一保留六位小数，显示为零时省略负号。

#### 示例 1

输入

~~~text
8
~~~

输出

~~~text
2.000000
~~~

2 的三次方是 8，因此 8 的实立方根为 2，按六位小数写作 2.000000。

### 402 最短回文串

**第 402 名 · 8 次**　·　[力扣 214](https://leetcode.cn/problems/shortest-palindrome/)　·　[返回索引](#题目索引)

给定一个小写字母串，只允许在字符串的开头插入字符，不能改动原有的字符和顺序。返回能够得到的最短回文串。若原串已是回文，则直接返回它。

#### 输入与输出

一行输入小写字符串，空串写 ""。输出在开头补齐后的最短回文。

#### 数据范围与约定

长度至多 52，只含小写英文字母。新增字符只能位于原串之前，结果必须保留完整输入作为后缀。

#### 示例 1

输入

~~~text
aacecaaa
~~~

输出

~~~text
aaacecaaa
~~~

aacecaaa 的最长回文前缀是 aacecaa，后面只多出一个 a。在开头补上这个 a 就得到 aaacecaaa。

### 403 N叉树的最大深度

**第 403 名 · 8 次**　·　[力扣 559](https://leetcode.cn/problems/maximum-depth-of-n-ary-tree/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · N叉树的最大深度](https://programmercarl.com/algo/binary-tree/0104-maximum-depth-of-binary-tree.html#_559-n%E5%8F%89%E6%A0%91%E7%9A%84%E6%9C%80%E5%A4%A7%E6%B7%B1%E5%BA%A6)

一棵多叉树中，根到某个叶子所经过的节点个数称为这条路径的深度。请计算所有此类路径中最大的深度。空树的最大深度定义为零。

#### 输入与输出

输入一行多叉树层序序列，孩子组之间写 null。输出最大深度，以节点数计。

#### 数据范围与约定

层序文本至多 48 项。根节点后按父节点的层序依次列出各组孩子，每组以 null 开头。连续两个 null 表示前一组没有孩子，末尾的空组可省略，空树写 []。

#### 示例 1

输入

~~~text
1 null 3 2 4 null 5 6
~~~

输出

~~~text
3
~~~

根 1 经过 3 到 5 或 6 都包含三个节点，没有更长的根到叶路径，答案为 3。

### 404 二叉搜索树迭代器

**第 404 名 · 8 次**　·　[力扣 173](https://leetcode.cn/problems/binary-search-tree-iterator/)　·　[返回索引](#题目索引)

实现二叉搜索树的中序迭代器。迭代开始前位于最小值之前，next 前进一步并返回当前值，hasNext 判断是否还有尚未访问的节点。要求迭代器按严格递增次序返回树中各节点的值。

#### 输入与输出

首行输入层序树，空孩子写 null，空树写 []。第二行列出由空格分隔的 next 与 hasNext 操作。依次输出每次调用的结果。

#### 数据范围与约定

给定的是中序严格递增的二叉搜索树，层序最多 63 个位置。指令最多 72 次，调用 next 时必须还有元素。

#### 示例 1

输入

~~~text
7 3 15 null null 9 20
next next hasNext next hasNext next hasNext next hasNext
~~~

输出

~~~text
[3, 7, true, 9, true, 15, true, 20, false]
~~~

根 7 的左孩子是 3，所以前两次 next 先返回 3、7。接着右子树中还有 9、15、20，最后一次检查才会返回 false。

### 405 双栈排序

**第 405 名 · 8 次 · 补充题24**　·　[力扣练习 面试题 03.05](https://leetcode.cn/problems/sort-of-stacks-lcci/)　·　[返回索引](#题目索引)

补充题24。力扣链接用于相关练习，输入和任务可能与本题不同。

给出一个装有整数的栈，只允许借用一个辅助栈和常数个临时变量。请将原栈重新排好，使从栈顶到栈底的值非递减。只能通过查看栈顶、弹栈和压栈移动元素。

#### 输入与输出

输入与输出都按栈顶到栈底的顺序给出，空栈写 []。动画中栈的末尾是栈顶。

#### 数据范围与约定

至多 24 个有符号整数，允许负数和重复值。输入输出只展示栈的逻辑顺序，排序过程只可再借用一个栈。

#### 示例 1

输入

~~~text
3 1 4 2
~~~

输出

~~~text
[1, 2, 3, 4]
~~~

从栈顶读到 3、1、4、2。借助第二个栈逐步整理后，原栈从顶部可依次弹出 1、2、3、4。

### 406 滑动窗口的最大值

**第 406 名 · 8 次**　·　[力扣 LCR 183](https://leetcode.cn/problems/hua-dong-chuang-kou-de-zui-da-zhi-lcof/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 滑动窗口最大值](https://programmercarl.com/algo/stack-queue/0239-sliding-window-maximum.html)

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

### 407 有效的正方形

**第 407 名 · 7 次**　·　[力扣 593](https://leetcode.cn/problems/valid-square/)　·　[返回索引](#题目索引)

平面中给定四个整数坐标点，输入顺序任意。判断能否把这四个点作为同一个正方形的四个顶点。正方形可以旋转，但边长必须大于零，重合点不能作为不同顶点。

#### 输入与输出

一行给出四组横纵坐标，点之间用分号隔开。输出 true 或 false。

#### 数据范围与约定

恰好四个点，每个坐标绝对值不超过一亿。使用 64 位整数计算平方距离，不需要开方或浮点误差比较。

#### 示例 1

输入

~~~text
0 0;1 1;1 0;0 1
~~~

输出

~~~text
true
~~~

四个点组成单位正方形，四条边的长度平方都是 1，两条对角线的长度平方都是 2，输入次序不影响判断。

### 408 和等于 k 的最长子数组长度

**第 408 名 · 7 次**　·　[力扣 325](https://leetcode.cn/problems/maximum-size-subarray-sum-equals-k/)　·　[返回索引](#题目索引)

给定一个包含正数、负数与零的整数数组和整数 k。找出所有元素和恰好等于 k 的非空连续子数组，返回它们中的最大长度。若不存在这样的子数组就返回零。

#### 输入与输出

第一行输入整数数组，第二行输入目标 k。空数组写 []，输出最长长度。

#### 数据范围与约定

长度至多 48，每项绝对值不超过一百万，目标绝对值至多一亿。区间和不具有单调性，不能假定所有数为正。

#### 示例 1

输入

~~~text
1 -1 5 -2 3
3
~~~

输出

~~~text
4
~~~

从下标 0 到 3，四个数 1、−1、5、−2 的和为 3。再加入下一个 3 就不符合，所以最长长度为 4。

### 409 在 D 天内送达包裹的能力

**第 409 名 · 7 次**　·　[力扣 1011](https://leetcode.cn/problems/capacity-to-ship-packages-within-d-days/)　·　[返回索引](#题目索引)

包裹必须按原顺序装船，船每天只能出发一次，每天装入一段连续的包裹且总重量不得超过固定运力。要在给定天数内全部送达，求所需的最小整数运力。

#### 输入与输出

首行依次给出包裹重量，次行输入天数 days。输出最小运力。

#### 数据范围与约定

包裹数 1 至 12，每件重量为 1 至一百万。天数为 1 至包裹数量，允许提前完成，不能重排包裹。

#### 示例 1

输入

~~~text
1 2 3 4 5 6 7 8 9 10
5
~~~

输出

~~~text
15
~~~

运力 15 时可分成 [1,2,3,4,5]、[6,7]、[8]、[9]、[10] 五天。运力降为 14 时至少需要六天。

### 410 最后一块石头的重量 II

**第 410 名 · 7 次**　·　[力扣 1049](https://leetcode.cn/problems/last-stone-weight-ii/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 最后一块石头的重量 II](https://programmercarl.com/algo/dynamic-programming/1049-last-stone-weight-ii.html)

每次任选两块石头相撞。若重量相等就都消失，否则留下一块重量为两者差的石头。不断操作直到最多只剩一块。求所有可能碰撞顺序中最后石头的最小重量，全部消失时记作零。

#### 输入与输出

一行输入各块正整数重量，输出最小可能的剩余重量。

#### 数据范围与约定

石头数量为 1 至 20，每块重 1 至 100，总重量最多 400。每块初始石头只能使用一次。

#### 示例 1

输入

~~~text
2 7 4 1 8 1
~~~

输出

~~~text
1
~~~

总重量 23，可以把 7 和 4 分在一组，另外 2、1、8、1 共 12 分在另一组。差为一，奇数总重不可能得到零。

### 411 删除被覆盖区间

**第 411 名 · 7 次**　·　[力扣 1288](https://leetcode.cn/problems/remove-covered-intervals/)　·　[返回索引](#题目索引)

给定若干互不相同的左闭右开区间。如果另一个区间的左端不大于它的左端，右端又不小于它的右端，就称这个区间被覆盖。删除所有被其他区间覆盖的区间，求剩余数量。

#### 输入与输出

一行写入各段的左右整数端点，段间用分号隔开。输出剩余的区间数。

#### 数据范围与约定

至多 36 个互不相同的区间，每个端点为有符号整数，左端严格小于右端。空数组写 []。

#### 示例 1

输入

~~~text
1 4;3 6;2 8
~~~

输出

~~~text
2
~~~

[3,6) 被 [2,8) 包含，而 [1,4) 的起点更早，不被其他区间覆盖。最后留下两段。

### 412 买卖股票的最佳时机含手续费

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

### 413 删除链表中的节点

**第 413 名 · 7 次**　·　[力扣 237](https://leetcode.cn/problems/delete-node-in-a-linked-list/)　·　[返回索引](#题目索引)

给定一条值互不相同的单链表，只把需要删除的那个非尾节点交给解法，不能访问头指针或它的前驱。修改节点使原链表少一个元素，待删值不再出现，其他值及次序保持不变。

#### 输入与输出

第一行给出整条链表，第二行为要删除的值。平台负责定位节点并展示修改后的全表，算法只收到该节点。

#### 数据范围与约定

链表长 2 至 40，节点值为互异的有符号整数。目标节点确实存在且不能是尾节点。按删除后的值序列判断结果。

#### 示例 1

输入

~~~text
4 5 1 9
5
~~~

输出

~~~text
[4, 1, 9]
~~~

要删 5 时，将其后继的 1 写入这个位置，再让它越过后继连向 9。新序列为 4、1、9。

### 414 最小差

**第 414 名 · 7 次**　·　[力扣 面试题 16.06](https://leetcode.cn/problems/smallest-difference-lcci/)　·　[返回索引](#题目索引)

从两个非空整数数组中分别选出一个元素，计算两个值之差的绝对值。请找出所有跨数组配对中最小的绝对差，返回该差值。原数组可能无序，也可能有相同的值。

#### 输入与输出

两行分别输入两个数组，输出最小非负差值。

#### 数据范围与约定

两个数组各有 1 至 48 个有符号 32 位整数。减法使用 64 位，防止在绝对值运算前发生溢出。

#### 示例 1

输入

~~~text
1 3 15 11 2
23 127 235 19 8
~~~

输出

~~~text
3
~~~

第一列的 11 和第二列的 8 相差 3，其他跨列配对的绝对差都不小于 3。

### 415 最长等差数列

**第 415 名 · 7 次**　·　[力扣 1027](https://leetcode.cn/problems/longest-arithmetic-subsequence/)　·　[返回索引](#题目索引)

给定一个整数数组，在保持原有下标顺序的条件下选取若干项，使相邻选中项的差都相同。等差子序列不必连续，公差可以是零或负数。求能够选出的最大长度。

#### 输入与输出

输入一行整数，返回最长等差子序列的长度，空数组写 []。

#### 数据范围与约定

输入最多 17 个有符号 32 位整数。长度小于二时返回自身长度。计算公差用 64 位整数，不能提前排序。

#### 示例 1

输入

~~~text
9 4 7 2 10
~~~

输出

~~~text
3
~~~

从 9、4、7、2、10 中依次选出 4、7、10，公差为 3，能够取得的最大长度为 3。

### 416 打印从1到最大的n位数

**第 416 名 · 7 次**　·　[力扣 LCR 135](https://leetcode.cn/problems/da-yin-cong-1dao-zui-da-de-nwei-shu-lcof/)　·　[返回索引](#题目索引)

给定正整数 n，按从小到大的顺序列出所有不超过 n 位的正十进制整数。从 1 开始，直到 n 个 9 组成的数为止，输出中没有零或含多余前导零的表示。

#### 输入与输出

输入一行位数 n。返回由 1 至十的 n 次幂减一的所有整数构成的序列。

#### 数据范围与约定

为了完整输出，演示选择 1 至 3 位，最多返回 999 项。动画中的长输出保留开头和正在写入的末尾，中间项数会标明，最终结果完整。

#### 示例 1

输入

~~~text
1
~~~

输出

~~~text
[1, 2, 3, 4, 5, 6, 7, 8, 9]
~~~

一位正整数从 1 开始，到 9 为止。0 不属于正整数，10 已经是两位数，因此共得到九项。

### 417 数组中两个数的最大异或值

**第 417 名 · 7 次**　·　[力扣 421](https://leetcode.cn/problems/maximum-xor-of-two-numbers-in-an-array/)　·　[返回索引](#题目索引)

给定一组非负整数，从中选择两个元素，使它们按位异或后的结果尽可能大，返回这个最大值。允许选到同一个位置，所以数组中只有一个数时最大值为零。

#### 输入与输出

输入空格分隔的非负整数，输出可以取得的最大异或值。

#### 数据范围与约定

输入 1 至 16 个非负整数，最大值 2147483647。算法从有效最高位向最低位做选择，允许重复数字。

#### 示例 1

输入

~~~text
3 10 5 25 2 8
~~~

输出

~~~text
28
~~~

25 与 5 的二进制分别是 11001、00101，异或得到 11100，也就是 28，其他数对无法超过它。

### 418 木头切割问题

**第 418 名 · 7 次 · 补充题7**　·　[力扣练习 2226](https://leetcode.cn/problems/maximum-candies-allocated-to-k-children/)　·　[返回索引](#题目索引)

补充题7。力扣链接用于相关练习，输入和任务可能与本题不同。

给出若干根长度为正整数的木头，要求切出至少 k 段长度相同的木料，每段长度必须是正整数。余料可以不用，不同木头不能拼接。求能达到的最大段长，连长度一也达不到时返回零。

#### 输入与输出

第一行输入各根木头的长度，第二行输入所需段数 k。输出最大整数段长。

#### 数据范围与约定

1 至 24 根木头，长度为 1 至十亿，目标为 1 至 100 段。切割不损耗长度，所有无法用足的余料都可舍弃。

#### 示例 1

输入

~~~text
232 124 456
7
~~~

输出

~~~text
114
~~~

每段长 114 时可从 232、124、456 中分别切出 2、1、4 段，共七段。改成长 115 就只能切出六段。

### 419 删除子文件夹

**第 419 名 · 7 次**　·　[力扣 1233](https://leetcode.cn/problems/remove-sub-folders-from-the-filesystem/)　·　[返回索引](#题目索引)

给出若干绝对文件夹路径。若某路径是另一条路径的完整目录前缀，后者就是前者的子文件夹。移除所有存在祖先目录的路径，只返回没有祖先出现在列表中的路径。为便于对照，按原输入顺序输出。

#### 输入与输出

一行输入空格分隔的不同路径。每个目录名由小写字母组成，目录级别以斜杠分隔。没有路径时写 []。

#### 数据范围与约定

至多 20 条互不相同的非根路径，字符总数不超过 160。每个路径以斜杠开始，不能以斜杠结束，不含空目录名。

#### 示例 1

输入

~~~text
/a /a/b /c/d /c/d/e /c/f
~~~

输出

~~~text
[/a, /c/d, /c/f]
~~~

/a/b 位于 /a 之下，应当删去。/c/d/e 也位于 /c/d 之下。/c/f 与 /c/d 同层，所以保留 /a、/c/d 和 /c/f。

### 420 返回倒数第 k 个节点

**第 420 名 · 7 次**　·　[力扣 面试题 02.02](https://leetcode.cn/problems/kth-node-from-end-of-list-lcci/)　·　[返回索引](#题目索引)

给出一条单链表和正整数 k，从尾端往前数，返回倒数第 k 个节点保存的整数值。链表尾节点算倒数第一个。只能沿着 next 连接向前访问，不需要改变原有节点。

#### 输入与输出

第一行按从头到尾的顺序给出节点值，第二行给出 k。返回的是一个整数值。

#### 数据范围与约定

链表非空且至多 100 项，节点值可重复。k 至少为一且不大于链表长度，答案取该节点保存的值。

#### 示例 1

输入

~~~text
1 2 3 4 5
2
~~~

输出

~~~text
4
~~~

链表末尾是 5，倒数第二个节点存储 4，故答案为 4。

### 421 学生们参加各科测试的次数

**第 421 名 · 7 次**　·　[力扣 1280](https://leetcode.cn/problems/students-and-examinations/)　·　[返回索引](#题目索引)

学生表 Students(student_id, student_name) 与科目表 Subjects(subject_name) 各自有唯一键。考试表 Examinations(student_id, subject_name) 的每行表示一次到考，允许重复。为每名学生列出每个科目及其参加次数，未参加的科目也要输出零。先按学号再按科目名升序排列。

#### 输入与输出

输入四行，依次为学号、对应姓名、科目名，以及若干“学号 科目”考试记录。末行无记录时写 []。每一输出项依次为学号、姓名、科目和次数。阅读页另附可复制的 SQL。

#### 数据范围与约定

1 至 6 名学生，学号是不同的非负整数。科目 1 至 5 个，名称互异。姓名和科目名为 1 至 12 个英文字母。考试记录最多 24 条。排序按字母编码，区分大小写。

#### 示例 1

输入

~~~text
2 1
Bob Alice
Math English
1 Math 2 English 1 English 1 Math
~~~

输出

~~~text
[1 Alice English 1, 1 Alice Math 2, 2 Bob English 1, 2 Bob Math 0]
~~~

Alice 的 Math 记录出现两次，English 一次；Bob 没有 Math 记录。学号 1 先于 2，English 排在 Math 之前，四个组合都要输出。

### 422 两个数组的交集 II

**第 422 名 · 7 次**　·　[力扣 350](https://leetcode.cn/problems/intersection-of-two-arrays-ii/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 两个数组的交集](https://programmercarl.com/algo/hash-table/0349-intersection-of-two-arrays.html)

给出两个整数数组，返回同时出现在两边的元素，允许重复。每个值输出的次数等于它在两个数组中出现次数的较小者。题目允许任意顺序，本课按第二个数组中的匹配顺序返回。

#### 输入与输出

两行分别输入两个整数数组，空数组写 []。输出带重复次数的交集。

#### 数据范围与约定

两个数组各至多 40 个有符号 32 位整数，均可无序。每个下标只能用来配对一次，保留重复项。

#### 示例 1

输入

~~~text
1 2 2 1
2 2
~~~

输出

~~~text
[2, 2]
~~~

第一个数组中的 2 出现了两次，第二个数组也有两个 2，能够逐个配对，所以返回两个 2。

### 423 杨辉三角 II

**第 423 名 · 7 次**　·　[力扣 119](https://leetcode.cn/problems/pascals-triangle-ii/)　·　[返回索引](#题目索引)

杨辉三角的顶行为单个一，两侧边缘均为一，中间的每个数等于上一行相邻两个数之和。输入从零开始的行号，请只返回这一行的全部数字，尽量减少额外存储。

#### 输入与输出

输入行号 rowIndex，顶行为第 0 行。输出该行从左到右的整数数组。

#### 数据范围与约定

行号在 0 至 33 之间。最终每项都能存入 32 位整数，组合数递推中的乘积需要使用 64 位整数。

#### 示例 1

输入

~~~text
3
~~~

输出

~~~text
[1, 3, 3, 1]
~~~

第 2 行为 1、2、1，把相邻两数相加并在两侧补一得到第 3 行 1、3、3、1。

### 424 求区间最小数乘区间和的最大值

**第 424 名 · 7 次 · 补充题3**　·　[力扣练习 1856](https://leetcode.cn/problems/maximum-subarray-min-product/)　·　[返回索引](#题目索引)

补充题3。力扣链接用于相关练习，输入和任务可能与本题不同。

给定一个非负整数数组，选一个连续非空区间，把区间中的最小元素与区间内所有数之和相乘，称作这段区间的得分。请返回所有区间中能达到的最大得分，结果不取模。

#### 输入与输出

一行输入一组非负整数，输出最大得分的完整十进制数。

#### 数据范围与约定

长度 1 至 48，每项为零至一亿的非负整数。前缀和与乘积使用 64 位整数，保留原值，不按其他题目的规则取模。

#### 示例 1

输入

~~~text
6 2 1
~~~

输出

~~~text
36
~~~

只选 6 的得分为 6 乘 6，即 36。若再向右扩展，最小值降为 2 或 1，其他区间也无法超过 36。

### 425 数据流中的第K大元素

**第 425 名 · 7 次**　·　[力扣 703](https://leetcode.cn/problems/kth-largest-element-in-a-stream/)　·　[返回索引](#题目索引)

设计一个能持续接收新整数的数据流。给出初始数据和固定的 k，每增加一个数后，都要返回截至当前的全部数据中第 k 大的数。相同数值出现多次时按多个位置计算。

#### 输入与输出

第一行输入 k，第二行输入初始数组，第三行输入依次到达的值。空列写 []，每次添加后输出一个值。

#### 数据范围与约定

初始序列最多 24 项，后续最多 30 项。k 在一到初始长度加一之间，元素为有符号 32 位整数，允许重复。

#### 示例 1

输入

~~~text
3
4 5 8 2
3 5 10 9 4
~~~

输出

~~~text
[4, 5, 5, 8, 8]
~~~

原有 4、5、8、2。加入 3 后前三大是 8、5、4，故返回 4。再加入 5，前三大为 8、5、5，这次返回 5。

### 426 合并两个排序的链表

**第 426 名 · 7 次**　·　[力扣 LCR 142](https://leetcode.cn/problems/he-bing-liang-ge-pai-xu-de-lian-biao-lcof/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 合并两个有序链表](https://programmercarl.com/hot100/0021.merge-two-sorted-lists.html)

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

### 427 航班预订统计

**第 427 名 · 7 次**　·　[力扣 1109](https://leetcode.cn/problems/corporate-flight-bookings/)　·　[返回索引](#题目索引)

有 n 个航班，编号从 1 到 n。每条预订记录包含起始编号、结束编号和座位数，表示在起止编号之间的每个航班上都订下这么多座位，包含两个端点。求每个航班被预订的座位总数。

#### 输入与输出

第一行每条记录写三个整数，记录间用分号分隔，无记录写 []。第二行给出航班数量 n。按航班编号返回总数。

#### 数据范围与约定

1 至 48 个航班，至多 32 条记录。每条的起始、结束编号均合法且前者不大于后者，每条座位数为 1 至一百万。

#### 示例 1

输入

~~~text
1 2 10;2 3 20;2 5 25
5
~~~

输出

~~~text
[10, 55, 45, 25, 25]
~~~

航班 2 同时受到三条记录影响，合计 10 加 20 加 25 为 55。航班 3 只受后两条影响，合计 45。

### 428 数据流中的中位数

**第 428 名 · 7 次**　·　[力扣 LCR 160](https://leetcode.cn/problems/shu-ju-liu-zhong-de-zhong-wei-shu-lcof/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 数据流的中位数](https://programmercarl.com/hot100/0295.find-median-from-data-stream.html)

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

### 429 绝对差不超过限制的最长连续子数组

**第 429 名 · 7 次**　·　[力扣 1438](https://leetcode.cn/problems/longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit/)　·　[返回索引](#题目索引)

给定一个整数数组和非负限制值 limit。在一段非空连续子数组中，任意两个元素的绝对差都不能超过限制。返回满足条件的连续子数组的最大长度。

#### 输入与输出

首行给出数组，第二行输入非负限制值。输出最长合法区间的元素数。

#### 数据范围与约定

非空数组最多 48 项，数值为有符号 32 位整数。限制值至少为零，最大为 2147483647。比较极差时先转成宽整数。

#### 示例 1

输入

~~~text
8 2 4 7
4
~~~

输出

~~~text
2
~~~

8、2 的差已经超过 4，但 2、4 和 4、7 均可组成长度为 2 的合法区间。长度三的两种取法都不符合限制。

### 430 二叉树的下一个节点

**第 430 名 · 7 次 · 补充题12**　·　[力扣练习 面试题 04.06](https://leetcode.cn/problems/successor-lcci/)　·　[返回索引](#题目索引)

补充题12。力扣链接用于相关练习，输入和任务可能与本题不同。

在一棵普通二叉树中，每个节点除左右孩子外还带有指向父节点的指针。只给出其中一个节点的引用，寻找它在中序遍历中的下一个节点。若已是最后一个节点，返回空。

#### 输入与输出

第一行用层序输入二叉树，空孩子写 null。第二行输入要定位的节点值。平台连接父指针后只传入该节点，输出后继节点值或 null。

#### 数据范围与约定

非空二叉树的层序输入不超过 63 个位置，值互不相同，目标必须存在。不要求二叉搜索树的大小关系，根的父指针为空。

#### 示例 1

输入

~~~text
1 2 3 4 5 6 7
5
~~~

输出

~~~text
1
~~~

中序遍历依次为 4、2、5、1、6、3、7。节点 5 没有右子树，先向上经过 2，再从 1 的左侧返回，因此后继为 1。

### 431 K 个不同整数的子数组

**第 431 名 · 6 次**　·　[力扣 992](https://leetcode.cn/problems/subarrays-with-k-different-integers/)　·　[返回索引](#题目索引)

给定一个整数数组，统计其中恰好含有 k 种不同整数的连续非空子数组有多少个。相同数值重复出现只算一种，起止下标不同的区间需要分别计数。

#### 输入与输出

第一行输入整数数组，第二行给出正整数 k。输出满足要求的区间数，空数组写 []。

#### 数据范围与约定

至多 48 个有符号整数，1 ≤ k ≤ 64。允许 k 超过输入中的种类总数，此时没有可取的子数组。

#### 示例 1

输入

~~~text
1 2 1 2 3
2
~~~

输出

~~~text
7
~~~

1、2、1、2、3 中，右端下标依次为 0 至 4 时分别有 0、1、2、3、1 个有效起点，共计七段。

### 432 不同岛屿的数量

**第 432 名 · 6 次**　·　[力扣 694](https://leetcode.cn/problems/number-of-distinct-islands/)　·　[返回索引](#题目索引)

在由零和一组成的网格中，一表示陆地，沿上下左右相邻的陆地构成岛屿。若两个岛屿可以仅通过平移后完全重合，视为同一种形状，不允许旋转或镜像。返回不同形状的数量。

#### 输入与输出

一行输入零一矩阵，行间用分号隔开。返回形状去重后的岛屿数。

#### 数据范围与约定

网格行数和列数都在 1 至 7 之间，按四连通定义岛屿。只判断平移后的重合，形状相同但朝向不同也算不同。

#### 示例 1

输入

~~~text
1 1 0 0 0;1 1 0 0 0;0 0 0 1 1;0 0 0 1 1
~~~

输出

~~~text
1
~~~

左上与右下各有一块两行两列的正方形陆地。它们位置不同但平移后完全相同，因此只计算一种。

### 433 任务调度器

**第 433 名 · 6 次**　·　[力扣 621](https://leetcode.cn/problems/task-scheduler/)　·　[返回索引](#题目索引)

处理器每个单位时间可以执行一个任务或空闲。任务按大写字母区分，任意两个同类任务之间至少要间隔 n 个完整的时间单位，不同任务之间没有限制。给出全部任务与冷却时间，求执行完所需的最短时间。

#### 输入与输出

第一行输入连续的大写任务字母，第二行为冷却时间 n。返回包含等待时间的最短总时长。

#### 数据范围与约定

任务数最多 50，空任务用 "" 表示。只含大写英文字母。冷却时间为 0 至 50，允许重新安排全部任务的次序。

#### 示例 1

输入

~~~text
AAABBB
2
~~~

输出

~~~text
8
~~~

A 与 B 各有三个，冷却时间为二。按 A、B、空闲、A、B、空闲、A、B 执行只需八个单位，两个同类任务之间都空出了两个位置。

### 434 对链表进行插入排序

**第 434 名 · 6 次**　·　[力扣 147](https://leetcode.cn/problems/insertion-sort-list/)　·　[返回索引](#题目索引)

用插入排序整理一条单链表。按原次序逐个处理节点，把每个节点插到已经有序的部分中。返回按节点值非递减排列的链表，并让值相等的节点保持原相对顺序。

#### 输入与输出

输入一行链表节点值，空链表写 []。输出排序后的节点值序列。

#### 数据范围与约定

节点数为零至 32，值为有符号整数。只移动原节点，不另建结果节点，允许增加常数个哨兵节点。

#### 示例 1

输入

~~~text
4 2 1 3
~~~

输出

~~~text
[1, 2, 3, 4]
~~~

先把 2 插到 4 之前，再把 1 插到链表最前面，最后把 3 放在 2 和 4 之间，得到 1、2、3、4。

### 435 单词搜索 II

**第 435 名 · 6 次**　·　[力扣 212](https://leetcode.cn/problems/word-search-ii/)　·　[返回索引](#题目索引)

给定一个小写字母网格与若干不同的单词，找出所有能在网格上拼出的单词。每个单词可以从任意格出发，每步只能走到上下左右的邻格，同一次拼写不能重复使用一个格子。每个单词最多输出一次。

#### 输入与输出

首行用空格隔开网格的各行，每行内部字母连续，第二行用空格隔开单词。按词典输入次序返回所有命中的单词。

#### 数据范围与约定

网格宽高 1 至 5，至多 8 个不同单词，长度 1 至 7，总长不超过 36，均为小写字母。空词典写 []，只沿四个正方向移动。

#### 示例 1

输入

~~~text
oaan etae ihkr iflv
oath pea eat rain
~~~

输出

~~~text
[oath, eat]
~~~

从左上角 o 向右再向下可依次读出 o、a、t、h。第二行从最右侧向左读出 e、a、t。pea 与 rain 都无法按规则拼出。

### 436 删掉一个元素以后全为 1 的最长子数组

**第 436 名 · 6 次**　·　[力扣 1493](https://leetcode.cn/problems/longest-subarray-of-1s-after-deleting-one-element/)　·　[返回索引](#题目索引)

给定一个只由零和一构成的数组，必须删掉其中恰好一个元素。其余元素会依原顺序接在一起。删除之后，最长的连续全一子数组有多少项？若没有任何一则返回零。

#### 输入与输出

输入一行零一数组，返回删除一个元素后最多连续的一的数量。

#### 数据范围与约定

数组长度 1 至 64，每个元素是 0 或 1。必须删除一项，原串全为一时也不能保留原长度。

#### 示例 1

输入

~~~text
1 1 0 1
~~~

输出

~~~text
3
~~~

1、1、0、1 中删除唯一的零，左右的三项一连在一起，得到长度为三的连续段。

### 437 最佳买卖股票时机含冷冻期

**第 437 名 · 6 次**　·　[力扣 309](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-with-cooldown/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 买卖股票的最佳时机含冷冻期](https://programmercarl.com/algo/dynamic-programming/0309-best-time-to-buy-and-sell-stock-with-cooldown.html)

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

### 438 格雷编码

**第 438 名 · 6 次**　·　[力扣 89](https://leetcode.cn/problems/gray-code/)　·　[返回索引](#题目索引)

给定位数 n，生成长度为二的 n 次幂的循环格雷编码。序列必须从零开始，包含全部 n 位非负整数且不重复。任意相邻两项以及最后一项与第一项之间，都恰好只有一个二进制位不同。

#### 输入与输出

输入正整数 n。输出十进制整数序列。本课使用标准的镜像格雷码顺序。

#### 数据范围与约定

演示位数为 1 至 7，输出 2ⁿ 个不同整数，范围为零到 2ⁿ−1。末项与首项也必须只差一位。

#### 示例 1

输入

~~~text
2
~~~

输出

~~~text
[0, 1, 3, 2]
~~~

两位编码为 00、01、11、10，对应 0、1、3、2。连续两项各变一位，最后的 10 回到 00 也只改变一位。

### 439 分裂二叉树的最大乘积

**第 439 名 · 6 次**　·　[力扣 1339](https://leetcode.cn/problems/maximum-product-of-splitted-binary-tree/)　·　[返回索引](#题目索引)

给出一棵至少有两个节点的正整数二叉树。删除其中一条父子边后，树分为两个连通部分。求两部分节点值之和的乘积所能达到的最大值，选定最大值以后再对 1000000007 取余。

#### 输入与输出

一行输入层序树，缺失孩子用 null。输出最大乘积对 1000000007 的余数。

#### 数据范围与约定

至少两个节点，输入不超过 63 个层序位置。每个值为 1 至 10000。先用 64 位整数比较实际乘积，最后再取余。

#### 示例 1

输入

~~~text
1 2 3 4 5 6
~~~

输出

~~~text
110
~~~

整树节点和为 21。断开 1 与 2 之间的边，左侧子树和为 11，另一部分和为 10，乘积为 110。

### 440 重复的DNA序列

**第 440 名 · 6 次**　·　[力扣 187](https://leetcode.cn/problems/repeated-dna-sequences/)　·　[返回索引](#题目索引)

给定一条仅由 A、C、G、T 构成的字符串，在其中寻找至少出现两次的、长度恰好为十的连续片段。相邻匹配允许相互重叠。每个符合条件的片段只返回一次，本课按第二次出现的先后次序输出。

#### 输入与输出

输入一行仅含四种大写字母的字符串，空串写 ""。输出出现过至少两次的十字符片段。

#### 数据范围与约定

输入长度 0 至 64，字母限 A、C、G、T。窗口宽度固定为十，出现次数按不同起始下标统计，重叠也计入。

#### 示例 1

输入

~~~text
AAAAACCCCCAAAAACCCCCCAAAAAGGGTTT
~~~

输出

~~~text
[AAAAACCCCC, CCCCCAAAAA]
~~~

AAAAACCCCC 和 CCCCCAAAAA 都有两次完整出现。前者第二次匹配较早，因此先输出。

### 441 为运算表达式设计优先级

**第 441 名 · 6 次**　·　[力扣 241](https://leetcode.cn/problems/different-ways-to-add-parentheses/)　·　[返回索引](#题目索引)

给出一条由非负整数及加、减、乘三种二元运算符组成的表达式。通过添加括号确定所有可能的运算顺序，返回每种完整括号结构的计算结果。不同结构即便得到相同结果也要全部保留。

#### 输入与输出

输入一行无空格的表达式，不含原有括号。按最外层运算符从左到右递归枚举，输出全部结果。

#### 数据范围与约定

1 至 6 个无多余前导零的整数，每个介于 0 和 99 之间。只使用 +、-、*，不含一元负号，结果使用 64 位整数。

#### 示例 1

输入

~~~text
2-1-1
~~~

输出

~~~text
[2, 0]
~~~

2−1−1 有两种根运算位置。先算右边得到 2−(1−1) 为 2，先算左边得到 (2−1)−1 为 0。

### 442 验证二叉树的前序序列化

**第 442 名 · 6 次**　·　[力扣 331](https://leetcode.cn/problems/verify-preorder-serialization-of-a-binary-tree/)　·　[返回索引](#题目索引)

用前序遍历序列表示二叉树，非空节点写整数，空孩子写 #，各项用英文逗号分开。判断给出的序列是否恰好能描述一棵完整二叉树，要求不真正构造节点。一个 # 本身是合法空树。

#### 输入与输出

输入一行序列，不含空格。整数或 # 之间以逗号分隔，输出 true 或 false。

#### 数据范围与约定

序列最多 48 项、总长至多 150。节点标记为一至九位整数或 #，允许负数。输入项格式合法，重点判断树结构是否完整。

#### 示例 1

输入

~~~text
9,3,4,#,#,1,#,#,2,#,6,#,#
~~~

输出

~~~text
true
~~~

9 的左右子树从 3 和 2 开始。每个非空节点都能读到左右两个孩子的位置，最后一个 # 恰好填完所有空位，序列合法。

### 443 最长的斐波那契子序列的长度

**第 443 名 · 6 次**　·　[力扣 873](https://leetcode.cn/problems/length-of-longest-fibonacci-subsequence/)　·　[返回索引](#题目索引)

给定一个严格递增的正整数数组。保留原有顺序选出若干项，使第三项开始每项都等于前两项之和。返回这种斐波那契式子序列的最大长度。若无法选出至少三项则返回零。

#### 输入与输出

输入一行严格递增的正整数，空数组写 []。输出最长长度，至少需要三项才算成功。

#### 数据范围与约定

至多 20 个严格递增的正整数，每项最多十亿。所选元素不需连续，但不能打乱原有次序。

#### 示例 1

输入

~~~text
1 2 3 4 5 6 7 8
~~~

输出

~~~text
5
~~~

从 1 到 8 的序列可以选出 1、2、3、5、8，每一项都是前两项之和，因此最长长度为 5。

### 444 链表随机节点

**第 444 名 · 6 次**　·　[力扣 382](https://leetcode.cn/problems/linked-list-random-node/)　·　[返回索引](#题目索引)

给定一条非空单链表，从所有节点中等概率抽取一个并返回它的值。若多个节点保存相同的数，也按不同节点分别计算机会。演示中把每一步的随机选择写入输入，便于倒退、重放和切换语言。

#### 输入与输出

第一行输入节点值，第二行输入相同长度的抽签序列。第 i 项从 0 到 i−1 中均匀抽取，i 从 1 开始。抽到零时改选当前节点。输出最终的值。

#### 数据范围与约定

链表由 1 至 48 个有符号整数节点组成。每个节点对应一个签号。随机输入会独立生成各项合法签号，手动输入可复现实验。

#### 示例 1

输入

~~~text
10 20 30 40
0 1 0 3
~~~

输出

~~~text
30
~~~

第一次必选 10，第二次签号为 1 保持不变，第三次抽到零改选 30，第四次没有替换。因此结果是 30。

### 445 优势洗牌

**第 445 名 · 6 次**　·　[力扣 870](https://leetcode.cn/problems/advantage-shuffle/)　·　[返回索引](#题目索引)

给出长度相同的两个数组 a 和 b，允许重新排列 a。某个位置上重新排列后的值严格大于 b 的对应值，就获得一分。返回使总分尽可能高的一种排列。不同的最优排列都有效。

#### 输入与输出

两行分别给出 a 和 b。输出重新排列后的 a，不能改变 b 的次序。

#### 数据范围与约定

两列长度相同，为 1 至 28，数值介于零和十亿之间，可以有重复。只有严格大于才得分，允许输出不同的最优排列。

#### 示例 1

输入

~~~text
2 7 11 15
1 10 4 11
~~~

输出

~~~text
[2, 11, 7, 15]
~~~

把第一列排成 2、11、7、15，分别超过第二列的 1、10、4、11，四个位置都得分。

### 446 寻找重复的子树

**第 446 名 · 6 次**　·　[力扣 652](https://leetcode.cn/problems/find-duplicate-subtrees/)　·　[返回索引](#题目索引)

给定一棵可以含重复数值的二叉树，找出所有出现至少两次的子树。同一种子树的所有节点值、左右结构都必须相同。每一种重复子树只返回一个根节点，不因第三次出现而重复返回。

#### 输入与输出

输入一行层序树，空孩子写 null。输出按后序中第二次发现的次序列出各重复子树的层序序列，空树用 []。

#### 数据范围与约定

层序树最多 63 个位置，允许负数及重复值。左、右孩子不能互换，所有空指针都保留在结构比较中。

#### 示例 1

输入

~~~text
1 2 3 4 null 2 4 null null 4
~~~

输出

~~~text
[[4], [2, 4]]
~~~

叶子 4 有三个副本，带左孩子 4 的节点 2 有两个。因而只返回 [4] 和 [2,4] 两种结构。

### 447 摆动序列

**第 447 名 · 6 次**　·　[力扣 376](https://leetcode.cn/problems/wiggle-subsequence/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 摆动序列](https://programmercarl.com/algo/greedy/0376-wiggle-subsequence.html)

在一个整数数组中选取下标严格递增的若干元素。若相邻项的差依次严格正负交替或者严格负正交替，这就是摆动子序列。相等相邻项不能产生摆动。求可选出的最大长度。

#### 输入与输出

输入一行整数，空数组写 []。返回最长摆动子序列的元素数。

#### 数据范围与约定

数组最多 36 项，每项为有符号 32 位整数。单个元素本身是长度为一的摆动序列，长度二时要求两项不同。

#### 示例 1

输入

~~~text
1 7 4 9 2 5
~~~

输出

~~~text
6
~~~

1、7、4、9、2、5 相邻变化依次为上、下、上、下、上，整列都可保留，得到六项。

### 448 石子游戏

**第 448 名 · 6 次**　·　[力扣 877](https://leetcode.cn/problems/stone-game/)　·　[返回索引](#题目索引)

一排石子有偶数堆，每堆数量为正，所有石子总数是奇数。两人轮流取走当前最左或最右的一整堆，取完后获得石子较多的人胜。双方都采取最优策略，判断先手能否获胜。

#### 输入与输出

输入一行各堆石子数，输出 true 或 false。先手与后手每轮各自只能取一端的一整堆。

#### 数据范围与约定

堆数为不超过 16 的正偶数，每堆 1 至十万颗，石子总数为奇数，保证没有平局。

#### 示例 1

输入

~~~text
5 3 4 5
~~~

输出

~~~text
true
~~~

原下标为偶数的两堆共有 9 颗，奇数下标共有 8 颗。先手可始终保留拿到原偶数下标的策略，以 9 比 8 获胜。

### 449 水壶问题

**第 449 名 · 6 次**　·　[力扣 365](https://leetcode.cn/problems/water-and-jug-problem/)　·　[返回索引](#题目索引)

有两个容量分别为 a 和 b 的水壶，最初都为空，可以任意装满一壶、倒空一壶，或从一壶向另一壶倒水直到前者空或后者满。判断能否让两个壶中的水量合计恰好为目标值。

#### 输入与输出

分三行输入 a、b 和目标 target。返回 true 或 false。目标可分布在两壶中。

#### 数据范围与约定

为完整展示搜索状态，每个水壶容量为 1 至 24。目标是零至一百的整数。可使用无限水源并可任意倒掉整壶水。

#### 示例 1

输入

~~~text
3
5
4
~~~

输出

~~~text
true
~~~

容量为 3 和 5 时，先装满 5 倒入 3，余 2。把 3 倒空，再倒入这 2，重新装满 5 并补满 3，5 中就剩 4，最后倒空 3。

### 450 分割数组

**第 450 名 · 6 次**　·　[力扣 915](https://leetcode.cn/problems/partition-array-into-disjoint-intervals/)　·　[返回索引](#题目索引)

将整数数组切成两个非空连续部分，要求左半部分的每个值都不大于右半部分的每个值。输入保证至少有一种合法切法，求左半部分尽可能短时的长度。

#### 输入与输出

输入一行数组，输出最短合法左半部分的长度。可以在相等值之间切开。

#### 数据范围与约定

数组长度 2 至 64，元素为有符号 32 位整数。必须至少有一个切点能使左边最大值不大于右边最小值。

#### 示例 1

输入

~~~text
5 0 3 8 6
~~~

输出

~~~text
3
~~~

取前 3 项 5、0、3 时左段最大值为 5，后段最小值为 6。更早切开都会把 0 或 3 留在右侧，不能满足条件。

### 451 第 K 个最小的素数分数

**第 451 名 · 6 次**　·　[力扣 786](https://leetcode.cn/problems/k-th-smallest-prime-fraction/)　·　[返回索引](#题目索引)

一个严格递增数组的第一项是 1，其余各项为互异的素数。对所有下标 i 小于 j 的组合构造分数 arr[i]/arr[j]。将这些分数按数值从小到大排列，返回第 k 个分数的分子与分母。

#### 输入与输出

第一行输入以 1 开头的递增数组，第二行输入从 1 开始的排名 k。返回 [分子, 分母]。

#### 数据范围与约定

长度为 2 至 14，首项为 1，之后是小于等于 30000 的递增素数。k 在 1 至 n(n−1)/2 之间，排序不使用浮点近似。

#### 示例 1

输入

~~~text
1 2 3 5
3
~~~

输出

~~~text
[2, 5]
~~~

全部分数依次为 1/5、1/3、2/5、1/2、3/5、2/3，排在第三位的分数是 2/5。

### 452 股票的最大利润

**第 452 名 · 6 次**　·　[力扣 LCR 188](https://leetcode.cn/problems/gu-piao-de-zui-da-li-run-lcof/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 买卖股票的最佳时机](https://programmercarl.com/algo/dynamic-programming/0121-best-time-to-buy-and-sell-stock.html)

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

### 453 可获得的最大点数

**第 453 名 · 5 次**　·　[力扣 1423](https://leetcode.cn/problems/maximum-points-you-can-obtain-from-cards/)　·　[返回索引](#题目索引)

一排卡牌各自写有正整数点数。每次只能从当前最左或最右端拿走一张牌，总共必须取 k 张。两端可以交替选择，求拿到的点数总和的最大值。

#### 输入与输出

第一行输入从左到右的牌面点数，第二行输入取牌数 k。输出最大的点数和。

#### 数据范围与约定

卡牌数量 1 至 60，每张的点数是 1 至一百万的整数。k 从零至全部张数，不能跳过端点直接取牌。

#### 示例 1

输入

~~~text
1 2 3 4 5 6 1
3
~~~

输出

~~~text
12
~~~

连续从右边拿走 1、6、5，可以得到 12 分。其他分配左端和右端数量的取法都不超过这个值。

### 454 粉刷房子

**第 454 名 · 5 次**　·　[力扣 256](https://leetcode.cn/problems/paint-house/)　·　[返回索引](#题目索引)

一排房子都要粉刷为红、蓝、绿三种颜色之一。每座房子使用每种颜色的费用已给出，紧邻的两座不能使用相同颜色，求全部粉刷完毕的最低总费用。

#### 输入与输出

每行费用按红、蓝、绿顺序输入，房子之间用分号分隔。没有房子时写 []。输出最低费用。

#### 数据范围与约定

最多 24 座房子，每座恰有三种正整数费用，每项至多十万。只对直接相邻的两座房子限制颜色。

#### 示例 1

输入

~~~text
17 2 17;16 16 5;14 3 19
~~~

输出

~~~text
10
~~~

依次使用蓝、绿、蓝，费用为 2、5、3，相邻颜色均不同，总费用为 10。

### 455 子树的最大平均值

**第 455 名 · 5 次**　·　[力扣 1120](https://leetcode.cn/problems/maximum-average-subtree/)　·　[返回索引](#题目索引)

给出一棵节点值非负的非空二叉树。任选一个节点，把它及其全部后代组成的子树中所有节点的平均值称作该子树的平均值。返回所有非空子树中最大的平均值。

#### 输入与输出

一行输入层序节点值，空孩子写 null。输出最高平均值，显示六位小数。

#### 数据范围与约定

层序最多 63 个位置，至少有一个节点，节点值为零至一百万。最终输出保留六位小数，比较时使用完整精度。

#### 示例 1

输入

~~~text
5 6 1
~~~

输出

~~~text
6.000000
~~~

整棵树的平均值是 (5+6+1)/3，即 4，单个叶子 6 的平均值为 6，比其余两种选择都高。

### 456 H 指数

**第 456 名 · 5 次**　·　[力扣 274](https://leetcode.cn/problems/h-index/)　·　[返回索引](#题目索引)

一位研究者的每篇论文都有一个非负的引用次数。H 指数是满足以下条件的最大整数 h，即至少有 h 篇论文各自被引用了不少于 h 次。给定无序的引用次数数组，求 H 指数。

#### 输入与输出

输入一行各论文引用次数，空数组写 []。输出非负整数 h。

#### 数据范围与约定

论文数最多 60，每篇引用数为零至十亿，允许多个论文的引用次数相同。H 指数不可能大于论文总数。

#### 示例 1

输入

~~~text
3 0 6 1 5
~~~

输出

~~~text
3
~~~

引用数为 3、6、5 的三篇论文均至少被引用三次，但只有两篇至少被引用四次，所以 H 指数为 3。

### 457 规划兼职工作

**第 457 名 · 5 次**　·　[力扣 1235](https://leetcode.cn/problems/maximum-profit-in-job-scheduling/)　·　[返回索引](#题目索引)

每份兼职都有开始时间、结束时间与报酬。你可以从中选择若干份，但同一时刻只能做一份工作。上一份结束的时刻可以立刻开始下一份，求能获得的最大报酬总和。

#### 输入与输出

三行依次输入同一批工作的开始时间、结束时间和报酬，各数组按下标一一对应。无工作时三行都写 []。

#### 数据范围与约定

最多 30 份工作，时间和报酬在零至一百万之间，每份的结束时刻严格晚于开始时刻。区间右端允许与下一份工作的起点重合。

#### 示例 1

输入

~~~text
1 2 3 3
3 4 5 6
50 10 40 70
~~~

输出

~~~text
120
~~~

选择 1 至 3 的工作收入 50，再接上 3 至 6 的工作收入 70，时间不冲突，总报酬为 120。

### 458 二进制矩阵中的最短路径

**第 458 名 · 5 次**　·　[力扣 1091](https://leetcode.cn/problems/shortest-path-in-binary-matrix/)　·　[返回索引](#题目索引)

在一个正方形零一网格中，零是可以进入的空格，一表示不可通过的障碍。从左上走到右下，每步可走到上下左右或斜对角的八个邻居。返回经过格子的最少数量，无法到达时返回 −1。

#### 输入与输出

一行输入方形网格，行间用分号隔开。路径长度包含起点和终点两格。

#### 数据范围与约定

正方形边长为 1 至 8。八个方向均可移动，只要求目标格为空。起点或终点被挡住时直接无解。

#### 示例 1

输入

~~~text
0 1;1 0
~~~

输出

~~~text
2
~~~

左上与右下都是空格，可以直接沿对角线移动。共经过两格，所以最短长度为 2。

### 459 查找常用字符

**第 459 名 · 5 次**　·　[力扣 1002](https://leetcode.cn/problems/find-common-characters/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 查找常用字符](https://programmercarl.com/algo/other/1002-find-common-characters.html)

给出若干个小写英文单词，找出每个单词中都出现的字符。如果某个字符在所有单词里都至少出现若干次，应当返回相应数量的副本。本课按字母顺序排列结果。

#### 输入与输出

一行输入空格分开的非空单词，至少一个。返回由单字符字符串组成的列表，允许同一项重复。

#### 数据范围与约定

单词个数为 1 至 10，每个长度为 1 至 20，字符只使用小写英文字母。结果按字母表顺序输出。

#### 示例 1

输入

~~~text
bella label roller
~~~

输出

~~~text
[e, l, l]
~~~

bella、label、roller 都包含至少一个 e 和两个 l。其他字母并非每个单词都有，所以输出 e、l、l。

### 460 丑数

**第 460 名 · 5 次**　·　[力扣 263](https://leetcode.cn/problems/ugly-number/)　·　[返回索引](#题目索引)

若一个正整数的全部质因数都属于 2、3、5，就称它为丑数。数字一不含任何质因数，也符合要求。给出一个有符号整数，判断它是不是丑数。

#### 输入与输出

输入一行整数，输出 true 或 false。非正数一律返回 false。

#### 数据范围与约定

输入为有符号 32 位整数。只有正整数可能满足，数字一为真，零与负数为假。

#### 示例 1

输入

~~~text
6
~~~

输出

~~~text
true
~~~

6 可以先整除 2 再整除 3，最后得到 1，没有留下其他因子，因此它满足要求。

### 461 移除无效的括号

**第 461 名 · 5 次**　·　[力扣 1249](https://leetcode.cn/problems/minimum-remove-to-make-valid-parentheses/)　·　[返回索引](#题目索引)

一个字符串包含小写英文字母和两种圆括号。只可以删除括号，所有字母及其先后次序必须保留。请删除尽可能少的括号，使留下的括号能够按顺序正确匹配，返回任意一个最短删除方案得到的字符串。

#### 输入与输出

输入一行小写字母与圆括号，空串写 ""。返回删除后的字符串，若有多种合法最简结果都可接受。

#### 数据范围与约定

字符串长度至多 64，仅含小写英文字母和圆括号。不同解法选择保留的括号位置可能不同，必要删除数必须相同。

#### 示例 1

输入

~~~text
lee(t(c)o)de)
~~~

输出

~~~text
lee(t(c)o)de
~~~

lee(t(c)o)de) 最末尾的右括号没有可以匹配的左括号，只删这个括号即可得到 lee(t(c)o)de。

### 462 统计封闭岛屿的数目

**第 462 名 · 5 次**　·　[力扣 1254](https://leetcode.cn/problems/number-of-closed-islands/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 统计封闭岛屿的数目](https://programmercarl.com/algo/other/1254-number-of-closed-islands.html)

在一个零一矩阵中，零表示陆地，一表示水域。上下左右相连的陆地构成一座岛。若整座岛没有任何格子触及矩阵边界，则算作封闭岛屿。请统计封闭岛屿的数量。

#### 输入与输出

输入一行矩阵，列用空格分开，行用分号分开。输出封闭岛屿数。注意本题用零表示陆地。

#### 数据范围与约定

行数和列数都在 1 至 7 之间。只允许上下左右连通，斜角接触不连通。触及边界的整座岛都不能计入。

#### 示例 1

输入

~~~text
1 1 1;1 0 1;1 1 1
~~~

输出

~~~text
1
~~~

中间唯一的陆地格被四周水面包围，整座岛都不在边界，因此有一座封闭岛。

### 463 子集 II

**第 463 名 · 5 次**　·　[力扣 90](https://leetcode.cn/problems/subsets-ii/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 子集 II](https://programmercarl.com/algo/backtracking/0090-subsets-ii.html)

给出一个可能包含重复整数的数组。请列出所有不同的子集，包括空集。子集中的值按出现次数选取，每个输入位置最多用一次。即使不同位置选出了相同内容，也只保留一份。

#### 输入与输出

一行输入整数，空数组写 []。输出所有唯一子集，每个子集内部按非递减顺序列出。

#### 数据范围与约定

数组至多 8 项，值的绝对值不超过一百万。子集可以包含多个相同的值，但不能超出它在原数组中的出现次数。

#### 示例 1

输入

~~~text
1 2 2
~~~

输出

~~~text
[[], [1], [2], [1, 2], [2, 2], [1, 2, 2]]
~~~

输入含一个 1 和两个 2。1 可取零或一份，2 可取零、一或两份，所以共有二乘三等于六个不同子集。

### 464 三角形的最大周长

**第 464 名 · 5 次**　·　[力扣 976](https://leetcode.cn/problems/largest-perimeter-triangle/)　·　[返回索引](#题目索引)

给定若干根长度为正整数的线段，从中选取三根组成面积大于零的三角形，返回所有可行三角形的最大周长。如果没有任何三个长度可以组成非退化三角形，就返回零。

#### 输入与输出

一行输入所有线段长度，空数组写 []。输出最大周长，每个位置最多选择一次。

#### 数据范围与约定

至多 20 根线段，每根长度从 1 到十亿。周长以 64 位整数计，刚好排成直线的三条边不算合法。

#### 示例 1

输入

~~~text
2 1 2
~~~

输出

~~~text
5
~~~

取 2、1、2 时两条较短边相加为 3，严格大于 2，因此可以组成周长为 5 的三角形。

### 465 最低票价

**第 465 名 · 5 次**　·　[力扣 983](https://leetcode.cn/problems/minimum-cost-for-tickets/)　·　[返回索引](#题目索引)

已知一年中计划出行的日期，数组中的日期严格递增。可以买到有效期为连续 1 天、7 天、30 天的三种通票，购票当天算第一天。要覆盖所有指定的出行日期，求最低总票价。

#### 输入与输出

第一行是出行日期，第二行按日票、周票、三十天票的顺序给出三个价格。没有出行日期时第一行写 []。

#### 数据范围与约定

出行日期为 1 至 365 内互异的递增整数，演示至多 32 个出行日。每种票价都是 1 至十万的整数，可在出行当天购买。

#### 示例 1

输入

~~~text
1 4 6 7 8 20
2 7 15
~~~

输出

~~~text
11
~~~

第 1 天买日票，在第 4 天买周票覆盖第 4 至 10 天，最后在第 20 天再买日票，花费 2 加 7 加 2 为 11。

### 466 给单链表加一

**第 466 名 · 5 次**　·　[力扣 369](https://leetcode.cn/problems/plus-one-linked-list/)　·　[返回索引](#题目索引)

一条非空单链表从头到尾按高位到低位存储一个非负十进制整数，每个节点只有一位。请给这个整数加一，返回表示新结果的链表。不能把整条链表先转换为机器整数。

#### 输入与输出

输入一行从最高位到最低位的数字，空格分隔。返回加一后的数字链表，必要时增加新的最高位。

#### 数据范围与约定

节点数 1 至 48，每个值是零至九之间的数字。除单独的零外不能有前导零，可能需要在头部进一位。

#### 示例 1

输入

~~~text
1 2 9
~~~

输出

~~~text
[1, 3, 0]
~~~

1、2、9 表示 129，末位九进一变零，下一位从 2 变成 3，结果表示为 1、3、0。

### 467 单调递增的数字

**第 467 名 · 5 次**　·　[力扣 738](https://leetcode.cn/problems/monotone-increasing-digits/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 单调递增的数字](https://programmercarl.com/algo/greedy/0738-monotone-increasing-digits.html)

给定一个非负整数 n，找出不超过它的最大整数，使这个整数从左到右的十进制各位数字单调不下降。相邻两位可以相等，结果是一个整数，不需要保留前导零。

#### 输入与输出

输入一行非负整数，返回满足条件的最大值。

#### 数据范围与约定

输入从 0 至 1000000000。单调指低位数字必须不小于紧邻的高位数字。允许结果为零。

#### 示例 1

输入

~~~text
332
~~~

输出

~~~text
299
~~~

332 的第二个 3 大于末位 2，降低第二位后又会造成第一位大于第二位，因此最终首位降为 2，后两位填成 9，得到 299。

### 468 岛屿的周长

**第 468 名 · 5 次**　·　[力扣 463](https://leetcode.cn/problems/island-perimeter/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 岛屿的周长](https://programmercarl.com/algo/other/0463-island-perimeter.html)

一幅方格地图用一表示陆地、零表示水域，每个格子的边长为一。陆地格与水域或地图外部接触的边构成海岸线，两个相邻陆地之间的公共边不计。请计算陆地总周长。

#### 输入与输出

输入零一矩阵，行与行之间用分号。输出陆地和水域或地图外部相邻的单位边总数。

#### 数据范围与约定

网格长宽均为 1 至 8。原题为无内湖的单岛，本课也支持计算多块陆地以及所有与零相邻的边界。

#### 示例 1

输入

~~~text
0 1 0 0;1 1 1 0;0 1 0 0;1 1 0 0
~~~

输出

~~~text
16
~~~

十字形岛屿共有七个陆地格，有六条相邻陆地的公共边。先算 28 条边，再扣除两倍的六条公共边，剩 16。

### 469 最长同值路径

**第 469 名 · 5 次**　·　[力扣 687](https://leetcode.cn/problems/longest-univalue-path/)　·　[返回索引](#题目索引)

给定一棵二叉树，寻找一条路径，使路径上的节点值全都相同。路径可以从任意节点开始和结束，不一定经过根节点，每条边最多走一次。返回最长路径的边数。

#### 输入与输出

输入一行二叉树层序值，缺失的孩子写 null，空树写 []。返回相同值路径的最大边数。

#### 数据范围与约定

允许重复值与空树，层序至多 63 个位置。长度按边计，所以单个节点的贡献为零。

#### 示例 1

输入

~~~text
5 4 5 1 1 null 5
~~~

输出

~~~text
2
~~~

根 5 的右边连着两个值同样是 5 的节点，三点之间有两条边。左子树虽有两个 1，它们中间的 4 使路径无法连通。

### 470 最小区间

**第 470 名 · 5 次**　·　[力扣 632](https://leetcode.cn/problems/smallest-range-covering-elements-from-k-lists/)　·　[返回索引](#题目索引)

给定若干条非递减整数列表，寻找长度最小的闭区间，使每条列表都至少有一个元素在区间内。长度用右端减左端衡量，若有多个最短区间，选择左端更小的那个。

#### 输入与输出

同一列表内的数用空格隔开，列表之间用分号分隔，长度可以不同。输出 [左端, 右端]。

#### 数据范围与约定

列表数为 1 至 8，每条至少有一个整数，所有列表总长至多 52。各行非递减，数值绝对值至多一亿。

#### 示例 1

输入

~~~text
4 10 15 24 26;0 9 12 20;5 18 22 30
~~~

输出

~~~text
[20, 24]
~~~

区间 [20,24] 包含第一列的 24、第二列的 20 和第三列的 22。不存在更短且覆盖全部三列的区间。

### 471 二叉树剪枝

**第 471 名 · 5 次**　·　[力扣 814](https://leetcode.cn/problems/binary-tree-pruning/)　·　[返回索引](#题目索引)

给你一棵每个节点值只能是零或一的二叉树。删除所有不含一的子树，再返回剩下的树。子树的范围包括它的根和全部后代，原树中包含任何一个一的祖先都需要保留。

#### 输入与输出

一行输入层序树，空孩子写 null，空树写 []。输出剪枝后仍可达节点的层序结果。

#### 数据范围与约定

节点值限定为零或一，层序最多 63 个位置，允许空树。若整棵树不含一，返回空树。

#### 示例 1

输入

~~~text
1 null 0 0 1
~~~

输出

~~~text
[1, null, 0, null, 1]
~~~

根节点 1 的右孩子为 0，但它的右侧仍有 1，所以这个 0 要保留。左侧不含 1 的零叶节点会被删除。

### 472 除法求值

**第 472 名 · 5 次**　·　[力扣 399](https://leetcode.cn/problems/evaluate-division/)　·　[返回索引](#题目索引)

已知若干变量之间的除法等式，每个等式给出两个变量名及正数比值。对于一批查询，计算前一个变量除以后一个变量的结果。若某个变量没有出现，或已有关系无法推出这个比值，返回 −1。

#### 输入与输出

共三行。首行按“被除数 除数”依次给出等式中的名字，第二行按顺序给出各比值，第三行给出查询变量对。每个答案保留六位小数。按双精度计算值舍入，恰好居中时末位取偶数。

#### 数据范围与约定

1 至 8 条相互一致的等式，比值在 0.1 至 10 之间，查询至多 10 组。变量名由 1 至 8 个英文字母或数字组成。未知变量与自身相除仍返回 −1。

#### 示例 1

输入

~~~text
a b b c
2 3
a c b a a e a a x x
~~~

输出

~~~text
[6.000000, 0.500000, -1.000000, 1.000000, -1.000000]
~~~

已知 a/b 为 2、b/c 为 3，所以 a/c 为 6，b/a 为 0.5。a/a 等于一，但从未定义的 x 即使与自身相除也返回负一。

### 473 N皇后 II

**第 473 名 · 5 次**　·　[力扣 52](https://leetcode.cn/problems/n-queens-ii/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · N皇后 II](https://programmercarl.com/algo/other/0052-n-queens-ii.html)

在 n 行 n 列的棋盘上放置 n 个皇后，任意两枚都不能位于同一行、同一列或同一条斜线。请返回所有不同合法布局的数量，不需要列出每一张棋盘。

#### 输入与输出

输入棋盘边长 n，返回完整布局总数。旋转或镜像后只要落子位置不同就分别计算。

#### 数据范围与约定

边长为 1 至 9，每行选一个位置。搜索较大棋盘时可折叠重复分支，最终数量来自完整搜索。

#### 示例 1

输入

~~~text
4
~~~

输出

~~~text
2
~~~

四行棋盘按从零开始的列号，可以依次选择 [1,3,0,2] 或 [2,0,3,1]，两种布局互为镜像，计数为二。

### 474 平方数之和

**第 474 名 · 5 次**　·　[力扣 633](https://leetcode.cn/problems/sum-of-square-numbers/)　·　[返回索引](#题目索引)

给定非负整数 c，判断是否存在两个整数，使它们的平方和刚好等于 c。两个数可以相等，也允许其中一个或两个为零，只需回答这种表示是否存在。

#### 输入与输出

输入一行整数 c。输出 true 或 false。

#### 数据范围与约定

输入为 0 至 2147483647。比较平方和时使用 64 位整数。很大的输入可以折叠重复比较，最终判定仍按完整循环计算。

#### 示例 1

输入

~~~text
5
~~~

输出

~~~text
true
~~~

5 可以写成 1 的平方加上 2 的平方，所以返回 true。

### 475 单词的压缩编码

**第 475 名 · 5 次**　·　[力扣 820](https://leetcode.cn/problems/short-encoding-of-words/)　·　[返回索引](#题目索引)

把一组小写单词编码到一个由若干段“单词加结束标记 #”拼成的参考串中。每个原单词可从参考串的某个下标开始，连续读到下一个 # 为止。多个词可以共用后缀。求可能的最短参考串长度。

#### 输入与输出

输入一行空格隔开的非空单词，空列表写 []。返回含全部结束标记的最小长度。

#### 数据范围与约定

至多 14 个单词，每个长 1 至 14，总长不超过 72，均为小写字母。允许重复的词共用同一个起始位置。

#### 示例 1

输入

~~~text
time me bell
~~~

输出

~~~text
10
~~~

time#bell# 的长度为 10。从 time 的第三个字符 m 读到第一个 # 就能得到 me，所以无需再单独写入 me。

### 476 删除字符串中的所有相邻重复项 II

**第 476 名 · 5 次**　·　[力扣 1209](https://leetcode.cn/problems/remove-all-adjacent-duplicates-in-string-ii/)　·　[返回索引](#题目索引)

给定一个小写字符串和整数 k。每当有连续 k 个相同字符时，就可以删除这 k 个字符，让左右剩余部分重新相接。重复执行直到不能继续删除，返回最终的字符串。

#### 输入与输出

第一行输入字符串，第二行输入整数 k。空串写 ""。连续超过 k 个相同字符时每次只删 k 个。

#### 数据范围与约定

文本长度至多 64，仅包含小写字母，2 ≤ k ≤ 100。允许多轮连锁删除，返回不能再消去任何一组的结果。

#### 示例 1

输入

~~~text
deeedbbcccbdaa
3
~~~

输出

~~~text
aa
~~~

先去掉 eee 和 ccc，原来的多个 b、d 随后能跨过已删除的部分重新连成三项。所有可删组依次消失后剩 aa。

### 477 翻转URL字符串里的单词

**第 477 名 · 5 次 · 补充题11**　·　[力扣练习 151](https://leetcode.cn/problems/reverse-words-in-a-string/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 反转字符串中的单词](https://programmercarl.com/algo/string/0151-reverse-words-in-a-string.html)

补充题11。力扣链接用于相关练习，输入和任务可能与本题不同。

输入一行以完整字符片段 %20 分隔单词的 URL 文本。把单词次序反转，保留每个单词内部的字符次序和其他编码。首尾以及连续的 %20 不产生空单词，输出单词间只保留一个 %20。

#### 输入与输出

输入一行文本，输出反转后的文本。空串写 ""。只把连续三个字符 %、2、0 作为一个完整分隔符。

#### 数据范围与约定

输入长度至多 80 个 UTF-16 代码单元。只对字面量 %20 分词，不解码其他百分号组合，不对单词本身做改写。

#### 示例 1

输入

~~~text
hello%20world%20java
~~~

输出

~~~text
java%20world%20hello
~~~

原始三段为 hello、world、java。逆序连接得到 java%20world%20hello，单词本身没有被反向写出。

### 478 分割回文串 II

**第 478 名 · 5 次**　·　[力扣 132](https://leetcode.cn/problems/palindrome-partitioning-ii/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 分割回文串 II](https://programmercarl.com/algo/other/0132-palindrome-partitioning-ii.html)

把一个字符串沿相邻字符之间的缝隙切开，使每段从前往后和从后往前读都一样。求满足要求的最少切割次数。整个字符串本身为回文时不必切割。

#### 输入与输出

输入一行小写字母，返回最少要切几次。用 "" 表示空串，约定其结果为 0。

#### 数据范围与约定

输入仅包含小写英文字母，长度不超过 32。每段必须连续且非空，单个字符本身也是回文。

#### 示例 1

输入

~~~text
aab
~~~

输出

~~~text
1
~~~

aab 在第二个 a 和 b 之间切一刀，得到 aa 和 b，二者都是回文。原串并非回文，至少需要这一刀。

### 479 同构字符串

**第 479 名 · 5 次**　·　[力扣 205](https://leetcode.cn/problems/isomorphic-strings/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 同构字符串](https://programmercarl.com/algo/other/0205-isomorphic-strings.html)

两个字符串如果能通过固定的一对一字符替换互相转化，就称为同构。相同字符必须映到同一字符，不同字符不能映到同一字符。允许某个字符仍映到自身。判断给定字符串是否同构。

#### 输入与输出

分两行输入文本，空串用 "" 表示。按相同位置配对，不允许重新排列字符。

#### 数据范围与约定

每个字符串不超过 56 个 UTF-16 代码单元。区分大小写，逐个代码单元映射，长度不等时一定不能同构。

#### 示例 1

输入

~~~text
egg
add
~~~

输出

~~~text
true
~~~

egg 可以按 e 对应 a、g 对应 d 替换为 add。两次出现的 g 对应同一个 d，且没有两个不同字符挤到同一位置。

### 480 字符串中的第一个唯一字符

**第 480 名 · 5 次**　·　[力扣 387](https://leetcode.cn/problems/first-unique-character-in-a-string/)　·　[返回索引](#题目索引)

给定一个由小写英文字母组成的字符串，找出从左向右第一个在整串中只出现一次的字符，返回其从零开始的下标。如果找不到这样的字符，返回负一。

#### 输入与输出

一行字符串，空串写 ""。返回下标，不返回字符本身。

#### 数据范围与约定

最多 64 个小写英文字母，下标从 0 开始。空串和没有唯一字符的字符串都返回 -1。

#### 示例 1

输入

~~~text
loveleetcode
~~~

输出

~~~text
2
~~~

loveleetcode 中 l 和 o 都会再次出现。下标 2 的 v 只出现一次，是从左边遇到的第一个唯一字符。

### 481 最小时间差

**第 481 名 · 5 次**　·　[力扣 539](https://leetcode.cn/problems/minimum-time-difference/)　·　[返回索引](#题目索引)

一天内给出若干个精确到分钟的时刻。任选两个不同的记录，在循环的二十四小时表盘上计算较短方向的分钟差，求所有配对中的最小差。两个记录可以显示相同时刻。

#### 输入与输出

一行输入若干个 HH:mm，时刻间用空格分隔。按 24 小时制记录，返回整数分钟差。

#### 数据范围与约定

输入 2 至 48 个时刻，格式为 00:00 至 23:59，时和分都必须写两位。允许相同记录，此时答案为零。

#### 示例 1

输入

~~~text
23:59 00:00
~~~

输出

~~~text
1
~~~

23:59 再走一分钟就是次日的 00:00。虽然把它们直接相减得到 1439，跨过午夜的那段间隔只有 1 分钟。

### 482 稀疏矩阵的乘法

**第 482 名 · 5 次**　·　[力扣 311](https://leetcode.cn/problems/sparse-matrix-multiplication/)　·　[返回索引](#题目索引)

两个矩阵 A、B 主要由零组成，且 A 的列数等于 B 的行数。计算它们的矩阵乘积。结果的第 i 行第 j 列，等于 A 的第 i 行和 B 的第 j 列对应项乘积之和。尽量跳过没有贡献的零。

#### 输入与输出

第一行输入 A，第二行输入 B。矩阵内部用分号分行，元素之间用空格分隔，返回完整的乘积矩阵。

#### 数据范围与约定

A 和 B 各维长度为 1 至 7，元素在 -100 至 100 之间。每个矩阵都要等宽，内侧维度必须相等。

#### 示例 1

输入

~~~text
1 0 0;-1 0 2
7 0 0;0 0 0;0 0 3
~~~

输出

~~~text
[[7, 0, 0], [-7, 0, 6]]
~~~

第一行只有 1 与 B 的第一行相乘，得到 [7, 0, 0]。第二行把 B 的第一行取负再加上两倍的第三行，得到 [-7, 0, 6]。

### 483 火柴拼正方形

**第 483 名 · 5 次**　·　[力扣 473](https://leetcode.cn/problems/matchsticks-to-square/)　·　[返回索引](#题目索引)

每根火柴都有一个正整数长度，不能折断。能否恰好用完全部火柴拼出一个正方形？每根火柴只能用于一条边，同一条边允许首尾相连地摆放多根火柴。

#### 输入与输出

一行输入所有火柴长度。能分成四组且每组长度之和相等时返回 true，否则返回 false。

#### 数据范围与约定

最多 15 根火柴，每根长度在 1 至 1000000 之间。少于四根时不能成形。总长度必须能被四整除。

#### 示例 1

输入

~~~text
1 1 2 2 2
~~~

输出

~~~text
true
~~~

总长度为 8，每边应长 2。把两根 1 拼为一边，另外三根长度 2 的火柴各自构成一边，所有火柴都恰好用完。

### 484 旋转字符串

**第 484 名 · 5 次**　·　[力扣 796](https://leetcode.cn/problems/rotate-string/)　·　[返回索引](#题目索引)

一次左旋会把字符串的第一个字符挪到末尾，其余字符整体前移。判断能否把第一个字符串经过零次或多次左旋变成第二个字符串。字符的相对环形顺序不能改变。

#### 输入与输出

分两行输入原串和目标串，空串写 ""。若存在可行的旋转量则返回 true。

#### 数据范围与约定

两串都由小写字母组成，各自长度至多 60。允许不移动，两个空串也可以相互旋转得到。

#### 示例 1

输入

~~~text
abcde
cdeab
~~~

输出

~~~text
true
~~~

把 abcde 的前两个字符依次移到末尾，先得到 bcdea，再得到 cdeab。目标串确实可以由两次左旋得到。

### 485 迷路的机器人

**第 485 名 · 5 次**　·　[力扣 面试题 08.02](https://leetcode.cn/problems/robot-in-a-grid-lcci/)　·　[返回索引](#题目索引)

机器人位于网格左上角。每一步可以向下或向右移动一格，不能进入障碍格。请返回一条从左上角到右下角的可行路径，包含起点与终点。无路可走时返回空列表。

#### 输入与输出

一行输入矩阵，行间用分号分隔，0 表示可通行，1 表示障碍。输出从零开始的 [行, 列] 坐标列表。

#### 数据范围与约定

网格为 1 至 8 行、1 至 8 列。允许起点或终点被堵住。任一路径都可行，演示在两条路都能到达时优先向下。

#### 示例 1

输入

~~~text
0 0 0;0 1 0;0 0 0
~~~

输出

~~~text
[[0, 0], [1, 0], [2, 0], [2, 1], [2, 2]]
~~~

中心格是障碍。从起点沿最左列向下两步，再沿底行向右两步，全程都没有经过障碍，最终到达右下角。

### 486 对角线遍历 II

**第 486 名 · 5 次**　·　[力扣 1424](https://leetcode.cn/problems/diagonal-traverse-ii/)　·　[返回索引](#题目索引)

给出一组行长可以不同的整数列表。先访问行号加列号最小的元素，再按这个和递增遍历各条对角线。同一条对角线从左下向右上输出，跳过缺失的格子。返回依次读到的整数。

#### 输入与输出

用分号分隔各行，每行由空格分开整数。各行长度不必相同，整张表为空时输入 []。

#### 数据范围与约定

至多 10 行，非空时每行 1 到 10 个整数，绝对值至多 10000。按行列下标从零开始计算对角线编号。

#### 示例 1

输入

~~~text
1 2 3;4 5 6;7 8 9
~~~

输出

~~~text
[1, 4, 2, 7, 5, 3, 8, 6, 9]
~~~

先读左上角的 1，再读行列和为 1 的 4、2。下一条对角线依次读到 7、5、3，最后输出 8、6 和 9。

### 487 移除元素

**第 487 名 · 5 次**　·　[力扣 27](https://leetcode.cn/problems/remove-element/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 移除元素](https://programmercarl.com/algo/array/0027-remove-element.html)

在整数数组中原地移除所有等于给定值的元素，返回保留的元素个数 k。数组前 k 个位置应恰好放入全部保留值，顺序可以改变。下标从 k 开始的内容不参与答案。

#### 输入与输出

第一行输入数组，空数组写 []。第二行输入待移除的值。函数返回 k，演示展示前 k 项，次序可能随方法而变化。

#### 数据范围与约定

数组长度至多 64，数值与目标的绝对值不超过十万。保留每个非目标元素的全部出现次数，允许空数组。

#### 示例 1

输入

~~~text
3 2 2 3
3
~~~

输出

~~~text
[2, 2]
~~~

数组中有两个 3 需要移除，余下两个元素都是 2。因此函数返回 2，有效前缀是 [2, 2]。

### 488 删除给定值的叶子节点

**第 488 名 · 5 次**　·　[力扣 1325](https://leetcode.cn/problems/delete-leaves-with-a-given-value/)　·　[返回索引](#题目索引)

给定二叉树和目标值，删除所有值等于目标的叶子节点。如果某个父节点失去孩子后也变成值等于目标的叶子，就继续删除。重复这一规则，直到树中不再存在要删除的叶子。

#### 输入与输出

第一行输入层序树，空位写 null，空树写 []。第二行输入目标值。返回剩余树的层序结果。

#### 数据范围与约定

层序最多 63 个位置，目标值绝对值不超过一百万。原根节点也可以被删除，此时返回空树。

#### 示例 1

输入

~~~text
1 2 3 2 null 2 4
2
~~~

输出

~~~text
[1, null, 3, null, 4]
~~~

两个值为 2 的叶子先被删除。根节点左边的 2 随之变成新的目标叶子，也要删掉。右子树的 3 和 4 会保留。

### 489 一次编辑

**第 489 名 · 5 次**　·　[力扣 面试题 01.05](https://leetcode.cn/problems/one-away-lcci/)　·　[返回索引](#题目索引)

允许对字符串做一次插入一个字符、删除一个字符或替换一个字符的操作，也可以完全不修改。给你两个字符串，判断能否在至多一次操作后把前者变成后者。

#### 输入与输出

分两行输入文本，空串写 ""。区分大小写，返回是否至多需要一次编辑。

#### 数据范围与约定

每行至多 64 个 UTF-16 代码单元。按单个代码单元算一次编辑，相同字符串不需要编辑，交换两个字符不算一次操作。

#### 示例 1

输入

~~~text
pale
ple
~~~

输出

~~~text
true
~~~

从 pale 中删去第二个字符 a 就能得到 ple，只需一次删除，所以可以完成。

### 490 区域和检索 - 数组不可变

**第 490 名 · 5 次**　·　[力扣 303](https://leetcode.cn/problems/range-sum-query-immutable/)　·　[返回索引](#题目索引)

给定一个之后不会改变的整数数组，需要回答一批区间求和查询。每次给出左右下标，求从左端到右端所有元素的和，两个端点都包含在内。按输入顺序返回各次查询的答案。

#### 输入与输出

第一行给出数组。第二行每两个整数表示一个闭区间，用分号分隔多次查询。没有查询时输入 []。

#### 数据范围与约定

数组长 1 至 64，元素的绝对值至多一百万。最多 24 次查询。下标从零开始，左端不大于右端，输入不包含修改操作。

#### 示例 1

输入

~~~text
-2 0 3 -5 2 -1
0 2;2 5;0 5
~~~

输出

~~~text
[1, -1, -3]
~~~

区间 [0, 2] 包含 -2、0、3，和为 1。[2, 5] 的四项之和为 -1。最后一次查询遍历整个数组，结果为 -3。

### 491 UTF-8 编码验证

**第 491 名 · 5 次**　·　[力扣 393](https://leetcode.cn/problems/utf-8-validation/)　·　[返回索引](#题目索引)

判断一串字节能否按题设的 UTF-8 位模式恰好切成若干组。单字节组以 0 开头，多字节组首字节依次可以以 110、1110、11110 开头，后面分别接一、二、三个以 10 开头的字节。

#### 输入与输出

一行输入十进制字节值，空序列写 []。检查组的前缀和长度是否正确，返回布尔值。

#### 数据范围与约定

输入至多 64 项，每项在 0 到 255 之间。按本题要求只验证字节结构，不检查过长编码、代理项或 Unicode 码点范围。

#### 示例 1

输入

~~~text
197 130 1
~~~

输出

~~~text
true
~~~

197 的高位是 110，需要一个后续字节。130 的高位为 10，恰好补齐。最后的 1 以 0 开头，可独立成组。

### 492 递归乘法

**第 492 名 · 5 次**　·　[力扣 面试题 08.05](https://leetcode.cn/problems/recursive-mulitply-lcci/)　·　[返回索引](#题目索引)

给定两个非负整数，在不使用乘法运算符的情况下，利用递归、加法和位移计算它们的乘积。请尽量减少实际执行的加法次数，并观察按二进制拆分较小因子时如何缩小问题。

#### 输入与输出

两行分别输入一个整数。返回它们的乘积，演示也支持其中一个因子为零。

#### 数据范围与约定

两个输入均为 0 至 46340 的整数，乘积可以放入有符号 32 位整数。只用加法、比较和位运算实现乘法。

#### 示例 1

输入

~~~text
7
8
~~~

输出

~~~text
56
~~~

把 7 分成两份 3 和多出的 1，先求 3 份 8 的和 24，再把它加倍并补一份 8，最终得到 56。

### 493 找树左下角的值

**第 493 名 · 5 次**　·　[力扣 513](https://leetcode.cn/problems/find-bottom-left-tree-value/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 找树左下角的值](https://programmercarl.com/algo/binary-tree/0513-find-bottom-left-tree-value.html)

给定一棵非空二叉树。找出整棵树最深一层中位置最靠左的节点，返回它的值。节点值可以重复，也可能是负数。最左位置由树的结构决定。

#### 输入与输出

一行输入非空层序树，空孩子用 null 占位。返回最深层第一个节点的值。

#### 数据范围与约定

输入至少有一个节点，层序最多 63 个位置。节点按从左到右排列，值的大小不参与位置判断。

#### 示例 1

输入

~~~text
1 2 3 4 null 5 6 null null 7
~~~

输出

~~~text
7
~~~

左子树中能到达 4，但右子树节点 5 的左孩子 7 更深。最深的一层只有节点 7，因此应返回 7。

### 494 判断二分图

**第 494 名 · 5 次**　·　[力扣 785](https://leetcode.cn/problems/is-graph-bipartite/)　·　[返回索引](#题目索引)

给定无向图的邻接表，判断能否把所有顶点分到两个组中，使每一条边的两个端点都不在同一组。图可以有多个互不连通的部分，孤立顶点也允许分组。

#### 输入与输出

第 i 行列出顶点 i 的所有邻居，各行放在同一行输入，用分号隔开。顶点从 0 编号。孤立点用 [] 占位，单个孤立点写 [[]]，空图写 []。

#### 数据范围与约定

最多 14 个顶点。输入是无自环、无重复边的无向图，邻接关系对称，允许单独的孤立点和多个连通分量。

#### 示例 1

输入

~~~text
1 3;0 2;1 3;0 2
~~~

输出

~~~text
true
~~~

图中四条边构成长度为四的环。把 0、2 分到 A 组，把 1、3 分到 B 组，每条边都会跨越两个组。

### 495 两个非重叠子数组的最大和

**第 495 名 · 5 次**　·　[力扣 1031](https://leetcode.cn/problems/maximum-sum-of-two-non-overlapping-subarrays/)　·　[返回索引](#题目索引)

从非负整数数组中选出两段下标互不重叠的连续子数组，长度分别固定为给定的两个数。两段可以相邻，长度较短的一段也可以在后面。求两段中所有元素之和的最大值。

#### 输入与输出

第一行输入数组，第二、三行分别输入两个窗口的长度。两段都必须完整选出，返回最大总和。

#### 数据范围与约定

数组长 2 至 64，元素在 0 至十万之间。两段长度都是正整数，长度之和不超过数组长度。

#### 示例 1

输入

~~~text
0 6 5 2 2 5 1 9 4
1
2
~~~

输出

~~~text
20
~~~

选长度为一的 [9] 和长度为二的 [6, 5]，它们下标不相交，总和为 20。这里第二个指定长度的窗口排在前面。

### 496 二进制中1的个数

**第 496 名 · 5 次**　·　[力扣 LCR 133](https://leetcode.cn/problems/er-jin-zhi-zhong-1de-ge-shu-lcof/)　·　[返回索引](#题目索引)

给定一个以十进制输入的非负整数，将它看作 32 位无符号二进制数。请统计其中有多少个二进制位为 1，这个数目也叫汉明重量。

#### 输入与输出

输入一行十进制整数，输出其 32 位二进制表示中的 1 的个数。

#### 数据范围与约定

输入范围 0 至 4294967295。用宽整数承载无符号 32 位输入，前导零对结果没有影响。

#### 示例 1

输入

~~~text
11
~~~

输出

~~~text
3
~~~

11 的二进制末四位为 1011，前面全是零，共有三个 1，所以答案为 3。

### 497 队列的最大值

**第 497 名 · 5 次**　·　[力扣 LCR 184](https://leetcode.cn/problems/dui-lie-de-zui-da-zhi-lcof/)　·　[返回索引](#题目索引)

实现一个队列，支持在队尾加入整数、取出并返回队首元素、查询当前最大值。要求这些操作的均摊时间都是常数。若队列为空，取出或查询最大值都返回 -1。

#### 输入与输出

在一行中依次输入 push_back 数值、pop_front、max_value。用空格隔开，只输出取出和查询操作的返回值。

#### 数据范围与约定

操作和参数共不超过 72 个词项，入队值绝对值不超过一百万。允许重复最大值，队列初始为空，空操作序列写 []。

#### 示例 1

输入

~~~text
push_back 1 push_back 2 max_value pop_front max_value
~~~

输出

~~~text
[2, 1, 2]
~~~

依次加入 1、2 后查询得到 2。弹出的队首是 1，队列仍有 2，所以下一次查询也返回 2。

### 498 序列化和反序列化 N 叉树

**第 498 名 · 5 次**　·　[力扣 428](https://leetcode.cn/problems/serialize-and-deserialize-n-ary-tree/)　·　[返回索引](#题目索引)

为有序多叉树设计一对编码与解码过程。先把整棵树写成文本，再只根据文本创建一棵新树，要求节点值、每个节点的孩子个数与次序都保持一致，允许不同节点取相同的值。

#### 输入与输出

输入多叉树的层序表示，变量 encoded 展示中间编码。输出解码后规范化的层序序列，逐项校验与原树一致，尾部空组省略。

#### 数据范围与约定

层序文本至多 48 项。根节点后按父节点的层序依次列出各组孩子，每组以 null 开头。连续两个 null 表示前一组没有孩子，末尾的空组可省略，空树写 []。

#### 示例 1

输入

~~~text
1 null 3 2 4 null 5 6
~~~

输出

~~~text
[1, null, 3, 2, 4, null, 5, 6]
~~~

先序编码以 1,3 开头，表示根 1 有三个孩子。先完整读取节点 3 的两个子树，再还原 2 和 4，最终层序与原树相同。

### 499 翻转单词顺序

**第 499 名 · 5 次**　·　[力扣 LCR 181](https://leetcode.cn/problems/fan-zhuan-dan-ci-shun-xu-lcof/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 反转字符串中的单词](https://programmercarl.com/algo/string/0151-reverse-words-in-a-string.html)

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

### 500 左叶子之和

**第 500 名 · 5 次**　·　[力扣 404](https://leetcode.cn/problems/sum-of-left-leaves/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 左叶子之和](https://programmercarl.com/algo/binary-tree/0404-sum-of-left-leaves.html)

给定一棵二叉树，求所有左叶子节点的值之和。左叶子必须同时满足两个条件，既是父节点的左孩子，又没有任何孩子。空树、单独的根和只包含右叶子的树都返回零。

#### 输入与输出

一行输入层序树，缺失孩子写 null，空树写 []。返回所有符合条件的节点值之和。

#### 数据范围与约定

层序表示不超过 63 个位置。节点值是有符号 32 位整数，使用更宽的累加值保存可能超过单个节点范围的和。

#### 示例 1

输入

~~~text
3 9 20 null null 15 7
~~~

输出

~~~text
24
~~~

节点 9 是 3 的左孩子，节点 15 是 20 的左孩子，它们都没有孩子。节点 7 位于右边，不能计入。结果为 9 加 15，等于 24。

## CodeTop 第 501 名起

### 501 序列化和反序列化二叉搜索树

**第 501 名 · 5 次**　·　[力扣 449](https://leetcode.cn/problems/serialize-and-deserialize-bst/)　·　[返回索引](#题目索引)

[代码随想录 · 专题 · 二叉搜索树](https://programmercarl.com/algo/binary-tree/binary-tree-basics.html#%E4%BA%8C%E5%8F%89%E6%90%9C%E7%B4%A2%E6%A0%91)

设计一对互逆操作，把键值互异的二叉搜索树写成紧凑字符串，再仅凭这段字符串建立一棵新树。新树必须保留原树的根、左右孩子关系和每个节点的值。每个节点左侧子树的所有值较小，右侧子树的所有值较大。

#### 输入与输出

一行输入紧凑层序，空孩子用 null，空树用 []。输出解码所得树的层序列表，省略末尾连续的空孩子。可在步骤中查看编码。

#### 数据范围与约定

层序最多 63 个位置，键为 0 至 10000 的互异整数。解码器只接收配套编码器的输出。

#### 示例 1

输入

~~~text
8 3 10 1 6 null 14
~~~

输出

~~~text
[8, 3, 10, 1, 6, null, 14]
~~~

先序写出 8 3 1 6 10 14。重建时 14 位于 10 的右边，层序保留 10 的空左孩子。

### 502 最多可以参加的会议数目

**第 502 名 · 5 次**　·　[力扣 1353](https://leetcode.cn/problems/maximum-number-of-events-that-can-be-attended/)　·　[返回索引](#题目索引)

每场会议给出开始日和结束日。在闭区间内任取一天到场即可参加这场会议。每场最多参加一次，每天最多参加一场，求可以参加的最大场数。时间完全相同的会议仍各自独立。

#### 输入与输出

一行输入各场的开始日和结束日，同一对用空格分开，各场之间用分号。空列表写 []。输出最大场数。

#### 数据范围与约定

演示范围为 0 至 32 场。日期是 1 至 100000 的整数，开始日不晚于结束日。

#### 示例 1

输入

~~~text
1 2;1 1;2 3
~~~

输出

~~~text
3
~~~

第 1 天参加只有当天开放的会议，第 2 天参加从第 1 天开放到第 2 天的会议，第 3 天参加最后一场。

### 503 正则表达式匹配

**第 503 名 · 5 次**　·　[力扣 LCR 137](https://leetcode.cn/problems/zheng-ze-biao-da-shi-pi-pei-lcof/)　·　[返回索引](#题目索引)

给定小写字母组成的文本和一个模式，判断模式能否匹配整段文本。点号可匹配任意一个字母，星号允许紧邻在它之前的一个字母或点号出现零次或多次。

#### 输入与输出

第一行输入文本，第二行输入模式，空串用 "" 表示。输出是否完全匹配。

#### 数据范围与约定

文本最多 18 个小写字母，模式最多 20 个字符，只含小写字母、点号和星号。星号不能出现在开头或另一个星号之后。

#### 示例 1

输入

~~~text
aab
c*a*b
~~~

输出

~~~text
true
~~~

模式 c*a*b 中的 c* 可以省去，a* 匹配 aa，再用 b 匹配最后一个字符，正好覆盖 aab。

### 504 0～n-1中缺失的数字

**第 504 名 · 5 次**　·　[力扣 LCR 173](https://leetcode.cn/problems/que-shi-de-shu-zi-lcof/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 二分查找](https://programmercarl.com/algo/array/0704-binary-search.html)

有 n 个连续编号，从 0 到 n−1。给出其中 n−1 个编号，已按从小到大的顺序排列。找出唯一没有出现在数组中的编号。

#### 输入与输出

输入一行严格递增的整数，空数组写作 []。输出从 0 到数组长度之间唯一缺少的整数。

#### 数据范围与约定

数组长度为 0 至 80，元素严格递增且在 0 至数组长度之间，包含两个端点。空数组写作 []。

#### 示例 1

输入

~~~text
0 1 3 4 5
~~~

输出

~~~text
2
~~~

输入 0、1、3、4、5，完整编号应为 0 到 5，只有 2 未出现。

### 505 求众数 II

**第 505 名 · 4 次**　·　[力扣 229](https://leetcode.cn/problems/majority-element-ii/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 多数元素](https://programmercarl.com/hot100/0169.majority-element.html)

给定长度为 n 的整数数组，找出所有出现次数严格大于 n/3 的数。每个符合条件的数只返回一次，按从小到大的顺序输出，若没有这样的数则返回空列表。

#### 输入与输出

输入一行非空整数数组，升序输出出现次数严格超过数组长度三分之一的所有不同整数。

#### 数据范围与约定

一行输入 1 至 128 个有符号 32 位整数。次数恰好等于总长度的三分之一时不计入结果。

#### 示例 1

输入

~~~text
2 1 2 3 1 4 2 1
~~~

输出

~~~text
[1, 2]
~~~

8 个数字中，2 和 1 各出现 3 次，3 和 4 各出现 1 次。只有 1 和 2 严格超过 8/3，结果为 [1, 2]。

### 506 删除一次得到子数组最大和

**第 506 名 · 4 次**　·　[力扣 1186](https://leetcode.cn/problems/maximum-subarray-sum-with-one-deletion/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 最大子数组和](https://programmercarl.com/algo/greedy/0053-maximum-subarray.html)

从整数数组中选取一段非空的连续区间，再从中删除至多一个元素。删除后必须至少保留一个元素，求剩余元素之和的最大值。

#### 输入与输出

输入一行非空整数数组，输出选择连续段后至多删除一项能得到的最大非空和。

#### 数据范围与约定

输入 1 至 64 个整数，每个整数在 −10000 至 10000 之间。允许不删除，也允许只选择一个数。

#### 示例 1

输入

~~~text
1 -2 0 3
~~~

输出

~~~text
4
~~~

选取 [1, -2, 0, 3]，删掉 −2 后剩下 1、0、3，和为 4。保留全部非负项已达到可能的上界。

### 507 颜色交替的最短路径

**第 507 名 · 4 次**　·　[力扣 1129](https://leetcode.cn/problems/shortest-path-with-alternating-colors/)　·　[返回索引](#题目索引)

[代码随想录 · 专题 · 广度优先搜索](https://programmercarl.com/algo/graph/breadth-first-search-basics.html)

有 n 个节点，红色和蓝色的有向边各自给出。从节点 0 出发，第一步可用任一颜色，之后相邻两步的边色必须不同。按节点编号返回最少边数，不可到达时填 −1。

#### 输入与输出

第一行输入节点数 n，第二、三行分别输入红边和蓝边。每条边写起点和终点，边之间用分号分隔，无边写 []。输出距离数组。

#### 数据范围与约定

演示范围为 1 至 12 个节点，编号 0 至 n−1，每种颜色至多 24 条边。允许重边、自环和空边集。

#### 示例 1

输入

~~~text
4
0 1;1 2;2 3
1 2
~~~

输出

~~~text
[0, 1, 2, 3]
~~~

从 0 走红边到 1 后，可走蓝边到 2，再走红边到 3。两条连续的红边不能作为捷径。

### 508 乘积小于K的子数组

**第 508 名 · 4 次**　·　[力扣 713](https://leetcode.cn/problems/subarray-product-less-than-k/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 长度最小的子数组](https://programmercarl.com/algo/array/0209-minimum-size-subarray-sum.html)

输入正整数数组 nums 和非负整数 k。统计元素乘积严格小于 k 的非空连续子数组数量。起点或终点不同的子数组分别计数，即使它们的值完全相同。

#### 输入与输出

第一行输入空格分隔的正整数数组，第二行输入 k。输出满足条件的非空连续子数组个数。

#### 数据范围与约定

数组长度 1 至 64，元素在 1 至 1000 之间。k 的范围为 0 至 1000000。乘积恰好等于 k 时不计入。

#### 示例 1

输入

~~~text
10 5 2 6
100
~~~

输出

~~~text
8
~~~

以 10、5、2、6 为右端点的合法区间数量依次为 1、2、2、3，合计 8。前三项相乘刚好为 100，应当排除。

### 509 最小高度树

**第 509 名 · 4 次**　·　[力扣 310](https://leetcode.cn/problems/minimum-height-trees/)　·　[返回索引](#题目索引)

[代码随想录 · 专题 · 广度优先搜索](https://programmercarl.com/algo/graph/breadth-first-search-basics.html)

给一棵无向树，任选一个顶点作为根，树高是根到最远顶点的路径所含边数。找出所有能使树高最小的根，按编号从小到大输出。

#### 输入与输出

第一行输入顶点数 n。第二行是无向边，每条写两个端点，不同边以分号分开，单点树写 []。输出升序根列表。

#### 数据范围与约定

顶点数为 1 至 24，编号从 0 到 n−1。恰有 n−1 条边，整图连通且无环，禁止自环与重边。

#### 示例 1

输入

~~~text
6
3 0;3 1;3 2;3 4;5 4
~~~

输出

~~~text
[3, 4]
~~~

路径 0、3、4、5 长为三条边。选择 3 或 4 时最远距离都为 2，其他根至少要走三条边。

### 510 从英文中重建数字

**第 510 名 · 4 次**　·　[力扣 423](https://leetcode.cn/problems/reconstruct-original-digits-from-english/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 有效的字母异位词](https://programmercarl.com/algo/hash-table/0242-valid-anagram.html)

把若干个 0 至 9 的英文单词拼接后任意打乱字母。请恢复所有原数字，按从小到大的顺序拼成字符串，重复数字和开头的零都必须保留。

#### 输入与输出

输入一行小写字母，不含空格。输出一行按数字大小非递减排列的数字字符串。

#### 数据范围与约定

输入为 1 至 100 个小写英文字母，保证来自完整数词组合。数字 0 至 9 依次写作 zero、one、two、three、four、five、six、seven、eight、nine。

#### 示例 1

输入

~~~text
owoztneoer
~~~

输出

~~~text
012
~~~

owoztneoer 可以重排为 zero、one 和 two，按升序输出 012。结果是字符串，不能去掉开头的零。

### 511 最少交换次数来组合所有的 1

**第 511 名 · 4 次**　·　[力扣 1151](https://leetcode.cn/problems/minimum-swaps-to-group-all-1s-together/)　·　[返回索引](#题目索引)

给定一个仅含 0 和 1 的数组，每次可以任意选两个位置并交换其中的值。让所有的 1 出现在同一段连续位置中，求最少需要多少次交换。

#### 输入与输出

一行输入由空格分隔的 0 与 1，输出将全部 1 移入同一连续区间的最少交换次数。

#### 数据范围与约定

输入一行 1 至 80 个二进制数字，数字之间用空格分隔。数组首尾不相连，允许交换不相邻的两个数。没有 1 时返回 0。

#### 示例 1

输入

~~~text
1 0 1 0 1
~~~

输出

~~~text
1
~~~

在 [1, 0, 1, 0, 1] 中交换下标 1 和 4，前三个位置就全为 1。原数组中的 1 互相隔开，所以至少要交换一次。

### 512 车队

**第 512 名 · 4 次**　·　[力扣 853](https://leetcode.cn/problems/car-fleet/)　·　[返回索引](#题目索引)

一条单车道上有若干辆车驶向同一个终点。车不能超车，追到前车后就与它同速行驶。恰在终点相遇也算同一车队。请返回最终到达终点的车队数量，单独一辆车也算一队。

#### 输入与输出

依次输入终点位置、起点数组和速度数组，共三行，数组元素用空格分隔。输出车队数。

#### 数据范围与约定

终点位置和速度均为 1 至 1000000 的整数。车辆有 1 至 32 辆，起点为互不相同的非负整数，均小于终点位置。位置和速度按下标一一对应。

#### 示例 1

输入

~~~text
12
10 8 0 5 3
2 4 1 1 3
~~~

输出

~~~text
3
~~~

位置 10 和 8 的两车同时抵达 12，合成一队。位置 3 的车追上位置 5 的车，另一队从位置 0 单独出发，一共三队。

### 513 把字符串转换成整数

**第 513 名 · 4 次**　·　[力扣 LCR 192](https://leetcode.cn/problems/ba-zi-fu-chuan-zhuan-huan-cheng-zheng-shu-lcof/)　·　[返回索引](#题目索引)

从一行文字中读取开头的十进制整数。先跳过前导空格，再接受一个可选的正号或负号，然后连续读取数字，遇到其他字符就停止。没有读到数字时返回 0，超出有符号 32 位整数范围时返回离结果最近的边界值。

#### 输入与输出

输入一行至多 200 个可打印 ASCII 字符。只忽略开头的普通空格，正负号只能出现一次。无有效数字时输出 0，空串写两个英文双引号。

#### 数据范围与约定

输入最多 200 个可打印 ASCII 字符，空串写作 ""。允许前导零，输出范围为 -2147483648 至 2147483647。

#### 示例 1

输入

~~~text
-0042xyz
~~~

输出

~~~text
-42
~~~

在 -0042xyz 中先读到负号，再读到 0042，遇到 x 停止。忽略前导零并保留负号，得到 −42。

### 514 不同的子序列 II

**第 514 名 · 4 次**　·　[力扣 940](https://leetcode.cn/problems/distinct-subsequences-ii/)　·　[返回索引](#题目索引)

可以从字符串中删除任意多个字符，保留其余字符的相对顺序。求能够得到多少个不同的非空字符串。同一字符串即使可以由多组下标得到，也只计一次。返回计数除以 1000000007 的余数。

#### 输入与输出

输入一行 1 至 80 个小写英文字母，输出不同非空子序列数对 1000000007 取模的结果。

#### 数据范围与约定

输入由 1 至 80 个小写英文字母组成。允许一个字符也不删，删除全部字符得到的空串不计入结果。

#### 示例 1

输入

~~~text
aba
~~~

输出

~~~text
6
~~~

aba 的不同非空子序列是 a、b、aa、ab、ba、aba，共 6 个。首尾两处的 a 只能贡献一个单字母串。

### 515 扁平化嵌套列表迭代器

**第 515 名 · 4 次**　·　[力扣 341](https://leetcode.cn/problems/flatten-nested-list-iterator/)　·　[返回索引](#题目索引)

一个列表中每项可能是整数，也可能是另一份这样的列表。模拟按从左到右、由外至内顺序读取整数的迭代器。hasNext 只查询还有没有整数，next 返回并消费下一个整数。空列表不贡献任何整数。输出各次调用的结果。

#### 输入与输出

首行输入嵌套列表，方括号内各项以空格分开，如 [[1 2] 3 []]。第二行输入用空格分开的 next 和 hasNext，无操作写 []。输出按调用顺序组成的列表。

#### 数据范围与约定

首行至多 120 个字符，整数为一至三位十进制数字，可带负号。至多 60 次操作，调用 next 时必须仍有可用整数。

#### 示例 1

输入

~~~text
[[1 [] -2] 3 []]
hasNext hasNext next next next hasNext
~~~

输出

~~~text
[true, true, 1, -2, 3, false]
~~~

连续两次查询都发现了 1，但没有取走它。三次读取依次得到 1、−2、3，末尾空列表不影响最后的查询。

### 516 救生艇

**第 516 名 · 4 次**　·　[力扣 881](https://leetcode.cn/problems/boats-to-save-people/)　·　[返回索引](#题目索引)

给出每个人的体重和一艘救生艇的载重上限。每艘船最多搭乘两人，乘客体重之和不能超过上限。所有人都必须乘船且只能乘一次，求需要的最少船数。

#### 输入与输出

第一行输入空格分隔的体重数组，第二行输入载重上限 limit。输出所需的最少救生艇数量。

#### 数据范围与约定

演示范围为 1 至 48 人，载重上限为 1 至 100 的整数。每人体重为正整数，不超过载重上限。

#### 示例 1

输入

~~~text
3 2 2 1
3
~~~

输出

~~~text
3
~~~

体重 3 的人只能单独乘船。体重 2 的一人和体重 1 的人合乘，另一位体重 2 的人单独乘船，共三艘。

### 517 删除与获得点数

**第 517 名 · 4 次**　·　[力扣 740](https://leetcode.cn/problems/delete-and-earn/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 打家劫舍](https://programmercarl.com/algo/dynamic-programming/0198-house-robber.html)

每次选择一个元素 x 删除并获得 x 点，同时删除数组中所有值为 x−1 或 x+1 的元素，后者不得分。你可以重复操作，直到不想再选为止。请计算最多能获得多少点。

#### 输入与输出

输入一行空格分隔的正整数。输出可以获得的最大总点数。

#### 数据范围与约定

演示数组含 1 至 64 个整数，取值为 1 至 100。相同的值可以多次选取，删除的邻居由数值决定，与下标无关。

#### 示例 1

输入

~~~text
2 2 3 3 3 4
~~~

输出

~~~text
9
~~~

先后选两次 2 和一次 4 可得 8 点。改为选完三个 3 可得 9 点，此时所有 2 和 4 都已被删除。

### 518 不相交的线

**第 518 名 · 4 次**　·　[力扣 1035](https://leetcode.cn/problems/uncrossed-lines/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 不相交的线](https://programmercarl.com/algo/dynamic-programming/1035-uncrossed-lines.html)

在两条平行线上依次放置两个整数数组中的数。可以连接两个相等的数，每个数最多作为一条线的端点，任意两条线不能相交。求最多可以连多少条线。

#### 输入与输出

第一行输入数组 a，第二行输入数组 b，同行用空格分隔。输出不相交的连线数上限。

#### 数据范围与约定

两行各有 1 至 24 项，每项为 1 至 2000 之间的整数。重复值出现在不同下标时可以分别配对。

#### 示例 1

输入

~~~text
1 4 2
1 2 4
~~~

输出

~~~text
2
~~~

分别连接 1 与 1、4 与 4 可得到两条线。若再连接两边的 2，就会和连接 4 的线相交，故最多为两条。

### 519 分发饼干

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

### 520 反转每对括号间的子串

**第 520 名 · 4 次**　·　[力扣 1190](https://leetcode.cn/problems/reverse-substrings-between-each-pair-of-parentheses/)　·　[返回索引](#题目索引)

一个字符串由小写英文字母和成对的圆括号组成。先处理最内层括号，把每对括号内的内容反转，去掉括号后返回结果。括号外的字符也要保留。

#### 输入与输出

输入一行字符串，输出完成所有反转并去掉括号后的字符串。没有字母时结果为空串。

#### 数据范围与约定

输入长度为 1 至 80，只含小写英文字母及左右圆括号，每个右括号必须与最近的未配对左括号匹配。允许空括号。

#### 示例 1

输入

~~~text
(u(love)i)
~~~

输出

~~~text
iloveu
~~~

先把 love 反转为 evol，得到 (uevoli)。外层反转后得到 iloveu。

### 521 合并两个链表

**第 521 名 · 4 次**　·　[力扣 1669](https://leetcode.cn/problems/merge-in-between-linked-lists/)　·　[返回索引](#题目索引)

给出两条互不共享节点的单链表。移除第一条中下标从 a 到 b 的所有节点，两个端点都移除，再把第二条链完整接到原位置。返回拼接后的头节点。

#### 输入与输出

四行依次输入第一条链、下标 a、下标 b、第二条链。每条链用空格分隔整数。输出新链表的值列表。

#### 数据范围与约定

下标从零起，1 ≤ a ≤ b ≤ 第一条链长度减二，第二条非空。两链合计至多 40 个有符号 32 位整数。

#### 示例 1

输入

~~~text
0 1 2 3 4
2
3
7 8
~~~

输出

~~~text
[0, 1, 7, 8, 4]
~~~

移除值为 2 和 3 的两个节点，改由 7、8 连接前面的 1 与后面的 4。

### 522 最小跳跃次数

**第 522 名 · 4 次**　·　[力扣 LCP 09](https://leetcode.cn/problems/zui-xiao-tiao-yue-ci-shu/)　·　[返回索引](#题目索引)

小球从编号 0 的弹簧出发。在编号 i 处按一次弹簧，可向右恰好跳 jump[i] 格，或跳到任意编号小于 i 的弹簧。向右跳到数组范围外即离开机器，求最少按动次数。

#### 输入与输出

输入一行以空格分隔的各弹簧右跳距离，输出最少按动次数。

#### 数据范围与约定

输入含 1 至 16 个正整数，每项为 1 至 100。弹簧从 0 开始编号，只能从右侧离开。

#### 示例 1

输入

~~~text
2 5 1 1 1 1
~~~

输出

~~~text
3
~~~

从 0 向右到 2，再向左回到 1，最后由 1 跳到机器外，共按三次。一直向右则需要五次。

### 523 第三大的数

**第 523 名 · 4 次**　·　[力扣 414](https://leetcode.cn/problems/third-maximum-number/)　·　[返回索引](#题目索引)

给定一个非空整数数组，按数值从大到小排列时，相同数值只占一个名次。返回第三大的不同数值。若不同数值不足三个，返回最大值。

#### 输入与输出

输入一行 1 至 80 个整数，输出第三大的不同值，不足三种时输出最大值。

#### 数据范围与约定

一行输入 1 至 80 个有符号 32 位整数，可有重复值，负数同样参与排名。

#### 示例 1

输入

~~~text
2 2 3 1
~~~

输出

~~~text
1
~~~

数组中 2 出现两次，只占一名。不同数值按降序是 3、2、1，第三名是 1。

### 524 第 k 个缺失的正整数

**第 524 名 · 4 次**　·　[力扣 1539](https://leetcode.cn/problems/kth-missing-positive-number/)　·　[返回索引](#题目索引)

给出一个严格递增的正整数数组。把所有未在数组中出现的正整数从小到大排列，求其中第 k 个数。

#### 输入与输出

第一行输入严格递增的正整数数组，第二行输入正整数 k，输出第 k 个缺失的正整数。

#### 数据范围与约定

第一行含 1 至 80 个严格递增的整数，每个数在 1 到 1000 之间。第二行的 k 在 1 至 1000 之间。

#### 示例 1

输入

~~~text
2 3 4 7 11
5
~~~

输出

~~~text
9
~~~

数组中没有 1、5、6、8、9，这五个数是最先缺失的正整数，因此第 5 个是 9。

### 525 有效数字

**第 525 名 · 4 次**　·　[力扣 65](https://leetcode.cn/problems/valid-number/)　·　[返回索引](#题目索引)

判断整个字符串能否表示十进制数字。尾数允许前置正负号和至多一个小数点，点的两侧合计至少有一位数字。可在尾数后接 e 或 E，再接可带正负号的非空整数。不能有其他字符。

#### 输入与输出

输入一行原始字符串，若整行表示有效数字则输出 true，否则输出 false。

#### 数据范围与约定

一行包含 1 至 64 个可打印 ASCII 字符。不忽略空格，允许前导零和大写的指数标记，不需要求出数值。

#### 示例 1

输入

~~~text
-90.5E+3
~~~

输出

~~~text
true
~~~

−90.5E+3 的尾数含整数和小数部分，指数是带正号的整数，因此符合语法。输入时使用半角减号。

### 526 翻转等价二叉树

**第 526 名 · 4 次**　·　[力扣 951](https://leetcode.cn/problems/flip-equivalent-binary-trees/)　·　[返回索引](#题目索引)

一次翻转可以交换任意一个节点的左右子树，包括空子树。给出两棵二叉树，判断能否对第一棵做零次或多次翻转，使它的结构和对应节点的值都与第二棵相同。

#### 输入与输出

两行分别输入两棵树的紧凑层序，用 null 表示缺失的孩子，空树写 []。输出 true 或 false。

#### 数据范围与约定

每棵树的层序最多 63 个位置；同一棵树中的键互不相同且在 0 至 99 之间。

#### 示例 1

输入

~~~text
1 2 3 4 5
1 3 2 null null 5 4
~~~

输出

~~~text
true
~~~

先交换根节点的左右子树，再把节点 2 的两个孩子互换，即能得到第二棵树。

### 527 可能的二分法

**第 527 名 · 4 次**　·　[力扣 886](https://leetcode.cn/problems/possible-bipartition/)　·　[返回索引](#题目索引)

有编号 1 至 n 的 n 个人。列表中的每一对都不能被安排在同一组。判断能否把所有人分到两个组中，使每对互斥的人都分开。允许某组为空。

#### 输入与输出

第一行输入人数，第二行输入互斥对，每对由两个空格分隔的编号组成，各对之间用分号分隔。没有互斥对写 []。输出 true 或 false。

#### 数据范围与约定

人数为 1 至 16，最多 40 对互斥关系。每对先写较小编号再写较大编号，相同的一对不重复输入。

#### 示例 1

输入

~~~text
4
1 2;1 3;2 4
~~~

输出

~~~text
true
~~~

把 1 和 4 放在一组，2 和 3 放在另一组，三对互斥的人都分属两组，因此返回 true。

### 528 给定数字能组成的最大时间

**第 528 名 · 4 次**　·　[力扣 949](https://leetcode.cn/problems/largest-time-for-given-digits/)　·　[返回索引](#题目索引)

给定四个十进制数字，必须每个恰好用一次，组成 24 小时制时间 HH:MM。返回能够组成的最晚合法时间，若无法组成任何时间则返回空串。

#### 输入与输出

输入四个以空格分开的数字，输出两位小时、冒号和两位分钟。无解时输出空串。

#### 数据范围与约定

一行输入四个 0 至 9 的整数，可重复。小时为 00 到 23，分钟为 00 到 59，均保留两位。

#### 示例 1

输入

~~~text
1 2 3 4
~~~

输出

~~~text
23:41
~~~

用 1、2、3、4 能得到的最大小时是 23，剩下 1 和 4 可组成的最大分钟数是 41，返回 23:41。

### 529 链表相交

**第 529 名 · 4 次**　·　[力扣 面试题 02.07](https://leetcode.cn/problems/intersection-of-two-linked-lists-lcci/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 相交链表](https://programmercarl.com/hot100/0160.intersection-of-two-linked-lists.html)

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

### 530 使用最小花费爬楼梯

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

### 531 随机数索引

**第 531 名 · 4 次**　·　[力扣 398](https://leetcode.cn/problems/random-pick-index/)　·　[返回索引](#题目索引)

给定一个可能有重复数字的数组。每次查询一个确实出现过的目标值，要求等概率返回它的某个原下标。为了能重放随机选择，输入中记录了每次均匀抽到的签号，按匹配下标的升序从零开始编号。

#### 输入与输出

依次输入原数组、查询目标数组和等长的签号数组，共三行，每行用空格分隔。按查询顺序输出抽中的下标数组。

#### 数据范围与约定

数组长度 1 至 32，元素是有符号 32 位整数。查询 1 至 16 次。目标出现 m 次时对应的签号必须在 0 至 m−1 之间。随机输入会独立生成有效签号。

#### 示例 1

输入

~~~text
1 2 3 3 3
3 3 1
2 0 0
~~~

输出

~~~text
[4, 2, 0]
~~~

3 出现在下标 2、3、4。签号 2 对应下标 4，签号 0 对应下标 2。目标 1 只在下标 0 出现。

### 532 交替打印字符串

**第 532 名 · 4 次**　·　[力扣 1195](https://leetcode.cn/problems/fizz-buzz-multithreaded/)　·　[返回索引](#题目索引)

四个线程分别输出普通整数、fizz、buzz 和 fizzbuzz。依次处理 1 到 n 的整数，同时被 3 和 5 整除时输出 fizzbuzz，只被 3 整除时输出 fizz，只被 5 整除时输出 buzz，其余输出该整数。请按原整数顺序给出整体结果。

#### 输入与输出

输入一行整数 n，输出一行结果，各项用一个空格分隔。

#### 数据范围与约定

n 在 1 至 32 之间。使用4个真实工作线程。主线程等待它们完成后，按写入顺序逐项回放输出。

#### 示例 1

输入

~~~text
15
~~~

输出

~~~text
1 2 fizz 4 buzz fizz 7 8 fizz buzz 11 fizz 13 14 fizzbuzz
~~~

第 3 项由 fizz 线程写入，第 5 项由 buzz 线程写入，第 15 项由专门的 fizzbuzz 线程写入。

### 533 节点与其祖先之间的最大差值

**第 533 名 · 4 次**　·　[力扣 1026](https://leetcode.cn/problems/maximum-difference-between-node-and-ancestor/)　·　[返回索引](#题目索引)

在二叉树中，若从根走到某节点的路径经过另一个节点，后者就是它的祖先。求所有不同的祖先与后代配对中，两个节点值的绝对差最大是多少。

#### 输入与输出

一行紧凑层序，缺失孩子写 null，空树用 []。输出最大绝对差。

#### 数据范围与约定

最多 63 个层序位置，键值在 0 至 100000 之间。空树和单节点树约定返回 0。

#### 示例 1

输入

~~~text
8 3 10 1 6 null 14
~~~

输出

~~~text
7
~~~

祖先 8 和后代 1 相差 7。虽然 1 与 14 相差更大，它们分属两侧，不能配对。

### 534 Nim 游戏

**第 534 名 · 4 次**　·　[力扣 292](https://leetcode.cn/problems/nim-game/)　·　[返回索引](#题目索引)

一堆石子由两人轮流拿取，先手先拿。每次必须取一到三颗且不能超过剩余数，拿到最后一颗的人获胜。双方都采取最优策略，判断先手能否保证胜利。

#### 输入与输出

输入一行正整数 n 表示石子数量，先手必胜输出 true，否则输出 false。

#### 数据范围与约定

输入一个 1 至 120 的整数表示初始石子数量。每次必须拿取整颗石子，不能跳过回合。

#### 示例 1

输入

~~~text
6
~~~

输出

~~~text
true
~~~

有 6 颗时先手取 2 颗，剩 4 颗。对方无论取几颗，先手下一回合都能把剩余石子取完。

### 535 最后一个单词的长度

**第 535 名 · 4 次**　·　[力扣 58](https://leetcode.cn/problems/length-of-last-word/)　·　[返回索引](#题目索引)

给定一行由英文字母和空格组成的文本。单词是一段连续的非空格字符，且左右不能再扩展。求最后一个单词的字符数。

#### 输入与输出

输入一行英文字母和空格，至少包含一个字母，输出最后一个单词的长度。

#### 数据范围与约定

文本长度为 1 至 120，至少包含一个英文字母，允许首尾空格和连续的多个空格。

#### 示例 1

输入

~~~text
Hello World
~~~

输出

~~~text
5
~~~

Hello World 的最后一个单词是 World，包含 W、o、r、l、d 五个字母，答案为 5。

### 536 二叉树的垂序遍历

**第 536 名 · 4 次**　·　[力扣 987](https://leetcode.cn/problems/vertical-order-traversal-of-a-binary-tree/)　·　[返回索引](#题目索引)

设根在第 0 行第 0 列。孩子均比父节点低一行，左孩子向左一列，右孩子向右一列。按列从左到右输出各列，每列从上到下，同一行同一列时按值从小到大排列。

#### 输入与输出

一行紧凑层序，空位写 null，空树用 []。输出由各列构成的二维列表。

#### 数据范围与约定

层序至多 63 个位置，节点值为 0 至 1000 的整数，重复值必须分别保留。

#### 示例 1

输入

~~~text
1 2 3 4 6 5 7
~~~

输出

~~~text
[[4], [2], [1, 5, 6], [3], [7]]
~~~

节点 6 和 5 都位于第 2 行第 0 列。因此根 1 下方先输出 5，再输出 6。

### 537 连续整数求和

**第 537 名 · 4 次**　·　[力扣 829](https://leetcode.cn/problems/consecutive-numbers-sum/)　·　[返回索引](#题目索引)

给定一个正整数 n，统计有多少种方法将它写成一段连续正整数的和。每段从某个正整数开始，每一项都比前一项大一，单独一个数也算一种方法。

#### 输入与输出

输入一行正整数 n，输出连续正整数求和等于 n 的不同表示数。

#### 数据范围与约定

输入一个 1 至 1000000 的整数。首项必须大于零，按起点或长度区分不同表示。

#### 示例 1

输入

~~~text
15
~~~

输出

~~~text
4
~~~

15 可以写成 15、7+8、4+5+6、1+2+3+4+5，共四种表示。

### 538 计算器

**第 538 名 · 4 次**　·　[力扣 面试题 16.26](https://leetcode.cn/problems/calculator-lcci/)　·　[返回索引](#题目索引)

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

### 539 交替打印FooBar

**第 539 名 · 4 次**　·　[力扣 1115](https://leetcode.cn/problems/print-foobar-alternately/)　·　[返回索引](#题目索引)

两个线程分别负责打印 foo 与 bar，各自打印 n 次。它们必须从 foo 开始严格交替，不得重复或遗漏。请输出所有字符组成的最终字符串。

#### 输入与输出

输入一行整数 n，输出连续拼接的字符串，各项之间不加空格。

#### 数据范围与约定

n 在 1 至 16 之间。使用2个真实工作线程。主线程等待它们完成后，按写入顺序逐项回放输出。

#### 示例 1

输入

~~~text
3
~~~

输出

~~~text
foobarfoobarfoobar
~~~

输入 3 时两个线程各输出三次。每一对 foo 都紧跟一个 bar，结果由三个 foobar 组成。

### 540 火星词典

**第 540 名 · 4 次**　·　[力扣 269](https://leetcode.cn/problems/alien-dictionary/)　·　[返回索引](#题目索引)

有一份按未知字母顺序排好序的外星词典。请恢复所有出现过的字母的先后顺序，每个字母输出一次。有多解时，课件选用按普通英文字母比较最小的合法排列。若词典自相矛盾，则返回空字符串。

#### 输入与输出

输入一行用空格分隔的单词，输出恢复的字母排列。无解时输出空字符串。

#### 数据范围与约定

输入 1 至 12 个非空小写英文单词，每个至多 12 个字母，总共不超过 7 种字母。相同单词可以重复，较短的真前缀必须排在较长单词之前。

#### 示例 1

输入

~~~text
wrt wrf er ett rftt
~~~

输出

~~~text
wertf
~~~

由 wrt 与 wrf 得到 t 在 f 前。其余相邻词依次确定 w 在 e 前、r 在 t 前、e 在 r 前，合并为 wertf。

### 541 最长单词

**第 541 名 · 4 次**　·　[力扣 面试题 17.15](https://leetcode.cn/problems/longest-word-lcci/)　·　[返回索引](#题目索引)

给定一组小写单词，找出能由其中至少两个更短单词依次拼接而成的最长单词。一个短单词可以重复使用。若有多个同样长的答案，返回字典序最小者。若无解，返回空串。

#### 输入与输出

一行输入以空格分隔的单词，输出符合要求的最长单词，无解时输出空串。

#### 数据范围与约定

输入一行 1 至 10 个单词，每个单词由 1 至 8 个小写英文字母组成。重复的整词不能当作拆分。

#### 示例 1

输入

~~~text
dog cat dogcat catdog
~~~

输出

~~~text
catdog
~~~

catdog 可以拆成 cat 和 dog，dogcat 也能拆分。二者长度相同，catdog 的字典序更小。

### 542 飞机座位分配概率

**第 542 名 · 4 次**　·　[力扣 1227](https://leetcode.cn/problems/airplane-seat-assignment-probability/)　·　[返回索引](#题目索引)

有 n 位乘客按编号依次登机，每人有对应编号的座位。第一位乘客在全部座位中等概率随机入座。其余人若自己的座位还空就坐回去，否则在空座中等概率随机选择。求最后一位乘客坐到自己座位的概率。

#### 输入与输出

输入乘客人数 n，输出末位乘客坐回自己座位的概率。

#### 数据范围与约定

输入 1 至 120 的整数 n，乘客与座位的编号都从 1 开始。输出十进制概率。

#### 示例 1

输入

~~~text
3
~~~

输出

~~~text
0.5
~~~

有 3 人时，第一位选 1 号必然成功，选 3 号必然失败，选 2 号则第二位在 1 和 3 中任选。总成功概率为 0.5。

### 543 自定义字符串排序

**第 543 名 · 4 次**　·　[力扣 791](https://leetcode.cn/problems/custom-sort-string/)　·　[返回索引](#题目索引)

给定一个不含重复字母的顺序串 order 和一个待重排的字符串 s。若两个字母都在 order 中，排在前面的字母的全部副本都应先输出。返回 s 的一个合法重排。课件把不在 order 中的字母排在最后，并按普通字母序排列。

#### 输入与输出

第一行输入 order，第二行输入 s。输出重排后的字符串，保留所有重复字母。

#### 数据范围与约定

order 和 s 仅含小写英文字母。order 长度 1 至 26，字符互异。s 长度 1 至 48，可以含重复字母。

#### 示例 1

输入

~~~text
cba
eabcdc
~~~

输出

~~~text
ccbade
~~~

顺序串 cba 要求两个 c 排在 b 前，b 又排在 a 前。d 和 e 不在顺序串中，按字母序放在最后。

### 544 填充每个节点的下一个右侧节点指针

**第 544 名 · 4 次**　·　[力扣 116](https://leetcode.cn/problems/populating-next-right-pointers-in-each-node/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 填充每个节点的下一个右侧节点指针](https://programmercarl.com/algo/other/0116-populating-next-right-pointers-in-each-node.html)

一棵完美二叉树的所有叶子深度相同，每个非叶节点都有两个孩子。各节点的 next 初始为空。让它指向同层紧邻的右侧节点，每层最右端仍指向空位，保留所有左右孩子关系。

#### 输入与输出

一行完整层序，空树用 []。按层输出节点值，用 # 表示本层结束，同时检查 next 所指对象。

#### 数据范围与约定

输入完整层序，不含空位，节点数可为 0、1、3、7、15、31、63。值为有符号 32 位整数，允许重复。

#### 示例 1

输入

~~~text
1 2 3 4 5 6 7
~~~

输出

~~~text
[1, #, 2, 3, #, 4, 5, 6, 7, #]
~~~

第三层的四个节点应按 4、5、6、7 相连，即便 5 与 6 不属于同一个父节点。

### 545 数组的度

**第 545 名 · 4 次**　·　[力扣 697](https://leetcode.cn/problems/degree-of-an-array/)　·　[返回索引](#题目索引)

非空数组的度是其中任意元素出现次数的最大值。请找出一个非空连续子数组，使它的度与原数组相同，并返回满足要求的最短长度。

#### 输入与输出

输入一行空格分隔的非负整数，输出与原数组同度的最短连续子数组长度。

#### 数据范围与约定

输入数组含 1 至 64 个整数，取值在 0 至 49999 之间。连续子数组不能跳过中间位置，长度包含左右两个端点。

#### 示例 1

输入

~~~text
1 2 2 3 1
~~~

输出

~~~text
2
~~~

原数组的度为 2，数字 1 和 2 都出现两次。覆盖两个 1 需要五个位置，而两个 2 相邻，因此最短长度为 2。

### 546 数组的均值分割

**第 546 名 · 4 次**　·　[力扣 805](https://leetcode.cn/problems/split-array-with-same-average/)　·　[返回索引](#题目索引)

给定一个非负整数数组，把每个元素恰好分配到两个组中的一个，每组都至少有一个元素。判断能否让两组的算术平均数相同。数值相同的不同位置可以分到不同组。

#### 输入与输出

输入一行非负整数，能分成两个非空等均值组时输出 true，否则输出 false。

#### 数据范围与约定

输入 1 至 14 个整数，每个数在 0 到 10000 之间。两组无需等长，也不要求元素连续。

#### 示例 1

输入

~~~text
1 2 3 4 5 6 7 8
~~~

输出

~~~text
true
~~~

从 1 至 8 中选 1 和 8 作一组，平均数为 4.5。另一组 2 至 7 的平均数也是 4.5，因此可以分割。

### 547 把二叉搜索树转换为累加树

**第 547 名 · 4 次**　·　[力扣 538](https://leetcode.cn/problems/convert-bst-to-greater-tree/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 把二叉搜索树转换为累加树](https://programmercarl.com/algo/binary-tree/0538-convert-bst-to-greater-tree.html)

将二叉搜索树每个节点的值改为原树中所有大于等于这个键的节点值之和。保留节点身份和树的左右连接，返回更新后的根。

#### 输入与输出

一行紧凑层序，空位写 null，空树用 []。输出更新后的层序，省略末尾连续空位。

#### 数据范围与约定

至多 63 个位置，原始键互异且在 −10000 至 10000 之间，中序严格递增。

#### 示例 1

输入

~~~text
4 2 6 1 3 5 7
~~~

输出

~~~text
[22, 27, 13, 28, 25, 18, 7]
~~~

键 4 替换为 4+5+6+7 即 22，键 1 则替换为全部键之和 28。

### 548 机器人的运动范围

**第 548 名 · 4 次**　·　[力扣 LCR 130](https://leetcode.cn/problems/ji-qi-ren-de-yun-dong-fan-wei-lcof/)　·　[返回索引](#题目索引)

机器人从 m 行 n 列网格左上角的 (0,0) 出发，每次可向上、下、左、右移动一格。不能越界，也不能进入行号和列号的十进制数位和之和超过 k 的格子。求能到达的不同格子数量。

#### 输入与输出

一行输入 m、n、k 三个以空格分隔的整数，输出可到达格子数。

#### 数据范围与约定

三项均为整数。行数和列数分别为 1 至 12，行列下标从零开始。k 在 0 至 20 之间。只统计从原点连续走到的格子。

#### 示例 1

输入

~~~text
2 3 1
~~~

输出

~~~text
3
~~~

2 行 3 列且 k 为 1 时，可进入 (0,0)、(0,1) 和 (1,0)，其他格子的数位和都超过限制。

### 549 连续差相同的数字

**第 549 名 · 4 次**　·　[力扣 967](https://leetcode.cn/problems/numbers-with-same-consecutive-differences/)　·　[返回索引](#题目索引)

找出全部满足条件的 n 位十进制正整数，任意两个相邻数字的绝对差必须恰好等于 k。首位不能是零，答案中不能有重复数字。

#### 输入与输出

第一行输入位数 n，第二行输入差值 k。按数值从小到大输出列表。

#### 数据范围与约定

演示限制为 2 至 4 位，k 介于 0 与 9 之间，首位以外允许出现零。

#### 示例 1

输入

~~~text
3
7
~~~

输出

~~~text
[181, 292, 707, 818, 929]
~~~

从 1 出发，差为 7 时只能接 8，再接 1。其余可行起点为 2、7、8、9。

### 550 3的幂

**第 550 名 · 4 次**　·　[力扣 326](https://leetcode.cn/problems/power-of-three/)　·　[返回索引](#题目索引)

给定一个整数 n，判断是否存在非负整数指数 x，使得 n 恰好等于三的 x 次方。

#### 输入与输出

输入一行十进制整数。输出 true 或 false。

#### 数据范围与约定

输入须在有符号 32 位整数范围内，三的零次方为一。

#### 示例 1

输入

~~~text
27
~~~

输出

~~~text
true
~~~

27 除以三连续三次得到一，所以它等于三的三次方。

### 551 视频拼接

**第 551 名 · 4 次**　·　[力扣 1024](https://leetcode.cn/problems/video-stitching/)　·　[返回索引](#题目索引)

有若干视频片段，每段给出开始和结束时刻。允许裁剪、重叠和重新排列，要求毫无间断地覆盖从 0 到目标时刻的全部时间。求最少使用的片段数，不能覆盖时返回 -1。

#### 输入与输出

第一行输入片段矩阵，每行用分号分隔。第二行是目标时刻，输出最少片段数，无解返回 -1。

#### 数据范围与约定

第一行是 1 至 24 个起止对，每对用空格分隔，片段之间使用分号。端点为 0 至 40 的整数，开始不晚于结束。第二行为 1 至 40 的目标时刻。

#### 示例 1

输入

~~~text
0 2;1 5;4 7;0 1
7
~~~

输出

~~~text
3
~~~

选取 [0,2]、[1,5]、[4,7] 可连续覆盖至 7。起点与终点的两段不能直接相接，故至少需要三段。

### 552 硬币

**第 552 名 · 4 次**　·　[力扣 面试题 08.11](https://leetcode.cn/problems/coin-lcci/)　·　[返回索引](#题目索引)

使用面值为 1、5、10 和 25 分的硬币凑出恰好 n 分。每种硬币的数量不限，只要各面值使用的数量相同就算同一种方案。输出方案数除以 1000000007 后的余数。

#### 输入与输出

输入一行金额 n，输出不同硬币组合数对 1000000007 取余的结果。

#### 数据范围与约定

输入 0 至 300 的整数金额。金额为零时不取硬币也算一种方案。

#### 示例 1

输入

~~~text
10
~~~

输出

~~~text
4
~~~

10 分可以用一枚 10 分、两枚 5 分、一枚 5 分加五枚 1 分，或十枚 1 分，共四种。

### 553 单字符重复子串的最大长度

**第 553 名 · 4 次**　·　[力扣 1156](https://leetcode.cn/problems/swap-for-longest-repeated-character-substring/)　·　[返回索引](#题目索引)

给定一个小写字母串，可以不操作，也可以交换任意两个位置的字符一次。求操作后最长的连续相同字符片段可以有多长。

#### 输入与输出

输入一行小写英文字母，输出至多一次交换后连续相同字母的最大长度。

#### 数据范围与约定

输入含 1 至 60 个小写字母。交换的位置不要求相邻，最终只输出长度。

#### 示例 1

输入

~~~text
aaabaaa
~~~

输出

~~~text
6
~~~

在 aaabaaa 中有六个 a，交换中间的 b 与末尾的 a 可得到六个连续 a，不可能再长。

### 554 存在重复元素

**第 554 名 · 4 次**　·　[力扣 217](https://leetcode.cn/problems/contains-duplicate/)　·　[返回索引](#题目索引)

给定一个非空整数数组。如果有至少两个不同位置的数值相等，返回 true。若每个数都只出现一次，返回 false。

#### 输入与输出

输入一行空格分隔的整数，输出 true 或 false。

#### 数据范围与约定

数组长度为 1 至 64，每项为有符号 32 位整数。下标不同的相等元素即使不相邻也算重复。

#### 示例 1

输入

~~~text
1 2 3 1
~~~

输出

~~~text
true
~~~

首项和末项都是 1，虽然中间隔着 2 和 3，仍然存在重复元素。

### 555 保持城市天际线

**第 555 名 · 4 次**　·　[力扣 807](https://leetcode.cn/problems/max-increase-to-keep-city-skyline/)　·　[返回索引](#题目索引)

正方形网格的每格记录一栋楼的高度，零表示空地。可以分别增加各格高度，但从东、西、南、北四个方向看到的天际线必须保持不变，也就是每一行和每一列的最大值不变。求所有楼的最大增高量之和。

#### 输入与输出

输入一行方阵，行内用空格、行间用分号分隔。输出最大增高量之和。

#### 数据范围与约定

网格边长为 1 至 8，高度是 0 至 100 的整数。空地也可以建楼，不允许降低原高度。

#### 示例 1

输入

~~~text
1 3;4 2
~~~

输出

~~~text
3
~~~

左上角所在行最高为 3，所在列最高为 4，因此可由 1 升至 3。右下角可由 2 升至 3，总增量为 3。

### 556 不同路径 III

**第 556 名 · 4 次**　·　[力扣 980](https://leetcode.cn/problems/unique-paths-iii/)　·　[返回索引](#题目索引)

在网格上从起点走到终点，每步只能移动到上下左右的相邻格，不得越界或经过障碍。所有非障碍格都要恰好走一次，包括起点和终点。请统计不同路线的总数。

#### 输入与输出

输入一行网格，行内用空格、行间用分号分隔。输出符合条件的路径数。

#### 数据范围与约定

网格共有 2 至 9 格，恰有一个起点 1 和一个终点 2。空地用 0 表示，障碍用 −1 表示。不同的行走顺序分别计数。

#### 示例 1

输入

~~~text
1 0 0;0 0 2
~~~

输出

~~~text
1
~~~

在两行三列网格中，沿上边一直向右再下移会过早抵达终点。先向下，再右、上、右、下，才能覆盖全部六格。

### 557 部分排序

**第 557 名 · 4 次**　·　[力扣 面试题 16.16](https://leetcode.cn/problems/sub-sort-lcci/)　·　[返回索引](#题目索引)

选择一个最短的连续区间，使得仅将其中的数升序排序，整个数组就成为非递减序列。返回这段区间的左右下标。

#### 输入与输出

输入一行整数，空数组写 []。输出从零开始的闭区间端点，已有序时返回 [-1, -1]。

#### 数据范围与约定

最多 64 个有符号 32 位整数，允许重复；空数组也视为有序。

#### 示例 1

输入

~~~text
2 6 4 8 10 9 15
~~~

输出

~~~text
[1, 5]
~~~

排序下标 1 至 5 后，数组变成 2、4、6、8、9、10、15。

### 558 监控二叉树

**第 558 名 · 4 次**　·　[力扣 968](https://leetcode.cn/problems/binary-tree-cameras/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 监控二叉树](https://programmercarl.com/algo/greedy/0968-binary-tree-cameras.html)

在二叉树节点上安装摄像头。每台可以监控自身、直接父节点和直接孩子。求让所有节点都受到监控所需的最少摄像头数量。

#### 输入与输出

一行紧凑层序，缺失节点写 null，空树用 []，输出最少台数。

#### 数据范围与约定

至多 63 个层序位置，每个节点值均为零。空树无需摄像头。

#### 示例 1

输入

~~~text
0 0 null 0 0
~~~

输出

~~~text
1
~~~

只在根的左孩子安装一台，就能同时覆盖根、这个孩子和它的两个孩子。

### 559 按奇偶排序数组 II

**第 559 名 · 4 次**　·　[力扣 922](https://leetcode.cn/problems/sort-array-by-parity-ii/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 按奇偶排序数组 II](https://programmercarl.com/algo/other/0922-sort-array-by-parity-ii.html)

一个数组中奇数与偶数个数相同。重新排列所有元素，使偶数下标存偶数，奇数下标存奇数。原题允许任意合法排列，本课固定保持同一类数的相对顺序。

#### 输入与输出

输入一行非负整数，空数组写 []，输出重排后的数组。

#### 数据范围与约定

长度为 0 至 32，元素在 0 至 1000 之间，奇偶数目相等。

#### 示例 1

输入

~~~text
4 2 5 7
~~~

输出

~~~text
[4, 5, 2, 7]
~~~

偶数依次是 4、2，奇数依次是 5、7。交替放入后得到 4、5、2、7。

### 560 杀死进程

**第 560 名 · 4 次**　·　[力扣 582](https://leetcode.cn/problems/kill-process/)　·　[返回索引](#题目索引)

给出一棵进程树，每个进程对应一个唯一的正整数编号，父编号为零表示根。模拟终止指定进程及它的所有直接、间接子进程。请按原编号数组中的出现顺序输出受影响的编号。只处理输入数据，不操作系统进程。

#### 输入与输出

第一行输入进程编号数组，第二行输入对应的父编号，第三行输入目标编号。输出受影响的编号数组。

#### 数据范围与约定

进程数为 1 至 16，编号在 1 至 100 之间。两个数组等长，根唯一，其他父编号存在且无环。目标必须在树内。

#### 示例 1

输入

~~~text
1 3 10 5
3 0 5 3
5
~~~

输出

~~~text
[10, 5]
~~~

目标 5 的子进程是 10，其他进程不受影响。原列表中 10 排在 5 前，因此返回 [10, 5]。

### 561 判断一个点是否在三角形内

**第 561 名 · 4 次 · 补充题19**　·　[力扣练习 812](https://leetcode.cn/problems/largest-triangle-area/)　·　[返回索引](#题目索引)

补充题19。力扣链接用于相关练习，输入和任务可能与本题不同。

给出平面上三个顶点 A、B、C 和待判断的点 P。若 P 在三角形 ABC 内部或边界上，返回 true，否则返回 false。三个顶点共线或有顶点重合时按退化情形返回 false。

#### 输入与输出

一行按 A、B、C、P 的顺序输入四对坐标。每对用空格分隔横纵坐标，点之间用分号分隔。输出 true 或 false。

#### 数据范围与约定

四个点各有两个整数坐标，每个坐标在 −10000 至 10000 之间。按顺时针或逆时针列出顶点均可。相关练习为力扣 812「最大三角形面积」，本题是独立补充题。

#### 示例 1

输入

~~~text
0 0;4 0;0 4;1 1
~~~

输出

~~~text
true
~~~

三条边为坐标轴和连接 (4,0) 与 (0,4) 的线段。点 (1,1) 在两轴正侧且坐标之和小于 4，故在三角形内。

### 562 摆动排序

**第 562 名 · 4 次**　·　[力扣 280](https://leetcode.cn/problems/wiggle-sort/)　·　[返回索引](#题目索引)

原地重新排列给定整数数组，使每个奇数下标处的值都不小于左右相邻的值。只存在一侧邻居时只比较这一侧，相邻项可以相等。保留原数组的所有元素及次数。

#### 输入与输出

输入一行非空整数，原地摆动排序并输出修改后的数组。下标从零开始。

#### 数据范围与约定

输入 1 至 60 个有符号 32 位整数。多解时演示将升序序列中下标 1 与 2、3 与 4 等完整数对交换，单独的末项保持原位。

#### 示例 1

输入

~~~text
3 5 2 1 6 4
~~~

输出

~~~text
[1, 3, 2, 5, 4, 6]
~~~

把 1、2、3、4、5、6 排成 1、3、2、5、4、6，三个奇数下标处的值均不小于相邻的值。

### 563 网络延迟时间

**第 563 名 · 4 次**　·　[力扣 743](https://leetcode.cn/problems/network-delay-time/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 网络延迟时间](https://programmercarl.com/algo/other/0743-network-delay-time.html)

有 n 个编号从 1 开始的节点，每条有向边给出发送信号所需时间。源节点 k 在时刻零发出信号，收到信号的节点可立即同时向所有出边转发。求所有节点都收到信号所需的最短时间。若有节点永远收不到，返回 −1。

#### 输入与输出

第一行输入 n 和 k，第二行输入边表。每条边写起点、终点、时间，边之间用分号分隔，无边写 []。输出总延迟或 −1。

#### 数据范围与约定

节点数为 1 至 12，源编号在 1 至 n 之间。最多 36 条有向边，端点不同，同一有序端点对只出现一次。时间为 0 至 100 的整数。

#### 示例 1

输入

~~~text
4 2
2 1 1;2 3 1;3 4 1
~~~

输出

~~~text
2
~~~

源节点 2 在时刻 1 同时到达 1 和 3，接着由 3 在时刻 2 到达 4，最后一个节点在时刻 2 收到信号。

### 564 二叉搜索树中的搜索

**第 564 名 · 4 次**　·　[力扣 700](https://leetcode.cn/problems/search-in-a-binary-search-tree/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 二叉搜索树中的搜索](https://programmercarl.com/algo/binary-tree/0700-search-in-a-binary-search-tree.html)

给定严格二叉搜索树和一个目标键。找到值等于目标的原节点，返回以它为根的整棵子树。若树中没有此键，返回空树。

#### 输入与输出

第一行输入紧凑层序，空位用 null，空树用 []。第二行输入目标键。输出结果树的层序，省略末尾空位。

#### 数据范围与约定

层序最多 63 个位置，节点值和目标均为有符号 32 位整数，原树键值互不相同。

#### 示例 1

输入

~~~text
4 2 7 1 3
2
~~~

输出

~~~text
[2, 1, 3]
~~~

目标 2 位于根 4 的左侧。找到后连同左右孩子 1 和 3 一起返回。

### 565 摆动排序 II

**第 565 名 · 4 次**　·　[力扣 324](https://leetcode.cn/problems/wiggle-sort-ii/)　·　[返回索引](#题目索引)

将非空整数数组原地重新排列，使所有奇数下标上的值都严格大于它们的每个邻居，偶数下标上的值严格小于相邻峰值。必须保留每个值的出现次数。

#### 输入与输出

输入一行可严格摆动的整数，原地重排后输出数组。若不可能实现严格不等式，提示输入无效。

#### 数据范围与约定

一行输入 1 至 60 个整数，须存在合法排列。为统一演示，将较小的向上取整一半倒序放入偶数位，其余倒序放入奇数位。

#### 示例 1

输入

~~~text
1 5 1 1 6 4
~~~

输出

~~~text
[1, 6, 1, 5, 1, 4]
~~~

原数组有三个 1 可占据所有谷位，峰位从大到小放 6、5、4，得到 [1, 6, 1, 5, 1, 4]。

### 566 移除链表元素

**第 566 名 · 4 次**　·　[力扣 203](https://leetcode.cn/problems/remove-linked-list-elements/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 移除链表元素](https://programmercarl.com/algo/linked-list/0203-remove-linked-list-elements.html)

给定单链表和目标值，删去其中所有值等于目标的节点，保持其余节点的相对顺序，返回删除后的头节点。

#### 输入与输出

第一行输入链表值，空链写 []。第二行输入目标值。输出剩余节点值列表。

#### 数据范围与约定

最多 40 个节点，所有输入均为有符号 32 位整数。允许多次连续命中。

#### 示例 1

输入

~~~text
1 6 6 2 3 6
6
~~~

输出

~~~text
[1, 2, 3]
~~~

两个连续的 6 和末尾的 6 都必须删除，剩余节点依次为 1、2、3。

### 567 删除链表的节点

**第 567 名 · 4 次**　·　[力扣 LCR 136](https://leetcode.cn/problems/shan-chu-lian-biao-de-jie-dian-lcof/)　·　[返回索引](#题目索引)

在一条节点值互不相同的单链表中删除值等于目标的节点。返回新的头节点。目标不存在时保留原链表。

#### 输入与输出

第一行输入链表值，空链写 []。第二行输入目标值。输出剩余节点值列表。

#### 数据范围与约定

最多 40 个节点，所有输入均为有符号 32 位整数。节点值两两不同。

#### 示例 1

输入

~~~text
4 5 1 9
5
~~~

输出

~~~text
[4, 1, 9]
~~~

删除值 5 后，4 的后继直接变为 1，后面的 9 仍然保留。

### 568 不同字符的最小子序列

**第 568 名 · 3 次**　·　[力扣 1081](https://leetcode.cn/problems/smallest-subsequence-of-distinct-characters/)　·　[返回索引](#题目索引)

给定一个小写字母串，从中选取一个子序列，要求原串中的每种不同字母恰好出现一次。字符相对次序不能改变，在满足要求的所有子序列中返回字典序最小者。

#### 输入与输出

输入一行小写字母，输出字典序最小的不重复子序列。空串用 "" 表示。

#### 数据范围与约定

一行输入至多 60 个小写英文字母。空串用 "" 表示，空串对应的输出也是空串。

#### 示例 1

输入

~~~text
cbacdcbc
~~~

输出

~~~text
acdb
~~~

cbacdcbc 中需要保留 a、b、c、d 四种字母。选取 a、c、d、b 可以保留原顺序，而在 a 后马上选 b 会失去 d。

### 569 最大人工岛

**第 569 名 · 3 次**　·　[力扣 827](https://leetcode.cn/problems/making-a-large-island/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 最大人工岛](https://programmercarl.com/algo/other/0827-making-a-large-island.html)

正方形网格中的 1 是陆地，0 是水域。水平或竖直相邻的陆地属于同一座岛。你最多可以把一个 0 改成 1，求操作后最大岛屿的面积，面积等于岛中的格子数。

#### 输入与输出

输入一行零一方阵，行内用空格、行间用分号分隔。输出最大可得岛屿面积。

#### 数据范围与约定

边长为 1 至 4，每格只能是 0 或 1。允许没有水域或没有陆地。对角接触不算连通。

#### 示例 1

输入

~~~text
1 0;0 1
~~~

输出

~~~text
3
~~~

任选一块水域填成陆地，都能连接原先对角线上的两座单格岛，因此最大面积是 3。

### 570 日期之间隔几天

**第 570 名 · 3 次**　·　[力扣 1360](https://leetcode.cn/problems/number-of-days-between-two-dates/)　·　[返回索引](#题目索引)

给定两个公历日期，求从较早日期走到较晚日期需要经过的天数。输入的先后顺序不影响结果，同一天的间隔为零。

#### 输入与输出

分两行输入公历日期，输出两个日期相隔的非负天数。

#### 数据范围与约定

每行输入一个有效日期，格式为 YYYY-MM-DD。年份为 1971 至 2100，月份和日号均用两位数字。

#### 示例 1

输入

~~~text
2020-02-28
2020-03-01
~~~

输出

~~~text
2
~~~

2020 年是闰年。从 2 月 28 日到 3 月 1 日需要先经过 2 月 29 日，间隔为两天。

### 571 消失的两个数字

**第 571 名 · 3 次**　·　[力扣 面试题 17.19](https://leetcode.cn/problems/missing-two-lcci/)　·　[返回索引](#题目索引)

从 1 到 n 的整数中去掉两个不同的数，剩下的数打乱顺序给出。找出缺失的两个整数，按从小到大的顺序输出。

#### 输入与输出

输入一行互异整数，输出按升序排列的两个缺失编号。

#### 数据范围与约定

一行输入 0 至 80 个互不相同的整数，n 为数组长度加二，每项必须在 1 至 n 之间。空数组写作 []。

#### 示例 1

输入

~~~text
4 1 3
~~~

输出

~~~text
[2, 5]
~~~

输入 4、1、3 时原编号从 1 至 5，其中缺少 2 和 5，因此返回 [2, 5]。

### 572 最长重复子串

**第 572 名 · 3 次**　·　[力扣 1062](https://leetcode.cn/problems/longest-repeating-substring/)　·　[返回索引](#题目索引)

给定一个小写字母串，找出至少在两个不同起始位置出现的最长连续子串，返回它的长度。两次出现可以重叠，没有重复子串时返回零。

#### 输入与输出

输入一行非空小写字母串，输出最长重复子串长度。

#### 数据范围与约定

输入 1 至 48 个小写字母。必须选择连续字符，重复子串的不同副本可以占用相同位置。

#### 示例 1

输入

~~~text
banana
~~~

输出

~~~text
3
~~~

banana 的下标 1 和 3 都可以开始读出 ana，长度为 3。两处出现共享一个 a，更长的子串没有重复。

### 573 搜索推荐系统

**第 573 名 · 3 次**　·　[力扣 1268](https://leetcode.cn/problems/search-suggestions-system/)　·　[返回索引](#题目索引)

给定一组互不相同的商品名称和一个搜索词。每输入搜索词的一个字母，就列出以当前已输入部分开头的商品，按英文字典序取最前面三个。若不足三个则全部返回，没有匹配时返回空列表。

#### 输入与输出

第一行输入空格分隔的商品名，第二行输入搜索词。输出一个二维列表，依次列出每个非空前缀的推荐项。

#### 数据范围与约定

商品数量为 1 至 24。商品名和搜索词分别由 1 至 12 个小写英文字母组成。每输入一个字母都要产生一组推荐结果。

#### 示例 1

输入

~~~text
mobile mouse moneypot monitor mousepad
mouse
~~~

输出

~~~text
[[mobile, moneypot, monitor], [mobile, moneypot, monitor], [mouse, mousepad], [mouse, mousepad], [mouse, mousepad]]
~~~

输入 m 或 mo 时，最靠前的是 mobile、moneypot、monitor。输入 mou 后只剩 mouse 和 mousepad，这两项也都匹配完整搜索词。

### 574 一年中的第几天

**第 574 名 · 3 次**　·　[力扣 1154](https://leetcode.cn/problems/day-of-the-year/)　·　[返回索引](#题目索引)

给定公历中的一个有效日期，计算它是该年中的第几天。每年 1 月 1 日是第一天，闰年的 2 月有 29 天，其余年份的 2 月有 28 天。

#### 输入与输出

输入一行公历日期，输出从一开始计算的年内日号。

#### 数据范围与约定

按 YYYY-MM-DD 输入有效日期。演示支持 1971 至 2100 年，月份和日期均写作两位。

#### 示例 1

输入

~~~text
2020-03-01
~~~

输出

~~~text
61
~~~

2020 年是闰年，一月有 31 天，二月有 29 天，加上三月第一天即第 61 天。

### 575 二叉搜索树节点最小距离

**第 575 名 · 3 次**　·　[力扣 783](https://leetcode.cn/problems/minimum-distance-between-bst-nodes/)　·　[返回索引](#题目索引)

给定一棵至少有两个节点的二叉搜索树。任选两个不同的节点，计算它们的值之差的绝对值。请从全部可能的节点对中找到最小的绝对差并返回。

#### 输入与输出

一行输入层序节点值，空孩子写 null，末尾空缺可以省略。输出最小差。

#### 数据范围与约定

至少两个节点，输入为合法二叉搜索树，各值在 32 位有符号整数范围内，中序遍历严格递增。结果用 64 位整数。

#### 示例 1

输入

~~~text
4 2 6 1 3
~~~

输出

~~~text
1
~~~

中序遍历得到 1、2、3、4、6，相邻差分别为 1、1、1、2，最小为 1。

### 576 猜数字游戏

**第 576 名 · 3 次**　·　[力扣 299](https://leetcode.cn/problems/bulls-and-cows/)　·　[返回索引](#题目索引)

给出等长的秘密数字串和猜测串。值与位置都正确的项算作 A；去掉这些项后，位置错误但能匹配到同值的项算作 B。每个位置至多用一次，返回形如 1A3B 的提示。

#### 输入与输出

两行分别输入秘密串、猜测串，保留前导零。输出 A 和 B 各自的数量与标记。

#### 数据范围与约定

两串均由 1 至 40 个十进制数字组成，长度相同，可含重复数字。

#### 示例 1

输入

~~~text
1807
7810
~~~

输出

~~~text
1A3B
~~~

8 在第二个位置完全正确。1、0、7 都能在另一位置找到，因此返回 1A3B。

### 577 小于 K 的两数之和

**第 577 名 · 3 次**　·　[力扣 1099](https://leetcode.cn/problems/two-sum-less-than-k/)　·　[返回索引](#题目索引)

从数组中选择下标不同的两个数，要求它们的和严格小于给定整数 K。求满足条件的最大和；如果不存在这样的两个位置，返回 −1。

#### 输入与输出

第一行输入正整数数组，空数组写 []。第二行输入 K。输出最大合法和或 −1。

#### 数据范围与约定

演示数组最多 40 个数，各项为 1 至 1000，K 为 1 至 2000。允许重复值。

#### 示例 1

输入

~~~text
34 23 1 24 75 33 54 8
60
~~~

输出

~~~text
58
~~~

和 34+24=58 最接近 60 且严格小于它；其余可选对都没有更大的合法和。

### 578 最小体力消耗路径

**第 578 名 · 3 次**　·　[力扣 1631](https://leetcode.cn/problems/path-with-minimum-effort/)　·　[返回索引](#题目索引)

从高度网格左上角走到右下角，每步可以移到上下左右的一个相邻格。每一步的代价为两格高度差的绝对值，整条路线的体力消耗为所有步中最大的代价。求可能的最小体力消耗。

#### 输入与输出

输入一行高度矩阵，行内用空格、行间用分号分隔。输出最小可能的最大高度差。

#### 数据范围与约定

行列数分别为 1 至 5，高度是 1 至 100 的整数。起点与终点相同时消耗为零。

#### 示例 1

输入

~~~text
1 2 2;3 8 2;5 3 5
~~~

输出

~~~text
2
~~~

沿左列向下再沿底行向右，经过 1、3、5、3、5，各步高度差均为 2。若限制为 1，起点所在区域无法到达终点。

### 579 不含 AAA 或 BBB 的字符串

**第 579 名 · 3 次**　·　[力扣 984](https://leetcode.cn/problems/string-without-aaa-or-bbb/)　·　[返回索引](#题目索引)

给定 a 和 b 两个非负整数，构造一个只含小写字母 a 和 b 的字符串，其中字母 a 恰好出现 a 次，字母 b 恰好出现 b 次，并且不允许有三个相同的连续字母。

#### 输入与输出

第一行是字母 a 的数量，第二行是字母 b 的数量，输出满足要求的字符串。

#### 数据范围与约定

两个数量各在 0 到 40 之间，总数至少一且存在有效解。演示优先使用剩余较多的字母，余量相同时优先最初较多者，初始也相同则优先 a。若会产生三连则换另一种。

#### 示例 1

输入

~~~text
4
1
~~~

输出

~~~text
aabaa
~~~

四个 a 和一个 b 可以排成 aabaa，用 b 分开两组 a，每组只有两项。

### 580 搜索旋转排序数组 II

**第 580 名 · 3 次**　·　[力扣 81](https://leetcode.cn/problems/search-in-rotated-sorted-array-ii/)　·　[返回索引](#题目索引)

非递减整数数组在某个位置整体循环移动后得到 nums，允许相等元素和零次移动。判断给定目标值是否至少在 nums 中出现一次。

#### 输入与输出

第一行输入旋转后的数组，第二行输入目标值。输出 true 或 false。

#### 数据范围与约定

数组含 1 至 64 个有符号 32 位整数，并且能由一个非递减数组循环移动得到。目标也是有符号 32 位整数。

#### 示例 1

输入

~~~text
2 5 6 0 0 1
0
~~~

输出

~~~text
true
~~~

数组可由 0、0、1、2、5、6 顺序排列后循环移动得到。目标 0 出现在下标 3 和 4，返回 true。

### 581 01 矩阵

**第 581 名 · 3 次**　·　[力扣 542](https://leetcode.cn/problems/01-matrix/)　·　[返回索引](#题目索引)

给定仅有 0 和 1 的矩阵，求每格到最近的 0 的最少移动步数。每步只能上下左右移动一格，所有格子都允许通过。请按原矩阵的行列顺序返回距离。

#### 输入与输出

输入一行零一矩阵，行内用空格、行间用分号分隔。输出同形状的整数距离矩阵。

#### 数据范围与约定

行数和列数均在 1 至 6 之间，至少有一个零。原本为零的格子到自身的距离为零。

#### 示例 1

输入

~~~text
0 0 0;0 1 0;1 1 1
~~~

输出

~~~text
[[0, 0, 0], [0, 1, 0], [1, 2, 1]]
~~~

底行中间到最近的零至少要走两步。底行两端上方各有一个零，因此只需一步。

### 582 合并石头的最低成本

**第 582 名 · 3 次**　·　[力扣 1000](https://leetcode.cn/problems/minimum-cost-to-merge-stones/)　·　[返回索引](#题目索引)

有一排石堆，每次必须选择恰好 k 个相邻石堆合成一堆，支付这些石堆所含石子的总数作为费用。求合成一堆的最低总费用，若无法完成则返回 -1。

#### 输入与输出

第一行输入石堆数量数组，第二行输入每次合并的堆数 k，输出最低总费用或 -1。

#### 数据范围与约定

第一行是 1 至 9 个整数，每堆有 1 至 100 个石子。第二行输入 2 至 9 的整数 k。已经只有一堆时无需付费。

#### 示例 1

输入

~~~text
3 2 4 1
2
~~~

输出

~~~text
20
~~~

对 [3,2,4,1] 每次合并两堆。先合并 3 和 2，再合并 4 和 1，最后合并两个 5，总价为 5+5+10=20。

### 583 账户合并

**第 583 名 · 3 次**　·　[力扣 721](https://leetcode.cn/problems/accounts-merge/)　·　[返回索引](#题目索引)

每条账户记录包含姓名和至少一个邮箱。共用邮箱的记录属于同一人，间接关联也要合并。仅仅同名不代表同一人。每组先输出姓名，再按字典序输出去重后的邮箱。各组按其最早出现的账户顺序排列。

#### 输入与输出

首行输入账户数，其后每行输入姓名和用空格分隔的邮箱。输出合并后的账户列表。

#### 数据范围与约定

输入 1 至 12 个账户，每个账户含 1 至 6 个邮箱。姓名由 1 至 12 个英文字母组成，邮箱采用小写字母或数字组成的用户名、@ 和小写域名，各段长度 1 至 8，以 .com 结尾。同邮箱必须同名。

#### 示例 1

输入

~~~text
3
Ann b@x.com a@x.com
Ann c@x.com b@x.com
Ann z@x.com
~~~

输出

~~~text
[[Ann, a@x.com, b@x.com, c@x.com], [Ann, z@x.com]]
~~~

前两个 Ann 账户共用 b@x.com，因此合并并按序输出三个邮箱。最后一个 Ann 没有共用邮箱，仍是独立账户。

### 584 字母大小写全排列

**第 584 名 · 3 次**　·　[力扣 784](https://leetcode.cn/problems/letter-case-permutation/)　·　[返回索引](#题目索引)

给定仅含英文字母和数字的字符串，每个字母都可以独立改为大写或小写，数字保持不变。列出所有不同结果。为便于比较，按 ASCII 字典序排列。

#### 输入与输出

输入一行字母和数字，输出所有变化后的字符串组成的列表。

#### 数据范围与约定

演示长度为 1 至 8，区分大小写。每个位置只能改变大小写，不能改变相对次序。

#### 示例 1

输入

~~~text
a1B
~~~

输出

~~~text
[A1B, A1b, a1B, a1b]
~~~

a 和 B 各自有两种大小写选择，数字 1 保持原位，因此共有四个结果。

### 585 堆箱子

**第 585 名 · 3 次**　·　[力扣 面试题 08.13](https://leetcode.cn/problems/pile-box-lcci/)　·　[返回索引](#题目索引)

有一组不能旋转的箱子，每只给出宽度、深度和高度。上面箱子的三个尺寸都必须严格小于下方箱子的对应尺寸，每只箱子最多用一次。任选若干只堆叠，求可以达到的最大总高度。

#### 输入与输出

输入分号分隔的宽深高三元组，每项不超过 100，输出最大堆叠高度。

#### 数据范围与约定

输入 1 至 14 行，每行按宽、深、高给出三个 1 至 100 的整数。箱子之间以分号隔开，尺寸相同的两只箱子不能相叠。

#### 示例 1

输入

~~~text
1 1 1;2 2 2;3 3 3
~~~

输出

~~~text
6
~~~

三个箱子的宽、深、高分别同时递增，将 3×3×3 放在底部，2×2×2 居中，1×1×1 放在顶部，总高度为 6。

### 586 灯泡开关

**第 586 名 · 3 次**　·　[力扣 319](https://leetcode.cn/problems/bulb-switcher/)　·　[返回索引](#题目索引)

编号 1 至 n 的灯起初全部关闭。执行 n 轮操作，第 i 轮切换所有编号为 i 的倍数的灯，开变关、关变开。求结束时仍亮着的灯数。

#### 输入与输出

输入一行灯泡数量 n，输出最终亮灯数。

#### 数据范围与约定

n 为 0 至 1000000000 的整数。零盏灯时不执行操作。

#### 示例 1

输入

~~~text
10
~~~

输出

~~~text
3
~~~

编号 1、4、9 有奇数个因子，其他灯都切换了偶数次，所以十盏中有三盏亮。

### 587 矩阵的最大非负积

**第 587 名 · 3 次**　·　[力扣 1594](https://leetcode.cn/problems/maximum-non-negative-product-in-a-matrix/)　·　[返回索引](#题目索引)

从矩阵左上角走到右下角，每一步只能向下或向右一格。将经过的所有格子的数相乘，包含起点和终点。若存在非负乘积，求其中的最大值对 1000000007 的余数，否则返回 -1。

#### 输入与输出

输入一个矩阵，行间用分号分隔，输出最大非负积取余后的结果。不存在时输出 -1。

#### 数据范围与约定

矩阵有 1 至 6 行、1 至 6 列，元素在 −9 至 9 之间。零是合法的非负乘积，比较大小之后才取余。

#### 示例 1

输入

~~~text
1 -2 1;1 -2 1;3 -4 1
~~~

输出

~~~text
8
~~~

从起点向下、向右、向下、向右，经过 1、1、−2、−4、1，两个负数相乘得到最大非负积 8。

### 588 钥匙和房间

**第 588 名 · 3 次**　·　[力扣 841](https://leetcode.cn/problems/keys-and-rooms/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 钥匙和房间](https://programmercarl.com/algo/other/0841-keys-and-rooms.html)

有 n 个从 0 开始编号的房间，起初只能进入 0 号。每个房间里有若干钥匙，每把钥匙可以打开对应编号的房间。钥匙不消耗，房间可重复进入。请判断能否进入全部房间。

#### 输入与输出

首行输入房间数 n，其后依次输入每个房间的钥匙编号，每个房间占一行，多个编号用空格分隔。没有钥匙写 []。输出 true 或 false。

#### 数据范围与约定

房间数为 1 至 16，钥匙编号为 0 至 n−1。一个房间内的钥匙互不重复，不同房间可以含相同钥匙。

#### 示例 1

输入

~~~text
4
1
2
3
[]
~~~

输出

~~~text
true
~~~

先在 0 号房间拿到 1 号钥匙，再依次找到 2 号和 3 号钥匙。即使最后一间没有钥匙也已经全部到达。

### 589 地图分析

**第 589 名 · 3 次**　·　[力扣 1162](https://leetcode.cn/problems/as-far-from-land-as-possible/)　·　[返回索引](#题目索引)

正方形地图中 1 表示陆地，0 表示海洋。两格的距离是行差和列差的绝对值之和。对每个海格先求到最近陆地的距离，再返回这些距离里的最大值。全为陆地或全为海洋时返回 −1。

#### 输入与输出

输入一行零一方阵，行内用空格、行间用分号分隔。输出最大最近距离，不存在两种地形时输出 −1。

#### 数据范围与约定

地图边长为 1 至 6，元素为 0 或 1。距离只按水平和竖直移动计算，对角方向不能一步到达。

#### 示例 1

输入

~~~text
1 0 1;0 0 0;1 0 1
~~~

输出

~~~text
2
~~~

四个角都是陆地，中心海格离任何一个角都要走两步，其余海格只需一步，所以最大距离为 2。

### 590 K个逆序对数组

**第 590 名 · 3 次**　·　[力扣 629](https://leetcode.cn/problems/k-inverse-pairs-array/)　·　[返回索引](#题目索引)

把从 1 到 n 的每个整数恰好使用一次组成一个排列。若某个较早位置的值大于较晚位置的值，就形成一个逆序对。求恰好有 k 个逆序对的不同排列数，对 1000000007 取余。

#### 输入与输出

分两行输入 n 和 k，输出符合条件的排列数量对 1000000007 取余的结果。

#### 数据范围与约定

第一行输入 1 至 18 的整数 n，第二行输入 0 至 100 的整数 k。不存在合法排列时返回零。

#### 示例 1

输入

~~~text
3
1
~~~

输出

~~~text
2
~~~

三个元素的排列中，132 和 213 都恰有一个逆序对，其余排列的逆序对数不是一，所以答案为 2。

### 591 链表中的下一个更大节点

**第 591 名 · 3 次**　·　[力扣 1019](https://leetcode.cn/problems/next-greater-node-in-linked-list/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 下一个更大元素](https://programmercarl.com/algo/monotonic-stack/0496-next-greater-element-i.html)

对单链表的每个节点，找出其后第一个值严格大于它的节点。按原链顺序输出这些节点的值，某处没有这样的节点则填零。

#### 输入与输出

一行输入链表中的正整数，空链用 []。输出等长整数列表。

#### 数据范围与约定

演示链长最多 40，节点值为 1 至 1000000000，可以重复。

#### 示例 1

输入

~~~text
2 1 5
~~~

输出

~~~text
[5, 5, 0]
~~~

2 和 1 在向后搜索时都先遇到大于自身的 5，而 5 之后没有节点，所以末项为零。

### 592 括号的分数

**第 592 名 · 3 次**　·　[力扣 856](https://leetcode.cn/problems/score-of-parentheses/)　·　[返回索引](#题目索引)

计算非空合法圆括号串的得分。空括号对 () 得一分，两个合法串拼接时得分相加，一个合法串被新的一对括号包围时得分翻倍。

#### 输入与输出

一行输入只含圆括号的合法串，输出整数得分。

#### 数据范围与约定

长度为 2 至 50，每个前缀的左括号数不少于右括号数，整个串左右括号数相等。

#### 示例 1

输入

~~~text
(()(()))
~~~

输出

~~~text
6
~~~

里面的 () 和 (()) 分别为 1 和 2，拼接后为 3，再被最外层翻倍得到 6。

### 593 下一个更大元素 I

**第 593 名 · 3 次**　·　[力扣 496](https://leetcode.cn/problems/next-greater-element-i/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 下一个更大元素](https://programmercarl.com/algo/monotonic-stack/0496-next-greater-element-i.html)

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

### 594 统计全为 1 的正方形子矩阵

**第 594 名 · 3 次**　·　[力扣 1277](https://leetcode.cn/problems/count-square-submatrices-with-all-ones/)　·　[返回索引](#题目索引)

给定只含 0 和 1 的矩形网格，统计所有内部每个单元都是 1 的正方形子矩阵。正方形的边平行于网格线，不同位置或不同边长分别计数。

#### 输入与输出

输入一行整数矩阵，行间用分号分隔，同一行的单元用空格分隔。输出满足条件的正方形总数。

#### 数据范围与约定

行数和列数均在 1 至 10 之间，每行等长。单格的 1 也算正方形，多个正方形可以重叠。

#### 示例 1

输入

~~~text
0 1 1 1;1 1 1 1;0 1 1 1
~~~

输出

~~~text
15
~~~

网格中有十个单格为 1，有四个边长为二的全 1 方形，最右三列还构成一个边长为三的方形，共 15 个。

### 595 数字序列中某一位的数字

**第 595 名 · 3 次**　·　[力扣 LCR 163](https://leetcode.cn/problems/shu-zi-xu-lie-zhong-mou-yi-wei-de-shu-zi-lcof/)　·　[返回索引](#题目索引)

将非负整数从零开始按顺序连续写下，得到 0123456789101112… 这一无限序列。给定从零计数的下标 n，返回该位置上的单个十进制数字。

#### 输入与输出

输入一行从零计数的下标 n，输出该位置的数字，取值为 0 至 9。

#### 数据范围与约定

n 是 0 至 2147483647 之间的整数。序列从数字 0 开始，整数之间没有空格，整数本身没有多余的前导零。

#### 示例 1

输入

~~~text
11
~~~

输出

~~~text
0
~~~

下标 0 到 9 分别对应一位整数 0 到 9。下标 10 和 11 依次读到整数 10 的第一位和第二位，因此下标 11 的答案是 0。

### 596 最大单词长度乘积

**第 596 名 · 3 次**　·　[力扣 318](https://leetcode.cn/problems/maximum-product-of-word-lengths/)　·　[返回索引](#题目索引)

从给定单词数组中选取下标不同且没有公共字母的两个单词，求它们长度乘积的最大值。如果没有符合条件的单词对，返回零。

#### 输入与输出

输入一行用空格分隔的小写英文单词，输出最大长度乘积。不存在合法配对时输出 0。

#### 数据范围与约定

输入 2 至 12 个单词，每个单词由 1 至 12 个小写英文字母组成。单词可以重复，长度按所有字符计，包括重复字母。

#### 示例 1

输入

~~~text
abcw baz foo bar xtfn abcdef
~~~

输出

~~~text
16
~~~

abcw 与 xtfn 各有四个字母，且没有公共字母。最长的 abcdef 与其余每个词都有交集，所以最大乘积是 4×4=16。

### 597 解析布尔表达式

**第 597 名 · 3 次**　·　[力扣 1106](https://leetcode.cn/problems/parsing-a-boolean-expression/)　·　[返回索引](#题目索引)

计算布尔表达式。常量 t 表示真，f 表示假。!(表达式) 取反，&(表达式列表) 要求全部为真，|(表达式列表) 要求至少一个为真。参数可以继续嵌套。

#### 输入与输出

输入一行不含空格的合法表达式，多项参数用英文逗号分隔。输出 true 或 false。

#### 数据范围与约定

长度为 1 至 80。取反仅有一个参数，与和或至少各有一个参数。

#### 示例 1

输入

~~~text
&(!(f),&(t,t))
~~~

输出

~~~text
true
~~~

先算 !(f) 为真，内层与为真，因此最外层与得到真。

### 598 最短的桥

**第 598 名 · 3 次**　·　[力扣 934](https://leetcode.cn/problems/shortest-bridge/)　·　[返回索引](#题目索引)

一张零一方形地图中有两座岛。水平或竖直相连的 1 构成同一座岛，0 表示水。每次可将一个水格变为陆地。求至少要改变多少个水格才能使两座岛相连。

#### 输入与输出

输入一行零一方阵，行内用空格、行间用分号分隔。输出最少需要改变的水格数。

#### 数据范围与约定

地图边长为 2 至 5，所有格子为 0 或 1，且按四邻域划分恰好有两座岛。对角相邻的两个格子不能直接连通。

#### 示例 1

输入

~~~text
1 0 0;0 0 0;0 0 1
~~~

输出

~~~text
3
~~~

两座岛分居左上和右下，任意最短路线要走四步，起点和终点都是陆地，因此只需改变中间三个水格。

### 599 太平洋大西洋水流问题

**第 599 名 · 3 次**　·　[力扣 417](https://leetcode.cn/problems/pacific-atlantic-water-flow/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 太平洋大西洋水流问题](https://programmercarl.com/algo/other/0417-pacific-atlantic-water-flow.html)

左边与上边连接太平洋，右边与下边连接大西洋。水可以从一个格子流向上下左右高度不超过它的邻格，也可以从边界直接入海。请按行号、列号递增顺序，输出能分别沿某条路线流入两片海洋的所有坐标。

#### 输入与输出

输入一行高度矩阵，行内用空格、行间用分号分隔。输出按行优先排列的坐标对列表。

#### 数据范围与约定

高度矩阵的行数和列数分别为 1 至 4，每项为 0 至 100 的整数。坐标从零开始。相同高度可以互相流动，流入两片海洋的路线可以不同。

#### 示例 1

输入

~~~text
1 2;4 3
~~~

输出

~~~text
[[0, 1], [1, 0], [1, 1]]
~~~

左上角高度 1，无法流向更高的邻格。另两个角本身就与两片海洋接壤，右下角则可以向上流到上边界。

### 600 找到小镇的法官

**第 600 名 · 3 次**　·　[力扣 997](https://leetcode.cn/problems/find-the-town-judge/)　·　[返回索引](#题目索引)

小镇有 n 位居民，编号 1 至 n。给定若干条有向信任关系。法官不信任任何人，但除法官外所有人都信任法官。若有符合条件的居民则返回其编号，否则返回 −1。

#### 输入与输出

第一行输入人数 n。第二行输入信任关系，每对依次写信任者与被信任者，关系之间用分号分隔，无关系写 []。输出编号或 −1。

#### 数据范围与约定

人数为 1 至 24，关系数不超过 64 条。每对编号不同且都在 1 至 n 范围内，有序编号对互不重复。只有一人且没有关系时，此人是法官。

#### 示例 1

输入

~~~text
3
1 3;2 3
~~~

输出

~~~text
3
~~~

1 和 2 都信任 3，而 3 没有信任其他人，所以 3 同时满足两个条件。

### 601 丑数

**第 601 名 · 3 次**　·　[力扣 LCR 168](https://leetcode.cn/problems/chou-shu-lcof/)　·　[返回索引](#题目索引)

丑数是只含质因子 2、3、5 的正整数，1 也计入。把这些数从小到大排列并去重，求从 1 开始计数的第 n 个丑数。

#### 输入与输出

输入排名 n，输出对应的正整数。可以重复使用因子 2、3、5。

#### 数据范围与约定

演示使用 1 至 180 的排名。1 是第一个丑数，相同数字无论有多少种生成方式都只出现一次。

#### 示例 1

输入

~~~text
10
~~~

输出

~~~text
12
~~~

最初十个丑数是 1、2、3、4、5、6、8、9、10、12。6 可以由两种乘法得到，却只能占一个名次。

### 602 拼车

**第 602 名 · 3 次**　·　[力扣 1094](https://leetcode.cn/problems/car-pooling/)　·　[返回索引](#题目索引)

一辆初始空车只向东行驶。每组乘客在指定位置一起上车，在更东边的指定位置一起下车。给出全部行程和座位数，判断汽车能否接送所有人且始终不超载。

#### 输入与输出

首行每组按人数、起点、终点输入，数字以空格分隔，组间用分号。第二行输入容量，输出 true 或 false。

#### 数据范围与约定

行程数为 1 至 16，每组人数和总容量均为 1 至 100。位置为 0 至 30 的整数，上车位置严格小于下车位置。同站先下后上。

#### 示例 1

输入

~~~text
2 1 5;3 3 7
4
~~~

输出

~~~text
false
~~~

车到位置 3 时，原来的两位乘客尚未下车，又有三位上车，共五人超过四个座位，所以返回假。

### 603 两数之和 IV - 输入 BST

**第 603 名 · 3 次**　·　[力扣 653](https://leetcode.cn/problems/two-sum-iv-input-is-a-bst/)　·　[返回索引](#题目索引)

判断二叉搜索树中是否存在两个不同的节点，使它们的键值之和等于指定目标。不能重复使用同一个节点。

#### 输入与输出

第一行输入层序树，空位用 null，空树写 []。第二行输入目标，输出 true 或 false。

#### 数据范围与约定

至多 63 个层序位置，中序严格递增。键和目标均为有符号 32 位整数。

#### 示例 1

输入

~~~text
5 3 6 2 4 null 7
9
~~~

输出

~~~text
true
~~~

节点 2 与 7 的和为 9，因此能够找到两个不同的节点满足条件。

### 604 滑动谜题

**第 604 名 · 3 次**　·　[力扣 773](https://leetcode.cn/problems/sliding-puzzle/)　·　[返回索引](#题目索引)

在两行三列的棋盘上，零代表空位。一回合可以让空位与一个上下左右相邻的数字交换。求达到第一行 1 2 3、第二行 4 5 0 最少要几回合。若无法达到，返回 -1。

#### 输入与输出

输入一行棋盘，行内空格分隔、两行用分号隔开。输出最少回合数或 -1。

#### 数据范围与约定

矩阵必须恰好两行三列，六个位置各填一个不同的 0 至 5 的整数。已是目标时返回 0，换行处不能左右跨越。

#### 示例 1

输入

~~~text
1 2 3;4 0 5
~~~

输出

~~~text
1
~~~

空位在第二行中间，和右邻的数字 5 交换一次就得到目标。初始状态不同于目标，至少需要一步。

### 605 组合总和 III

**第 605 名 · 3 次**　·　[力扣 216](https://leetcode.cn/problems/combination-sum-iii/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 组合总和 III](https://programmercarl.com/algo/backtracking/0216-combination-sum-iii.html)

从 1 到 9 中挑选恰好 k 个互不相同的整数，要求总和为 n。列出所有符合要求的组合，组合内部升序排列，组合之间按字典序排列，无解则返回空列表。

#### 输入与输出

第一行输入选择个数 k，第二行输入目标和 n，输出按字典序排列的所有升序组合。

#### 数据范围与约定

第一行输入 2 至 9 的整数 k，第二行输入 1 至 60 的整数 n。每个数字最多选一次，交换顺序不产生新的组合。

#### 示例 1

输入

~~~text
3
9
~~~

输出

~~~text
[[1, 2, 6], [1, 3, 5], [2, 3, 4]]
~~~

三个不同数字凑成 9 时，以 1 开头可选 2 和 6 或 3 和 5，以 2 开头只能配 3 和 4。以 3 开头的最小和已超过 9。

### 606 最大平均值和的分组

**第 606 名 · 3 次**　·　[力扣 813](https://leetcode.cn/problems/largest-sum-of-averages/)　·　[返回索引](#题目索引)

把一个正整数数组分成至多 k 个非空的连续段，每个元素恰好属于一段。以各段算术平均值之和为得分，求能得到的最大得分。

#### 输入与输出

第一行输入正整数数组，第二行输入组数上限 k，输出双精度的最大平均值和。

#### 数据范围与约定

第一行输入 1 至 10 个正整数，各项不超过 10000。第二行输入 1 至数组长度的组数上限 k。答案按双精度浮点数计算，允许 10 的负六次方误差。

#### 示例 1

输入

~~~text
9 1 2 3 9
3
~~~

输出

~~~text
20.0
~~~

把首尾的 9 各自独立成组，中间三个数 1、2、3 分成一组，平均值为 2，总得分为 9+2+9=20。

### 607 反转字符串 II

**第 607 名 · 3 次**　·　[力扣 541](https://leetcode.cn/problems/reverse-string-ii/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 反转字符串 II](https://programmercarl.com/algo/string/0541-reverse-string-ii.html)

把字符串从左到右每两个 k 个字符划为一组。每组只反转前 k 个字符；最后一组不足 k 个时全部反转，达到 k 个时后半部分保持不变。

#### 输入与输出

第一行输入小写英文串，第二行输入 k，输出变换后的字符串。

#### 数据范围与约定

串长 1 至 60，k 为 1 至 60 的整数。最后一组允许不完整。

#### 示例 1

输入

~~~text
abcdefg
2
~~~

输出

~~~text
bacdfeg
~~~

abcd 的前两个字符变成 ba，efg 的前两个字符变成 fe，拼接得到 bacdfeg。

### 608 两个字符串的删除操作

**第 608 名 · 3 次**　·　[力扣 583](https://leetcode.cn/problems/delete-operation-for-two-strings/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 两个字符串的删除操作](https://programmercarl.com/algo/dynamic-programming/0583-delete-operation-for-two-strings.html)

给定两个小写英文字符串，每次可以从任意一个字符串删除一个字符，其他字符相对次序保持不变。求使两串完全相同需要的最少删除次数。

#### 输入与输出

分两行输入小写英文字符串，输出使它们相等的最少删除次数。

#### 数据范围与约定

每行输入一个长度 1 至 24 的非空小写英文字符串，可以从首尾或中间删除，允许最终得到两个空串。

#### 示例 1

输入

~~~text
sea
eat
~~~

输出

~~~text
2
~~~

从 sea 删除 s，从 eat 删除 t，都得到 ea，共删除两个字符。两串同长且不同，删除一次无法相同。

### 609 匹配子序列的单词数

**第 609 名 · 3 次**　·　[力扣 792](https://leetcode.cn/problems/number-of-matching-subsequences/)　·　[返回索引](#题目索引)

给定一串小写字母和一个单词列表。若从主串删除任意若干字符后能按原顺序留下一个单词，就说它匹配。计算列表中有多少项匹配，重复项分别计数。

#### 输入与输出

首行输入主串，次行以空格分隔输入单词。输出匹配的项数。

#### 数据范围与约定

主串长度 1 至 40，列表包含 1 至 16 个单词，每个长度 1 至 12。仅用小写英文字母。相同位置不能在同一次匹配中重复使用。

#### 示例 1

输入

~~~text
abcde
a bb acd ace
~~~

输出

~~~text
3
~~~

主串 abcde 能依次选出 a、acd 和 ace。字母 b 只出现一次，无法选出 bb，所以共有三项。

### 610 设计哈希集合

**第 610 名 · 3 次**　·　[力扣 705](https://leetcode.cn/problems/design-hashset/)　·　[返回索引](#题目索引)

从空集合开始，完成添加、删除和查询整数键的操作，不使用现成的哈希表。重复添加同一键只保存一份，删除不存在的键不改变集合。

#### 输入与输出

一行输入操作，各操作用分号分隔。1 键表示添加，2 键表示删除，0 键表示查询。按次序输出查询结果，存在为 1，否则为 0。

#### 数据范围与约定

最多 48 次操作，键在 0 至 1000000 之间。没有操作时写 []。

#### 示例 1

输入

~~~text
1 1;1 18;0 1;2 1;0 1;0 18
~~~

输出

~~~text
[1, 0, 1]
~~~

添加 1 与 18 后查到 1，删除 1 后再查得到 0，同时 18 仍然存在。

### 611 水果成篮

**第 611 名 · 3 次**　·　[力扣 904](https://leetcode.cn/problems/fruit-into-baskets/)　·　[返回索引](#题目索引)

一排果树每棵只结一种水果。可以任选起点，之后只能向右逐棵摘取，不能跳过。两只篮子各自只能容纳一种水果且容量不限，求最多能连续摘取多少个水果。

#### 输入与输出

一行输入水果编号数组，空数组写 []。输出最长连续采摘数量。

#### 数据范围与约定

一行至多 60 个整数，水果类型用 0 至 100000 的编号表示，可重复。

#### 示例 1

输入

~~~text
1 2 3 2 2
~~~

输出

~~~text
4
~~~

从第二棵开始连续摘取 2、3、2、2，只有两种水果。若再包括首棵树，就会出现第三种。

### 612 二叉树的垂直遍历

**第 612 名 · 3 次**　·　[力扣 314](https://leetcode.cn/problems/binary-tree-vertical-order-traversal/)　·　[返回索引](#题目索引)

根位于第零列，向左走一条边列号减一，向右走一条边列号加一。按列号升序分组，每列由上到下输出；同一行同一列时保留从左到右的顺序。

#### 输入与输出

一行输入层序，空位写 null，空树写 []。输出各列的值组成的二维列表。

#### 数据范围与约定

紧凑层序最多 63 个位置，值在 −1000 至 1000 之间。同一格中可以有多个节点。

#### 示例 1

输入

~~~text
1 2 3 4 6 5 7
~~~

输出

~~~text
[[4], [2], [1, 6, 5], [3], [7]]
~~~

6 和 5 同在根下方两层的第零列，6 属于左侧子树，先于 5 输出。

### 613 完美矩形

**第 613 名 · 3 次**　·　[力扣 391](https://leetcode.cn/problems/perfect-rectangle/)　·　[返回索引](#题目索引)

给出若干条边平行于坐标轴的矩形。判断它们能否恰好拼成一个大矩形，内部没有空隙，也没有任何一块正面积区域被覆盖多次。相邻矩形允许共用边界。

#### 输入与输出

每行记录按左下角横纵坐标、右上角横纵坐标给出，用空格分隔四个整数。记录间用分号，输出 true 或 false。

#### 数据范围与约定

有 1 至 16 个矩形。四个整数坐标都在 -30 至 30 之间，左边严格小于右边，下边严格小于上边。重复矩形会造成重叠。

#### 示例 1

输入

~~~text
0 0 2 2;2 0 3 1;2 1 3 2
~~~

输出

~~~text
true
~~~

左侧一整块和右侧上下两块覆盖了宽三高二的矩形。右侧两块共边但内部互不重叠，所以可以拼成。

### 614 迷宫

**第 614 名 · 3 次**　·　[力扣 490](https://leetcode.cn/problems/the-maze/)　·　[返回索引](#题目索引)

小球在零表示的空地上沿四个正方向之一滚动，遇到墙壁或边界才会在前一格停下，停下后才能改向。判断能否从给定起点出发，最终恰好停在目标格。

#### 输入与输出

第一行输入零一矩阵，行内用空格，行间用分号。第二、三行分别输入起点与目标的行号和列号。输出 true 或 false。

#### 数据范围与约定

迷宫宽高各为 1 至 5，格值 1 表示墙壁，0 表示空地。坐标按行列从零计，两端必须为空地。允许同一格作为起终点，单纯经过目标不算成功。

#### 示例 1

输入

~~~text
0 0 0;1 1 0;0 0 0
0 0
2 0
~~~

输出

~~~text
true
~~~

从左上角向右滚到第一行末尾，向下滚到右下角，再向左滚到最后一行首格，正好停在目标上。

### 615 一和零

**第 615 名 · 3 次**　·　[力扣 474](https://leetcode.cn/problems/ones-and-zeroes/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 一和零](https://programmercarl.com/algo/dynamic-programming/0474-ones-and-zeroes.html)

给定一个二进制字符串数组和两个整数 m、n。选出尽可能多的字符串，使选中字符中零的总数不超过 m，一的总数不超过 n，求最多可选几项。

#### 输入与输出

第一行输入空格分隔的二进制串，第二行输入零的上限 m，第三行输入一的上限 n。输出最多可选项数。

#### 数据范围与约定

第一行输入 1 至 9 个仅含 0 和 1 的字符串，各长 1 至 10。第二、三行分别输入 1 至 15 的 m 和 n。相同字符串在不同下标可以分别选择。

#### 示例 1

输入

~~~text
10 0001 111001 1 0
5
3
~~~

输出

~~~text
4
~~~

选择 10、0001、1 和 0 恰好用五个零和三个一，能选四项。再加入 111001 会同时超过两个容量上限。

### 616 迷宫 II

**第 616 名 · 3 次**　·　[力扣 505](https://leetcode.cn/problems/the-maze-ii/)　·　[返回索引](#题目索引)

小球在零表示的空地上沿四个正方向之一滚动，遇到墙壁或边界才会在前一格停下，停下后才能改向。求从起点到目标并停下的最短滚动距离，按经过的格数累计，不计起点，不能停在目标则返回 -1。

#### 输入与输出

第一行输入零一矩阵，行内用空格，行间用分号。第二、三行分别输入起点与目标的行号和列号。输出最短距离或 -1。

#### 数据范围与约定

迷宫宽高各为 1 至 5，格值 1 表示墙壁，0 表示空地。坐标按行列从零计，两端必须为空地。允许同一格作为起终点，单纯经过目标不算成功。

#### 示例 1

输入

~~~text
0 0 1 0 0;0 0 0 0 0;0 0 0 1 0;1 1 0 1 1;0 0 0 0 0
0 4
4 4
~~~

输出

~~~text
12
~~~

从右上角先向左再向下，随后依次向左、下、右、下、右滚动，距离为 1 加 1 加 3 加 1 加 2 加 2 加 2，共十二格。

### 617 通过删除字母匹配到字典里最长单词

**第 617 名 · 3 次**　·　[力扣 524](https://leetcode.cn/problems/longest-word-in-dictionary-through-deleting/)　·　[返回索引](#题目索引)

从原串删除任意字符且保留其余字符顺序。找出由此可得到的最长字典单词。长度并列时选字典序最小的单词；无解时返回空串。

#### 输入与输出

首行原串，第二行空格分隔的字典，空字典写 []。输出选中的单词，空串用 "" 表示。

#### 数据范围与约定

均为小写英文字母。原串长度至多 50，字典至多 20 个单词，每词 1 至 24 个字母。

#### 示例 1

输入

~~~text
abpcplea
ale apple monkey plea
~~~

输出

~~~text
apple
~~~

apple 按原顺序出现在 abpcplea 中，长度超过 ale 和 plea；monkey 无法得到。

### 618 最长字符串链

**第 618 名 · 3 次**　·　[力扣 1048](https://leetcode.cn/problems/longest-string-chain/)　·　[返回索引](#题目索引)

给定若干小写单词，若在一个词的任意位置插入恰好一个字符能得到另一个词，则前者可以紧接在后者之前。请从给出的单词中任选并重排，求能组成的最长链所含的单词数。

#### 输入与输出

输入一行空格分隔的英文小写单词，输出最长链的单词数。

#### 数据范围与约定

输入 1 至 18 个长度 1 至 12 的小写英文单词。每次插入必须保持原字符顺序，允许重复单词，单独一个词也构成长为一的链。

#### 示例 1

输入

~~~text
a b ba bca bda bdca
~~~

输出

~~~text
4
~~~

可取 a、ba、bda、bdca，依次插入 b、d、c。最长单词只有四个字母，所以这条长度为四的链已经最优。

### 619 HTML 实体解析器

**第 619 名 · 3 次**　·　[力扣 1410](https://leetcode.cn/problems/html-entity-parser/)　·　[返回索引](#题目索引)

将文本中的 &quot;、&apos;、&gt;、&lt;、&frasl; 和 &amp; 分别解码为双引号、单引号、大于号、小于号、斜线和与号。仅解码原文一次，其他内容原样保留。

#### 输入与输出

一行输入原文，输出解码后的文本，空串用 "" 表示。

#### 数据范围与约定

至多 80 个可打印 ASCII 字符。缺少分号时保留原文。

#### 示例 1

输入

~~~text
&amp;gt;
~~~

输出

~~~text
&gt;
~~~

先把与号实体还原，后面的 gt; 在原文里没有前导与号，因此不会再被解码。

### 620 包含所有三种字符的子字符串数目

**第 620 名 · 3 次**　·　[力扣 1358](https://leetcode.cn/problems/number-of-substrings-containing-all-three-characters/)　·　[返回索引](#题目索引)

给定只包含 a、b、c 的字符串，统计其中同时至少含有一次 a、一次 b 和一次 c 的连续子串数。起点或终点不同的子串分别计数。

#### 输入与输出

输入一行由 a、b、c 组成的字符串，输出同时含三种字符的连续子串数。

#### 数据范围与约定

输入一行长度 3 至 60 的字符串，每个字符都属于 a、b、c。字符顺序不限，某个字符可以在同一子串中重复出现。

#### 示例 1

输入

~~~text
abcabc
~~~

输出

~~~text
10
~~~

在 abcabc 中按右端点从左到右统计，前两项没有贡献，之后依次有 1、2、3、4 个可行起点，总数为 10。

### 621 单词规律

**第 621 名 · 3 次**　·　[力扣 290](https://leetcode.cn/problems/word-pattern/)　·　[返回索引](#题目索引)

给出一串模式字母和一句按单词分好的话。每个模式字母必须对应一个固定的单词，不同字母还必须对应不同单词。判断能否按顺序逐项对应并恰好用完整句话。

#### 输入与输出

首行输入模式，第二行输入空格分隔的单词。输出 true 或 false。

#### 数据范围与约定

首行含 1 至 40 个小写英文字母，次行有 1 至 16 个小写英文单词，每个单词长 1 至 12。字母和单词数不等时返回假。

#### 示例 1

输入

~~~text
abba
dog cat cat dog
~~~

输出

~~~text
true
~~~

模式 abba 中首尾两个 a 对应 dog，中间两个 b 对应 cat，两个单词也彼此不同，所以符合。

### 622 克隆 N 叉树

**第 622 名 · 3 次**　·　[力扣 1490](https://leetcode.cn/problems/clone-n-ary-tree/)　·　[返回索引](#题目索引)

给出一棵有序 N 叉树。为每个节点分配独立副本，保持节点值、孩子个数和排列顺序。返回副本的根节点，不能与原树共享节点。

#### 输入与输出

输入层序表示，输出副本的规范层序，省略结尾的空组。

#### 数据范围与约定

至多 48 项。根后每组孩子以 null 开始，按父节点的层序排列。空树写 []。

#### 示例 1

输入

~~~text
1 null 3 2 4 null 5 6
~~~

输出

~~~text
[1, null, 3, 2, 4, null, 5, 6]
~~~

根的三个孩子值为 3、2、4，首个孩子还有 5 和 6 两个孩子，副本中这些位置都得到独立节点。

### 623 递增子序列

**第 623 名 · 3 次**　·　[力扣 491](https://leetcode.cn/problems/non-decreasing-subsequences/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 递增子序列](https://programmercarl.com/algo/backtracking/0491-non-decreasing-subsequences.html)

从数组中选取至少两个下标递增的元素，使对应数值从左到右不下降。列出所有这样的值序列。不同下标得到相同值序列时仅保留一次。

#### 输入与输出

输入一行整数数组，输出所有不同的非递减子序列。每个下标 i 对应第 i 位，按最小选择掩码升序输出。

#### 数据范围与约定

输入 1 至 9 个整数，每项在 −100 至 100 之间。下标 i 对应权重 2 的 i 次幂，按每个答案首次实现的最小权重和升序输出。相邻值允许相等。

#### 示例 1

输入

~~~text
4 6 7 7
~~~

输出

~~~text
[[4, 6], [4, 7], [6, 7], [4, 6, 7], [7, 7], [4, 7, 7], [6, 7, 7], [4, 6, 7, 7]]
~~~

在 4、6、7、7 中，两个 7 可以分别接在 4 后面，但都得到同一序列 [4,7]。也可以连续选择两个 7，得到 [7,7] 以及更长的序列。

### 624 寻找数组的中心索引

**第 624 名 · 3 次**　·　[力扣 724](https://leetcode.cn/problems/find-pivot-index/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 寻找数组的中心索引](https://programmercarl.com/algo/other/0724-find-pivot-index.html)

给定一个整数数组，寻找最靠左的下标，使它左侧所有数的和等于右侧所有数的和。计算两侧时均不包含当前元素。若不存在这样的下标，返回 -1。

#### 输入与输出

输入一行整数数组，输出从零开始的最左中心索引，无解输出 -1。

#### 数据范围与约定

数组有 1 至 60 个整数，每项介于 −10000 和 10000。下标从零开始，首尾位置没有元素的一侧按和为零处理。

#### 示例 1

输入

~~~text
1 7 3 6 5 6
~~~

输出

~~~text
3
~~~

对数组 [1,7,3,6,5,6]，下标 3 两侧分别是 1+7+3 与 5+6，均为 11。前三个位置都不能使两侧相等。

### 625 从上到下打印二叉树 II

**第 625 名 · 3 次**　·　[力扣 LCR 150](https://leetcode.cn/problems/cong-shang-dao-xia-da-yin-er-cha-shu-ii-lcof/)　·　[返回索引](#题目索引)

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

### 626 反转字符串中的元音字母

**第 626 名 · 3 次**　·　[力扣 345](https://leetcode.cn/problems/reverse-vowels-of-a-string/)　·　[返回索引](#题目索引)

给定字符串，按相反的次序重新放置其中所有元音字母，其余字符位置不变。元音为 a、e、i、o、u 及其大写形式，保留原有大小写。

#### 输入与输出

一行输入字符串，输出处理后的字符串。空串写 ""。

#### 数据范围与约定

至多 80 个可打印 ASCII 字符。数字与标点都保持原位。

#### 示例 1

输入

~~~text
IceCreAm
~~~

输出

~~~text
AceCreIm
~~~

元音依次是 I、e、e、A。逆序后开头变成 A，末尾元音变成 I，辅音保持不动。

### 627 按序打印

**第 627 名 · 3 次**　·　[力扣 1114](https://leetcode.cn/problems/print-in-order/)　·　[返回索引](#题目索引)

三个独立线程各运行一次，编号 1、2、3 分别负责写入 first、second、third。给出它们的启动次序，请用同步机制使三次写入无论如何调度都按编号顺序发生，返回实际拼接的结果。

#### 输入与输出

输入一行三个空格分隔的线程编号，输出按实际写入顺序拼接的字符串。

#### 数据范围与约定

输入必须恰好是 1、2、3 的一个排列。启动次序只约束创建线程的顺序，不规定实际运行先后。主线程等待全部结束后读取日志。

#### 示例 1

输入

~~~text
3 1 2
~~~

输出

~~~text
firstsecondthird
~~~

即使先启动负责 third 的线程，它也要等第二次写入完成。第二个线程同样等待 first，因而最终得到 firstsecondthird。

### 628 最短公共超序列

**第 628 名 · 3 次**　·　[力扣 1092](https://leetcode.cn/problems/shortest-common-supersequence/)　·　[返回索引](#题目索引)

给定两个字符串，构造一个尽量短的字符串，使输入两串都能通过只删除其中部分字符得到。若存在多个最短公共超序列，本演示返回其中字典序最小的一个。

#### 输入与输出

分两行输入小写字符串，输出所有最短公共超序列中字典序最小的一个。

#### 数据范围与约定

分两行输入长度均为 1 至 12 的小写英文字符串。作为子序列只需保持字符次序，不要求连续，同一个输出位置可以为两个输入共用。

#### 示例 1

输入

~~~text
abac
cac
~~~

输出

~~~text
abcac
~~~

abcac 中删除第三个字符得到 abac，取末尾三个字符得到 cac。两串最多共享两个字符，因此长度五已经最短。

### 629 最长和谐子序列

**第 629 名 · 3 次**　·　[力扣 594](https://leetcode.cn/problems/longest-harmonious-subsequence/)　·　[返回索引](#题目索引)

找出整数数组中最长和谐子序列的长度。和谐要求所选数字的最大值与最小值恰好相差一。可以删除任意元素，未删除的项保持原有相对顺序。

#### 输入与输出

输入一行整数数组，输出最长和谐子序列长度，不存在时输出零。

#### 数据范围与约定

输入 1 至 60 个整数，数值在 −1000000000 到 1000000000 之间。全相等的序列不合格，没有合格子序列时返回零。

#### 示例 1

输入

~~~text
1 3 2 2 5 2 3 7
~~~

输出

~~~text
5
~~~

数组中有三个 2 和两个 3，按原顺序全部选出得到 [3,2,2,3,2]。两类数字相差一，共有五项，其他相邻值配对都更短。

### 630 重新安排行程

**第 630 名 · 3 次**　·　[力扣 332](https://leetcode.cn/problems/reconstruct-itinerary/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 重新安排行程](https://programmercarl.com/algo/other/0332-reconstruct-itinerary.html)

给定一组单程机票，每张写有出发和到达机场。从 JFK 起飞，恰好使用每张票一次，返回按机场代码序列比较时字典序最小的完整行程。相同的票也要按张数使用。

#### 输入与输出

输入一行，按出发地、到达地依次写下各张票，所有代码用空格分隔。输出包括起点的机场列表。

#### 数据范围与约定

输入 1 至 6 张票，机场代码均为三个大写英文字母。保证存在从 JFK 出发的完整行程，无解输入会被拒绝。允许重复航段。

#### 示例 1

输入

~~~text
JFK KUL JFK NRT NRT JFK
~~~

输出

~~~text
[JFK, NRT, JFK, KUL]
~~~

若从 JFK 先到 KUL，就没有机票继续使用。必须先飞 NRT 再回到 JFK，最后使用前往 KUL 的票。

### 631 前缀和后缀搜索

**第 631 名 · 3 次**　·　[力扣 745](https://leetcode.cn/problems/prefix-and-suffix-search/)　·　[返回索引](#题目索引)

给定一个有序词典和多组非空前后缀查询。每组返回同时满足前缀和后缀的最大单词下标，从零计数。两部分可以重叠，没有符合的单词返回 −1。

#### 输入与输出

三行依次输入词典、前缀列表、后缀列表，各行用空格分隔。同一位置构成一次查询，输出下标列表。

#### 数据范围与约定

词典与查询各 1 至 16 项。每项含 1 至 7 个小写字母，前后缀列表等长。

#### 示例 1

输入

~~~text
apple apple axe
a a p
le e z
~~~

输出

~~~text
[1, 2, -1]
~~~

前两个词均以 a 开头并以 le 结尾，最大下标为 1。第三个词满足 a 和 e，最后一组没有匹配。

### 632 礼物的最大价值

**第 632 名 · 3 次**　·　[力扣 LCR 166](https://leetcode.cn/problems/li-wu-de-zui-da-jie-zhi-lcof/)　·　[返回索引](#题目索引)

从矩形棋盘左上角出发，每步只能向右或向下移动一格，直到右下角。每经过一格便取走其中的礼物，起点和终点也计入。求一条路径能够获得的最大总价值。

#### 输入与输出

输入一行正整数矩阵，行间以分号分隔，输出最大礼物总价值。

#### 数据范围与约定

输入 1 至 6 行、1 至 6 列的矩形，每格价值为 1 至 1000 的正整数。若起点就是终点，只计入一次礼物价值。

#### 示例 1

输入

~~~text
1 3 1;1 5 1;4 2 1
~~~

输出

~~~text
12
~~~

依次经过 1、3、5、2、1，移动方向为右、下、下、右，礼物价值为 12。其他单调路径所得总价值都不超过 12。

### 633 可以到达的最远建筑

**第 633 名 · 3 次**　·　[力扣 1642](https://leetcode.cn/problems/furthest-building-you-can-reach/)　·　[返回索引](#题目索引)

从编号为零的建筑出发，每次移到下一栋。平路或下坡免费，上坡可用一架梯子或消耗等于高度差的砖块。每架梯子只能用一次，求能到达的最大建筑下标。

#### 输入与输出

第一行输入空格分隔的高度，第二行输入砖块数，第三行输入梯子数。输出从零起算的下标。

#### 数据范围与约定

有 1 至 18 栋建筑，高度在 1 至 100 之间。砖块数为 0 至 1000，梯子数为 0 至 18。资源恰好用完仍能抵达。

#### 示例 1

输入

~~~text
4 2 7 6 9 14 12
5
1
~~~

输出

~~~text
4
~~~

从 4 降到 2 免费，爬到 7 用梯子，降到 6 免费，爬到 9 再花三块砖。到 14 需要五块砖，调换梯子的用途也不够，因此停在下标 4。

### 634 拼写单词

**第 634 名 · 3 次**　·　[力扣 1160](https://leetcode.cn/problems/find-words-that-can-be-formed-by-characters/)　·　[返回索引](#题目索引)

给出若干单词和一组可用字母。拼写同一个单词时每个字母位置最多使用一次，不同单词独立使用全部字母。求所有能拼出的单词的总长度，重复单词分别计入。

#### 输入与输出

首行可用字母，次行单词用空格分隔，输出长度总和。

#### 数据范围与约定

首行至多 50 个小写字母，空串写 ""。单词至多 20 个，各含 1 至 24 个小写字母。

#### 示例 1

输入

~~~text
atach
cat bt hat tree
~~~

输出

~~~text
6
~~~

用 atach 可以分别组成 cat 和 hat，二者各长三。bt 和 tree 分别缺少 b 和 r。

### 635 供暖器

**第 635 名 · 3 次**　·　[力扣 475](https://leetcode.cn/problems/heaters/)　·　[返回索引](#题目索引)

一条直线上有若干房屋和若干供暖器。每个供暖器使用同一半径，覆盖距它不超过该半径的所有房屋。求使每间房都至少被一个供暖器覆盖的最小非负半径。

#### 输入与输出

第一行输入房屋位置，第二行输入供暖器位置，输出最小统一半径。

#### 数据范围与约定

第一行和第二行分别输入 1 至 40 个整数位置，每个位置在 1 至 1000000000 之间。无需预先排序，允许重复位置和房屋与供暖器重合。

#### 示例 1

输入

~~~text
1 2 3
2
~~~

输出

~~~text
1
~~~

房屋位于 1、2、3，唯一供暖器位于 2。两端的房屋相距供暖器各一格，半径一恰好覆盖三间房，零则不够。

### 636 到家的最少跳跃次数

**第 636 名 · 3 次**　·　[力扣 1654](https://leetcode.cn/problems/minimum-jumps-to-reach-home/)　·　[返回索引](#题目索引)

从零出发，每步可向右跳 a 或向左跳 b，不能连续两次向左。落点不能为负数或在禁区内，可以越过家的位置再跳回来。求到达家 x 的最少步数，不可达则返回 -1。

#### 输入与输出

第一行输入空格分隔的禁区位置，空集写 []。随后三行依次输入 a、b、x，输出最少次数或 -1。

#### 数据范围与约定

禁区最多 10 个不同的位置，各在 1 至 20 之间，不能包括家。a 和 b 各为 1 至 10，x 在 0 至 20 之间。家在原点时不必跳。

#### 示例 1

输入

~~~text
14 4 18 1 15
3
10
9
~~~

输出

~~~text
3
~~~

从零连续向右跳三次，依次落在 3、6、9，都避开禁区。每步至多前进三格，到 9 至少要三步。

### 637 树的直径

**第 637 名 · 3 次**　·　[力扣 1245](https://leetcode.cn/problems/tree-diameter/)　·　[返回索引](#题目索引)

给定一棵无向树，节点编号从零开始，每条边长度均为一。树的直径指所有简单路径中的最大边数，求该直径。

#### 输入与输出

首行节点数 n，次行 n−1 条边，每条边写两个整数，边用分号分开。输出直径长度。

#### 数据范围与约定

节点数为 1 至 24，端点从 0 至 n−1，不允许环或重边。单点的边集写 []。

#### 示例 1

输入

~~~text
6
3 0;3 1;3 2;3 4;5 4
~~~

输出

~~~text
3
~~~

从 0 经 3 和 4 到达 5 共经过三条边。其他分支都不能构成更长路径。

### 638 组合总和 Ⅳ

**第 638 名 · 3 次**　·　[力扣 377](https://leetcode.cn/problems/combination-sum-iv/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 组合总和 Ⅳ](https://programmercarl.com/algo/dynamic-programming/0377-combination-sum-iv.html)

给定若干互不相同的正整数以及一个正目标值。每个数都可以重复使用，请统计元素之和等于目标的有序序列数。使用相同数字但排列不同也分别计数。

#### 输入与输出

第一行输入不同的正整数，第二行输入目标和，输出考虑排列顺序的方案数。

#### 数据范围与约定

第一行有 1 至 8 个不同的 1 至 100 的整数，第二行输入 1 至 25 的目标。任一有序拆分都对应目标单位间的一种切法，计数不会超过 2 的 24 次方。

#### 示例 1

输入

~~~text
1 2 3
4
~~~

输出

~~~text
7
~~~

使用 1、2、3 凑成 4。以 1 结尾的方案有四个，以 2 结尾有两个，以 3 结尾有一个，互不重叠，共七种。

### 639 图像渲染

**第 639 名 · 3 次**　·　[力扣 733](https://leetcode.cn/problems/flood-fill/)　·　[返回索引](#题目索引)

给出一幅用整数表示颜色的图像、一个起始像素和新颜色。把所有能从起始像素经过上下左右相邻且颜色与起始像素原色相同的像素到达的位置改为新颜色，返回更新后的图像。

#### 输入与输出

首行输入矩阵，行内用空格、行间用分号。第二、三行分别输入起点行号和列号，第四行输入新颜色。输出矩阵。

#### 数据范围与约定

图像宽高为 1 至 5，原颜色与新颜色均为 0 至 99。行列从零计，起点必须位于图内。仅对角相邻不算连通，新旧同色时图像保持不变。

#### 示例 1

输入

~~~text
1 1 1;1 1 0;1 0 1
1
1
2
~~~

输出

~~~text
[[2, 2, 2], [2, 2, 0], [2, 0, 1]]
~~~

中央的 1 与上行和左列的 1 连通，它们全被改成 2。右下角的 1 仅对角相邻，因此仍是 1。

### 640 所有可能的路径

**第 640 名 · 3 次**　·　[力扣 797](https://leetcode.cn/problems/all-paths-from-source-to-target/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 所有可能的路径](https://programmercarl.com/algo/other/0797-all-paths-from-source-to-target.html)

在有向无环图中，顶点按零至 n 减一编号。列出从零号顶点到最后一个顶点的所有有向路径，每条包含两端，按顶点编号序列的字典序从小到大输出。没有路径则返回空列表。

#### 输入与输出

输入一行邻接矩阵，行间分号分隔，行内空格分隔。转成按编号递增的邻接表后求解，输出嵌套路径列表。

#### 数据范围与约定

节点数为 2 至 6，输入零一方阵。第 i 行第 j 列的 1 表示从 i 指向 j，不能有自环或其他环。节点编号不一定是拓扑序。

#### 示例 1

输入

~~~text
0 1 1 0;0 0 0 1;0 0 0 1;0 0 0 0
~~~

输出

~~~text
[[0, 1, 3], [0, 2, 3]]
~~~

从 0 可先走到 1 再走到 3，也能经 2 到 3。两条路径比较第二个节点，1 更小，因此经过 1 的路径排在前面。

### 641 等差数列划分 II - 子序列

**第 641 名 · 3 次**　·　[力扣 446](https://leetcode.cn/problems/arithmetic-slices-ii-subsequence/)　·　[返回索引](#题目索引)

在整数数组中选择至少三个严格递增的下标，使对应数值每一对相邻项的差都相等。求这样的下标选择共有多少种。不同下标即使组成相同数值序列，也分别计数。

#### 输入与输出

输入一行整数数组，输出长度至少三的等差子序列数量，按下标区分。

#### 数据范围与约定

输入 1 至 32 个有符号 32 位整数。允许负公差和零公差。公差与计数都使用有符号 64 位整数，最大答案不超过所有下标子集总数。

#### 示例 1

输入

~~~text
2 4 6 8 10
~~~

输出

~~~text
7
~~~

对 2、4、6、8、10，可取公差二的连续三项三种、四项两种、五项一种，还能取公差四的 2、6、10，总计七种。

### 642 数值的整数次方

**第 642 名 · 3 次**　·　[力扣 LCR 134](https://leetcode.cn/problems/shu-zhi-de-zheng-shu-ci-fang-lcof/)　·　[返回索引](#题目索引)

给定实数 x 和有符号整数 n，求 x 的 n 次幂。负指数要求先把底数替换为倒数，零指数返回乘法单位元 1。

#### 输入与输出

第一行输入实数 x，第二行输入整数 n。输出双精度运算得到的幂。

#### 数据范围与约定

底数绝对值在 0.01 到 100 之间时，指数限制为 −100 到 100。±1 接受任意 32 位指数，零只接受正指数。

#### 示例 1

输入

~~~text
2
-2
~~~

输出

~~~text
0.25
~~~

2 的 −2 次幂等于 1/2 的平方，两次折半后剩余指数为零，结果为 0.25。

### 643 根据身高重建队列

**第 643 名 · 3 次**　·　[力扣 406](https://leetcode.cn/problems/queue-reconstruction-by-height/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 根据身高重建队列](https://programmercarl.com/algo/greedy/0406-queue-reconstruction-by-height.html)

每个人用身高 h 和数字 k 表示。k 指排在他前面、身高至少为 h 的人数。给出被打乱的这些记录，重建符合每一条记录的队列，按从前到后的顺序返回原来的二元组。

#### 输入与输出

每人用空格分隔身高和计数，人员之间用分号隔开。输出按站位顺序排列的二元组列表。

#### 数据范围与约定

输入 1 至 16 人，身高在 0 至 100 之间，k 从 0 起且小于总人数。只接受存在合法队列的数据，同身高不能有相同的 k。

#### 示例 1

输入

~~~text
7 0;4 4;7 1;5 0;6 1;5 2
~~~

输出

~~~text
[[5, 0], [7, 0], [5, 2], [6, 1], [4, 4], [7, 1]]
~~~

两名身高 7 的人按计数排好后，身高 6 的人插在他们中间。再插入较矮的人后，两名身高 7 的人的计数仍为 0 和 1。

### 644 在圆内随机生成点

**第 644 名 · 3 次**　·　[力扣 478](https://leetcode.cn/problems/generate-random-point-in-a-circle/)　·　[返回索引](#题目索引)

给定圆的半径与圆心，按面积均匀随机生成圆盘内一点。演示用输入种子驱动可重放的伪随机序列，同一方法重复使用同一种子会返回同一点，切换算法允许得到不同的合法样本。

#### 输入与输出

依次用四行输入半径、圆心横坐标、圆心纵坐标和种子。输出一对实数坐标。切换种子即可取新样本。

#### 数据范围与约定

半径取 1 至 100 的整数，圆心两坐标为 -100 至 100 的整数，种子为 1 至 2147483646。均匀性指理想独立随机数模型，演示中偏移向零截断到六位小数。

#### 示例 1

输入

~~~text
2
1
-1
1
~~~

输出

~~~text
[1.00816, -0.995172]
~~~

圆心在 (1, -1)，半径为 2。所得点到圆心的距离不超过 2。两种方法对同一随机流的取用不同，因此坐标可以不同。

### 645 最大二叉树

**第 645 名 · 3 次**　·　[力扣 654](https://leetcode.cn/problems/maximum-binary-tree/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 最大二叉树](https://programmercarl.com/algo/binary-tree/0654-maximum-binary-tree.html)

给出互不相同的整数数组。最大值作为根，左边的连续部分按同样规则建左子树，右边的连续部分建右子树。空区间对应空树，返回构建好的最大二叉树。

#### 输入与输出

一行输入整数数组，空数组写 []。输出紧凑层序，用 null 标出中间空位。

#### 数据范围与约定

至多 32 个不同的整数，范围为 0 至 1000。空数组生成空树。

#### 示例 1

输入

~~~text
3 2 1 6 0 5
~~~

输出

~~~text
[6, 3, 5, null, 2, 0, null, null, 1]
~~~

最大值 6 成为根，左段由 3 统领，右段由 5 统领。0 在 5 的左边，成为它的左孩子。

### 646 员工空闲时间

**第 646 名 · 3 次**　·　[力扣 759](https://leetcode.cn/problems/employee-free-time/)　·　[返回索引](#题目索引)

给出各员工的工作时段，求所有人同时空闲的全部有限且长度为正的最大时间段。按起点递增输出，不包括第一次工作前或最后一次工作后的无限时间段。

#### 输入与输出

输入一行，每条记录按员工编号、开始、结束输入，用空格分隔三项，分号分隔记录。输出空闲区间列表。

#### 数据范围与约定

共有 1 至 16 条记录，员工编号 1 至 8。时间为 0 至 40 的整数，开始严格早于结束。同一员工的时段按时间顺序给出且内部不重叠。首尾相接不产生空隙。

#### 示例 1

输入

~~~text
1 1 2;1 5 6;2 1 3
~~~

输出

~~~text
[[3, 5]]
~~~

第一位员工在 1 到 2、5 到 6 工作，另一位在 1 到 3 工作。有人忙的时段合并为 1 到 3 和 5 到 6，所以公共空闲为 3 到 5。

### 647 加一

**第 647 名 · 3 次**　·　[力扣 66](https://leetcode.cn/problems/plus-one/)　·　[返回索引](#题目索引)

非负整数以十进制数位数组给出，最高位在前，除零本身外没有前导零。请将它加一，返回相同格式的数位数组，不把整体转成定长整数。

#### 输入与输出

一行输入空格分开的数位，输出加一后的数位列表。

#### 数据范围与约定

输入含 1 至 80 个数位，每位在 0 到 9 之间。多位输入首项不能为 0。

#### 示例 1

输入

~~~text
4 9 9
~~~

输出

~~~text
[5, 0, 0]
~~~

末尾两个九相继产生进位并变为零，十进制百位上的四加一变为五。

### 648 二维区域和检索 - 矩阵不可变

**第 648 名 · 3 次**　·　[力扣 304](https://leetcode.cn/problems/range-sum-query-2d-immutable/)　·　[返回索引](#题目索引)

给定固定的整数矩阵和一批矩形查询。每条查询指定左上角与右下角坐标，求包含四条边的矩形中所有元素之和。按查询顺序返回所有结果。

#### 输入与输出

第一行输入分号分行的矩阵。第二行每组 r1 c1 r2 c2 表示含两端的矩形，组间用分号分隔，输出各矩形之和。

#### 数据范围与约定

矩阵有 1 至 12 行、1 至 12 列，各元素在 −1000000 至 1000000 之间。最多 24 条查询，行列从零计数，左上坐标均不超过相应右下坐标。无查询可输入 []。

#### 示例 1

输入

~~~text
3 0 1 4 2;5 6 3 2 1;1 2 0 1 5;4 1 0 1 7;1 0 3 0 5
2 1 4 3;1 1 2 2;1 2 2 4
~~~

输出

~~~text
[8, 11, 12]
~~~

矩阵第一条查询覆盖第 2 至 4 行和第 1 至 3 列。三行各自在所查列内的和为 3、2、3，相加得 8。后两条依次得到 11 和 12。

### 649 数组中数字出现的次数 II

**第 649 名 · 3 次**　·　[力扣 LCR 178](https://leetcode.cn/problems/shu-zu-zhong-shu-zi-chu-xian-de-ci-shu-ii-lcof/)　·　[返回索引](#题目索引)

一个整数数组中有且只有一个数字出现一次，其他数字都恰好出现三次。找出只出现一次的数字。需要正确处理零、负数以及有符号整数边界。

#### 输入与输出

输入一行整数，输出唯一没有重复的值。

#### 数据范围与约定

输入 1 至 64 个 32 位有符号整数，除了唯一值之外的每个数都必须正好出现三次。

#### 示例 1

输入

~~~text
2 2 3 2
~~~

输出

~~~text
3
~~~

2 在数组中出现三次，每一位对三取余都抵消，保留下来的只有 3。

### 650 检查数组对是否可以被 k 整除

**第 650 名 · 3 次**　·　[力扣 1497](https://leetcode.cn/problems/check-if-array-pairs-are-divisible-by-k/)　·　[返回索引](#题目索引)

给定一个偶数长度的整数数组和正整数 k。每个位置必须恰好使用一次，判断能否分成若干对，使每对的和都能被 k 整除。

#### 输入与输出

首行整数数组，次行正整数 k，输出 true 或 false。

#### 数据范围与约定

数组含 2 至 60 个整数，每项在 −100000 至 100000，长度为偶数，k 在 1 至 100。

#### 示例 1

输入

~~~text
-1 1 2 3
5
~~~

输出

~~~text
true
~~~

−1 与 1、2 与 3 的和分别为零和五，均能被五整除。负数的余数先调整到非负区间。

### 651 构建乘积数组

**第 651 名 · 3 次**　·　[力扣 LCR 191](https://leetcode.cn/problems/gou-jian-cheng-ji-shu-zu-lcof/)　·　[返回索引](#题目索引)

给定整数数组 a，构造等长数组，使第 i 项等于 a 中除了下标 i 以外的所有数的乘积。不能使用除法。即使数值相同，也只排除指定位置的一项。

#### 输入与输出

输入一行整数数组，空数组写 []，按原位置输出除当前项外的所有元素乘积。

#### 数据范围与约定

输入 0 至 18 个整数，每项在 −9 至 9 之间。空数组返回空数组，单元素数组的空积为一。乘积使用 64 位有符号整数，包含中间乘积也不会溢出。

#### 示例 1

输入

~~~text
1 2 3 4
~~~

输出

~~~text
[24, 12, 8, 6]
~~~

对 [1,2,3,4]，第一项排除 1 后得到 24，第二项排除 2 后得到 12，同理剩下两项为 8 和 6。

### 652 字母移位

**第 652 名 · 3 次**　·　[力扣 848](https://leetcode.cn/problems/shifting-letters/)　·　[返回索引](#题目索引)

给出小写字符串和等长的非负整数数组。下标从零开始，第 i 次将前 i+1 个字母各向后移动 shifts[i] 位，z 的下一位是 a。返回全部操作后的字符串。

#### 输入与输出

首行字符串，次行用空格分隔各个位移，输出最终字符串。

#### 数据范围与约定

长度 1 至 60，字符串只含小写字母。各位移在 0 至 1000000000，数组长度必须与字符串相同。

#### 示例 1

输入

~~~text
abc
3 5 9
~~~

输出

~~~text
rpl
~~~

三个位置分别移动 17、14 和 9 位，a 变为 r，b 变为 p，c 变为 l。

### 653 掷骰子的N种方法

**第 653 名 · 3 次**　·　[力扣 1155](https://leetcode.cn/problems/number-of-dice-rolls-with-target-sum/)　·　[返回索引](#题目索引)

有 n 颗可以区分的骰子，每颗都能掷出 1 到 k 中的任意整数。求所有骰子点数之和恰好等于 target 的方案数，对 1000000007 取余。

#### 输入与输出

分三行输入骰子数 n、每颗面数 k 和目标和 target，输出方案数对 1000000007 的余数。

#### 数据范围与约定

三行分别输入骰子数量 n、每颗面数 k、目标和 target。n 在 1 至 20，k 在 1 至 30，target 在 1 至 50。交换不同骰子的点数可能产生新方案。

#### 示例 1

输入

~~~text
2
6
7
~~~

输出

~~~text
6
~~~

两颗六面骰子要得到七点，第一颗可以取一至六，每种情况下第二颗都恰好有一个可行点数，因此共六种。

### 654 最接近原点的 K 个点

**第 654 名 · 3 次**　·　[力扣 973](https://leetcode.cn/problems/k-closest-points-to-origin/)　·　[返回索引](#题目索引)

给出平面上的整数坐标点和正整数 K，选出欧氏距离最接近原点的 K 个点。演示按距离平方从小到大输出，距离相同再按横坐标、纵坐标从小到大选择和排列。

#### 输入与输出

首行每个点按横纵坐标输入，点内用空格、点间用分号。次行输入 K，输出有序点列表。

#### 数据范围与约定

点数为 1 至 20，横纵坐标都在 -100 至 100 之间，K 从 1 到点数。重复点按出现次数分别计算，距离相等时也遵循指定顺序。

#### 示例 1

输入

~~~text
1 3;-2 2;0 1
2
~~~

输出

~~~text
[[0, 1], [-2, 2]]
~~~

三个点的距离平方依次是 10、8 和 1。第三点最靠近原点，其次是第二点，所以输出最后两个点并按距离重排。

### 655 层数最深叶子节点的和

**第 655 名 · 3 次**　·　[力扣 1302](https://leetcode.cn/problems/deepest-leaves-sum/)　·　[返回索引](#题目索引)

给定一棵二叉树。节点深度按根到节点的边数计算，找出全树深度最大的所有叶子，返回这些叶子的值之和。

#### 输入与输出

一行输入紧凑层序，空位写 null，空树写 []。输出最深一层的和。

#### 数据范围与约定

层序至多 63 项，节点值在 1 至 100 之间。空树的和按零处理，单点树计入根。

#### 示例 1

输入

~~~text
1 2 3 4 5 null 6 7 null null null null 8
~~~

输出

~~~text
15
~~~

7 和 8 在第四层，也是最深的两个叶子。上一层的叶子 5 不计入，总和为十五。

### 656 36进制减法

**第 656 名 · 3 次 · 补充题10**　·　[力扣练习 415](https://leetcode.cn/problems/add-strings/)　·　[返回索引](#题目索引)

补充题10。力扣链接用于相关练习，输入和任务可能与本题不同。

给定两个非负三十六进制整数的文本 a 和 b。数字 0 至 9 对应原数值，小写字母 a 至 z 对应十至三十五。按数位计算 a 减 b，返回去掉多余前导零的带符号结果。

#### 输入与输出

两行各输入一个三十六进制数。输出小写结果，负数以减号开头，零写成 0。

#### 数据范围与约定

每个输入含 1 至 80 个数字或小写英文字母，可以有前导零，不能带正负号。

#### 示例 1

输入

~~~text
1000
1
~~~

输出

~~~text
zzz
~~~

从个位连续向高位借，每次借一相当于本位增加三十六，最后三位都是三十五，对应 zzz。

### 657 有序数组中的缺失元素

**第 657 名 · 3 次**　·　[力扣 1060](https://leetcode.cn/problems/missing-element-in-sorted-array/)　·　[返回索引](#题目索引)

给定严格递增的正整数数组和正整数 k，从数组首项开始沿数轴向右计数，求没有出现在数组中的第 k 个整数。最后一项右侧的缺失数字也要继续计入。

#### 输入与输出

第一行输入严格递增数组，第二行输入从一开始的缺失排名 k，输出第 k 个缺失整数。

#### 数据范围与约定

第一行输入 1 至 50 个严格递增整数，每项在 1 至 1000000000 之间。第二行输入 1 至 1000000000 的 k。首项之前的整数不参与计数。

#### 示例 1

输入

~~~text
4 7 9 10
3
~~~

输出

~~~text
8
~~~

从 4 向右看，5 和 6 不在数组中，7 已出现，接着 8 也缺失，因此第三个缺失整数是 8。

### 658 形成三的最大倍数

**第 658 名 · 3 次**　·　[力扣 1363](https://leetcode.cn/problems/largest-multiple-of-three/)　·　[返回索引](#题目索引)

给定若干十进制数字，可以选择部分或全部数字并任意排列，每个位置最多使用一次。构造能被三整除的最大非负整数并返回其十进制字符串。无解返回空字符串，零只写一个 0。

#### 输入与输出

输入一行十进制数字数组，输出最大的三的倍数字符串。无解时返回空字符串，全零结果仅保留一位零。

#### 数据范围与约定

输入 1 至 18 个整数，每项是 0 至 9 的一个数字。必须选择至少一位，不能添加前导零。输出空字符串时显示为空，案例中用两个双引号表示。

#### 示例 1

输入

~~~text
8 6 7 1 0
~~~

输出

~~~text
8760
~~~

8、6、7、1、0 的数字和为 22，余一。只删除最小的余一数字 1 后，剩余各位降序写成 8760，是可得到的最大三的倍数。

### 659 寻找最近的回文数

**第 659 名 · 3 次**　·　[力扣 564](https://leetcode.cn/problems/find-the-closest-palindrome/)　·　[返回索引](#题目索引)

输入一个正整数的十进制字符串，在除它自身以外的非负整数回文数中，找到与它绝对差最小的数。若两个回文数的绝对差相同，返回较小的一个，以十进制字符串输出。

#### 输入与输出

输入一行十进制正整数字符串，输出最近回文数的十进制表示。

#### 数据范围与约定

输入为不含前导零的 1 至 18 位正整数。零也是回文数。答案不得等于原数，允许跨越位数边界。计算使用足够宽的整数。

#### 示例 1

输入

~~~text
123
~~~

输出

~~~text
121
~~~

123 的相邻回文数为 121 和 131，距离分别为 2 和 8。因此选择较近的 121。

### 660 岛屿数量 II

**第 660 名 · 3 次**　·　[力扣 305](https://leetcode.cn/problems/number-of-islands-ii/)　·　[返回索引](#题目索引)

一个矩形网格开始时全是水。依次把给定坐标改为陆地，若已有陆地则保持不变。上下左右相邻的陆地属于同一座岛。每完成一次操作，就记录此时网格内的岛屿数量。

#### 输入与输出

第一行输入行数，第二行输入列数，第三行依次按行号、列号输入操作，坐标内用空格、操作间用分号。输出岛数序列。

#### 数据范围与约定

行数和列数各为 1 至 5，操作数为 1 至 12。坐标从零计，必须在网格中，可以重复。仅在对角相邻的陆格仍属于不同岛屿。

#### 示例 1

输入

~~~text
3
3
0 0;0 1;1 2;2 1;1 1
~~~

输出

~~~text
[1, 1, 2, 3, 1]
~~~

最初两个陆格左右相连，接着右下方两个新陆格分别形成独立岛屿。中央位置最后连接三座岛，数量降回一。

### 661 找到所有数组中消失的数字

**第 661 名 · 3 次**　·　[力扣 448](https://leetcode.cn/problems/find-all-numbers-disappeared-in-an-array/)　·　[返回索引](#题目索引)

长度为 n 的数组中，每个元素都是 1 至 n 之间的整数。请列出这个范围内没有在数组中出现过的所有数字，按从小到大的顺序输出。

#### 输入与输出

输入一行空格分隔的整数，输出升序缺失列表。

#### 数据范围与约定

长度为 1 至 32，每个元素至少为 1 且不超过数组长度，可以多次重复。全部数字都出现时返回空列表，允许修改输入。

#### 示例 1

输入

~~~text
4 3 2 7 8 2 3 1
~~~

输出

~~~text
[5, 6]
~~~

范围是 1 至 8，数字 2 和 3 都重复出现，而 5 与 6 一次也没有出现，因此依次返回 5、6。

### 662 替换空格

**第 662 名 · 3 次**　·　[力扣 LCR 122](https://leetcode.cn/problems/ti-huan-kong-ge-lcof/)　·　[返回索引](#题目索引)

按剑指 Offer 原题，把一行文字中的每个普通空格替换成三个字符 %20。除空格外的内容全部原样保留，已有的 %20 也不作特殊解释。现行链接为相关练习 LCR 122，替换规则与此题不同。

#### 输入与输出

整行输入原串，空串写 ""。输出一行替换后的文字。

#### 数据范围与约定

允许空串，至多 64 个 UTF-16 编码单元。只替换半角空格，连续空格逐个处理，首尾空格也要保留其对应的替换结果。

#### 示例 1

输入

~~~text
We are happy.
~~~

输出

~~~text
We%20are%20happy.
~~~

We are happy. 共有两处空格，每一处都变成 %20。字母和结尾的句号保持原样。

### 663 颠倒二进制位

**第 663 名 · 3 次**　·　[力扣 190](https://leetcode.cn/problems/reverse-bits/)　·　[返回索引](#题目索引)

将一个无符号整数写成恰好三十二位的二进制串，连同前导零一起逆序排列。把所得位串仍按无符号整数解释并返回十进制结果。

#### 输入与输出

输入一行无符号十进制整数，输出位反转后的无符号十进制整数。

#### 数据范围与约定

用十进制输入 0 至 4294967295 的整数。无论最高位是否为一都处理完整三十二位，输入和输出都不使用负数表示。

#### 示例 1

输入

~~~text
1
~~~

输出

~~~text
2147483648
~~~

输入 1 的最低位为一，其余位为零。反转后这一位落在最高位，结果为二的三十一次方，即 2147483648。

### 664 反转双向链表

**第 664 名 · 3 次 · 补充题18**　·　[力扣练习 206](https://leetcode.cn/problems/reverse-linked-list/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 反转链表](https://programmercarl.com/algo/linked-list/0206-reverse-linked-list.html)

补充题18。力扣链接用于相关练习，输入和任务可能与本题不同。

给定一条双向链表，头节点的前驱和尾节点的后继都为空。原地反转整条链表，保持节点身份和数据不变，返回新头节点。

#### 输入与输出

一行按原顺序输入节点值，空链写 []。输出反转后的正向序列，同时检查反向连接和节点身份。

#### 数据范围与约定

链表无环，最多 40 个节点，节点值为 32 位有符号整数，允许重复。

#### 示例 1

输入

~~~text
1 2 3 4
~~~

输出

~~~text
[4, 3, 2, 1]
~~~

原尾节点 4 成为新头，其后继为 3，节点 3 的前驱也需要改为 4。

### 665 将数组拆分成斐波那契序列

**第 665 名 · 3 次**　·　[力扣 842](https://leetcode.cn/problems/split-array-into-fibonacci-sequence/)　·　[返回索引](#题目索引)

将给定十进制数字串按原顺序切成至少三个非负整数，使从第三项开始每一项等于前两项之和。不能改变或丢弃字符，不能出现多余前导零。无解返回空数组。

#### 输入与输出

输入一行数字串，输出完整序列。优先取最短第一项再取最短第二项，无解输出 []。

#### 数据范围与约定

输入 1 至 36 位十进制数字，每项最多为 2147483647。若有多解，优先第一项位数最少者，再选第二项位数最少者。数字零只能单独占一位。

#### 示例 1

输入

~~~text
11235813
~~~

输出

~~~text
[1, 1, 2, 3, 5, 8, 13]
~~~

将 11235813 从两个一开始切分，之后依次必须出现 2、3、5、8、13。这些数字正好匹配全部剩余字符。

### 666 从二叉搜索树到更大和树

**第 666 名 · 3 次**　·　[力扣 1038](https://leetcode.cn/problems/binary-search-tree-to-greater-sum-tree/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 把二叉搜索树转换为累加树](https://programmercarl.com/algo/binary-tree/0538-convert-bst-to-greater-tree.html)

将二叉搜索树每个节点的值改为原树中所有大于等于这个键的节点值之和。保留节点身份和树的左右连接，返回更新后的根。

#### 输入与输出

一行紧凑层序，空位写 null，空树用 []。输出更新后的层序，省略末尾连续空位。

#### 数据范围与约定

至多 63 个位置，原始键互异且在 0 至 100 之间，中序严格递增。

#### 示例 1

输入

~~~text
4 2 6 1 3 5 7
~~~

输出

~~~text
[22, 27, 13, 28, 25, 18, 7]
~~~

键 4 替换为 4+5+6+7 即 22，键 1 则替换为全部键之和 28。

### 667 字符的最短距离

**第 667 名 · 3 次**　·　[力扣 821](https://leetcode.cn/problems/shortest-distance-to-a-character/)　·　[返回索引](#题目索引)

给出一个小写英文字母串和一个在串中出现过的字符。对每个下标，计算它到任意一个该字符所在下标的最小绝对差，按原下标顺序返回所有距离。

#### 输入与输出

第一行输入字符串，第二行输入在其中出现的字符，输出各位置离该字符最近的距离。

#### 数据范围与约定

第一行输入长度 1 至 48 的小写英文字符串。第二行输入其中一个小写字母。目标字符自身距离为零，等距时只需记录距离。

#### 示例 1

输入

~~~text
loveleetcode
e
~~~

输出

~~~text
[3, 2, 1, 0, 1, 0, 0, 1, 2, 2, 1, 0]
~~~

在 loveleetcode 中，目标 e 出现在下标 3、5、6 和 11。开头的 l 离下标 3 最近，距离为 3，下标 4 左右都有 e，距离为 1。

### 668 移除重复节点

**第 668 名 · 3 次**　·　[力扣 面试题 02.01](https://leetcode.cn/problems/remove-duplicate-node-lcci/)　·　[返回索引](#题目索引)

给定未排序单链表，删除值重复的节点。对每种值只保留第一次出现的原节点，其他节点的相对顺序不变。返回处理后的链表头。

#### 输入与输出

一行输入链表中的整数，输出去重后的值列表。空链写 []。

#### 数据范围与约定

演示至多 40 个节点，数值在 0 至 20000 之间，允许重复或全部相同。

#### 示例 1

输入

~~~text
1 2 3 3 2 1
~~~

输出

~~~text
[1, 2, 3]
~~~

1、2 和 3 的第一次出现都保留。后面的 3、2 和 1 均已出现，因此结果只有前三个节点。

### 669 乘法表中第k小的数

**第 669 名 · 3 次**　·　[力扣 668](https://leetcode.cn/problems/kth-smallest-number-in-multiplication-table/)　·　[返回索引](#题目索引)

一个 m 行 n 列的乘法表中，第 i 行第 j 列的值为 i 乘 j，行列都从一开始计数。将表中所有项按从小到大排序，返回第 k 项的值，相等的值分别占据名次。

#### 输入与输出

分三行输入行数 m、列数 n 和从一开始的排名 k，输出第 k 小的乘积。

#### 数据范围与约定

三行分别输入 m、n 和 k。行列数均为 1 至 16 的正整数，排名 k 从一开始且不超过 m 与 n 的乘积。

#### 示例 1

输入

~~~text
3
3
5
~~~

输出

~~~text
3
~~~

三行三列表中的最小五项依次是 1、2、2、3、3。两个 3 分别来自第一行第三列和第三行第一列，第五项因此是 3。

### 670 二叉树的深度

**第 670 名 · 3 次**　·　[力扣 LCR 175](https://leetcode.cn/problems/er-cha-shu-de-shen-du-lcof/)　·　[返回索引](#题目索引)

[代码随想录 · 关联题 · 二叉树的最大深度](https://programmercarl.com/algo/binary-tree/0104-maximum-depth-of-binary-tree.html)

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

### 671 超级次方

**第 671 名 · 2 次**　·　[力扣 372](https://leetcode.cn/problems/super-pow/)　·　[返回索引](#题目索引)

给定正整数 a 和一个用十进制数字数组表示的正指数 b，计算 a 的 b 次方除以 1337 后的非负余数。指数从最高位到最低位排列，可能超过普通整数范围。

#### 输入与输出

第一行输入正底数 a，第二行输入高位在前的指数数字数组 b，输出模 1337 的结果。

#### 数据范围与约定

第一行输入 1 至 2147483647 的底数，第二行输入 1 至 40 个 0 到 9 的数字。首位不能为零，指数中的零仍占一位。

#### 示例 1

输入

~~~text
2
1 0
~~~

输出

~~~text
1024
~~~

数字数组 [1,0] 表示十而非一。二的十次方是 1024，小于 1337，故返回 1024。

### 672 比较字符串最小字母出现频次

**第 672 名 · 2 次**　·　[力扣 1170](https://leetcode.cn/problems/compare-strings-by-frequency-of-the-smallest-character/)　·　[返回索引](#题目索引)

对非空词 s，定义 f(s) 为其中字典序最小字母出现的次数。给出查询词和词典。对每个查询词 q，求词典中满足 f(w) 严格大于 f(q) 的单词个数，重复词分别计数。

#### 输入与输出

首行查询词，次行词典，各行以空格分隔。输出按查询顺序排列的计数列表。

#### 数据范围与约定

每行 1 至 20 项，每项为 1 至 10 个小写字母。频次相等的单词不计入。

#### 示例 1

输入

~~~text
bbb cc
a aa aaa aaaa
~~~

输出

~~~text
[1, 2]
~~~

查询词 bbb 的频次为三，仅 aaaa 满足。cc 的频次为二，aaa 和 aaaa 都满足。

### 673 找出最具竞争力的子序列

**第 673 名 · 2 次**　·　[力扣 1673](https://leetcode.cn/problems/find-the-most-competitive-subsequence/)　·　[返回索引](#题目索引)

从整数数组中按原顺序选出恰好 k 个元素，使所得子序列的字典序最小，返回这个序列。等长序列在第一个不同位置上数值较小者优先。

#### 输入与输出

首行输入整数数组，次行输入 k，输出所选序列。

#### 数据范围与约定

数组长度在 1 至 60 之间，元素为 0 至 1000000000，k 在 1 至数组长度之间。

#### 示例 1

输入

~~~text
3 5 2 6
2
~~~

输出

~~~text
[2, 6]
~~~

发现 2 时还有 6 可以填满两个位置，所以先后删除 5 和 3，最优子序列为 2、6。

### 674 合并排序的数组

**第 674 名 · 2 次**　·　[力扣 面试题 10.01](https://leetcode.cn/problems/sorted-merge-lcci/)　·　[返回索引](#题目索引)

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

### 675 完美数

**第 675 名 · 2 次**　·　[力扣 507](https://leetcode.cn/problems/perfect-number/)　·　[返回索引](#题目索引)

给定一个正整数，求它是否等于所有严格小于自身的正因子的和。相等则称为完美数，返回 true，否则返回 false。相同因子只计算一次。

#### 输入与输出

输入一行正整数，若它是完美数输出 true，否则输出 false。

#### 数据范围与约定

输入一个 1 至 10000000 的正整数。正因子要求整除原数，原数自身不能计入，数字一没有严格更小的正因子。

#### 示例 1

输入

~~~text
28
~~~

输出

~~~text
true
~~~

28 的真因子为 1、2、4、7 和 14。将它们相加得到 28，符合完美数的定义。

### 676 换酒问题

**第 676 名 · 2 次**　·　[力扣 1518](https://leetcode.cn/problems/water-bottles/)　·　[返回索引](#题目索引)

开始有 n 瓶装满的水，每喝完一瓶会得到一个空瓶。用 k 个空瓶可以换一瓶满水，不能借瓶。求反复兑换后最多能喝多少瓶。

#### 输入与输出

两行依次输入初始满瓶数 n 和兑换门槛 k，输出总饮用瓶数。

#### 数据范围与约定

n 介于 1 和 100 之间，k 介于 2 和 100 之间。兑换后的空瓶仍然可以使用。

#### 示例 1

输入

~~~text
9
3
~~~

输出

~~~text
13
~~~

九个空瓶先换三瓶，喝完后又可以换一瓶。总计喝了九加三加一共十三瓶。

### 677 K 站中转内最便宜的航班

**第 677 名 · 2 次**　·　[力扣 787](https://leetcode.cn/problems/cheapest-flights-within-k-stops/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · K 站中转内最便宜的航班](https://programmercarl.com/algo/other/0787-cheapest-flights-within-k-stops.html)

在若干城市间有单向航班，每张机票有固定价格。给定起点和终点，途中至多在 K 座城市中转。求到达终点的最低总票价，若没有符合条件的航线则返回 -1。

#### 输入与输出

依次输入五行，分别为城市数、航班表、起点、终点、K。航班按起点、终点、票价输入，空格分列分号分行，无航班写 []。输出最低票价或 -1。

#### 数据范围与约定

城市数 n 为 2 至 6，编号为 0 至 n 减一。航班最多 12 条，无自环或重复方向的同一航线，票价 1 至 100。起终点不同，K 从 0 到 n 减一。

#### 示例 1

输入

~~~text
3
0 1 10;1 2 10;0 2 50
0
2
1
~~~

输出

~~~text
20
~~~

经过城市 1 再到城市 2 只需 20，低于直飞的 50。给出的中转上限为一，允许购买这两段机票。

### 678 寻宝

**第 678 名 · 2 次**　·　[力扣 LCP 13](https://leetcode.cn/problems/xun-bao/)　·　[返回索引](#题目索引)

从 S 出发，每步向上下左右移动一格，不能穿过墙 #。在 O 可免费反复取石，每次最多携带一颗。到 M 可交出一颗石头永久开启该机关，也可暂不开启。求开启全部机关再到 T 所需的最少步数，无解返回 -1。

#### 输入与输出

输入一行由空格分隔的等长地图行，每行内部连续书写字符。输出最少移动步数或 -1。

#### 数据范围与约定

地图宽高均为 1 至 4，恰有一个起点 S 和宝藏 T，机关 M 至多两个。普通地面为点号，石堆 O 可以没有。所有非墙格都能通过，取石和开启机关不额外计步。

#### 示例 1

输入

~~~text
SOM ..T
~~~

输出

~~~text
3
~~~

先向右去石堆取石，再向右开启机关，最后向下到宝藏。必须到达右上角的机关，三步恰好完成。

### 679 存在重复元素 II

**第 679 名 · 2 次**　·　[力扣 219](https://leetcode.cn/problems/contains-duplicate-ii/)　·　[返回索引](#题目索引)

给出整数数组和非负整数 K。判断是否存在两个不同下标，满足对应的元素相同，而且它们的下标差的绝对值不超过 K。

#### 输入与输出

首行输入用空格分隔的整数数组，第二行输入 K，输出 true 或 false。

#### 数据范围与约定

输入长度为 1 至 40，元素为有符号三十二位整数，K 在 0 至 100000 之间。K 可以超过数组长度，也允许为零。

#### 示例 1

输入

~~~text
1 2 3 1
3
~~~

输出

~~~text
true
~~~

两个 1 分别位于下标 0 和 3，距离正好等于上限 3。因此存在满足要求的重复元素。

### 680 翻转子数组得到最大的数组值

**第 680 名 · 2 次**　·　[力扣 1330](https://leetcode.cn/problems/reverse-subarray-to-maximize-array-value/)　·　[返回索引](#题目索引)

数组的价值定义为所有相邻元素之差的绝对值之和。允许选择一个连续子数组，将其中元素的顺序翻转一次。求能得到的最大价值，可以只翻转一个元素保持不变。

#### 输入与输出

输入一行整数数组，输出翻转一个连续区间后可达到的最大相邻绝对差之和。

#### 数据范围与约定

输入 1 至 48 个整数，每项在 −100000 至 100000 之间。只允许翻转一个连续区间，首尾元素也可以包含在区间内。

#### 示例 1

输入

~~~text
2 3 1 5 4
~~~

输出

~~~text
10
~~~

将 [2,3,1,5,4] 中的 [1,5] 翻转，得到 [2,3,5,1,4]。新的相邻差依次为 1、2、4、3，总和为 10。

### 681 圆和矩形是否有重叠

**第 681 名 · 2 次**　·　[力扣 1401](https://leetcode.cn/problems/circle-and-rectangle-overlapping/)　·　[返回索引](#题目索引)

给出圆的半径、圆心和一个边平行于坐标轴的矩形。矩形由左下角及右上角确定。判断圆盘和矩形是否存在公共点，内部相交和仅边界接触都算重叠。

#### 输入与输出

输入一行七个整数，按半径、圆心横纵坐标、左下角横纵坐标、右上角横纵坐标排列。输出 true 或 false。

#### 数据范围与约定

半径为 1 至 2000，所有坐标均为 -10000 至 10000 的整数。左下角的两个坐标都严格小于右上角的相应坐标。距离平方可用有符号三十二位整数计算。

#### 示例 1

输入

~~~text
1 0 0 1 -1 3 1
~~~

输出

~~~text
true
~~~

圆心在原点，最近的矩形点是 (1, 0)。它到圆心的距离恰好等于半径 1，边界相切也算重叠。

### 682 在每个树行中找最大值

**第 682 名 · 2 次**　·　[力扣 515](https://leetcode.cn/problems/find-largest-value-in-each-tree-row/)　·　[返回索引](#题目索引)

给出一棵二叉树，按根到叶的层次顺序，为每一层找出该层全部节点值中的最大值，依次放入列表返回。

#### 输入与输出

一行紧凑层序，空位写 null，空树写 []。输出各层最大值列表。

#### 数据范围与约定

至多 63 个位置。节点值为有符号 32 位整数，允许全为负数。

#### 示例 1

输入

~~~text
1 3 2 5 3 null 9
~~~

输出

~~~text
[1, 3, 9]
~~~

第二层的 3 大于 2，第三层在 5、3 和 9 中选出 9，因此结果为 1、3、9。

### 683 扰乱字符串

**第 683 名 · 2 次**　·　[力扣 87](https://leetcode.cn/problems/scramble-string/)　·　[返回索引](#题目索引)

一个非空字符串可在任意内部位置切成两个非空部分，任选是否交换两部分，再对每部分独立重复该操作，单字符不再切分。判断第一串能否经过这种扰乱过程得到第二串。

#### 输入与输出

分两行输入等长的小写英文字符串，输出能否由第一串扰乱得到第二串。

#### 数据范围与约定

分两行输入等长的小写英文字符串，长度为 1 至 7。每个切分结点都能独立决定是否交换，允许一次也不交换。能得到时返回 true，否则返回 false。

#### 示例 1

输入

~~~text
great
rgeat
~~~

输出

~~~text
true
~~~

先把 great 拆为 gr 与 eat，保持这两段顺序。再把 gr 拆成 g 和 r 并交换得到 rg，后面的 eat 不变，最终得到 rgeat。

### 684 角矩形的数量

**第 684 名 · 2 次**　·　[力扣 750](https://leetcode.cn/problems/number-of-corner-rectangles/)　·　[返回索引](#题目索引)

在一个零一矩阵中选择两行和两列，若四个交点的值都是 1，则这些格子是一个角矩形的四个顶点。求不同角矩形总数，边上和内部其他格子的值没有要求。

#### 输入与输出

输入一行零一矩阵，行内以空格分列、行间用分号。输出矩形数量。

#### 数据范围与约定

矩阵的行数和列数均为 1 至 7，元素为 0 或 1。行或列不足两个时没有矩形，顶点不同即为不同矩形。

#### 示例 1

输入

~~~text
1 0 1;1 1 1
~~~

输出

~~~text
1
~~~

上下两行在第零列和第二列都为 1，恰有一种选取两列的方法，中间一列的零不会影响结果。

### 685 满足条件的子序列数目

**第 685 名 · 2 次**　·　[力扣 1498](https://leetcode.cn/problems/number-of-subsequences-that-satisfy-the-given-sum-condition/)　·　[返回索引](#题目索引)

给定一个正整数数组和目标值 target。统计非空子序列中最小元素与最大元素之和不超过目标的方案数。下标选择不同分别计数，答案对 1000000007 取余。

#### 输入与输出

第一行输入整数数组，第二行输入目标值，输出符合条件的非空子序列数对 1000000007 的余数。

#### 数据范围与约定

第一行输入 1 至 60 个整数，每项在 1 至 1000000 之间，第二行输入 1 至 2000000 的目标。单项序列的最小值与最大值都是该项。

#### 示例 1

输入

~~~text
3 5 6 7
9
~~~

输出

~~~text
4
~~~

在 [3,5,6,7] 中目标为 9，选择 3 后可以独立决定是否选择 5、6，共四种。不能加入 7，也不能省略 3 后单独选择其他数。

### 686 阈值距离内邻居最少的城市

**第 686 名 · 2 次**　·　[力扣 1334](https://leetcode.cn/problems/find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 阈值距离内邻居最少的城市](https://programmercarl.com/algo/other/1334-find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance.html)

给出连接各城市的双向带权道路。若两个城市之间存在一条总长度不超过阈值的路径，就互为邻居。求邻居数量最少的城市编号，若有多个则返回编号最大的一个。

#### 输入与输出

依次输入三行，分别为城市数、道路表、距离阈值。道路按两端和长度给出，空格分列、分号分行，无边写 []。输出城市编号。

#### 数据范围与约定

城市数为 2 至 7，编号从零开始。最多 16 条道路，长度 1 至 100，无重复边和自环。阈值为 1 至 500，不把自身算作邻居，允许孤立城市。

#### 示例 1

输入

~~~text
4
0 1 3;1 2 1;1 3 4;2 3 1
4
~~~

输出

~~~text
3
~~~

距离上限为 4。城市 0 和 3 都恰好有两个邻居，其余两城各有三个。并列时取较大编号 3。

### 687 路径和 IV

**第 687 名 · 2 次**　·　[力扣 666](https://leetcode.cn/problems/path-sum-iv/)　·　[返回索引](#题目索引)

按升序给出若干三位数，百位为树的层数，十位为该层在满二叉树中的位置，个位是节点值，层数和位置从一开始。求所有根到叶路径的节点值总和。

#### 输入与输出

一行输入编码序列，输出各条路径和的总和。

#### 数据范围与约定

树非空，深度至多四，位置唯一且父节点存在，值为零至九。输入按层和位置严格递增。

#### 示例 1

输入

~~~text
113 215 221
~~~

输出

~~~text
12
~~~

根值为三，两个孩子分别为五和一。两条路径和是八与四，合计十二。

### 688 设计一个支持增量操作的栈

**第 688 名 · 2 次**　·　[力扣 1381](https://leetcode.cn/problems/design-a-stack-with-increment-operation/)　·　[返回索引](#题目索引)

实现定容栈并依次执行操作。栈满时忽略入栈，空栈弹出返回 −1。增量操作把栈底起最多 k 项同时增加 v。返回所有弹出结果。

#### 输入与输出

首行容量，次行每条操作三个数，分号分隔。1 x 0 入栈，0 0 0 弹出，2 k v 增量。空操作写 []。

#### 数据范围与约定

容量 1 至 40，操作至多 60 条。x 和 k 为 1 至 1000，v 为 0 至 100。

#### 示例 1

输入

~~~text
3
1 1 0;1 2 0;2 2 10;1 3 0;0 0 0;0 0 0;0 0 0
~~~

输出

~~~text
[3, 12, 11]
~~~

先把栈底的 1、2 各加十，后来入栈的 3 不受影响，弹出顺序为 3、12、11。

### 689 公平的糖果交换

**第 689 名 · 2 次**　·　[力扣 888](https://leetcode.cn/problems/fair-candy-swap/)　·　[返回索引](#题目索引)

甲乙各有一些装着糖果的盒子，数字代表每盒的糖果数。双方必须各交给对方一盒，使交换后的糖果总数相同。返回甲和乙分别交出的糖果数，任意可行方案都可以。

#### 输入与输出

第一行输入甲各盒的糖果数，第二行输入乙各盒的糖果数，行内用空格。输出一对整数，先甲后乙。

#### 数据范围与约定

每人有 1 至 18 盒，每盒 1 至 100 颗。两人的原始总量不同且保证存在可行交换。若有多解，课件选择甲交出数量最少的一组。

#### 示例 1

输入

~~~text
1 1
2 2
~~~

输出

~~~text
[1, 2]
~~~

甲有两颗糖，乙有四颗。甲交出一颗、乙交出两颗后双方各三颗，返回的顺序与输入双方对应。

### 690 有序数组中出现次数超过25%的元素

**第 690 名 · 2 次**　·　[力扣 1287](https://leetcode.cn/problems/element-appearing-more-than-25-in-sorted-array/)　·　[返回索引](#题目索引)

非递减整数数组中恰有一个值的出现次数严格超过数组长度的四分之一。请找到并返回这个值。重复项都计入出现次数，等于四分之一不符合要求。

#### 输入与输出

输入一行非递减数组，输出唯一出现次数严格超过四分之一的数字。

#### 数据范围与约定

输入 1 至 64 个非递减整数，每项在 0 至 100000 之间。必须恰有一个符合条件的值，未排序、没有解或存在多个解时拒绝输入。

#### 示例 1

输入

~~~text
1 2 2 6 6 6 6 7 10
~~~

输出

~~~text
6
~~~

九个数中 6 连续出现四次，次数大于 9 的四分之一。其余数字最多出现两次，唯一符合条件的是 6。

### 691 最深叶节点的最近公共祖先

**第 691 名 · 2 次**　·　[力扣 1123](https://leetcode.cn/problems/lowest-common-ancestor-of-deepest-leaves/)　·　[返回索引](#题目索引)

给定二叉树，找出所有深度最大的叶子的最近公共祖先。这里节点也是自己的祖先，若只有一个最深叶子就返回它本身。返回原树中的节点。

#### 输入与输出

一行输入紧凑层序，空位写 null，空树写 []。将返回节点对应的子树按层序输出。

#### 数据范围与约定

层序最多 63 个位置，值为有符号 32 位整数。按节点身份判断，允许同值，空树返回空树。

#### 示例 1

输入

~~~text
3 5 1 6 2 0 8 null null 7 4
~~~

输出

~~~text
[2, 7, 4]
~~~

7 与 4 是最深的两个节点，向上追溯首次在节点 2 汇合，输出它和它的两个孩子。

### 692 制作 m 束花所需的最少天数

**第 692 名 · 2 次**　·　[力扣 1482](https://leetcode.cn/problems/minimum-number-of-days-to-make-m-bouquets/)　·　[返回索引](#题目索引)

花园中一排花各有自己的开放日期。每束要用恰好 K 朵相邻且已开放的花，每朵只能用一次。求最早哪一天能做出 M 束，若永远无法完成就返回 -1。

#### 输入与输出

第一行以空格分隔输入开放日期，第二行输入 M，第三行输入 K。输出最早天数或 -1。

#### 数据范围与约定

花的总数为 1 至 18，开放日期是 1 至 1000 的整数。M 和 K 均为 1 至 18。当天开放的花当天可用，不得跳过中间未开的花来拼接。

#### 示例 1

输入

~~~text
1 10 3 10 2
3
1
~~~

输出

~~~text
3
~~~

要求三束且每束只需一朵。第 3 天时，日期为 1、3、2 的三朵都已开放，前一天只有两朵，所以答案是 3。

### 693 优美的排列 II

**第 693 名 · 2 次**　·　[力扣 667](https://leetcode.cn/problems/beautiful-arrangement-ii/)　·　[返回索引](#题目索引)

把 1 到 n 的整数各用一次排成一行，使相邻两数之差的绝对值恰有 K 种不同取值。返回任意满足这两个条件的排列，不限制多个合法结果之间的顺序。

#### 输入与输出

第一行输入 n，第二行输入 K。输出任意合法的整数排列。

#### 数据范围与约定

n 为 2 至 30，K 至少为 1 且严格小于 n。只比较相邻项，最后一项不与第一项相连。相同差值只统计一种。

#### 示例 1

输入

~~~text
5
3
~~~

输出

~~~text
[1, 4, 2, 3, 5]
~~~

输入 n 为 5、K 为 3，两种构造都恰好使用五个数各一次。虽然具体差值集合可以不同，但分别去重后都有三种。

### 694 模拟行走机器人

**第 694 名 · 2 次**　·　[力扣 874](https://leetcode.cn/problems/walking-robot-simulation/)　·　[返回索引](#题目索引)

机器人从原点面朝北方出发。指令 -2 表示左转九十度，-1 表示右转九十度，正数表示向前走对应步数。若下一格有障碍就结束这次前进，继续执行后面的指令。求全程离原点最远距离的平方。

#### 输入与输出

首行输入空格分隔的指令，次行输入障碍坐标，横纵坐标用空格分隔、多个坐标间用分号，无障碍写 []。输出最大距离平方。

#### 数据范围与约定

指令有 1 至 16 个，前进步数为 1 至 9。障碍最多 12 个，坐标均在 -100 至 100。原点若有障碍仍可出发，但不能走回障碍格。北方是纵坐标增加的方向。

#### 示例 1

输入

~~~text
4 -1 3
[]
~~~

输出

~~~text
25
~~~

先向北走四步，右转后向东走三步，终点为 (3, 4)。最大距离平方为 9 加 16，得到 25。

### 695 乘积为正数的最长子数组长度

**第 695 名 · 2 次**　·　[力扣 1567](https://leetcode.cn/problems/maximum-length-of-subarray-with-positive-product/)　·　[返回索引](#题目索引)

给定整数数组，在所有连续且非空的子数组中，找出各项乘积严格大于零的最长长度。若没有这样的子数组，返回零。

#### 输入与输出

输入一行整数数组，输出乘积为正数的最长连续区间长度。

#### 数据范围与约定

输入 1 至 64 个有符号 32 位整数。数组可含正数、负数和零。乘积可能很大，只需判断符号并输出长度。

#### 示例 1

输入

~~~text
1 -2 -3 4
~~~

输出

~~~text
4
~~~

在 [1,-2,-3,4] 中恰好有两个负数，且没有零，整个数组乘积为正，最长长度为四。

### 696 验证前序遍历序列二叉搜索树

**第 696 名 · 2 次**　·　[力扣 255](https://leetcode.cn/problems/verify-preorder-sequence-in-binary-search-tree/)　·　[返回索引](#题目索引)

给出由互异正整数构成的序列，判断是否存在某棵二叉搜索树，按照根、左子树、右子树的顺序访问时恰好得到该序列。

#### 输入与输出

一行输入整数，空序列写 []，输出 true 或 false。

#### 数据范围与约定

序列至多 40 项，键在 1 至 10000 之间且互不相同。空序列视为空树。

#### 示例 1

输入

~~~text
5 2 6 1 3
~~~

输出

~~~text
false
~~~

出现 6 时已经进入根 5 的右子树，此后出现的 1 小于根，违反右子树的取值要求。

### 697 大小为 K 且平均值大于等于阈值的子数组数目

**第 697 名 · 2 次**　·　[力扣 1343](https://leetcode.cn/problems/number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold/)　·　[返回索引](#题目索引)

给定正整数数组、窗口长度 k 和阈值 threshold，统计有多少个长度恰好为 k 的连续子数组，其算术平均值大于或等于阈值。允许不同窗口相互重叠。

#### 输入与输出

第一行输入数组，第二行输入窗口长度 k，第三行输入平均值阈值，输出合格窗口的数量。

#### 数据范围与约定

第一行输入 1 至 64 个正整数，第二行输入 1 至数组长度之间的 k，第三行输入正整数阈值。每项与阈值均不超过 1000000000。

#### 示例 1

输入

~~~text
2 2 2 2 5 5 5 8
3
4
~~~

输出

~~~text
3
~~~

长度三的三个末尾窗口分别是 [2,5,5]、[5,5,5] 和 [5,5,8]。它们的和为 12、15、18，均达到 3×4，前面窗口则不足。

### 698 不同的二叉搜索树 II

**第 698 名 · 2 次**　·　[力扣 95](https://leetcode.cn/problems/unique-binary-search-trees-ii/)　·　[返回索引](#题目索引)

给定正整数 n，用一至 n 的每个键各一次，生成所有结构不同的二叉搜索树。返回各棵树的根，顺序任意，不重复。

#### 输入与输出

一行输入 n。为统一展示，每棵树按前序输出各键，再按字典序排列这些列表。互异键的搜索树由前序唯一确定。

#### 数据范围与约定

演示限制 n 在 1 至 5。结果可共享不再修改的子树，只读使用。

#### 示例 1

输入

~~~text
3
~~~

输出

~~~text
[[1, 2, 3], [1, 3, 2], [2, 1, 3], [3, 1, 2], [3, 2, 1]]
~~~

选 1 为根有两种右子树，选 2 为根仅有一种组合，选 3 为根有两种左子树，一共五种。

### 699 负二进制数相加

**第 699 名 · 2 次**　·　[力扣 1073](https://leetcode.cn/problems/adding-two-negabinary-numbers/)　·　[返回索引](#题目索引)

给定两个负二进制数的数字数组，最高位在前，每位是零或一，最低位权重为一，向左每移一位权重乘负二。求两数之和并返回同样格式的规范数字数组。

#### 输入与输出

分两行输入高位在前的负二进制数字数组，输出规范化的和。

#### 数据范围与约定

两行各输入 1 至 48 个零或一。除单独一个零以外不能有前导零。输出也去掉多余前导零，数值零返回 [0]。

#### 示例 1

输入

~~~text
1 1 1 1 1
1 1 1
~~~

输出

~~~text
[1, 0, 0, 1, 0]
~~~

第一行的五个一表示 16−8+4−2+1=11，第二行的三个一表示 4−2+1=3。和为 14，即 16−2，对应 [1,0,0,1,0]。

### 700 区间和的个数

**第 700 名 · 2 次**　·　[力扣 327](https://leetcode.cn/problems/count-of-range-sum/)　·　[返回索引](#题目索引)

给定整数数组与下界 lower、上界 upper，统计所有元素之和在闭区间 [lower,upper] 内的非空连续子数组数量。不同起止下标分别计数。

#### 输入与输出

第一行输入整数数组，第二行输入下界 lower，第三行输入上界 upper，输出和在闭区间内的非空子数组数量。

#### 数据范围与约定

第一行输入 1 至 48 个有符号 32 位整数。第二、三行输入 32 位有符号整数下界与上界，要求下界不超过上界。前缀和使用 64 位整数。

#### 示例 1

输入

~~~text
-2 5 -1
-2
2
~~~

输出

~~~text
3
~~~

在 [-2,5,-1] 中，单独的 -2 和 -1 满足条件，整个数组之和为 2 也满足闭区间 [-2,2]，共三段。

### 701 交换数字

**第 701 名 · 2 次**　·　[力扣 面试题 16.01](https://leetcode.cn/problems/swap-numbers-lcci/)　·　[返回索引](#题目索引)

给出仅含两个整数的数组，在不借助额外临时变量保存数值的情况下交换这两项，返回完成交换的原数组。

#### 输入与输出

一行输入两个以空格分隔的整数，输出交换后的数组。

#### 数据范围与约定

两项均为有符号 32 位整数，数值可以相等，两个位置互不相同。

#### 示例 1

输入

~~~text
3 5
~~~

输出

~~~text
[5, 3]
~~~

初始第一项为三、第二项为五，交换完成后第一项为五，第二项为三。

### 702 找出第 k 小的距离对

**第 702 名 · 2 次**　·　[力扣 719](https://leetcode.cn/problems/find-k-th-smallest-pair-distance/)　·　[返回索引](#题目索引)

在整数数组中任选两个不同下标，它们对应的元素之差的绝对值称为距离。把所有无序下标对的距离按从小到大排列，返回第 k 项，重复距离按出现次数保留。

#### 输入与输出

首行输入空格分隔的数组，次行输入 k。输出第 k 小的距离。

#### 数据范围与约定

长度 n 为 2 至 16，元素在 0 至 1000000 之间，可以重复。k 从一开始，不超过 n 乘 n 减一再除以二。相同值的不同位置距离为零。

#### 示例 1

输入

~~~text
1 3 1
1
~~~

输出

~~~text
0
~~~

三个无序下标对的距离依次为 2、0、2，排序后第一项为 0。相同值位于不同下标，确实组成一个合法数对。

### 703 早餐组合

**第 703 名 · 2 次**　·　[力扣 LCP 18](https://leetcode.cn/problems/2vYnGI/)　·　[返回索引](#题目索引)

从主食列表和饮料列表中各选一项，总价不能超过预算。计算可以组成多少份不同的早餐，按各自列表下标区分，同价商品也分别计数，结果对 1000000007 取余。

#### 输入与输出

第一行输入主食价格，第二行输入饮料价格，每行以空格分隔，第三行输入预算。输出取余后的方案数。

#### 数据范围与约定

两张列表长度各为 1 至 32，每种价格在 1 至 100 之间，预算为 1 至 200。总价等于预算时可以购买。

#### 示例 1

输入

~~~text
10 20 5
5 5 6
15
~~~

输出

~~~text
5
~~~

价格为 10 的主食能搭配两杯价格为 5 的饮料，价格为 5 的主食能搭配三杯。另一份主食超过预算，因此共有五种。

### 704 最小差值 II

**第 704 名 · 2 次**　·　[力扣 910](https://leetcode.cn/problems/smallest-range-ii/)　·　[返回索引](#题目索引)

对整数数组中的每一项恰好操作一次，可以选择给该项加 k 或减 k。所有操作完成后，数组最大值与最小值之差最小能是多少？不同位置可以独立选择方向。

#### 输入与输出

第一行输入整数数组，第二行输入调整量 k，输出每项恰好加或减一次后的最小极差。

#### 数据范围与约定

第一行输入 1 至 10 个 0 到 10000 的整数，第二行输入 0 至 10000 的 k。操作后的值允许为负数，每个位置都必须执行一次操作。

#### 示例 1

输入

~~~text
1 3 6
3
~~~

输出

~~~text
3
~~~

对 [1,3,6] 分别加三、加三、减三，结果 [4,6,3] 的极差是三。比较所有分界后，三就是最小可能极差。

### 705 最大重复子字符串

**第 705 名 · 2 次**　·　[力扣 1668](https://leetcode.cn/problems/maximum-repeating-substring/)　·　[返回索引](#题目索引)

给定字符串 sequence 与单词 word，重复 k 次指把 k 个 word 首尾直接相连。求最大的非负整数 k，使重复得到的字符串作为连续子串出现在 sequence 中。

#### 输入与输出

第一行输入待查字符串，第二行输入目标单词，输出能够连续重复的最大次数。

#### 数据范围与约定

第一、二行分别输入非空小写英文字符串 sequence 与 word，长度分别为 1 至 48、1 至 16。多次重复之间不能夹入其他字符，未出现时返回零。

#### 示例 1

输入

~~~text
ababc
ab
~~~

输出

~~~text
2
~~~

在 ababc 中，开头的 abab 恰是 ab 重复两次。重复三次需要六个字符，已经超过原串长度。

### 706 超级丑数

**第 706 名 · 2 次**　·　[力扣 313](https://leetcode.cn/problems/super-ugly-number/)　·　[返回索引](#题目索引)

给定一组互不相同的质数，把所有质因数均来自这组质数的正整数从小到大排列，数字一也在其中。求从一计数的第 n 个数，相同数值只能占一个名次。

#### 输入与输出

第一行输入排名 n，第二行输入递增质数数组，输出第 n 个超级丑数。

#### 数据范围与约定

第一行输入 1 至 40 的排名 n，第二行输入 1 至 10 个严格递增且不超过 97 的质数。要求第 n 项在有符号 32 位正整数范围内，超出时拒绝演示。

#### 示例 1

输入

~~~text
12
2 7 13 19
~~~

输出

~~~text
32
~~~

使用 2、7、13、19，依次生成 1、2、4、7、8、13、14、16、19、26、28、32。第十二项为 32，重复生成的 14 只计一次。

### 707 整数替换

**第 707 名 · 2 次**　·　[力扣 397](https://leetcode.cn/problems/integer-replacement/)　·　[返回索引](#题目索引)

从给定正整数 n 开始，若当前值为偶数只能除以二，若为奇数可以加一或减一。每次选择都算一步。求变为一所需的最少操作次数。

#### 输入与输出

输入一行正整数 n，输出变为一的最少操作数。

#### 数据范围与约定

输入 1 至 2147483647 的整数。到达一时立即停止。中间步骤允许暂时超过有符号 32 位上限，计算时要保留这些合法选择。

#### 示例 1

输入

~~~text
7
~~~

输出

~~~text
4
~~~

七可以依次变为八、四、二、一，共四步。若先减一则经过六、三、二、一，也需要四步。

### 708 二进制链表转整数

**第 708 名 · 2 次**　·　[力扣 1290](https://leetcode.cn/problems/convert-binary-number-in-a-linked-list-to-integer/)　·　[返回索引](#题目索引)

单链表的每个节点值为零或一，头节点对应二进制最高位，尾节点对应最低位。把这段二进制数转换成十进制整数并返回，不改变链表。

#### 输入与输出

一行输入空格分隔的各个二进制位，输出对应的十进制非负整数。

#### 数据范围与约定

链表长度在 1 至 30 之间，仅含零和一。允许前导零，三十位结果不超过整数上限。

#### 示例 1

输入

~~~text
1 0 1
~~~

输出

~~~text
5
~~~

从最高位到最低位的权重分别为四、二、一，二进制 101 对应四加一等于五。

### 709 最多能完成排序的块

**第 709 名 · 2 次**　·　[力扣 769](https://leetcode.cn/problems/max-chunks-to-make-sorted/)　·　[返回索引](#题目索引)

给定零到 n 减一的一个排列，把它划分为若干个连续非空块。各块内部独立升序排序后按原顺序拼接，要求整个数组升序。求最多可以分成多少块。

#### 输入与输出

输入一行空格分隔的排列，输出最多块数。

#### 数据范围与约定

排列长度 n 为 1 至 18，元素恰好是从零到 n 减一的各个整数，没有重复。块的位置不允许互换，整个数组作为一块总是合法。

#### 示例 1

输入

~~~text
1 0 2 3 4
~~~

输出

~~~text
4
~~~

前两项 1、0 放在同一块，排序后成为 0、1。后面的 2、3、4 各自成块即可，前两项不能再拆，故最多四块。

### 710 分割链表

**第 710 名 · 2 次**　·　[力扣 面试题 02.04](https://leetcode.cn/problems/partition-list-lcci/)　·　[返回索引](#题目索引)

给定单链表和数值 x，把值严格小于 x 的全部节点移动到其余节点之前。等于 x 的节点归到第二组。原题允许多种顺序，本课返回各组内保留原始相对次序的一种合法结果。

#### 输入与输出

输入两行，依次为链表节点值和分界值 x。输出分隔后的链表，空链写 []。

#### 数据范围与约定

最多 100 个节点，x 与节点值均为 32 位整数。两组内部均须保序，任一组都可以为空。

#### 示例 1

输入

~~~text
1 4 3 2 5 2
3
~~~

输出

~~~text
[1, 2, 2, 4, 3, 5]
~~~

在原链 1、4、3、2、5、2 中，较小的节点按原顺序为 1、2、2，其他节点为 4、3、5，把两组相接即可。

### 711 H指数 II

**第 711 名 · 2 次**　·　[力扣 275](https://leetcode.cn/problems/h-index-ii/)　·　[返回索引](#题目索引)

按非递减顺序给出每篇论文的引用次数。在对数时间内求最大的非负整数 h，使得至少有 h 篇论文各自被引用了不少于 h 次。

#### 输入与输出

一行输入有序引用次数，输出最大的 h。

#### 数据范围与约定

论文数量在 1 至 60 之间，引用次数在 0 至 1000 之间，可以重复且必须非递减。

#### 示例 1

输入

~~~text
0 1 3 5 6
~~~

输出

~~~text
3
~~~

最后三篇的引用数为 3、5、6，均至少为三。若要取四篇，最小引用数只有一，无法达到四。

### 712 计算各个位数不同的数字个数

**第 712 名 · 2 次**　·　[力扣 357](https://leetcode.cn/problems/count-numbers-with-unique-digits/)　·　[返回索引](#题目索引)

给定整数 n，统计从零开始、严格小于十的 n 次方的非负整数中，十进制表示的各位数字互不相同的数有多少。按照通常写法表示整数，不额外补前导零。

#### 输入与输出

输入一行非负整数 n，输出小于十的 n 次方且各位互不相同的非负整数个数。

#### 数据范围与约定

输入 0 至 8 的整数 n。数字零自身符合要求，同一个数字在不同整数中可以重复出现，单个整数内部不能重复使用。

#### 示例 1

输入

~~~text
2
~~~

输出

~~~text
91
~~~

n 为二时共有一百个候选。只有 11、22 直到 99 这九个两位数出现重复数字，因此答案为 91。

### 713 Lisp 语法解析

**第 713 名 · 2 次**　·　[力扣 736](https://leetcode.cn/problems/parse-lisp-expression/)　·　[返回索引](#题目索引)

计算简化 Lisp 表达式。整数和变量可直接求值，(add a b) 与 (mult a b) 分别求和与积。(let x e ... r) 依次求值并绑定至少一组变量，再返回 r。内层同名绑定只在该层生效。

#### 输入与输出

一行输入表达式，各词用空格分隔，括号可贴邻词。输出表达式的整数值。

#### 数据范围与约定

长度 1 至 180。变量以小写字母开头，只含小写字母和数字，不能用关键字，引用前须已绑定。整数和中间结果均在有符号 32 位范围内。

#### 示例 1

输入

~~~text
(let x 2 (mult x (let x 3 y 4 (add x y))))
~~~

输出

~~~text
14
~~~

外层 x 为 2，内层先把 x 设为 3，再令 y 为 4。内层和为 7，乘外层 x 得到 14。

### 714 汉明距离总和

**第 714 名 · 2 次**　·　[力扣 477](https://leetcode.cn/problems/total-hamming-distance/)　·　[返回索引](#题目索引)

两个非负整数的汉明距离是它们的二进制表示在相同位置上取值不同的位数。求给定数组中所有不同下标的无序数对的汉明距离之和，每一对下标只计一次。

#### 输入与输出

输入一行非负整数数组，输出所有无序下标对之间的汉明距离总和。

#### 数据范围与约定

输入 1 至 48 个 0 到 1000000000 的整数。相同数字位于不同下标时仍然作为不同元素参与配对，二进制位数不足时左侧补零。

#### 示例 1

输入

~~~text
4 14 2
~~~

输出

~~~text
6
~~~

4、14、2 的二进制表示为 0100、1110、0010。三对距离分别为 2、2、2，答案是 6。

### 715 判断三角形

**第 715 名 · 2 次**　·　[力扣 610](https://leetcode.cn/problems/triangle-judgement/)　·　[返回索引](#题目索引)

数据表的每一行有三个正整数 x、y、z，代表三条线段的长度。请逐行判断它们能否组成一个面积大于零的三角形，能则标为 Yes，否则标为 No。按原始行序返回所有标记。

#### 输入与输出

用一行输入整张表，列间用空格，行间用分号，空表写 []。输出按原行顺序排列的 Yes 或 No 列表。

#### 数据范围与约定

表含 0 至 16 行，每行三列，长度均为 1 至 2147483647 的整数。两边之和等于第三边时不能形成三角形。重复行也分别判断，空表输出空列表。

#### 示例 1

输入

~~~text
13 15 30;10 20 25
~~~

输出

~~~text
[No, Yes]
~~~

第一行的 13 加 15 只有 28，小于第三边 30。第二行的 10 加 20 大于 25，满足要求。因此标记依次为 No 和 Yes。

### 716 马戏团人塔

**第 716 名 · 2 次**　·　[力扣 面试题 17.08](https://leetcode.cn/problems/circus-tower-lcci/)　·　[返回索引](#题目索引)

给出若干队员的身高和体重。搭人塔时，上面的每个人都必须比紧挨着的下一个人严格矮且严格轻。可以重新安排次序，每人最多使用一次，求人塔最多能包含多少人。

#### 输入与输出

第一行输入身高数组，第二行输入对应体重数组，输出人塔可包含的最多人数。

#### 数据范围与约定

第一行输入身高数组，第二行输入等长的体重数组。相同下标对应同一个人。人数为 1 至 40，身高和体重都是 1 至 1000000 的整数，允许相同数据。

#### 示例 1

输入

~~~text
65 70 56 75 60 68
100 150 90 190 95 110
~~~

输出

~~~text
6
~~~

从上到下依次安排身高为 56、60、65、68、70、75 的队员，体重依次为 90、95、100、110、150、190。两项都严格递增，可以使用所有六个人。

### 717 二叉树中的列表

**第 717 名 · 2 次**　·　[力扣 1367](https://leetcode.cn/problems/linked-list-in-binary-tree/)　·　[返回索引](#题目索引)

给出非空单链表和二叉树。判断树中是否有一条连续向下的路径，按顺序读出的节点值与链表完全相同。可从树中任意节点出发，每一步只走向一个孩子。

#### 输入与输出

首行链表节点值，次行树的紧凑层序，空位写 null，空树写 []。输出 true 或 false。

#### 数据范围与约定

链表长度 1 至 30，树至多 63 个位置，节点值在 1 至 100 之间，允许重复。

#### 示例 1

输入

~~~text
4 2 8
1 4 4 null 2 2 null 1 null 6 8
~~~

输出

~~~text
true
~~~

从右侧的 4 开始，先向左走到 2，再向右走到 8，正好按序匹配链表的全部节点。

### 718 推箱子

**第 718 名 · 2 次**　·　[力扣 1263](https://leetcode.cn/problems/minimum-moves-to-move-a-box-to-their-target-location/)　·　[返回索引](#题目索引)

在有墙壁的方格地图上，玩家可向上下左右走到空地。若前方是箱子且箱子前面一格可进入，玩家可把箱子向前推一格并占据它原来的位置。求把箱子推到目标格的最少推动次数，无法完成返回 -1。

#### 输入与输出

一行输入地图，地图各行用空格分隔，行内字符连续。输出最少推箱次数或 -1。

#### 数据范围与约定

地图宽高均为 1 至 4。S、B、T 分别表示玩家、箱子、目标，各有一个。# 是墙，点号为空地。普通行走不计次数，不能拉箱子，玩家可经过目标格。

#### 示例 1

输入

~~~text
..T SB. ...
~~~

输出

~~~text
2
~~~

玩家从左侧把中央箱子向右推一次，再绕到箱子下方往上推，就能到达右上角。箱子至少要横竖各走一格，故两次最少。

### 719 二叉树最长连续序列

**第 719 名 · 2 次**　·　[力扣 298](https://leetcode.cn/problems/binary-tree-longest-consecutive-sequence/)　·　[返回索引](#题目索引)

找二叉树中最长连续递增路径的节点数。路径可从任意节点开始，只能沿父到子的方向，每个后继值必须恰好比前一个值大一。

#### 输入与输出

一行输入紧凑层序，空位写 null，空树写 []。输出最大节点数。

#### 数据范围与约定

紧凑层序至多 63 项，值在 −30000 至 30000 之间。空树长度为零，单节点为一。

#### 示例 1

输入

~~~text
1 null 3 2 4 null null null 5
~~~

输出

~~~text
3
~~~

根到 3 的增量为二，需要重新起算。右侧路径 3、4、5 连续增加一，长度为三。

### 720 最低成本联通所有城市

**第 720 名 · 2 次**　·　[力扣 1135](https://leetcode.cn/problems/connecting-cities-with-minimum-cost/)　·　[返回索引](#题目索引)

有 n 座城市，每条备选双向道路给出两座城市的编号及修建费用。可以任选若干条道路，使任意两座城市之间都能通过已修道路互相到达。返回最低总费用，若无法连通则返回 -1。

#### 输入与输出

第一行输入城市数。第二行每条路按两个端点和费用输入，空格分列、分号分行。无道路写 []。输出最低费用或 -1。

#### 数据范围与约定

城市数为 1 至 7，按 1 至 n 编号。备选道路至多 16 条，不能连接同一座城市，费用为 0 至 100000。允许同一对城市有不同报价。只有一座城市时无需费用。

#### 示例 1

输入

~~~text
3
1 2 5;1 3 6;2 3 1
~~~

输出

~~~text
6
~~~

从城市 2 到 3 的道路费用为 1，再用费用为 5 的道路把城市 1 连入即可。其余道路只会增加费用，因此最低总费用是 6。

### 721 亲密字符串

**第 721 名 · 2 次**　·　[力扣 859](https://leetcode.cn/problems/buddy-strings/)　·　[返回索引](#题目索引)

给定两个小写字符串，必须交换第一个字符串中的两个不同下标且恰好交换一次。判断能否得到第二个字符串。

#### 输入与输出

分两行输入原串和目标串，输出 true 或 false。

#### 数据范围与约定

每串包含 1 至 40 个小写字母。两个字符串允许相等，交换下标必须不同。

#### 示例 1

输入

~~~text
ab
ba
~~~

输出

~~~text
true
~~~

交换 ab 的两个不同位置可以得到 ba，因此答案为真。

### 722 打印零与奇偶数

**第 722 名 · 2 次**　·　[力扣 1116](https://leetcode.cn/problems/print-zero-even-odd/)　·　[返回索引](#题目索引)

三个线程分别负责写入零、正奇数和正偶数。请同步它们，按一到 n 的顺序输出每个整数，并在每个整数前恰好写入一个零。返回实际写入的连续字符串，不加分隔符。

#### 输入与输出

输入一行整数 n。输出一行由三个线程共同写成的字符串。

#### 数据范围与约定

整数 n 在 1 至 20 之间。三个线程均实际启动。数字按十进制整体写入，例如十前面只有一个零。主线程等待全部结束后回放实际日志。

#### 示例 1

输入

~~~text
3
~~~

输出

~~~text
010203
~~~

输入 3 时，三次数字写入分别来自奇数、偶数、奇数线程。每次之前零线程先写一个零，拼成 010203。

### 723 字母切换

**第 723 名 · 2 次**　·　[力扣 1087](https://leetcode.cn/problems/brace-expansion/)　·　[返回索引](#题目索引)

表达式中每个普通小写字母原样保留，每对大括号包含一组以逗号分隔的备选小写字母。每组选一个字母，按原顺序拼接，输出所有不同单词并按字典序升序排列。

#### 输入与输出

输入一行由小写字母、花括号和逗号组成的表达式，输出按字典序排列的单词列表。

#### 数据范围与约定

输入 1 至 48 个字符。每组至少有一个互不重复的字母，不包含嵌套括号或空格，组内输入顺序不限。为便于展示，展开结果至多 96 个。

#### 示例 1

输入

~~~text
{a,b}c{d,e}f
~~~

输出

~~~text
[acdf, acef, bcdf, bcef]
~~~

表达式 {a,b}c{d,e}f 有两组选项和两个固定字母。先用 a 得 acdf、acef，再用 b 得 bcdf、bcef，共四个单词。

### 724 文件的最长绝对路径

**第 724 名 · 2 次**　·　[力扣 388](https://leetcode.cn/problems/longest-absolute-file-path/)　·　[返回索引](#题目索引)

文件系统以缩进表示层级，每个条目一行，每层缩进一个制表符。名称含点的是文件，其余为目录。求从顶层到任一文件的最长绝对路径字符数，名称间以一个斜线相连。没有文件时返回零。

#### 输入与输出

一行输入，分号表示换行，每个前导 > 表示一个制表符。输出最长文件路径长度。

#### 数据范围与约定

输入长 1 至 200，名称含英文字母、数字、点、空格、下划线或短横线，不能为空白，子项必须有父目录。

#### 示例 1

输入

~~~text
dir;>subdir1;>subdir2;>>file.ext
~~~

输出

~~~text
20
~~~

最长路径为 dir/subdir2/file.ext，三段名称共十八个字符，加上两个斜线共二十。

### 725 先序遍历构造二叉树

**第 725 名 · 2 次**　·　[力扣 1008](https://leetcode.cn/problems/construct-binary-search-tree-from-preorder-traversal/)　·　[返回索引](#题目索引)

给定一棵二叉搜索树的先序遍历序列，键互不相同。根据根、左子树、右子树的访问顺序还原该树并返回根节点。

#### 输入与输出

一行输入先序序列。输出紧凑层序，空位置用 null，省略末尾空位。

#### 数据范围与约定

序列含 1 至 32 个互异的键，范围 1 至 1000。必须能构成合法搜索树先序。

#### 示例 1

输入

~~~text
8 5 1 7 10 12
~~~

输出

~~~text
[8, 5, 10, 1, 7, null, 12]
~~~

8 是根，5、1、7 属于左子树，10、12 属于右子树。10 没有左孩子。

### 726 最大三角形面积

**第 726 名 · 2 次**　·　[力扣 812](https://leetcode.cn/problems/largest-triangle-area/)　·　[返回索引](#题目索引)

给定平面上一组坐标互不相同的点，从中选出三个作为三角形顶点，求这些三角形中最大的面积。三个点共线时对应面积为零。

#### 输入与输出

输入一行坐标，每点使用两个整数，各点用分号隔开，输出最大三角形面积。

#### 数据范围与约定

输入 3 至 16 个不同的点，每个点用两个整数表示横纵坐标，均在 −50 至 50 之间。返回双精度面积，全部共线时返回零。

#### 示例 1

输入

~~~text
0 0;0 1;1 0;0 2;2 0
~~~

输出

~~~text
2.0
~~~

选取原点、(0,2) 和 (2,0)，得到两条直角边长度都为二的三角形，面积为 2。其余点都在这个三角形内部或边上。

### 727 环路检测

**第 727 名 · 2 次**　·　[力扣 面试题 02.08](https://leetcode.cn/problems/linked-list-cycle-lcci/)　·　[返回索引](#题目索引)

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

### 728 避免洪水泛滥

**第 728 名 · 2 次**　·　[力扣 1488](https://leetcode.cn/problems/avoid-flood-in-the-city/)　·　[返回索引](#题目索引)

所有湖最初都是空的。每天的正整数表示这座湖下雨并被注满，零表示晴天，可以任选一个湖抽干，抽空湖也允许。若满湖再次下雨就会泛滥。返回一种能避免泛滥的日程，无解返回空列表。

#### 输入与输出

输入一行按日期排列的整数，以空格分隔。输出逐日安排或空列表。

#### 数据范围与约定

天数为 1 至 24，湖编号为 1 至 1000000000。下雨日输出 -1，晴天输出抽干的正整数湖号。允许多种有效方案，演示优先处理下一场雨最近的湖，空闲日填 1。

#### 示例 1

输入

~~~text
1 2 0 0 2 1
~~~

输出

~~~text
[-1, -1, 2, 1, -1, -1]
~~~

前两天湖 1 和湖 2 都被注满。湖 2 先再次下雨，所以第三天先抽湖 2，第四天抽湖 1，之后就不会泛滥。

### 729 最短单词距离 II

**第 729 名 · 2 次**　·　[力扣 244](https://leetcode.cn/problems/shortest-word-distance-ii/)　·　[返回索引](#题目索引)

给定按出现顺序排列的单词列表，反复查询两个不同单词的最短距离。距离定义为两个出现位置下标差的绝对值，每组返回最小距离。

#### 输入与输出

首行词典，次行每次查询的第一个词，第三行对应第二个词，空格分隔。按查询顺序输出距离列表。

#### 数据范围与约定

词典和查询各 1 至 16 项，词含 1 至 7 个小写字母，两个查询词不同且均存在。

#### 示例 1

输入

~~~text
study makes perfect coding makes
coding coding
study makes
~~~

输出

~~~text
[3, 1]
~~~

coding 与 study 的下标差为三，coding 与 makes 最近的一次分别位于 3 和 4，相差一。

### 730 设计 Excel 求和公式

**第 730 名 · 2 次**　·　[力扣 631](https://leetcode.cn/problems/design-excel-sum-formula/)　·　[返回索引](#题目索引)

设计一张初始全零的表格。set 用整数覆盖一个单元格及其旧公式，get 读取当前值，sum 设置持续生效的求和公式并立即返回结果。区域包含两个角及其间全部单元格，重复或重叠引用按次数累加。按操作顺序返回所有 get 与 sum 的值。

#### 输入与输出

前三行分别输入高、宽、命令数，随后每行一条，例如 set A1 2、sum B2 A1 A1:B1 或 get B2。输出查询与求和结果列表。入口用 0、1、2 编码三类命令，单元格按行展平为从零起的编号，区域展开为逐项引用。

#### 数据范围与约定

高宽各为 1 至 3，共 1 至 10 条命令。列从 A、行从 1 编号。常量为 -100 至 100。每个公式含 1 至 3 项单元格或左上角到右下角的矩形区域，不允许直接或间接循环引用。

#### 示例 1

输入

~~~text
2
2
4
set A1 2
sum B2 A1 A1:B1
set A1 5
get B2
~~~

输出

~~~text
[4, 10]
~~~

初始给 A1 写入 2，B2 的公式中 A1 被单独引用一次，又出现在 A1:B1 中，所以返回 4。将 A1 改成 5 后再次查询 B2 得到 10。

### 731 矩形面积 II

**第 731 名 · 2 次**　·　[力扣 850](https://leetcode.cn/problems/rectangle-area-ii/)　·　[返回索引](#题目索引)

平面上有若干边平行于坐标轴的矩形，求至少被一个矩形覆盖的总面积。重叠部分只能计算一次，最后返回总面积对 1000000007 取余的结果。

#### 输入与输出

输入一行矩形表，每条按左下角横纵坐标、右上角横纵坐标给出，空格分列、分号分行。输出面积取余结果。

#### 数据范围与约定

输入 1 至 8 个矩形，坐标为 0 至 1000000000 的整数。每个矩形左下角坐标严格小于右上角的相应坐标。矩形可以完全重合或只接触边界。

#### 示例 1

输入

~~~text
0 0 2 2;1 0 3 1;1 0 2 3
~~~

输出

~~~text
6
~~~

第一个矩形覆盖四个单位，第二个贡献右下方一个新单位，第三个再贡献上方一个新单位。重叠处只算一次，总面积为六。

### 732 区间子数组个数

**第 732 名 · 2 次**　·　[力扣 795](https://leetcode.cn/problems/number-of-subarrays-with-bounded-maximum/)　·　[返回索引](#题目索引)

给定非负整数数组以及两个边界 left、right，统计最大元素处于闭区间 [left,right] 的非空连续子数组数量。不同位置的相同子数组分别计数。

#### 输入与输出

第一行输入数组，第二行输入下界 left，第三行输入上界 right，输出最大值在区间内的子数组数。

#### 数据范围与约定

第一行输入 1 至 64 个整数。第二、三行分别为下界与上界。所有数字均在 0 至 1000000000 之间，要求下界不大于上界。

#### 示例 1

输入

~~~text
2 1 4 3
2
3
~~~

输出

~~~text
3
~~~

在 [2,1,4,3] 中要求最大值在二到三之间。只有 [2]、[2,1] 和 [3] 符合条件，共三段。

### 733 有多少小于当前数字的数字

**第 733 名 · 2 次**　·　[力扣 1365](https://leetcode.cn/problems/how-many-numbers-are-smaller-than-the-current-number/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 有多少小于当前数字的数字](https://programmercarl.com/algo/other/1365-how-many-numbers-are-smaller-than-the-current-number.html)

给定一个非负整数数组，对每一项分别计算数组中有多少个元素严格小于它，按输入顺序输出这些数量。数值相等不算更小，不同位置的相同小值要分别计入。

#### 输入与输出

输入一行整数数组，按原下标顺序输出严格小于每个元素的项数。

#### 数据范围与约定

输入 2 至 64 个整数，每项在 0 至 100 之间。输出数组与输入等长，结果的第 i 项对应原数组第 i 个数。

#### 示例 1

输入

~~~text
8 1 2 2 3
~~~

输出

~~~text
[4, 0, 1, 1, 3]
~~~

在 [8,1,2,2,3] 中，八比其他四项都大，一没有更小项。两个二都只比一大，三比一和两个二大。

### 734 统计「优美子数组」

**第 734 名 · 2 次**　·　[力扣 1248](https://leetcode.cn/problems/count-number-of-nice-subarrays/)　·　[返回索引](#题目索引)

若一个非空连续子数组中恰好有 k 个奇数，就称它为优美子数组。给定正整数数组和 k，求所有优美子数组的个数。不同起点或终点的区间分别计算。

#### 输入与输出

第一行输入正整数数组，第二行输入 k，输出恰好有 k 个奇数的非空子数组数。

#### 数据范围与约定

第一行输入 1 至 64 个正整数，每项至多 1000000。第二行输入 1 至数组长度间的整数 k。偶数可以在区间内任意位置出现。

#### 示例 1

输入

~~~text
1 1 2 1 1
3
~~~

输出

~~~text
2
~~~

数组 [1,1,2,1,1] 中恰好含三个奇数的区间有两个，分别是从下标零到三和从一到四。

### 735 飞地的数量

**第 735 名 · 2 次**　·　[力扣 1020](https://leetcode.cn/problems/number-of-enclaves/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 飞地的数量](https://programmercarl.com/algo/other/1020-number-of-enclaves.html)

在零一矩阵中，1 是陆地，0 是水。每步只能在上下左右相邻的陆格之间移动，也可以从边界陆格走出矩阵。统计无法走出矩阵的陆地格子总数。

#### 输入与输出

一行输入零一矩阵，行间分号分隔，行内空格分隔。输出飞地格数。

#### 数据范围与约定

宽和高各为 1 至 6，所有格子只有零或一。对角相邻不能通行，只有一行或一列时所有陆格都在边界。允许在输入上标记。

#### 示例 1

输入

~~~text
0 0 0 0;1 0 1 0;0 1 1 0;0 0 0 0
~~~

输出

~~~text
3
~~~

左边界的陆格可以直接走出，中央三个相连陆格都不能走到任何边界。答案是三个格子，不是一个连通块。

### 736 股票价格跨度

**第 736 名 · 2 次**　·　[力扣 901](https://leetcode.cn/problems/online-stock-span/)　·　[返回索引](#题目索引)

逐日接收股票价格。每次接收后立即计算截至今天、从今天向前连续且价格都不超过今天的最大天数，包括今天自己。依次返回所有跨度。

#### 输入与输出

一行依次输入每天股价，输出按时间顺序的跨度列表。

#### 数据范围与约定

演示 1 至 40 天，价格为 1 至 100000 的整数，相同价格可以计入连续区间。

#### 示例 1

输入

~~~text
100 80 60 70 60 75 85
~~~

输出

~~~text
[1, 1, 1, 2, 1, 4, 6]
~~~

最后一天价格 85，往前 75、60、70、60、80 都可纳入，再向前是 100，因此跨度为六。

### 737 N叉树的前序遍历

**第 737 名 · 2 次**　·　[力扣 589](https://leetcode.cn/problems/n-ary-tree-preorder-traversal/)　·　[返回索引](#题目索引)

给出一棵有序 N 叉树，请返回所有节点值的先序遍历序列。先访问当前节点，再从左至右完整遍历它的各棵孩子子树。

#### 输入与输出

一行输入层序，根之后按父节点顺序给出每组孩子，组首写 null，末尾空组可省略。输出先序列表。

#### 数据范围与约定

层序最多 48 项。连续两个 null 表示前一组没有孩子，空树写 []，允许相同节点值。

#### 示例 1

输入

~~~text
1 null 3 2 4 null 5 6
~~~

输出

~~~text
[1, 3, 5, 6, 2, 4]
~~~

先访问根 1，再访问第一个孩子 3 及其子树 5、6，最后访问其余两个孩子 2、4。

### 738 二叉搜索子树的最大键值和

**第 738 名 · 2 次**　·　[力扣 1373](https://leetcode.cn/problems/maximum-sum-bst-in-binary-tree/)　·　[返回索引](#题目索引)

给定二叉树，选取某个节点及其全部后代，要求这棵子树是严格二叉搜索树。求可选子树键值总和的最大值，也允许空树，空树和为零。

#### 输入与输出

一行输入紧凑层序，空位写 null，空树写 []。输出最大和。

#### 数据范围与约定

层序至多 63 项，节点值在 −40000 至 40000 之间。搜索树中键严格递增，不能相等。

#### 示例 1

输入

~~~text
1 4 3 2 4 2 5 null null null null null null 4 6
~~~

输出

~~~text
20
~~~

根的左侧含重复键，整树不合要求。根为 3 的右子树可取 2、3、4、5、6，和为二十。

### 739 部门工资最高的员工

**第 739 名 · 2 次**　·　[力扣 184](https://leetcode.cn/problems/department-highest-salary/)　·　[返回索引](#题目索引)

给出部门表和员工表，每位员工属于一个已登记部门。列出每个部门中工资最高的所有员工，工资相同且并列最高的记录全部保留。没有员工的部门不产生结果。

#### 输入与输出

五行分别输入部门编号、部门名、员工姓名、工资、员工所属部门编号。每行用空格分隔，空列表写 []。输出列表，每项依次为部门名、姓名、工资，用空格分隔。

#### 数据范围与约定

部门数为 1 至 8，编号为 1 至 100 的互异整数。员工数为 0 至 20，按录入顺序隐含员工编号，工资为非负三十二位有符号整数。部门名和姓名各为 1 至 16 个英文字母。结果按部门编号、同部门员工的录入顺序排列。

#### 示例 1

输入

~~~text
2 1
Sales IT
Joe Jim Henry Sam Max
70000 90000 80000 60000 90000
1 1 2 2 1
~~~

输出

~~~text
[IT Jim 90000, IT Max 90000, Sales Henry 80000]
~~~

IT 部门的 Jim 和 Max 都拿 90000，并列第一，因此两人都要输出。Sales 部门只有 Henry 的 80000 最高，低薪员工被排除。

### 740 构造 K 个回文字符串

**第 740 名 · 2 次**　·　[力扣 1400](https://leetcode.cn/problems/construct-k-palindrome-strings/)　·　[返回索引](#题目索引)

给定小写英文字符串和正整数 k，可以重新排列所有字符，并要求每个字符恰好使用一次。判断能否将它们组成恰好 k 个非空回文字符串，允许不同回文的长度不同。

#### 输入与输出

第一行输入小写字母串，第二行输入正整数 k，能恰好组成 k 个非空回文时输出 true，否则输出 false。

#### 数据范围与约定

第一行输入 1 至 64 个小写英文字母，第二行输入 1 至 80 的 k。单字符也算回文。可以改变字符相对顺序，但不能添加或丢弃字符。

#### 示例 1

输入

~~~text
annabelle
2
~~~

输出

~~~text
true
~~~

annabelle 可以拆成 anna 和 elble。前者从两端向内都是 a、n，后者以 b 为中心，两边分别是 e、l，因此能组成两个回文。

### 741 哲学家进餐

**第 741 名 · 2 次**　·　[力扣 1226](https://leetcode.cn/problems/the-dining-philosophers/)　·　[返回索引](#题目索引)

五位哲学家围坐，每两位邻居之间只有一把叉子。每人需要同时持有左右两把叉子才能进餐。请让五个真实线程各完成 n 次进餐，不可共用同一把叉子或发生死锁，返回各线程记录的取叉、进餐和放叉动作。

#### 输入与输出

输入一行 n，输出三元组列表。第一项为人编号，第二项 1 表左叉、2 表右叉、0 表不用标明叉子，第三项 1 表拿、2 表放、3 表吃。

#### 数据范围与约定

每人进餐 1 至 4 次。人编号 0 至 4，右叉编号等于本人，左叉是下一编号并在五处回绕。线程实际交错次序不固定，展示按人编号分组，各组保留真实的本地动作顺序。

#### 示例 1

输入

~~~text
1
~~~

输出

~~~text
[[0, 1, 1], [0, 2, 1], [0, 0, 3], [0, 1, 2], [0, 2, 2], [1, 1, 1], [1, 2, 1], [1, 0, 3], [1, 1, 2], [1, 2, 2], [2, 1, 1], [2, 2, 1], [2, 0, 3], [2, 1, 2], [2, 2, 2], [3, 1, 1], [3, 2, 1], [3, 0, 3], [3, 1, 2], [3, 2, 2], [4, 1, 1], [4, 2, 1], [4, 0, 3], [4, 1, 2], [4, 2, 2]]
~~~

当 n 为 1，五人各记录一次拿左叉、拿右叉、进餐、放左叉、放右叉。共二十五条动作，记录拿叉前已独占两把叉子的使用权。

### 742 数组中两元素的最大乘积

**第 742 名 · 2 次**　·　[力扣 1464](https://leetcode.cn/problems/maximum-product-of-two-elements-in-an-array/)　·　[返回索引](#题目索引)

给出一组正整数，选取两个不同位置，把对应数值各减一后相乘，求所有可选位置对中能够得到的最大乘积。

#### 输入与输出

一行输入整数数组，输出最大乘积。

#### 数据范围与约定

元素数量为 2 至 40，每项为 1 至 1000，允许多个位置出现相同数值。

#### 示例 1

输入

~~~text
3 4 5 2
~~~

输出

~~~text
12
~~~

两个最大元素为 5 和 4，分别减一后得到 4 和 3，相乘结果为十二。

### 743 比特位计数

**第 743 名 · 2 次**　·　[力扣 338](https://leetcode.cn/problems/counting-bits/)　·　[返回索引](#题目索引)

给出非负整数 n，依次计算从零到 n 的每个整数的二进制表示中数字一出现了几次。返回长度为 n+1 的数组，结果下标就是对应的原整数。

#### 输入与输出

输入一行非负整数 n，输出按数值递增排列的各整数置位数量数组。

#### 数据范围与约定

输入 0 至 96 的整数 n，两个端点零与 n 都要计算。零的二进制中没有一，因此第零项固定为零。

#### 示例 1

输入

~~~text
5
~~~

输出

~~~text
[0, 1, 1, 2, 1, 2]
~~~

零到五的二进制依次是 0、1、10、11、100、101，对应的一的个数为 0、1、1、2、1、2。

### 744 最短超串

**第 744 名 · 2 次**　·　[力扣 面试题 17.18](https://leetcode.cn/problems/shortest-supersequence-lcci/)　·　[返回索引](#题目索引)

给出整数数组 big 与元素互不重复的数组 small。寻找 big 中包含 small 所有元素的最短连续区间，返回从零开始、包含两端的下标对。同长时返回起点最小的一组，不存在则返回空数组。

#### 输入与输出

第一行输入大数组 big，第二行输入目标数组 small，输出最短闭区间的左右下标，若无解输出 []。

#### 数据范围与约定

第一行输入 1 至 60 个有符号 32 位整数，第二行输入 1 至 12 个互异的有符号 32 位目标值。目标出现次序不限，区间内允许重复或出现非目标元素。

#### 示例 1

输入

~~~text
7 5 9 0 2 1 3 5 7 9 1 1 5 8 8 9 7
1 5 9
~~~

输出

~~~text
[7, 10]
~~~

第七到第十个下标对应 [5,7,9,1]，包含目标一、五、九。不存在包含这三项的更短连续区间，故返回 [7,10]。

### 745 困于环中的机器人

**第 745 名 · 2 次**　·　[力扣 1041](https://leetcode.cn/problems/robot-bounded-in-circle/)　·　[返回索引](#题目索引)

机器人从原点面向北方出发，G 表示前进一格，L 和 R 分别表示左转、右转九十度。它无限重复同一串指令。判断是否存在一个固定大小的圆，能包含它经过的所有位置。

#### 输入与输出

输入一行指令串，输出 true 或 false。

#### 数据范围与约定

指令串长度为 1 至 40，只包含大写字母 G、L、R。北方为纵坐标正方向，转向不改变位置。可以停在原点或重复访问同一格。

#### 示例 1

输入

~~~text
GGLLGG
~~~

输出

~~~text
true
~~~

先直行两格，再左转两次，最后向南走两格回到原点。之后即使方向改变，每轮仍回到出发点，所有轨迹都在有限范围内。

### 746 IP 到 CIDR

**第 746 名 · 2 次**　·　[力扣 751](https://leetcode.cn/problems/ip-to-cidr/)　·　[返回索引](#题目索引)

从给定 IPv4 地址开始，覆盖连续 n 个地址。每条 CIDR 记录由起始地址和前缀长度组成，表示具有该位前缀的全部地址。要求恰好覆盖给定范围，不含其他地址，并按起始地址递增返回最少条记录。

#### 输入与输出

第一行输入点分十进制 IPv4 地址，第二行输入连续地址数。输出由地址和斜杠前缀长度组成的列表。

#### 数据范围与约定

IPv4 由四个 0 至 255 的十进制整数用点分隔，多位数不能有前导零。n 为 1 至 1000，不能超过地址空间上界。前缀长度为 32 的块只覆盖一个地址。

#### 示例 1

输入

~~~text
255.0.0.7
10
~~~

输出

~~~text
[255.0.0.7/32, 255.0.0.8/29, 255.0.0.16/32]
~~~

从 255.0.0.7 开始的十个地址可分为末段 7、8 至 15、16。它们分别是一个、八个和一个地址的对齐块。

### 747 汉明距离

**第 747 名 · 2 次**　·　[力扣 461](https://leetcode.cn/problems/hamming-distance/)　·　[返回索引](#题目索引)

给定两个非负整数，求它们的汉明距离，也就是两个数的二进制表示中，在相同位置取值不同的位数。较短的表示在左侧补零后再对齐。

#### 输入与输出

分两行输入非负整数 x 和 y，输出二进制不同位置的数量。

#### 数据范围与约定

两行各输入一个 0 至 2147483647 的整数。只比较相同权位上的两个数字，完全相同的两个整数距离为零。

#### 示例 1

输入

~~~text
1
4
~~~

输出

~~~text
2
~~~

一写作 001，四写作 100。最低位和第三位不同，中间一位都是零，所以距离为二。

### 748 搜寻名人

**第 748 名 · 2 次**　·　[力扣 277](https://leetcode.cn/problems/find-the-celebrity/)　·　[返回索引](#题目索引)

聚会中有 n 个人，编号为零至 n 减一。若某个人被其他所有人认识，自己却不认识其他任何人，他就是名人。给出认识关系，找出名人编号，不存在时返回 -1。

#### 输入与输出

输入一行零一方阵，行内用空格，行间用分号。输出名人编号或 -1。

#### 数据范围与约定

人数为 1 至 8，输入零一方阵。第 i 行第 j 列为 1 表示 i 认识 j。对角线不影响结果。关系表模拟认识查询，算法只读取需要的关系。

#### 示例 1

输入

~~~text
1 1 0;0 1 0;1 1 1
~~~

输出

~~~text
1
~~~

零号和二号都认识一号，而一号只认识自己。忽略对角线后，一号满足全部条件，所以返回 1。

### 749 第二高的薪水

**第 749 名 · 2 次**　·　[力扣 176](https://leetcode.cn/problems/second-highest-salary/)　·　[返回索引](#题目索引)

给出员工表中每位员工的整数工资，求所有不同工资中第二高的数值。最高工资出现多次仍只算一种，若不足两种不同的工资则返回 null。

#### 输入与输出

一行输入空格分隔的工资，空表写 []。输出一个十进制整数，若没有第二高则输出 null。

#### 数据范围与约定

输入 0 至 32 条有符号三十二位整数工资，按员工编号顺序列出，可以重复。空表、单条记录及所有记录相同都返回小写 null。

#### 示例 1

输入

~~~text
100 200 300
~~~

输出

~~~text
200
~~~

三条记录分别为 100、200、300，最高工资是 300。去掉这一个不同值后最大的是 200，所以返回 200。

### 750 分糖果

**第 750 名 · 2 次**　·　[力扣 575](https://leetcode.cn/problems/distribute-candies/)　·　[返回索引](#题目索引)

有偶数颗糖，每个整数表示一颗糖的种类。必须恰好吃掉总数的一半，问能吃到的不同种类最多有多少种。

#### 输入与输出

一行输入各颗糖的种类编号，输出最大种类数。

#### 数据范围与约定

数量为 2 至 40 的偶数，种类编号在 −100000 至 100000 之间，可以为负数。

#### 示例 1

输入

~~~text
1 1 2 2 3 3
~~~

输出

~~~text
3
~~~

共有六颗糖，可以吃三颗。分别取一颗 1、2 和 3 类的糖，恰好达到三种。

### 751 使数组唯一的最小增量

**第 751 名 · 2 次**　·　[力扣 945](https://leetcode.cn/problems/minimum-increment-to-make-array-unique/)　·　[返回索引](#题目索引)

给定一个整数数组，每次操作可以任选一个下标，将这个位置上的整数增加一。求让数组中所有数两两不同所需要的最少操作次数。不能减小任何元素。

#### 输入与输出

输入一行非负整数数组，输出令所有数字互异的最少加一操作数。

#### 数据范围与约定

输入 1 至 48 个整数，每项在 0 至 100 之间。调整后的数允许大于一百。相同初始值的不同位置各自独立计费，只需输出总操作数。

#### 示例 1

输入

~~~text
3 2 1 2 1 7
~~~

输出

~~~text
6
~~~

将 [3,2,1,2,1,7] 排序为 [1,1,2,2,3,7]，依次安排到 1、2、3、4、5、7，总增量为 0+1+1+2+2+0=6。

### 752 连续出现的数字

**第 752 名 · 2 次**　·　[力扣 180](https://leetcode.cn/problems/consecutive-numbers/)　·　[返回索引](#题目索引)

日志记录按编号从小到大排列。请找出至少连续出现三次的数字。一个数字即使在多个连续段中满足条件也只返回一次，最终按数值升序输出。

#### 输入与输出

一行输入空格分隔的日志数字，空表写 []。输出去重后的升序数字列表。

#### 数据范围与约定

日志有 0 至 40 项，元素为三十二位有符号整数。记录按从一开始的连续编号输入，不需要另外写出编号。空表或不足三项时返回空列表。

#### 示例 1

输入

~~~text
1 1 1 2 1 2 2
~~~

输出

~~~text
[1]
~~~

数字 1 在开头连续三次，应当返回。数字 2 虽然累计出现三次，但中间被 1 隔开，最长连续只有两次。

### 753 黄金矿工

**第 753 名 · 2 次**　·　[力扣 1219](https://leetcode.cn/problems/path-with-maximum-gold/)　·　[返回索引](#题目索引)

矩形网格的每个正数代表一格金矿，零表示不可进入的空格。可以从任一金矿开始，向上下左右相邻金矿移动，每个格子最多经过一次，随时可以停止。求一条路线能收集到的最多黄金。

#### 输入与输出

一行输入网格，行内空格分列，行间分号分隔。输出最大黄金总量。

#### 数据范围与约定

宽高各为 1 至 5，每格含 0 至 100 单位黄金，正数格至多七个。对角相邻不能通行，不能跨过空格，全部是零时结果为零。

#### 示例 1

输入

~~~text
0 6 0;5 8 7;0 9 0
~~~

输出

~~~text
24
~~~

从值为 9 的格子走向中央 8，再走到右方的 7，能得到 24。若要继续拿 6 就必须再次经过中央，违反限制。

### 754 两个字符串的最小ASCII删除和

**第 754 名 · 2 次**　·　[力扣 712](https://leetcode.cn/problems/minimum-ascii-delete-sum-for-two-strings/)　·　[返回索引](#题目索引)

给定两个英文小写字符串，每次可以删除任意一个字符，代价为该字符的 ASCII 数值。求将两个字符串变成相同内容所需的最小删除代价总和。

#### 输入与输出

分两行输入两个小写字符串，输出使它们相同的最小 ASCII 删除代价总和。

#### 数据范围与约定

分两行输入长度各为 1 至 24 的小写英文字符串。删除不改变剩余字符的顺序，字母 a 到 z 的代价依次为 97 到 122，最终可以都为空。

#### 示例 1

输入

~~~text
sea
eat
~~~

输出

~~~text
231
~~~

在 sea 中删除 s，在 eat 中删除 t，余下的都是 ea。两个字符的 ASCII 值分别为 115 与 116，共支付 231。

### 755 扁平化多级双向链表

**第 755 名 · 2 次**　·　[力扣 430](https://leetcode.cn/problems/flatten-a-multilevel-doubly-linked-list/)　·　[返回索引](#题目索引)

多级双向链表的每个节点可以指向一条子链。请把子链连同它的后代依次放在该节点与原后继之间，返回扁平化的原节点链。要求双向链接一致且所有 child 置空。

#### 输入与输出

一行分号分隔若干项，每项为节点值和父节点下标。下标从零起，顶层父下标写 −1，同父节点按输入顺序相连。输出扁平化后的值列表。

#### 数据范围与约定

最多 30 项，父下标必须小于当前下标。值为有符号 32 位整数，空链写 []。

#### 示例 1

输入

~~~text
1 -1;2 -1;3 -1;4 1;5 1;6 3
~~~

输出

~~~text
[1, 2, 4, 6, 5, 3]
~~~

2 的子链是 4、5，4 的子链是 6。依次展开后，6 紧跟 4，顶层的 3 位于最后。

### 756 统计参与通信的服务器

**第 756 名 · 2 次**　·　[力扣 1267](https://leetcode.cn/problems/count-servers-that-communicate/)　·　[返回索引](#题目索引)

矩形机房平面图中，1 代表服务器，0 代表空位。同一行或同一列的服务器可以互相通信，中间隔着空位也不影响。求至少能与另一台服务器通信的服务器总数。

#### 输入与输出

输入一行零一矩阵，用空格分列、分号分行。输出服务器总数。

#### 数据范围与约定

矩阵宽高均为 1 至 7，元素为零或一。孤立服务器不能与自己通信，同时有同行和同列伙伴的服务器也只计一次。

#### 示例 1

输入

~~~text
1 0;1 1
~~~

输出

~~~text
3
~~~

左上方的服务器能和左下方通信，左下方还可以和右下方通信。因此这三台服务器都要计入。

### 757 分享巧克力

**第 757 名 · 2 次**　·　[力扣 1231](https://leetcode.cn/problems/divide-chocolate/)　·　[返回索引](#题目索引)

一排巧克力块的甜度都是正整数，要切 k 刀分给 k 位朋友和自己，每人分到一个非空连续段，每块恰好分配一次。自己得到甜度总和最小的那段，求可以保证的最大总甜度。

#### 输入与输出

第一行输入各块甜度，第二行输入朋友人数 k，输出自己可获得的最大保底甜度。

#### 数据范围与约定

第一行输入 1 至 16 块巧克力，甜度各为 1 至 100000。第二行输入 0 至块数减一的 k。每刀只能切在相邻巧克力块之间。

#### 示例 1

输入

~~~text
1 2 3 4 5 6 7 8 9
5
~~~

输出

~~~text
6
~~~

把前九个正整数分成 [1,2,3]、[4,5]、[6]、[7]、[8]、[9] 六段，最少的一段有六点。若每段至少七点，按最早达标方法也只能切出五段。

### 758 外观数列

**第 758 名 · 2 次**　·　[力扣 38](https://leetcode.cn/problems/count-and-say/)　·　[返回索引](#题目索引)

外观数列首项为字符串 1。后一项从左到右描述前一项的每一段连续相同数字，每段先写出现次数再写该数字。求第 n 项。

#### 输入与输出

输入一个整数 n，输出该项的数字字符串。

#### 数据范围与约定

演示 n 从 1 至 12，第一项无需变换。不相邻的相同数字必须分段描述。

#### 示例 1

输入

~~~text
4
~~~

输出

~~~text
1211
~~~

第一项为 1，之后依次为 11、21、1211。第四项描述一个 2 和一个 1。

### 759 判定字符是否唯一

**第 759 名 · 2 次**　·　[力扣 面试题 01.01](https://leetcode.cn/problems/is-unique-lcci/)　·　[返回索引](#题目索引)

给定只含小写英文字母的字符串，判断其中所有字符是否各不相同。只要某个字母出现两次或更多次就返回假。

#### 输入与输出

输入一行字符串，空串写 ""，输出 true 或 false。

#### 数据范围与约定

演示长度 0 至 100，仅小写英文字母。空串和单字符均无重复。

#### 示例 1

输入

~~~text
leetcode
~~~

输出

~~~text
false
~~~

leetcode 中 e 在下标一和二已经重复，因此无法满足所有字符都不同。

### 760 翻转字符串里的单词 II

**第 760 名 · 2 次**　·　[力扣 186](https://leetcode.cn/problems/reverse-words-in-a-string-ii/)　·　[返回索引](#题目索引)

输入由若干单词组成的字符数组，相邻单词只用一个空格分隔。请原地颠倒各个单词的次序，同时保持每个单词内部字符顺序不变。

#### 输入与输出

一行输入原句，程序按字符数组处理，输出修改后拼成的句子。

#### 数据范围与约定

原句长 1 至 80，每个单词只含英文字母或数字。单词之间一个半角空格，首尾不能有空格。

#### 示例 1

输入

~~~text
the sky is blue
~~~

输出

~~~text
blue is sky the
~~~

原句有四个单词，最后的 blue 移到最前面，各单词内部字母顺序保持不变。

### 761 受标签影响的最大值

**第 761 名 · 2 次**　·　[力扣 1090](https://leetcode.cn/problems/largest-values-from-labels/)　·　[返回索引](#题目索引)

每件物品有一个非负价值和一个标签。可以选至多 numWanted 件物品，每种标签至多选 useLimit 件，求符合两种限制的最大总价值。每个下标最多使用一次。

#### 输入与输出

前两行分别输入价值和标签，第三行输入总名额，第四行输入每个标签的名额，输出最大总价值。

#### 数据范围与约定

前两行分别为等长的价值与标签数组，共 1 至 10 件，价值及标签均为 0 至 20000 的整数。后两行分别输入总名额与标签名额，均为 1 至物品数之间的正整数。

#### 示例 1

输入

~~~text
5 4 3 2 1
1 1 2 2 3
3
1
~~~

输出

~~~text
9
~~~

价值五和四属于同一标签，只能取五。另一个标签取价值三，末一类取价值一。共选三件，价值 5+3+1=9。

### 762 煎饼排序

**第 762 名 · 2 次**　·　[力扣 969](https://leetcode.cn/problems/pancake-sorting/)　·　[返回索引](#题目索引)

给定从 1 至 n 的一个排列。每次可以把前 k 个元素的顺序完全颠倒。返回一组使整个排列升序的翻转长度列表，最多执行十倍 n 次，允许多种正确方案。

#### 输入与输出

输入一行空格分隔的排列，输出按执行次序记录的翻转长度列表。无需翻转时输出空列表。

#### 数据范围与约定

长度 n 为 1 至 16。每个整数从 1 至 n 恰好出现一次。每个翻转长度至少为 1，至多为 n。课件从大到小固定元素，略过已经归位的元素和长度为一的操作。

#### 示例 1

输入

~~~text
3 2 4 1
~~~

输出

~~~text
[3, 4, 2, 3, 2]
~~~

依次翻前 3 项、前 4 项使数字 4 到末尾，再翻前 2 项、前 3 项使 3 归位，最后翻前 2 项完成排序。

### 763 粉刷房子 II

**第 763 名 · 2 次**　·　[力扣 265](https://leetcode.cn/problems/paint-house-ii/)　·　[返回索引](#题目索引)

一排房屋需要分别刷上恰好一种颜色。给定每栋房子使用每种颜色的费用，要求相邻两栋的颜色不同，求全部刷完的最低总费用。非相邻房屋可以使用相同颜色。

#### 输入与输出

输入一行费用矩阵，房屋之间用分号分隔，每行各列对应颜色。输出最低总费用。

#### 数据范围与约定

输入 1 至 16 行，每行对应一栋房。颜色数为 2 至 12，只有一栋房时也允许仅一种颜色。每项费用在 1 至 1000 之间，各行长度必须相同。

#### 示例 1

输入

~~~text
1 5 3;2 9 4
~~~

输出

~~~text
5
~~~

第一栋刷第三种颜色花三，第二栋刷第一种颜色花二，共五。第一栋若刷第一种颜色，第二栋最少需四，也得到五。

### 764 最少移动次数使数组元素相等 II

**第 764 名 · 2 次**　·　[力扣 462](https://leetcode.cn/problems/minimum-moves-to-equal-array-elements-ii/)　·　[返回索引](#题目索引)

给定一个整数数组，每次可以选一个元素加一或减一。求让所有项变得相等所需的最少操作次数，可以自由选择最终共同的整数值。

#### 输入与输出

输入一行整数数组，输出使所有项相等的最少加减一步操作总数。

#### 数据范围与约定

输入 1 至 48 个有符号 32 位整数。只输出最少操作次数，不要求给出共同值。差值与总步数按有符号 64 位整数计算。

#### 示例 1

输入

~~~text
1 10 2 9
~~~

输出

~~~text
16
~~~

将 [1,10,2,9] 中各项移到 2，需要 1、8、0、7 步，共十六步。移到 2 与 9 之间的任一整数也可得到相同总步数。

### 765 删列造序 III

**第 765 名 · 2 次**　·　[力扣 960](https://leetcode.cn/problems/delete-columns-to-make-sorted-iii/)　·　[返回索引](#题目索引)

给定若干长度相同的小写字符串。可以选择一些列下标，并在每行同时删除这些列。要求删除后每一行从左到右都按字母非递减排列，求最少需要删除多少列。

#### 输入与输出

一行输入空格分隔的等长小写字符串，输出使每一行都非递减的最少删列数。

#### 数据范围与约定

输入 1 至 8 行字符串，每行长度相同且为 1 至 9。保留列的原顺序不变，允许相同字母相邻。不同字符串之间不需要按字典序排列。

#### 示例 1

输入

~~~text
babca bbazb
~~~

输出

~~~text
3
~~~

在 babca 和 bbazb 中保留下标 0 与 3 两列，得到 bc 与 bz，两行均不下降。无法同时保留三列，所以至少需要删除三列。

### 766 括号的最大嵌套深度

**第 766 名 · 2 次**　·　[力扣 1614](https://leetcode.cn/problems/maximum-nesting-depth-of-the-parentheses/)　·　[返回索引](#题目索引)

给定仅包含数字、四则运算符和圆括号的字符串，保证括号正确配对。忽略非括号字符，返回圆括号的最大嵌套深度。

#### 输入与输出

一行输入表达式文本，输出最大嵌套层数。

#### 数据范围与约定

长度 1 至 100，括号需匹配。没有括号时返回零，不必计算表达式。

#### 示例 1

输入

~~~text
(1+(2*3)+((4)/5))+1
~~~

输出

~~~text
3
~~~

数字 4 同时被三层括号包围，其他位置都没有更深的嵌套，因此返回三。

### 767 餐盘栈

**第 767 名 · 2 次**　·　[力扣 1172](https://leetcode.cn/problems/dinner-plate-stacks/)　·　[返回索引](#题目索引)

从零开始有无限多个相同容量的栈。压入时选择最左边未满的栈，普通弹出选择最右边非空的栈，也可以指定栈号弹出。无法弹出时返回 −1，按顺序收集所有弹出结果。

#### 输入与输出

首行容量，次行用分号分隔指令。1 x 压入，0 0 普通弹出，2 i 从第 i 栈弹出。无指令写 []。

#### 数据范围与约定

容量 1 至 30，最多 60 次操作。x 为 1 至 20000，栈号从 0 至 100000。

#### 示例 1

输入

~~~text
2
1 1;1 2;1 3;2 0;1 4;0 0;0 0
~~~

输出

~~~text
[2, 3, 4]
~~~

先弹出零号栈顶的 2，于是 4 能填回零号栈。普通弹出仍优先取一号栈的 3，再取 4。

### 768 设计链表

**第 768 名 · 2 次**　·　[力扣 707](https://leetcode.cn/problems/design-linked-list/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 设计链表](https://programmercarl.com/algo/linked-list/0707-design-linked-list.html)

从空链表开始执行查询、头插、尾插、指定下标插入和删除。下标从零起，插入在原位置之前，下标等于长度可尾插。越界修改忽略，越界查询返回 −1。输出所有查询结果。

#### 输入与输出

一行分号分隔指令。0 i 0 查询，1 0 x 头插，2 0 x 尾插，3 i x 在 i 处插入，4 i 0 删除。无指令写 []。

#### 数据范围与约定

最多 60 条操作。下标 i 与数值 x 在 0 至 1000，操作的其余占位参数必须为零。

#### 示例 1

输入

~~~text
1 0 1;2 0 3;3 1 2;0 1 0;4 1 0;0 1 0
~~~

输出

~~~text
[2, 3]
~~~

头插 1、尾插 3 后，在下标 1 插入 2，查询得到 2。删除它后下标 1 恢复为 3。

### 769 贪吃蛇

**第 769 名 · 2 次**　·　[力扣 353](https://leetcode.cn/problems/design-snake-game/)　·　[返回索引](#题目索引)

蛇从左上角开始，初始长度一。每步向指定方向移动一格，吃到当前食物时增长一格并得一分，随后才出现下一份食物。撞墙或撞到自身则游戏结束。返回各次移动后的累计分数，结束当步及之后均返回 -1。

#### 输入与输出

四行依次输入宽、高、食物坐标表、方向串。食物用空格分隔行列，分号分隔多项，无食物写 []。输出逐步得分列表。

#### 数据范围与约定

宽高各为 1 至 8。食物最多 12 个，按行列从零计，首次食物不能位于原点，新出现食物不得落在当前蛇身。方向串含 1 至 24 个 U、D、L、R。没有进食时可以走入本步腾出的尾格。

#### 示例 1

输入

~~~text
3
2
1 1;0 2
RDRULU
~~~

输出

~~~text
[0, 1, 1, 2, 2, -1]
~~~

先向右再向下吃到第一份食物，随后向右再向上吃到第二份，向左移动后再次向上撞墙，因此最后一步为 -1。

### 770 表现良好的最长时间段

**第 770 名 · 2 次**　·　[力扣 1124](https://leetcode.cn/problems/longest-well-performing-interval/)　·　[返回索引](#题目索引)

给出按日期排列的每天工作小时数。工作时间严格超过八小时算劳累日，否则为普通日。连续时段中若劳累日数严格多于普通日数，就称为表现良好。求最长这类时段的天数。

#### 输入与输出

一行输入空格分隔的各天工作小时数，输出最大连续长度。

#### 数据范围与约定

输入 1 至 36 天，每天工作时间为 0 至 24 的整数。恰好八小时属于普通日，数量打平不算良好。不存在良好时段时返回零。

#### 示例 1

输入

~~~text
9 9 6 0 6 6 9
~~~

输出

~~~text
3
~~~

前三天的 9、9、6 中有两天劳累、一天普通，符合要求。继续延长后劳累日不再占多数，其他起点也不能得到更长时段。

### 771 跳跃游戏 IV

**第 771 名 · 2 次**　·　[力扣 1345](https://leetcode.cn/problems/jump-game-iv/)　·　[返回索引](#题目索引)

站在数组下标零处，每次可以跳到相邻的合法下标，也可以跳到任意另一个与当前元素值相同的下标。每次跳跃都计一步，求到达最后一个下标的最少步数。

#### 输入与输出

一行输入空格分隔的整数数组。输出最少跳跃步数。

#### 数据范围与约定

数组长度为 1 至 24，元素是三十二位有符号整数。可以向左或向右跳，不能跳出数组。长度为一时起点即终点，答案为零。

#### 示例 1

输入

~~~text
100 -23 -23 404 100 23 23 23 3 404
~~~

输出

~~~text
3
~~~

从下标 0 跳到同为 100 的下标 4，再向前到下标 3，最后跳到同为 404 的末项，总共三步。

### 772 灯泡开关 III

**第 772 名 · 2 次**　·　[力扣 1375](https://leetcode.cn/problems/number-of-times-binary-string-is-prefix-aligned/)　·　[返回索引](#题目索引)

灯泡按 1 至 n 编号，初始全部关闭。依次按给定排列开启一盏灯。每次操作后若亮着的灯恰好占据从一开始的连续前缀，就记录一次。求这样的时刻总数。

#### 输入与输出

一行输入以空格分隔的亮灯顺序。输出符合要求的时刻数。

#### 数据范围与约定

输入长度为 1 至 32，编号 1 至 n 各出现一次。只在操作之后统计，不计初始空前缀。全部打开时必定满足条件。

#### 示例 1

输入

~~~text
2 1 3 5 4
~~~

输出

~~~text
3
~~~

第二次操作后灯 1 和 2 都亮着，第三次又接上灯 3。第四次先开了灯 5 留下缺口，到最后一次才补齐，一共三次。

### 773 树节点的第 K 个祖先

**第 773 名 · 2 次**　·　[力扣 1483](https://leetcode.cn/problems/kth-ancestor-of-a-tree-node/)　·　[返回索引](#题目索引)

用父节点数组表示以零号为根的树。对每组节点 u 和正整数 k，求从 u 沿父指针向上走 k 条边后到达的节点。超过根时返回 −1，按原顺序回答各组。

#### 输入与输出

首行父节点数组，根的父编号为 −1。次行以分号分隔查询，每组输入节点和步数。输出祖先编号列表。

#### 数据范围与约定

节点数 n 为 1 至 40，编号从 0 至 n−1。父指针必须构成一棵树。查询 1 至 20 组，k 在 1 至 n。

#### 示例 1

输入

~~~text
-1 0 0 1 1 2 2
3 1;5 2;6 3
~~~

输出

~~~text
[1, 0, -1]
~~~

节点 3 上移一步到 1，节点 5 上移两步到 0，而节点 6 上移三步越过根，结果为 −1。

### 774 到达终点数字

**第 774 名 · 2 次**　·　[力扣 754](https://leetcode.cn/problems/reach-a-number/)　·　[返回索引](#题目索引)

从数轴原点出发，第 i 步必须恰好向左或向右走 i 个单位，步长从一开始依次增加。给定非零整数目标位置，求恰好到达它的最少步数。

#### 输入与输出

输入一行非零整数 target，输出从原点按步长规则到达它的最少步数。

#### 数据范围与约定

输入 −1000000000 至 1000000000 之间的非零整数。可以在不同步骤独立选择方向，中途可以越过目标，正负方向对称。

#### 示例 1

输入

~~~text
2
~~~

输出

~~~text
3
~~~

目标为二时，前两步的总长度为三，差一无法通过改变方向消除。前三步依次向右、向左、向右，最终到达 1−2+3=2。

### 775 强密码检验器

**第 775 名 · 2 次**　·　[力扣 420](https://leetcode.cn/problems/strong-password-checker/)　·　[返回索引](#题目索引)

给定字符串，要求调整到长度为 6 至 20，且至少含一个小写字母、一个大写字母和一个数字，并且不能有三个相同字符连续出现。每次可以插入、删除或替换一个字符，求最少操作次数。

#### 输入与输出

输入一行长度 1 至 50 的字符串，输出同时满足长度、三种字符类别与无三连要求的最少编辑次数。

#### 数据范围与约定

输入一行长度 1 至 50 的字符串，允许英文字母、数字、英文句点和感叹号。大小写不同视作不同字符，标点也受相同字符不能三连的限制。

#### 示例 1

输入

~~~text
aA1aaa
~~~

输出

~~~text
1
~~~

aA1aaa 有六个字符且三类齐全，只有末尾三个连续的 a 违规。把其中一个替换为 b 即可，不做操作则仍不满足要求。

### 776 二叉树的最近公共祖先

**第 776 名 · 2 次**　·　[力扣 LCR 194](https://leetcode.cn/problems/er-cha-shu-de-zui-jin-gong-gong-zu-xian-lcof/)　·　[返回索引](#题目索引)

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

### 777 添加与搜索单词 - 数据结构设计

**第 777 名 · 2 次**　·　[力扣 211](https://leetcode.cn/problems/design-add-and-search-words-data-structure/)　·　[返回索引](#题目索引)

实现初始为空的单词词典，按顺序添加小写单词或查询模式。查询中的点号恰好匹配任意一个字母。每次查询须与某个已添加的完整单词匹配，按次序返回判定。

#### 输入与输出

一行用空格分隔指令，+word 添加，?pattern 查询。输出查询结果列表，1 表示匹配，0 表示未匹配。无操作写 []。

#### 数据范围与约定

最多 30 项，词与模式长度在 1 至 12，点号仅用于查询，重复添加不影响匹配。

#### 示例 1

输入

~~~text
+bad +dad +mad ?pad ?bad ?.ad ?b..
~~~

输出

~~~text
[0, 1, 1, 1]
~~~

词典含 bad、dad 和 mad。pad 不匹配，bad 精确命中，.ad 和 b.. 都能匹配已有词。

### 778 青蛙过河

**第 778 名 · 2 次**　·　[力扣 403](https://leetcode.cn/problems/frog-jump/)　·　[返回索引](#题目索引)

青蛙从位置零的第一块石头出发，第一跳必须向右跳一个单位。此后若上一跳长度为 k，下一跳只能向右跳 k−1、k 或 k+1 个单位，且必须为正并落在石头上。判断能否到达最后一块石头。

#### 输入与输出

输入一行从零开始的严格递增石头坐标，输出能否到达最后一块石头。

#### 数据范围与约定

输入 2 至 32 个严格递增的整数位置，首项为零，位置不超过 2147483647。跳跃不能停在原地，也不允许向左跳。

#### 示例 1

输入

~~~text
0 1 3 5 6 8 12 17
~~~

输出

~~~text
true
~~~

沿着 0、1、3、5、8、12、17 前进，跳长依次为 1、2、2、3、4、5。相邻跳长相差不超过一，且每个落点都确有石头。

### 779 复写零

**第 779 名 · 2 次**　·　[力扣 1089](https://leetcode.cn/problems/duplicate-zeros/)　·　[返回索引](#题目索引)

在固定长度的整数数组中，原来每个零都要连续写两次，其他元素只写一次，依次往右移动。越过数组末尾的内容丢弃。直接修改原数组，并展示修改后的完整内容。

#### 输入与输出

输入一行空格分隔的整数。方法原地修改数组，入口输出更新后的数组。

#### 数据范围与约定

数组长度为 1 至 32，元素为 0 至 9 的整数。只复写原来的零，新增零不再重复处理。若末尾只剩一格，第二个零会被截掉。

#### 示例 1

输入

~~~text
1 0 2 3 0 4 5
~~~

输出

~~~text
[1, 0, 0, 2, 3, 0, 0]
~~~

将第一个零写成两个后，2 和 3 向后平移。原数组第二个零也复写，第二个零正好填满末尾两个位置，原来的 4 和 5 被截断。

### 780 铺瓷砖

**第 780 名 · 2 次**　·　[力扣 1240](https://leetcode.cn/problems/tiling-a-rectangle-with-the-fewest-squares/)　·　[返回索引](#题目索引)

给定一个长宽均为正整数的矩形，用边长为正整数且边与矩形平行的正方形瓷砖铺满它。瓷砖大小可以不同，不能重叠、越界或留下空隙。求最少瓷砖块数。

#### 输入与输出

第一行输入边长 n，第二行输入边长 m，输出无缝铺满矩形的最少正方形块数。

#### 数据范围与约定

分两行输入边长 n 和 m，均在 1 至 13 之间。可自由组合任意尺寸的整块正方形，不要求存在贯穿整个矩形的切割线。

#### 示例 1

输入

~~~text
2
3
~~~

输出

~~~text
3
~~~

二乘三的矩形无法用一块正方形铺满。若用两块，只能并排相同宽度或相同高度的两块等大正方形，比例不符。使用一块二乘二和两块一乘一就能铺满。

### 781 计数二进制子串

**第 781 名 · 2 次**　·　[力扣 696](https://leetcode.cn/problems/count-binary-substrings/)　·　[返回索引](#题目索引)

给定仅含零和一的字符串，统计零和一的个数相同且两种字符各自连续出现的非空子串个数。内容相同但起点不同的子串分别计数。

#### 输入与输出

输入一行仅含 0 和 1 的字符串，输出符合条件的子串个数。

#### 数据范围与约定

输入一行长度为 1 至 64 的二进制字符串。子串必须连续且恰好有两段，可以先出现零也可以先出现一。

#### 示例 1

输入

~~~text
00110011
~~~

输出

~~~text
6
~~~

四段长度均为二，每处分界都能取左右各一个或各两个字符，共有三处分界，所以计入六个子串。

### 782 安卓系统手势解锁

**第 782 名 · 2 次**　·　[力扣 351](https://leetcode.cn/problems/android-unlock-patterns/)　·　[返回索引](#题目索引)

九个点排成三行三列，手势依次连接不同的点。若两点连线内部经过另一个点，该中间点必须已经被使用。统计长度在 m 至 n 之间的所有合法手势，不同顺序分别计数。

#### 输入与输出

第一行输入最短长度 m，第二行输入最长长度 n，输出手势总数。

#### 数据范围与约定

长度上下限满足 1 到 9 且 m 不超过 n。九个点从左到右、从上到下按 0 至 8 编号。允许经过已用的中点，但不能再次把它选作端点。

#### 示例 1

输入

~~~text
1
2
~~~

输出

~~~text
65
~~~

长度一有九种。长度二从七十二种有序点对中扣除跨过未用中点的十六种，得到五十六种。两者合计六十五。

### 783 全 O(1) 的数据结构

**第 783 名 · 2 次**　·　[力扣 432](https://leetcode.cn/problems/all-oone-data-structure/)　·　[返回索引](#题目索引)

维护初始为空的字符串计数结构。支持对键加一、对已有键减一、读取任一最大或最小计数的键。减至零时删除，空结构查询返回空串。要求各操作平均常数时间。

#### 输入与输出

一行空格分隔的 +key、-key、min、max，空操作写 []。只输出查询值，空串显示为 -。并列时数组法取桶内首项，链表法取最近移入的键。

#### 数据范围与约定

演示最多 60 项，键由 1 至 10 个小写字母组成。减一之前必须存在该键。

#### 示例 1

输入

~~~text
+a +a +b min max -b min max
~~~

输出

~~~text
[b, a, a, a]
~~~

a 被加两次，b 被加一次，最小键是 b，最大键是 a。移除 b 后最小和最大都只剩 a。

### 784 尽可能使字符串相等

**第 784 名 · 2 次**　·　[力扣 1208](https://leetcode.cn/problems/get-equal-substrings-within-budget/)　·　[返回索引](#题目索引)

给定等长字符串 s 和 t 及预算 maxCost。选择一段连续下标，将 s 的每个字符改为 t 同一位置的字符，每次付出两个字符编码差的绝对值。求预算内可选的最长长度。

#### 输入与输出

前两行输入等长小写串，第三行输入预算，输出能变得相等的最长连续区间长度。

#### 数据范围与约定

前两行输入长度均为 1 至 48 的等长小写字母串。第三行输入 0 至 1000000 的整数预算。无可选非空区间时返回零。

#### 示例 1

输入

~~~text
abcd
bcdf
3
~~~

输出

~~~text
3
~~~

对应代价为一、一、一、二。前三项刚好用完预算三，整段需要五，因此最长长度是三。

### 785 最多 K 次交换相邻数位后得到的最小整数

**第 785 名 · 2 次**　·　[力扣 1505](https://leetcode.cn/problems/minimum-possible-integer-after-at-most-k-adjacent-swaps-on-digits/)　·　[返回索引](#题目索引)

给定十进制正整数字符串，最多交换 K 次相邻的两个数位。求能够得到的字典序最小的等长数字串，交换产生的前导零必须保留。

#### 输入与输出

第一行输入数字串，第二行输入 K，输出保留所有数位的结果串。

#### 数据范围与约定

输入有 1 至 24 位且首位不为零，K 在 0 至 1000000000 之间。允许不做任何交换，相同数字按原次序取用即可。

#### 示例 1

输入

~~~text
4321
3
~~~

输出

~~~text
1432
~~~

把 1 从末尾向左移动三次，得到 1432。预算恰好用完，不能再对后三位排序。

### 786 坏了的计算器

**第 786 名 · 2 次**　·　[力扣 991](https://leetcode.cn/problems/broken-calculator/)　·　[返回索引](#题目索引)

计算器最初显示正整数 startValue，每次可以把当前值乘二，或将它减一。给出希望显示的正整数 target，求到达目标最少需要的操作次数。

#### 输入与输出

第一行输入初始值，第二行输入目标值，输出最少操作次数。

#### 数据范围与约定

两行各输入一个 1 至 1000000000 的正整数，依次是初始值与目标值。允许在倍增前后使用任意次减一操作。

#### 示例 1

输入

~~~text
2
3
~~~

输出

~~~text
2
~~~

初始为二，先乘二得到四，再减一得到三。一次操作只能得到一或四，所以两次恰好最少。

### 787 婴儿名字

**第 787 名 · 2 次**　·　[力扣 面试题 17.07](https://leetcode.cn/problems/baby-names-lcci/)　·　[返回索引](#题目索引)

出生记录给出名字及其人数，另有若干对可以视为同名的写法。同名关系具有对称性和传递性。请将同组人数相加，用组中按字典序最小的名字表示，按代表名字升序输出名字和括号中的总人数。

#### 输入与输出

第一行输入有记录的名字，第二行对应人数，第三行每两个名字表示一对同名关系，行内均以空格分隔，无关系写 []。入口把全部名字按字典序编号并补齐零人数，输出代表名及括号内人数的列表。

#### 数据范围与约定

涉及的不同名字共 1 至 12 个，各由 1 至 12 个英文字母组成，区分大小写。原始名字互异，每个计数为 1 至 10000000。同名对至多 16 组，未登记名字计零，仅输出总数为正的组。

#### 示例 1

输入

~~~text
John Jon Chris Kris Christopher
15 12 13 4 19
Jon John Chris Kris Chris Christopher
~~~

输出

~~~text
[Chris(36), John(27)]
~~~

John 和 Jon 计入同一组，共 27 人。Chris、Kris、Christopher 通过两组关系连通，合计 36 人，选字典序最小的 Chris 为代表。

### 788 二叉搜索树中的众数

**第 788 名 · 2 次**　·　[力扣 501](https://leetcode.cn/problems/find-mode-in-binary-search-tree/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 二叉搜索树中的众数](https://programmercarl.com/algo/binary-tree/0501-find-mode-in-binary-search-tree.html)

给定允许重复值的二叉搜索树，左子树所有键不大于根，右子树所有键不小于根。求出现次数最多的全部键，每个键只输出一次。

#### 输入与输出

一行紧凑层序，缺失节点写 null，空树写 []。输出按数值升序排列的众数列表。

#### 数据范围与约定

层序至多 63 个位置，键为 −10000 至 10000 的整数，中序必须非递减。空树输出空列表。

#### 示例 1

输入

~~~text
2 1 3 1 null null 3
~~~

输出

~~~text
[1, 3]
~~~

中序键为 1、1、2、3、3，1 和 3 都出现两次，频率并列最高。

### 789 剪绳子 II

**第 789 名 · 2 次**　·　[力扣 LCR 132](https://leetcode.cn/problems/jian-sheng-zi-ii-lcof/)　·　[返回索引](#题目索引)

给定一根长度为 n 的绳子，剪成至少两段长度为正整数的小绳。先在所有合法分法中求各段长度乘积的最大值，再返回它除以 1000000007 的余数。

#### 输入与输出

输入一行绳长 n，输出最大乘积对 1000000007 取余的结果。

#### 数据范围与约定

输入一个 2 至 1000 的整数。剪后所有段的长度之和必须等于 n，剪切次数不限，比较大小应在取余前完成。

#### 示例 1

输入

~~~text
10
~~~

输出

~~~text
36
~~~

长度十可以分成三、三、二、二，乘积为三十六。若分成三个三和一个一则只有二十七。

### 790 三步问题

**第 790 名 · 2 次**　·　[力扣 面试题 08.01](https://leetcode.cn/problems/three-steps-problem-lcci/)　·　[返回索引](#题目索引)

从地面出发要走到第 n 级台阶，每次可以上一级、两级或三级。不同步长顺序视为不同走法，求恰好到达终点的走法总数除以 1000000007 的余数。

#### 输入与输出

输入一行台阶总数 n，输出不同走法数对 1000000007 取余的结果。

#### 数据范围与约定

输入一个 1 至 1000000 的整数。只能向上走，不能超过终点，空序列仅作为零级台阶的一种初始走法。

#### 示例 1

输入

~~~text
5
~~~

输出

~~~text
13
~~~

走五级时最后一步可能从第四、第三或第二级出发，分别有七、四、两种走法，所以总数为十三。

### 791 较小的三数之和

**第 791 名 · 2 次**　·　[力扣 259](https://leetcode.cn/problems/3sum-smaller/)　·　[返回索引](#题目索引)

给定整数数组 nums 与目标值 target，求满足 i 小于 j 小于 k 且三项之和严格小于 target 的下标三元组数量。数值相同但下标不同的组合应分别计入。

#### 输入与输出

首行输入整数数组，空数组写 []，次行输入目标值，输出符合条件的下标三元组个数。

#### 数据范围与约定

第一行输入 0 至 32 个整数，空数组写 []。第二行输入目标整数。各项及目标均在 −100 至 100 之间，数组可以无序或包含重复元素。

#### 示例 1

输入

~~~text
-2 0 1 3
2
~~~

输出

~~~text
2
~~~

负二、零与一的和为负一，负二、零与三的和为一，两组都小于二。负二、一与三的和恰好为二，不满足严格不等式。

### 792 第K个语法符号

**第 792 名 · 2 次**　·　[力扣 779](https://leetcode.cn/problems/k-th-symbol-in-grammar/)　·　[返回索引](#题目索引)

第一行只有一个零，往后每一行将上一行的零替换为 01，将一替换为 10，再依次拼接。给定从一开始的行号 n 和列号 k，求第 n 行第 k 个符号。

#### 输入与输出

第一行输入行号 n，第二行输入列号 k，两者均从一计数，输出该位置的符号。

#### 数据范围与约定

第一行输入 n，范围 1 至 30。第二行输入 k，必须位于 1 至 2 的 n−1 次幂之间。输出整数零或一。

#### 示例 1

输入

~~~text
4
5
~~~

输出

~~~text
1
~~~

由零得到 01，再得到 0110，第四行是 01101001，按一开始计数的第五个符号是一。

### 793 等差数列划分

**第 793 名 · 2 次**　·　[力扣 413](https://leetcode.cn/problems/arithmetic-slices/)　·　[返回索引](#题目索引)

给定整数数组，求至少含三项且任意相邻两项差值相同的连续子数组数量。公差允许为零或负数，起止位置不同的片段分别统计。

#### 输入与输出

输入一行整数数组，输出连续等差片段的个数。

#### 数据范围与约定

输入长度为 1 至 64 的整数数组，每项在 −1000 至 1000 之间。只统计连续位置组成的片段，不允许跳过中间项。

#### 示例 1

输入

~~~text
1 2 3 4
~~~

输出

~~~text
3
~~~

一至四的相邻差值都为一。前三项和后三项分别形成长度三的片段，整个数组也符合要求，共有三个。

### 794 删点成林

**第 794 名 · 2 次**　·　[力扣 1110](https://leetcode.cn/problems/delete-nodes-and-return-forest/)　·　[返回索引](#题目索引)

给定节点值互异的二叉树和一组待删除值，移除对应节点及其连接的边，其余节点形成若干棵树。返回所有新树的根，不创建替代节点。

#### 输入与输出

首行紧凑层序，缺失写 null，次行待删除值，空输入项写 []。输出按根值升序排列的各棵树的层序列表。

#### 数据范围与约定

树至多 63 个位置，待删除值至多 40 个。两组数分别互异且在 1 至 1000，未出现的删除值忽略。

#### 示例 1

输入

~~~text
1 2 3 4 5 6 7
3 5
~~~

输出

~~~text
[[1, 2, null, 4], [6], [7]]
~~~

删除 3 后，其孩子 6 和 7 各自成树。删除 5 只断开一条边，根 1 的树仍保留 2 和 4。

### 795 “马”在棋盘上的概率

**第 795 名 · 2 次**　·　[力扣 688](https://leetcode.cn/problems/knight-probability-in-chessboard/)　·　[返回索引](#题目索引)

一匹马从正方形棋盘的指定格子出发，每一步独立且等概率地选择八种日字形跳法中的一种。马一旦跳到棋盘外就离开游戏。求经过指定步数后仍在棋盘上的概率。

#### 输入与输出

分四行输入棋盘边长、跳跃步数、起点行号和起点列号。输出存活概率。

#### 数据范围与约定

演示棋盘边长为 1 至 6，步数为 0 至 5。行列均从零编号，起点必须在棋盘上。

#### 示例 1

输入

~~~text
3
2
0
0
~~~

输出

~~~text
0.0625
~~~

在三行三列棋盘的角落只有两种跳法不会越界，落到的边格也各有两种有效跳法。两步共有四条有效路线，概率是四除以六十四。

### 796 并行课程 II

**第 796 名 · 2 次**　·　[力扣 1494](https://leetcode.cn/problems/parallel-courses-ii/)　·　[返回索引](#题目索引)

学校有若干门编号从一开始的课程，每学期最多修指定数量的课。每条关系要求先修完前一门课，至少到下一学期才能修后一门课。求全部修完所需的最少学期数，若存在循环依赖导致无法完成则返回负一。

#### 输入与输出

分三行输入课程数、先修关系列表和每学期容量。关系用空格分隔两个课号，多条关系用分号隔开，无关系写 []。输出最少学期数。

#### 数据范围与约定

演示课程数为 1 至 6，每学期容量为 1 至课程总数。先修关系至多 18 条，重复关系只约束一次。额外允许循环依赖以展示无解情况。

#### 示例 1

输入

~~~text
4
2 1;3 1;1 4
2
~~~

输出

~~~text
3
~~~

先并行修完第二、三门，再修第一门，最后修第四门。第二门到第一门再到第四门的依赖链至少需要三个学期。

### 797 密钥格式化

**第 797 名 · 2 次**　·　[力扣 482](https://leetcode.cn/problems/license-key-formatting/)　·　[返回索引](#题目索引)

重新排列密钥字符串的分组。移除原有短横线并将字母转成大写，在各组之间插入一个短横线。除第一组可短于 k 外，每组都必须有 k 个字符，不能有空组。

#### 输入与输出

首行输入密钥，次行输入 k。输出重新分组的字符串，若全部为短横线则输出空串。

#### 数据范围与约定

输入长 1 至 80，仅由英文字母、数字、短横线组成。分组长度 k 为 1 至 40。

#### 示例 1

输入

~~~text
5F3Z-2e-9-w
4
~~~

输出

~~~text
5F3Z-2E9W
~~~

去掉短横线并大写得到 5F3Z2E9W，八个字符按每组四个分成 5F3Z 和 2E9W。

### 798 表示数值的字符串

**第 798 名 · 2 次**　·　[力扣 LCR 138](https://leetcode.cn/problems/biao-shi-shu-zhi-de-zi-fu-chuan-lcof/)　·　[返回索引](#题目索引)

判断字符串能否表示一个十进制数。允许首尾空格、可选正负号、整数或带小数点且至少含一位数字的尾数，以及可选的 e 或 E 和一个可带正负号的整数指数。仅判断写法，不要求数值能装入某种机器类型。

#### 输入与输出

一行输入待判断的文本，空串写 ""。输出 true 或 false。

#### 数据范围与约定

演示长度为 0 至 50，只输入英文字母、数字、英文句点、正负号和普通空格。数值内部不能有空格，空串或纯空格均无效。

#### 示例 1

输入

~~~text
-1.5E+2
~~~

输出

~~~text
true
~~~

负号后的小数有整数部分和小数部分。大写 E 引入指数，指数有符号并且含数字，所以整串合法。

### 799 旋转函数

**第 799 名 · 2 次**　·　[力扣 396](https://leetcode.cn/problems/rotate-function/)　·　[返回索引](#题目索引)

将整数数组顺时针循环右移 k 位，得到新数组。将每项与它在新数组中从零开始的下标相乘，再把乘积求和，得到旋转函数值。求所有不同旋转位置上的最大值。

#### 输入与输出

输入一行整数数组，输出所有循环右移方案的最大加权和。

#### 数据范围与约定

输入 1 至 48 个整数，每项为 −100 至 100。旋转步数 k 取零到数组长度减一，右端移出的元素从左端回到数组中。

#### 示例 1

输入

~~~text
4 3 2 6
~~~

输出

~~~text
26
~~~

四个位置的函数值依次为二十五、十六、二十三、二十六，右移三位得到三、二、六、四，最大值是二十六。

### 800 最大连续1的个数

**第 800 名 · 2 次**　·　[力扣 485](https://leetcode.cn/problems/max-consecutive-ones/)　·　[返回索引](#题目索引)

给定只由零和一组成的数组，求其中取值全为一的最长连续区间包含多少个元素，不能修改元素。

#### 输入与输出

一行输入空格分隔的零和一，输出最长长度。

#### 数据范围与约定

长度为 1 至 80，全零时返回零，末尾连续的一也必须计入。

#### 示例 1

输入

~~~text
1 1 0 1 1 1
~~~

输出

~~~text
3
~~~

前两项是连续的两个一，第三项为零形成分隔，后面连续三个一更长。

### 801 二叉搜索树的最近公共祖先

**第 801 名 · 2 次**　·　[力扣 LCR 193](https://leetcode.cn/problems/er-cha-sou-suo-shu-de-zui-jin-gong-gong-zu-xian-lcof/)　·　[返回索引](#题目索引)

给定一棵严格二叉搜索树和两个确实存在的不同键值，求两个节点的最近公共祖先。一个节点可以是自己的祖先。输出这个祖先的键值。

#### 输入与输出

第一行输入搜索树层序，第二、三行分别输入两个目标键值。输出最近公共祖先的键。

#### 数据范围与约定

严格搜索树，层序不超过 63 个位置。两个目标键不同且均存在于树中，允许其中一方就是所求祖先。

#### 示例 1

输入

~~~text
6 2 8 0 4 7 9 null null 3 5
2
8
~~~

输出

~~~text
6
~~~

2 在根 6 的左侧，8 在右侧，两条搜索路径从根开始分开，因此最近公共祖先是 6。

### 802 赎金信

**第 802 名 · 2 次**　·　[力扣 383](https://leetcode.cn/problems/ransom-note/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 赎金信](https://programmercarl.com/algo/hash-table/0383-ransom-note.html)

给出一封信需要的字母和一本杂志里的字母。可以从杂志中剪出任意字母并重排，每个位置至多使用一次。判断杂志提供的字母是否足够拼出整封信。

#### 输入与输出

两行依次输入信件字符串和杂志字符串。输出 true 或 false。

#### 数据范围与约定

两串各含 1 至 48 个小写英文字母。相同字母每出现一次都需要一张独立纸片。

#### 示例 1

输入

~~~text
aa
ab
~~~

输出

~~~text
false
~~~

信件需要两张 a，杂志中虽有 a 却只有一张，不能重复剪取同一处，所以无法拼成。

### 803 字母与数字

**第 803 名 · 2 次**　·　[力扣 面试题 17.05](https://leetcode.cn/problems/find-longest-subarray-lcci/)　·　[返回索引](#题目索引)

一个字符串数组中，每个元素由字母或数字构成。请返回其中字母项与数字项个数相等的最长连续子数组。若有多个同样长的答案，返回起始位置最早的一段。不存在非空答案时返回空数组。

#### 输入与输出

一行输入数组，各项用空格分隔，空数组写 []。输出原有顺序的子数组。

#### 数据范围与约定

演示数组长度为 0 至 32，每项由 1 至 12 个英文字母或 1 至 12 个十进制数字组成。一个多位数仍然算一项，前导零保留。

#### 示例 1

输入

~~~text
A 1 B C 2 3 D
~~~

输出

~~~text
[A, 1, B, C, 2, 3]
~~~

前三对中有三项字母和三项数字，最后再加一个字母就会失衡。另一段同长的平衡区间起点更晚，因此选前六项。

### 804 从上到下打印二叉树

**第 804 名 · 2 次**　·　[力扣 LCR 149](https://leetcode.cn/problems/cong-shang-dao-xia-da-yin-er-cha-shu-lcof/)　·　[返回索引](#题目索引)

从上到下打印二叉树中的所有节点值。同一层按从左到右的顺序处理，结果放在一个一维列表中，跳过空孩子。

#### 输入与输出

一行紧凑层序，缺失写 null，空树写 []。按打印顺序输出一维列表。

#### 数据范围与约定

层序共至多 63 个位置，值为有符号 32 位整数。相等节点按位置分别输出。

#### 示例 1

输入

~~~text
3 9 20 null null 15 7
~~~

输出

~~~text
[3, 9, 20, 15, 7]
~~~

先打印根 3，再按左到右打印 9、20，最后接上第三层的 15、7，不保留空位。

### 805 从始点到终点的所有路径

**第 805 名 · 2 次**　·　[力扣 1059](https://leetcode.cn/problems/all-paths-from-source-lead-to-destination/)　·　[返回索引](#题目索引)

有向图中给定起点和目标点。判断从起点开始无论如何选择下一条出边，是否都能在有限步内停在目标点。遇到其他无出边节点或能够永远沿环走下去，都应返回假。

#### 输入与输出

四行依次输入点数、有向边、起点和目标点。每条边按来源和去向写两个整数，多条边用分号分隔，无边写 []。输出 true 或 false。

#### 数据范围与约定

演示图有 1 至 9 个点，编号从零开始，允许 0 至 24 条有向边，包括平行边和自环。起点与目标点可以相同。

#### 示例 1

输入

~~~text
4
0 1;0 2;1 3;2 3
0
3
~~~

输出

~~~text
true
~~~

起点可先到一号点或二号点，两条分支都只能再走到三号点并停下，因此所有走法都满足要求。

### 806 平衡二叉树

**第 806 名 · 2 次**　·　[力扣 LCR 176](https://leetcode.cn/problems/ping-heng-er-cha-shu-lcof/)　·　[返回索引](#题目索引)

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

### 807 香槟塔

**第 807 名 · 2 次**　·　[力扣 799](https://leetcode.cn/problems/champagne-tower/)　·　[返回索引](#题目索引)

一座塔有一百行杯子，行和列均从零编号，第 r 行有 r+1 杯。向塔顶倒入给定杯数的香槟，每杯最多装一杯，多余部分平均流到下一行正下方左右两杯。求停止流动后指定杯子的装满比例。

#### 输入与输出

依次分三行输入总杯数、零基行号和零基列号，输出该杯装满的比例。

#### 数据范围与约定

三行依次输入整数总杯数、行号和列号。总杯数为 0 至 1000000000，行号为 0 至 99，列号从 0 至行号。结果为零到一的双精度数。

#### 示例 1

输入

~~~text
4
2
1
~~~

输出

~~~text
0.5
~~~

倒入四杯后，塔顶留一杯，第二行各收到一点五杯。两侧各分出零点二五杯流到第三行中间，所以目标杯装满了一半。

### 808 删除最短的子数组使剩余数组有序

**第 808 名 · 2 次**　·　[力扣 1574](https://leetcode.cn/problems/shortest-subarray-to-be-removed-to-make-array-sorted/)　·　[返回索引](#题目索引)

给定整数数组，可以移除其中一个连续子数组，也可以不移除。将剩下的两部分按原顺序拼接，要求结果非递减。求需要移除的最短长度。

#### 输入与输出

输入一行整数数组，输出使余下部分非递减的最短连续删除长度。

#### 数据范围与约定

输入一行 1 至 64 个整数，每项在 0 至 1000000000 之间。允许移除前缀或后缀，数字相等也算有序。

#### 示例 1

输入

~~~text
1 2 3 10 4 2 3 5
~~~

输出

~~~text
3
~~~

可以移除十、四、二，留下的一、二、三、三、五已经有序。只删两项时无法同时消除所有逆序关系，因此答案为三。

### 809 修剪二叉搜索树

**第 809 名 · 2 次**　·　[力扣 669](https://leetcode.cn/problems/trim-a-binary-search-tree/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 修剪二叉搜索树](https://programmercarl.com/algo/binary-tree/0669-trim-a-binary-search-tree.html)

给定严格二叉搜索树以及闭区间，移除所有不在区间内的节点。保留其余原节点及它们的祖先与后代关系，返回修剪后的根。

#### 输入与输出

首行紧凑层序，空位写 null，后两行分别为下界和上界。输出修剪后的层序，空树写 []。

#### 数据范围与约定

层序至多 63 项，键互不相同。键及上下界在 0 至 10000，允许两端相等。

#### 示例 1

输入

~~~text
3 0 4 null 2 null null 1
1
3
~~~

输出

~~~text
[3, 2, null, 1]
~~~

0 低于下界，保留它的右侧 2 和 1。4 超过上界被删除，根 3 保留。

### 810 二叉搜索树中的中序后继 II

**第 810 名 · 2 次**　·　[力扣 510](https://leetcode.cn/problems/inorder-successor-in-bst-ii/)　·　[返回索引](#题目索引)

在一棵二叉搜索树中，每个节点除左右孩子外还带有指向父节点的指针。只给出其中一个节点的引用，寻找它在中序遍历中的下一个节点。若已是最后一个节点，返回空。

#### 输入与输出

第一行用层序输入二叉树，空孩子写 null。第二行输入要定位的节点值。平台连接父指针后只传入该节点，输出后继节点值或 null。

#### 数据范围与约定

非空严格二叉搜索树的层序输入至多 63 个位置，键为互异的有符号 32 位整数，目标必须存在。根的父指针为空。

#### 示例 1

输入

~~~text
8 6 10 5 7 9 11
7
~~~

输出

~~~text
8
~~~

节点 7 无右子树，沿父指针先到 6，再到 8。7 在 6 的右侧，而 6 在 8 的左侧，因此返回节点 8。

### 811 从尾到头打印链表

**第 811 名 · 2 次**　·　[力扣 LCR 123](https://leetcode.cn/problems/cong-wei-dao-tou-da-yin-lian-biao-lcof/)　·　[返回索引](#题目索引)

给定单链表的头节点，按从尾到头的顺序返回所有节点值。重复值逐个保留，并保持输入链表的连接不变。

#### 输入与输出

一行按从头到尾的顺序给出整数，空表写 []。输出逆序的值数组。

#### 数据范围与约定

至多 100 个节点，值为 32 位有符号整数。空表返回空数组。

#### 示例 1

输入

~~~text
1 3 2
~~~

输出

~~~text
[2, 3, 1]
~~~

沿 next 依次读出 1、3、2，最后一个读到的 2 应排在结果最前面。

### 812 索引处的解码字符串

**第 812 名 · 2 次**　·　[力扣 880](https://leetcode.cn/problems/decoded-string-at-index/)　·　[返回索引](#题目索引)

从空串开始逐个读取编码。遇到小写字母就把它追加到末尾，遇到数字 d 就把已有的整串连续写 d 遍。给定位置 k，返回解码后从一开始数的第 k 个字符。

#### 输入与输出

第一行输入编码，第二行输入一基位置 k，输出解码后的一个小写字母。

#### 数据范围与约定

首行输入长度 2 至 100 的编码，以小写字母开头，仅含小写字母和 2 至 9 的数字。次行输入 1 至 1000000000 的整数，不能超过解码总长度。

#### 示例 1

输入

~~~text
leet2code3
10
~~~

输出

~~~text
o
~~~

leet 遇到二变成 leetleet，追加 code 后前十二个字符为 leetleetcode。最后的三只会重复已有内容，第十个字符仍然是 o。

### 813 最小窗口子序列

**第 813 名 · 2 次**　·　[力扣 727](https://leetcode.cn/problems/minimum-window-subsequence/)　·　[返回索引](#题目索引)

给定文本 s 和目标串 pattern，找出 s 中包含 pattern 作为子序列的最短连续子串。子序列只要求相对次序相同，可以跳过字符。若有多个最短子串，返回起点最小的一个。

#### 输入与输出

第一行输入文本，第二行输入目标串，输出最早出现的最短窗口，无解输出空字符串。

#### 数据范围与约定

前两行依次输入文本与目标串，均只包含大小写英文字母，区分大小写，长度分别为 1 至 64 和 1 至 32。不存在可行窗口时返回空字符串。

#### 示例 1

输入

~~~text
abcdebdde
bde
~~~

输出

~~~text
bcde
~~~

文本中 bcde 与 bdde 都可依次读到 b、d、e，长度都是四，没有更短匹配。bcde 起点更早，因此选第一个。

### 814 4的幂

**第 814 名 · 2 次**　·　[力扣 342](https://leetcode.cn/problems/power-of-four/)　·　[返回索引](#题目索引)

给定一个有符号的三十二位整数，判断能否找到一个非负整数，使四的这个次幂等于输入值。四的零次幂也属于合法答案。

#### 输入与输出

一行输入整数，输出 true 或 false。

#### 数据范围与约定

覆盖三十二位有符号整数全范围，包括零、负数和最大的正数。结果为布尔值。

#### 示例 1

输入

~~~text
16
~~~

输出

~~~text
true
~~~

十六等于四的二次幂。它的二进制中只有从零开始的第四位为一，因此两个判断条件都满足。

### 815 数组形式的整数加法

**第 815 名 · 2 次**　·　[力扣 989](https://leetcode.cn/problems/add-to-array-form-of-integer/)　·　[返回索引](#题目索引)

用整数数组按从最高位到最低位的顺序表示非负整数，另给非负整数 k。求两者之和，按相同的十进制数组形式返回。

#### 输入与输出

首行 1 至 40 个数字，空格分隔。第二行给出整数 k。输出和的数字数组。

#### 数据范围与约定

每项为 0 至 9，除单个 0 外没有前导零。k 取 0 至 10000。

#### 示例 1

输入

~~~text
1 2 0 0
34
~~~

输出

~~~text
[1, 2, 3, 4]
~~~

1200 加 34 时，个位与十位分别变为 4、3，高位不变，得到 1234。

### 816 数字范围按位与

**第 816 名 · 2 次**　·　[力扣 201](https://leetcode.cn/problems/bitwise-and-of-numbers-range/)　·　[返回索引](#题目索引)

给定两个非负整数 left 和 right，求闭区间内从 left 到 right 的所有整数依次按位与运算后的结果。每个二进制位只有在所有数中都为一才保留。

#### 输入与输出

分两行输入有序的左右端点，输出闭区间所有整数的按位与。

#### 数据范围与约定

分两行输入左右端点，均在 0 至 2147483647 之间且左端不超过右端。端点也参与运算，单个整数的结果为自身。

#### 示例 1

输入

~~~text
5
7
~~~

输出

~~~text
4
~~~

五、六、七写成二进制分别是 101、110、111。只有最高一位在三个数中都是一，所以结果是四。

### 817 长度为 K 的无重复字符子串

**第 817 名 · 2 次**　·　[力扣 1100](https://leetcode.cn/problems/find-k-length-substrings-with-no-repeated-characters/)　·　[返回索引](#题目索引)

给定一个小写英文字符串和正整数 K，统计长度恰为 K 且内部字母互不重复的连续子串数量。即使不同位置的子串内容相同，也要分别统计。

#### 输入与输出

第一行输入小写字母串，第二行输入 K。输出符合条件的位置数。

#### 数据范围与约定

演示串长为 1 至 48，K 为 1 至 10000。允许 K 超过串长，此时没有满足要求的子串。

#### 示例 1

输入

~~~text
abcabb
3
~~~

输出

~~~text
3
~~~

长度为三的四个窗口中，abc、bca、cab 都没有重复字母，最后的 abb 含两个 b，共三个合法位置。

### 818 和为s的两个数字

**第 818 名 · 2 次**　·　[力扣 LCR 179](https://leetcode.cn/problems/he-wei-sde-liang-ge-shu-zi-lcof/)　·　[返回索引](#题目索引)

在非递减整数数组中选择两个不同位置，使两个数的和等于给定目标。返回这两个数的值。多解时课件按较小值最小的一对升序输出。

#### 输入与输出

第一行输入有序数组，第二行输入目标和。输出一对数值。

#### 数据范围与约定

2 至 64 个整数，元素与目标的绝对值不超过十亿，保证至少有一对解。两个值可以相等。

#### 示例 1

输入

~~~text
2 7 11 15
9
~~~

输出

~~~text
[2, 7]
~~~

先排除 15 与 11，再发现 2 加 7 正好是 9，因而输出这两个数。

### 819 访问所有节点的最短路径

**第 819 名 · 2 次**　·　[力扣 847](https://leetcode.cn/problems/shortest-path-visiting-all-nodes/)　·　[返回索引](#题目索引)

一张无向图的每条边长度均为一。你可以从任意顶点出发，重复经过边和顶点，最后停在任意位置。求至少访问每个顶点一次的最小总路程。若无法覆盖所有顶点则返回负一。

#### 输入与输出

第一行输入点数，第二行每条无向边用空格分开两个端点，边之间用分号分隔，无边写 []。输出最短路程。

#### 数据范围与约定

演示图有 1 至 6 个点，编号从零开始。允许 0 至 18 条边，重边和自环均不改变最优值。额外支持不连通图。

#### 示例 1

输入

~~~text
4
0 1;0 2;0 3
~~~

输出

~~~text
4
~~~

从一号叶子到中心，再到二号叶子，折返中心最后到三号叶子，共走四条边。三片叶子中至少一片必须进出各一次。

### 820 树中距离之和

**第 820 名 · 2 次**　·　[力扣 834](https://leetcode.cn/problems/sum-of-distances-in-tree/)　·　[返回索引](#题目索引)

一棵无向树的边长都为一。对每一个顶点，求它到树中其他所有顶点的最短距离之和。按顶点编号从小到大返回这些和。

#### 输入与输出

第一行输入点数，第二行输入无向边，每条边用空格分开两个端点，边之间用分号分隔，无边写 []。输出距离和数组。

#### 数据范围与约定

演示树有 1 至 12 个点，编号从零开始，边数恰为点数减一。输入必须连通，不允许重边、自环或环路。

#### 示例 1

输入

~~~text
6
0 1;0 2;2 3;2 4;2 5
~~~

输出

~~~text
[8, 12, 6, 10, 10, 10]
~~~

从零号点出发，两个相邻点距离为一，其余三个点距离为二，合计八。走到二号点后四个点近一步、两个点远一步，合计六。

### 821 求1+2+…+n

**第 821 名 · 2 次**　·　[力扣 LCR 189](https://leetcode.cn/problems/qiu-12n-lcof/)　·　[返回索引](#题目索引)

给定正整数 n，求从 1 到 n 的所有整数之和。不得使用乘法、除法、循环、if、else、switch、case 或条件运算符。

#### 输入与输出

一行输入正整数 n，输出 1 至 n 的和。

#### 数据范围与约定

课堂为逐帧观察递归限制 n 在 1 至 100。允许使用短路逻辑及位运算。

#### 示例 1

输入

~~~text
5
~~~

输出

~~~text
15
~~~

前五项相加得到 15，也可以将 1 至 5 与逆序排列相加得到五组 6，再取一半。

### 822 最大的以 1 为边界的正方形

**第 822 名 · 2 次**　·　[力扣 1139](https://leetcode.cn/problems/largest-1-bordered-square/)　·　[返回索引](#题目索引)

给定仅含零和一的矩阵，寻找一个边与矩阵平行、四条边上的元素全部为一的正方形子矩阵，内部元素不限。返回最大面积，若不存在则返回零。

#### 输入与输出

输入一行零一矩阵，行间以分号分隔，每行内数字用空格分隔，输出最大面积。

#### 数据范围与约定

矩阵有 1 至 16 行和 1 至 16 列。每项为零或一，边长按格数计算。一个单独的一也构成面积为一的正方形。

#### 示例 1

输入

~~~text
1 1 1;1 0 1;1 1 1
~~~

输出

~~~text
9
~~~

三行三列中只有中心是零，最外层八个位置都是一，因此整个正方形的边界符合条件，面积是九。

### 823 单词转换

**第 823 名 · 2 次**　·　[力扣 面试题 17.22](https://leetcode.cn/problems/word-transformer-lcci/)　·　[返回索引](#题目索引)

给出起始单词、目标单词及词典。每次必须恰好改变一个字母，新词必须出现在词典中。请给出一条从起点到目标的转换序列，包含起点和目标。若没有可行序列则返回空列表。多条路径均可。

#### 输入与输出

三行依次输入起始词、目标词和空格分隔的词典，空词典写 []。输出一条可行路径，两种演示均按词典中出现顺序优先选取最短路径。

#### 数据范围与约定

演示词长为 1 至 8，所有单词等长且仅含小写英文字母。词典至多 12 项，允许重复词。起点与目标相同时返回仅含起点的路径。

#### 示例 1

输入

~~~text
hit
cog
hot dot dog lot log cog
~~~

输出

~~~text
[hit, hot, dot, dog, cog]
~~~

先把 hit 的中间字母替换为 o 得到 hot，再依次经过 dot、dog 到达 cog。每次只改变一个位置，新词都能在词典中找到。

### 824 扫雷游戏

**第 824 名 · 2 次**　·　[力扣 529](https://leetcode.cn/problems/minesweeper/)　·　[返回索引](#题目索引)

单击扫雷棋盘中一格尚未揭示的位置。若点到地雷 M，则将它改为 X。若点到空格 E，则按周围八格的雷数写入数字，零雷时写 B 并对相邻未揭示空格执行相同操作。返回揭示后的棋盘。

#### 输入与输出

第一行输入等长棋盘行，行之间用空格隔开。第二行输入点击行号和列号。输出揭示后的字符矩阵。

#### 数据范围与约定

演示棋盘行列数均为 1 至 6，初始包含 M、E、B 或数字 1 至 8。已揭示格保持原状，点击位置只能是 M 或 E。行列号从零开始。

#### 示例 1

输入

~~~text
EEM EEE EEE
2 0
~~~

输出

~~~text
[[B, 1, M], [B, 1, 1], [B, B, B]]
~~~

左下角八邻域中没有地雷，揭示为空白并继续展开。邻近右上角地雷的格子显示一，地雷本身仍是 M。

### 825 基本计算器 IV

**第 825 名 · 2 次**　·　[力扣 770](https://leetcode.cn/problems/basic-calculator-iv/)　·　[返回索引](#题目索引)

计算由非负整数、小写变量名、括号和二元加减乘构成的表达式。代入给定变量值，按通常优先级展开并合并同类项。各项写成系数乘按字典序排列的变量，保留系数一与重复变量，去掉零项，按次数降序、同次变量序列字典序升序输出。

#### 输入与输出

第一行输入表达式，第二行用空格列出赋值变量，第三行列出对应整数，无赋值后两行均写 []。输出规范多项式的各项列表，零多项式输出 []。

#### 数据范围与约定

表达式限 128 字符、16 个操作数，允许空格。变量名至多 20 字母，整数字面量至多九位。另给至多 100 个不重复的变量名及对应 −100 至 100 的整数，无赋值时两行均写 []。为避免溢出，各操作数代入后取绝对值与二的较大值，未赋值变量取二，这些数的积不超过十的十八次方。

#### 示例 1

输入

~~~text
(e + 8) * (e - a)
e
1
~~~

输出

~~~text
[-9*a, 9]
~~~

把 e 代为一，第一项括号化为一加八，第二项括号化为一减 a。相乘得到九减九倍 a，一次项排在常数之前。

### 826 最大 BST 子树

**第 826 名 · 2 次**　·　[力扣 333](https://leetcode.cn/problems/largest-bst-subtree/)　·　[返回索引](#题目索引)

给定一棵二叉树，找出节点数量最多的严格二叉搜索子树，返回它的节点数。选中某个根时必须连同它的全部后代一起选中。

#### 输入与输出

一行输入紧凑层序，缺失写 null，空树写 []。输出最大节点数。

#### 数据范围与约定

层序至多 63 项，节点值在 −10000 至 10000 之间。搜索树左侧严格小于根，右侧严格大于根。

#### 示例 1

输入

~~~text
10 5 15 1 8 null 7
~~~

输出

~~~text
3
~~~

右侧的 7 比总根 10 小，所以整树不合要求。左侧以 5 为根有 1、5、8 三个节点，规模最大。

### 827 等式方程的可满足性

**第 827 名 · 2 次**　·　[力扣 990](https://leetcode.cn/problems/satisfiability-of-equality-equations/)　·　[返回索引](#题目索引)

每条约束由两个小写字母变量和等号或不等号组成。相同字母必须始终代表相同的整数。判断能否给所有变量赋整数值，使输入中的每一条约束都成立。

#### 输入与输出

一行输入全部约束，约束之间用空格隔开，约束内部不留空格。输出 true 或 false。

#### 数据范围与约定

演示包含 1 至 18 条约束，写作 a==b 或 a!=b。允许变量相同、重复约束以及互相矛盾的约束。

#### 示例 1

输入

~~~text
a==b b==c a!=c
~~~

输出

~~~text
false
~~~

前两条等式要求 a、b、c 拥有相同值。最后一条却要求 a 和 c 不同，因此不存在满足所有约束的赋值。

### 828 盈利计划

**第 828 名 · 2 次**　·　[力扣 879](https://leetcode.cn/problems/profitable-schemes/)　·　[返回索引](#题目索引)

给定可用成员总数 n 和最低利润 minProfit。每个项目有需要的人数和可获得的利润，每名成员至多参与一个项目。统计所需人数不超过 n 且总利润达到要求的项目子集数量，结果对 1000000007 取余。

#### 输入与输出

依次分四行输入人数上限、最低利润、项目所需人数数组、利润数组，输出合格子集数对 1000000007 取余的结果。

#### 数据范围与约定

四行依次输入 1 至 100 的人数、0 至 50 的利润门槛、各项目人数和各项目利润。两数组等长，共 1 至 40 项，每项需 1 至 100 人，利润为 0 至 100。按项目下标区分方案，空集在门槛为零时也计入。

#### 示例 1

输入

~~~text
5
3
2 2
2 3
~~~

输出

~~~text
2
~~~

两项目各要两人，利润分别为二和三。在五人以内达到利润三，可以只选第二项，也可以两项都选，共两种。

### 829 下降路径最小和

**第 829 名 · 2 次**　·　[力扣 931](https://leetcode.cn/problems/minimum-falling-path-sum/)　·　[返回索引](#题目索引)

给定一个非空整数方阵，从第一行任意位置开始，每一步下降一行，列号保持不变、减少一或增加一，且不能走出边界。求抵达最后一行时所经各格数字之和的最小值。

#### 输入与输出

输入一行整数方阵，矩阵各行用分号分隔，行内空格分隔数字，输出最小下降路径和。

#### 数据范围与约定

输入一个 1 至 16 阶的正方形矩阵，每项在 −100 至 100 之间。起点与终点都计入路径和，只需返回最小和，无需返回具体路径。

#### 示例 1

输入

~~~text
2 1 3;6 5 4;7 8 9
~~~

输出

~~~text
13
~~~

可以从第一行的一出发，到第二行的五，再走到末行的七，路径和为十三。从一到四再到八同样得到十三，不存在更小路径和。

### 830 非递减数列

**第 830 名 · 2 次**　·　[力扣 665](https://leetcode.cn/problems/non-decreasing-array/)　·　[返回索引](#题目索引)

给定整数数组，最多能选择一个位置，将它改为任意整数。判断能否使整个数组按非递减顺序排列，相邻元素允许相等。

#### 输入与输出

一行输入空格分隔的整数，输出 true 或 false。

#### 数据范围与约定

课堂数组长 1 至 20，每项在 −100000 至 100000 之间。原数组已有序时可以不改。

#### 示例 1

输入

~~~text
4 2 3
~~~

输出

~~~text
true
~~~

4、2 构成逆序。首位没有更早的约束，将 4 降到 2，得到非递减的 2、2、3。

### 831 转置矩阵

**第 831 名 · 2 次**　·　[力扣 867](https://leetcode.cn/problems/transpose-matrix/)　·　[返回索引](#题目索引)

给定一个矩形整数矩阵，返回它的转置。转置矩阵的每一行对应原矩阵的一列，原先第 i 行第 j 列的元素将出现在第 j 行第 i 列。

#### 输入与输出

一行输入整数矩阵，行内用空格隔开，行间用分号隔开。输出转置后的矩阵。

#### 数据范围与约定

矩阵行列数各为 1 至 8，元素可以是任意三十二位有符号整数。每一行的元素个数必须一致。

#### 示例 1

输入

~~~text
1 2 3;4 5 6
~~~

输出

~~~text
[[1, 4], [2, 5], [3, 6]]
~~~

原矩阵有两行三列，转置后变成三行两列。第一列的一和四组成结果的第一行，其余两列以相同方式排列。

### 832 对称的二叉树

**第 832 名 · 2 次**　·　[力扣 LCR 145](https://leetcode.cn/problems/dui-cheng-de-er-cha-shu-lcof/)　·　[返回索引](#题目索引)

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

### 833 环形数组循环

**第 833 名 · 2 次**　·　[力扣 457](https://leetcode.cn/problems/circular-array-loop/)　·　[返回索引](#题目索引)

环形数组每个元素都非零，正数表示向右走相应步数，负数表示向左走。判断是否存在一个循环，循环包含至少两个不同下标，并且其中所有跳跃方向相同。越过两端后从另一侧继续。

#### 输入与输出

一行输入用空格分隔的非零整数。输出 true 或 false。

#### 数据范围与约定

演示数组长度为 1 至 36，步数允许任意非零三十二位有符号整数。整圈跳回自身不能构成有效循环。

#### 示例 1

输入

~~~text
2 -1 1 2 2
~~~

输出

~~~text
true
~~~

从下标零向右两步到下标二，再向右一步到三，最后从三向右两步回到零。这三个位置都为正，满足同向和多点要求。

### 834 二叉树的层平均值

**第 834 名 · 2 次**　·　[力扣 637](https://leetcode.cn/problems/average-of-levels-in-binary-tree/)　·　[返回索引](#题目索引)

给定二叉树，按从根到最深层的顺序返回每一层所有非空节点的平均值。每层只统计在这一层真实存在的节点。

#### 输入与输出

一行输入紧凑层序，缺失写 null。输出每层的平均值列表。

#### 数据范围与约定

层序至多 63 个位置，每个值是 32 位有符号整数。空树 [] 扩展返回空列表。

#### 示例 1

输入

~~~text
3 9 20 null null 15 7
~~~

输出

~~~text
[3.0, 14.5, 11.0]
~~~

第一层只有 3。第二层 9 与 20 的平均值是 14.5，第三层 15 与 7 的平均值是 11。

### 835 根据数字二进制下 1 的数目排序

**第 835 名 · 2 次**　·　[力扣 1356](https://leetcode.cn/problems/sort-integers-by-the-number-of-1-bits/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 根据数字二进制下 1 的数目排序](https://programmercarl.com/algo/other/1356-sort-integers-by-the-number-of-1-bits.html)

给定非负整数数组，按每项二进制表示中一的个数从少到多排序。一的数量相同时按整数值从小到大排列，返回完整数组，重复元素全部保留。

#### 输入与输出

输入一行非负整数数组，输出先按置位数、再按数值升序排列的数组。

#### 数据范围与约定

输入 1 至 64 个整数，每个数在 0 至 10000 之间。零的二进制表示没有一。结果按指定两级次序输出。

#### 示例 1

输入

~~~text
0 1 2 3 4 5 6 7 8
~~~

输出

~~~text
[0, 1, 2, 4, 8, 3, 5, 6, 7]
~~~

零排在最前面，一、二、四、八各有一个一，再排含两个一的三、五、六，最后是含三个一的七。

### 836 最低加油次数

**第 836 名 · 2 次**　·　[力扣 871](https://leetcode.cn/problems/minimum-number-of-refueling-stops/)　·　[返回索引](#题目索引)

汽车从位置零开往 target，每行驶一个单位消耗一升油，出发时有 startFuel 升。沿途各站可停车一次并取走该站全部汽油，油箱容量无限。求到达终点的最少加油次数，无法到达返回负一。

#### 输入与输出

分三行输入终点、初始油量和站点矩阵。站点按位置升序，每站写位置与储油量，用分号分隔各站，无站写 []。输出最少加油次数或负一。

#### 数据范围与约定

前两行输入 1 至 1000000000 的目标和 0 至 1000000000 的初始油量。第三行输入至多 48 个站，每站为位置及 1 至 1000000000 的储油量，位置严格递增且在起点与终点之间，无站写 []。恰好耗尽燃料时仍可到站。

#### 示例 1

输入

~~~text
100
10
10 60;20 30;30 30;60 40
~~~

输出

~~~text
2
~~~

初始十升恰好开到位置十，补六十升后最远可到七十。再在位置六十补四十升，就能到达一百。只停一次最多到七十，因此最少两次。

### 837 将每个元素替换为右侧最大元素

**第 837 名 · 2 次**　·　[力扣 1299](https://leetcode.cn/problems/replace-elements-with-greatest-element-on-right-side/)　·　[返回索引](#题目索引)

给定正整数数组，将每个元素替换为原数组中严格位于它右边的最大元素。最后一项没有右邻，替换为 −1。返回替换后的数组。

#### 输入与输出

一行输入空格分隔的正整数。输出替换后的数组。

#### 数据范围与约定

课堂数组长 1 至 20，每项为 1 至 100000。只有一项时结果为 [−1]。

#### 示例 1

输入

~~~text
17 18 5 4 6 1
~~~

输出

~~~text
[18, 6, 6, 6, 1, -1]
~~~

首项 17 右侧最大值为 18。第二项 18 右侧最大值为 6，末项 1 替换为 −1。

### 838 数组中数字出现的次数

**第 838 名 · 2 次**　·　[力扣 LCR 177](https://leetcode.cn/problems/shu-zu-zhong-shu-zi-chu-xian-de-ci-shu-lcof/)　·　[返回索引](#题目索引)

给定一个整数数组，恰好有两个不同的数分别出现一次，其余每个数都恰好出现两次。找出这两个只出现一次的数，返回顺序不限。目标是线性时间和常数辅助空间，频次表用于对照。

#### 输入与输出

输入一行整数，输出两个只出现一次的值。展示结果按从小到大排列。

#### 数据范围与约定

2 至 64 个有符号 32 位整数。两项只出现一次，其余每个值恰好出现两次。允许零和负数。

#### 示例 1

输入

~~~text
1 2 1 3 2 5
~~~

输出

~~~text
[3, 5]
~~~

1、2 分别出现两次会在异或中互相抵消，3 与 5 是两个只出现一次的数。它们在某个二进制位上一定不同。

### 839 第一个错误的版本

**第 839 名 · 2 次**　·　[力扣 278](https://leetcode.cn/problems/first-bad-version/)　·　[返回索引](#题目索引)

有从一到 n 编号的连续版本。某个版本开始出错，之后的版本全都有错。你只能通过询问某个版本是否出错来定位最早的错误版本。返回这个版本号，并尽量减少询问次数。

#### 输入与输出

第一行输入版本总数，第二行输入模拟的首个错误版本号。输出定位到的版本号。

#### 数据范围与约定

版本总数在 1 至 2147483647 之间，保证至少有一个错误版本。演示用 bad 模拟接口，所有与 bad 的比较只用于回答被查询版本是否出错。

#### 示例 1

输入

~~~text
5
4
~~~

输出

~~~text
4
~~~

五个版本中从第四版开始出错。查询第三版得到正常，候选缩至四和五，再查询第四版得到出错，于是确定首个错误版本为四。

### 840 公交路线

**第 840 名 · 2 次**　·　[力扣 815](https://leetcode.cn/problems/bus-routes/)　·　[返回索引](#题目索引)

每条公交线路按给定顺序循环运行。你从起点站出发，乘坐一辆公交车可以到达该线路上的任意站点，可以在公共站点换车。求到达目标站最少需要乘坐几辆公交车。起终点相同无需乘车，无法到达返回负一。

#### 输入与输出

四行输入每条线路的站点个数、按线路顺序拼接的全部站号、起点和目标。各项用空格分隔，无线路时前两行都写 []。输出最少乘车数。

#### 数据范围与约定

演示包含 0 至 8 条线路，每条线路有 1 至 7 个站点，站号为非负三十二位整数。允许重复线路和重复站点，起终点也可能不在线路中。

#### 示例 1

输入

~~~text
3 3
1 2 7 3 6 7
1
6
~~~

输出

~~~text
2
~~~

在一号站搭乘第一条线路到七号站，换乘第二条线路到六号站。没有直达线路，所以至少需要乘坐两辆车。

### 841 给 N x 3 网格图涂色的方案数

**第 841 名 · 2 次**　·　[力扣 1411](https://leetcode.cn/problems/number-of-ways-to-paint-n-3-grid/)　·　[返回索引](#题目索引)

用三种颜色给 n 行三列的网格逐格上色。共用一条边的两个格子必须颜色不同，对角接触没有限制。求合法涂色方案数对 1000000007 取余的结果。

#### 输入与输出

输入一行行数 n，输出 n 行三列网格的合法配色总数对 1000000007 取余的结果。

#### 数据范围与约定

输入一个 1 至 5000 的整数 n。每格都要涂色，可只用其中部分颜色。不同位置的颜色排列分别计数。

#### 示例 1

输入

~~~text
2
~~~

输出

~~~text
54
~~~

首行有六种首尾同色、六种三色全异的合法排列。前者各能接五种新行，后者各能接四种，所以两行共有六乘五加六乘四等于五十四种。

### 842 敲击计数器

**第 842 名 · 2 次**　·　[力扣 362](https://leetcode.cn/problems/design-hit-counter/)　·　[返回索引](#题目索引)

设计计数器，按时间非递减的顺序处理敲击和查询。查询时返回最近 300 秒的敲击次数，包含当前秒和之前 299 秒，同一秒多次敲击分别计数。

#### 输入与输出

一行用正整数 t 记录一次敲击，负整数 −t 表示在 t 秒查询。输出各次查询结果，空指令写 []。

#### 数据范围与约定

最多 60 项，时间戳为 1 至十亿的整数。查询只统计在它之前已经执行的敲击。

#### 示例 1

输入

~~~text
1 1 2 -300 -301
~~~

输出

~~~text
[3, 1]
~~~

第 300 秒时第 1 秒仍有效。到第 301 秒两次第 1 秒的敲击都过期，只剩第 2 秒的一次。

### 843 交点

**第 843 名 · 2 次**　·　[力扣 面试题 16.03](https://leetcode.cn/problems/intersection-lcci/)　·　[返回索引](#题目索引)

平面上给出两条闭线段，每条由两个整数坐标的端点确定。求它们的交点。如果有多个公共点，先取横坐标最小的，再取纵坐标最小的。没有交点时返回空列表。

#### 输入与输出

一行输入四对坐标，每对写横坐标、纵坐标，点间以分号分隔。前两点为第一条线段的端点。输出形如 [x, y] 的交点或 []。

#### 数据范围与约定

每个坐标为负一万至一万的整数。允许端点重合、零长度线段、平行和部分重合。坐标误差允许在百万分之一以内。

#### 示例 1

输入

~~~text
0 0;2 2;0 2;2 0
~~~

输出

~~~text
[1.0, 1.0]
~~~

两条斜线段关于横轴方向对称，交点刚好位于各自中点。两维坐标都为一，且均落在两条闭线段的范围内。

### 844 存在重复元素 III

**第 844 名 · 2 次**　·　[力扣 220](https://leetcode.cn/problems/contains-duplicate-iii/)　·　[返回索引](#题目索引)

给定一个整数数组以及非负的下标距离上限和数值差上限。判断是否存在两个不同位置，使它们的下标之差的绝对值和对应元素之差的绝对值都不超过各自上限。

#### 输入与输出

分三行输入空格分隔的数组、下标差上限和数值差上限。输出 true 或 false。

#### 数据范围与约定

演示数组包含 1 至 40 个三十二位有符号整数。两项上限为 0 至 2147483647，允许下标上限超过数组长度。差值比较使用加宽类型。

#### 示例 1

输入

~~~text
1 2 3 1
3
0
~~~

输出

~~~text
true
~~~

第一个一和最后一个一相隔三格，两个数完全相同，所以下标差不超过三且数值差为零。

### 845 左旋转字符串

**第 845 名 · 2 次**　·　[力扣 LCR 182](https://leetcode.cn/problems/zuo-xuan-zhuan-zi-fu-chuan-lcof/)　·　[返回索引](#题目索引)

给定字符串和整数 k，把开头的 k 个字符按照原顺序移到末尾，返回左旋转后的字符串。其余字符之间的顺序也要保持。

#### 输入与输出

首行输入字符串，第二行输入左移的字符数量 k。输出旋转结果。

#### 数据范围与约定

字符串包含 1 至 40 个小写字母，k 从 0 到字符串长度，允许两端的切点。

#### 示例 1

输入

~~~text
abcdefg
2
~~~

输出

~~~text
cdefgab
~~~

把 abcdefg 在第二个字符之后切开，后段 cdefg 放到前段 ab 之前，得到 cdefgab。

### 846 丑数 III

**第 846 名 · 2 次**　·　[力扣 1201](https://leetcode.cn/problems/ugly-number-iii/)　·　[返回索引](#题目索引)

将所有能被 a、b、c 中至少一个正整数整除的正整数按从小到大排列，同一个数即使满足多个条件也只列一次。给定 n，返回序列中从一开始的第 n 项。

#### 输入与输出

依次输入 n 和三个除数，各占一行，输出按数值升序且去重后的第 n 项。

#### 数据范围与约定

分四行输入 n、a、b、c，均为 1 至 1000000000 的整数。演示要求三个除数乘积不超过十的十八次方，n 乘最小除数不超过二十亿。

#### 示例 1

输入

~~~text
3
2
3
5
~~~

输出

~~~text
4
~~~

二、三、五的倍数合并后，最小三个不同的数依次是二、三、四。四是二的倍数，所以第三项为四。

### 847 三次操作后最大值与最小值的最小差

**第 847 名 · 1 次**　·　[力扣 1509](https://leetcode.cn/problems/minimum-difference-between-largest-and-smallest-value-in-three-moves/)　·　[返回索引](#题目索引)

给定整数数组，一次操作可以将任意位置改成任意整数。至多进行三次操作后，求数组最大值与最小值之差的最小可能值。

#### 输入与输出

输入一行整数数组，输出至多三次修改后的最小极差。

#### 数据范围与约定

输入一行 1 至 64 个整数，每项在 −1000000000 至 1000000000 之间。允许完全不修改，重复元素按不同位置处理。

#### 示例 1

输入

~~~text
1 5 0 10 14
~~~

输出

~~~text
1
~~~

排序得到零、一、五、十、十四。将五、十和十四改成一，剩余极差为一。五个原值互不相同，至少两项未改，极差不可能再小。

### 848 交替位二进制数

**第 848 名 · 1 次**　·　[力扣 693](https://leetcode.cn/problems/binary-number-with-alternating-bits/)　·　[返回索引](#题目索引)

给定一个正整数，判断其标准二进制表示中的每对相邻位是否都不同。不计开头的补零，只有一位时也满足交替条件。

#### 输入与输出

一行输入一个正整数，输出 true 或 false。

#### 数据范围与约定

取值为 1 至 2147483647。最高有效位之前的零不参与判断。

#### 示例 1

输入

~~~text
5
~~~

输出

~~~text
true
~~~

十进制 5 写成二进制是 101，两对相邻位均不同，因此返回 true。

### 849 最小的必要团队

**第 849 名 · 1 次**　·　[力扣 1125](https://leetcode.cn/problems/smallest-sufficient-team/)　·　[返回索引](#题目索引)

给定全部所需技能和每位候选人掌握的技能列表，请选择人数最少的团队，使每项所需技能都至少由一位成员掌握。返回所选候选人的零基下标列表。

#### 输入与输出

首行空格分隔所需技能，次行输入人数，再按编号每人一行列出技能，无技能写 []。输出最小团队成员的零基下标列表。

#### 数据范围与约定

第一行输入 1 至 10 个互异小写技能名，每个最多 16 个字母。第二行输入人数 1 至 12，再逐人各输入一行已掌握的技能，无技能写 []。个人技能不得重复且应在需求内，保证可以全部覆盖。任一最小团队均可，演示按下标升序列出。

#### 示例 1

输入

~~~text
java nodejs reactjs
3
java
nodejs
nodejs reactjs
~~~

输出

~~~text
[0, 2]
~~~

零号会 java，二号会 nodejs 与 reactjs，两人合起来覆盖三项。没有任何单人掌握全套技能，因此选零号与二号人数最少。

### 850 一周中的第几天

**第 850 名 · 1 次**　·　[力扣 1185](https://leetcode.cn/problems/day-of-the-week/)　·　[返回索引](#题目索引)

给定一个有效公历日期的日、月、年，返回它对应的英文星期全称。需要正确处理闰年二月和整百年份的闰年规则。

#### 输入与输出

分三行依次输入日、月、年。输出星期的英文名称。

#### 数据范围与约定

年份从 1971 至 2100，月份从 1 至 12，日期必须在对应月份内。英文星期名称首字母大写。

#### 示例 1

输入

~~~text
31
8
2019
~~~

输出

~~~text
Saturday
~~~

给定日期是二零一九年八月三十一日，它比同年八月三十日星期五晚一天，所以应输出 Saturday。

### 851 绝对值表达式的最大值

**第 851 名 · 1 次**　·　[力扣 1131](https://leetcode.cn/problems/maximum-of-absolute-value-expression/)　·　[返回索引](#题目索引)

给定两个等长整数数组，在任意两个下标 i 和 j 处，分别计算第一数组两值之差的绝对值、第二数组两值之差的绝对值及下标差的绝对值。求三者之和的最大值。

#### 输入与输出

分两行输入等长整数数组，输出三个绝对值之和的最大值。

#### 数据范围与约定

分两行输入等长数组，长度 2 至 64，每项在 −1000000 至 1000000 之间。两个数组使用同一对下标，允许有负数或重复值。

#### 示例 1

输入

~~~text
1 2 3 4
-1 4 5 6
~~~

输出

~~~text
13
~~~

取下标零和三，第一组差为三，第二组差为七，下标差为三，三者相加得到十三，其他下标对都不超过它。

### 852 化栈为队

**第 852 名 · 1 次**　·　[力扣 面试题 03.04](https://leetcode.cn/problems/implement-queue-using-stacks-lcci/)　·　[返回索引](#题目索引)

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

### 853 找两个和为目标值且不重叠的子数组

**第 853 名 · 1 次**　·　[力扣 1477](https://leetcode.cn/problems/find-two-non-overlapping-sub-arrays-each-with-target-sum/)　·　[返回索引](#题目索引)

给定正整数数组和正整数目标值，选择两个互不重叠的非空连续子数组，要求每个子数组之和都等于目标。求两段长度之和的最小值，不存在时返回负一。

#### 输入与输出

第一行输入正整数数组，第二行输入目标值，输出两个不重叠目标区间的最短总长度，无解输出负一。

#### 数据范围与约定

首行输入 1 至 64 个整数，每项为 1 至 1000。次行输入目标值 1 至 100000000。两段允许相邻，不能共用任何位置。

#### 示例 1

输入

~~~text
3 2 2 4 3
3
~~~

输出

~~~text
2
~~~

首尾两个三各自组成一个和为三的子数组，两段互不相交，长度和为二，已经是两个非空区间能达到的下界。

### 854 最大数值

**第 854 名 · 1 次**　·　[力扣 面试题 16.07](https://leetcode.cn/problems/maximum-lcci/)　·　[返回索引](#题目索引)

给定两个三十二位有符号整数，在不使用大小比较运算和条件判断的情况下，计算并返回两者中较大的数。两个数相等时返回该值。

#### 输入与输出

两行各输入一个整数，输出较大者。

#### 数据范围与约定

两个输入都覆盖完整三十二位有符号整数范围，允许负数、零和相等值。中间差值、和与绝对值使用更宽的整数类型。

#### 示例 1

输入

~~~text
3
7
~~~

输出

~~~text
7
~~~

第一个数三小于第二个数七，差为负四，符号位为一。因此选中第二个数七。

### 855 整理字符串

**第 855 名 · 1 次**　·　[力扣 1544](https://leetcode.cn/problems/make-the-string-great/)　·　[返回索引](#题目索引)

给定由大小写英文字母组成的字符串。反复删除相邻的同一字母的大小写组合，直到不能继续删除，返回剩余字符串。

#### 输入与输出

一行输入英文字母串。输出整理后的串，允许结果为空。

#### 数据范围与约定

输入含 1 至 40 个英文字母。两个完全相同的字符不抵消，只有大小写相反才抵消。

#### 示例 1

输入

~~~text
leEeetcode
~~~

输出

~~~text
leetcode
~~~

leEeetcode 中相邻的 e 和 E 抵消，留下的 leetcode 中没有可继续删除的组合。

### 856 稀疏数组搜索

**第 856 名 · 1 次**　·　[力扣 面试题 10.05](https://leetcode.cn/problems/sparse-array-search-lcci/)　·　[返回索引](#题目索引)

一个按字典序非递减排列的单词数组中插入了若干空字符串。查找指定非空单词在原数组中的下标，不存在返回 −1。重复时返回最左位置。

#### 输入与输出

首行单词按空格分隔，用 - 表示一个空字符串，空数组写 []。第二行给出目标。输出从零起算的下标。

#### 数据范围与约定

至多 40 项，非空单词与目标由 1 至 16 个小写字母组成。空项可以连续出现。

#### 示例 1

输入

~~~text
at - - ball - car
ball
~~~

输出

~~~text
3
~~~

第 1 和第 2 个下标为空串，ball 位于原数组下标 3，跳过的空串仍占位置。

### 857 安排会议日程

**第 857 名 · 1 次**　·　[力扣 1229](https://leetcode.cn/problems/meeting-scheduler/)　·　[返回索引](#题目索引)

给出两个人分别可参加会议的一组空闲时段和所需持续时间。请在各自的一个空闲时段内，安排一段两个人都能完整参加的会议。返回最早可行的开始和结束时间，无法安排时返回空列表。

#### 输入与输出

前两行各输入一人的时段，时段内用空格隔开起止时间，多段间用分号隔开，空列表写 []。第三行输入时长。输出 [开始, 结束] 或 []。

#### 数据范围与约定

每人演示 0 至 12 个时段，端点为非负三十二位整数，开始严格早于结束，同一人的时段互不重叠。持续时间为正整数。允许会议恰好在空闲时段末尾结束。

#### 示例 1

输入

~~~text
10 50;60 120;140 210
0 15;60 70
8
~~~

输出

~~~text
[60, 68]
~~~

两人最早的一段重叠只有五个时间单位，不能容纳八个单位。下一段共同空闲从六十开始，可以安排到六十八结束。

### 858 阶乘函数后K个零

**第 858 名 · 1 次**　·　[力扣 793](https://leetcode.cn/problems/preimage-size-of-factorial-zeroes-function/)　·　[返回索引](#题目索引)

对非负整数 x，令 f(x) 表示 x 的阶乘在十进制末尾连续零的个数。给定非负整数 k，求满足 f(x) 恰好等于 k 的不同非负整数 x 的数量。

#### 输入与输出

输入一行目标尾零数 k，输出恰好具有该尾零数的阶乘自变量个数。

#### 数据范围与约定

输入一行整数 k，范围 0 至 1000000000。零的阶乘定义为一，不含尾零。只需返回满足条件的整数数量。

#### 示例 1

输入

~~~text
5
~~~

输出

~~~text
0
~~~

从二十到二十四的阶乘都恰有四个尾零，到了二十五额外得到两个因子五，尾零直接增至六。因此没有恰好五个尾零的阶乘。

### 859 使数组互补的最少操作次数

**第 859 名 · 1 次**　·　[力扣 1674](https://leetcode.cn/problems/minimum-moves-to-make-array-complementary/)　·　[返回索引](#题目索引)

给定长度为偶数的正整数数组和上限 limit。每次可以将任一元素改成 1 至 limit 内的某个整数。若所有首尾对称位置的元素和都相等，则数组互补。求最少修改次数。

#### 输入与输出

首行输入偶数长度的正整数数组，次行输入元素上限，输出使全部镜像对之和相等的最少修改次数。

#### 数据范围与约定

第一行输入 2 至 64 个整数且个数为偶数。第二行输入 1 至 64 的整数 limit。每项都应在 1 至 limit 之间，目标和可以自由选择。

#### 示例 1

输入

~~~text
1 2 4 3
4
~~~

输出

~~~text
1
~~~

原数组两对元素之和分别为四和六，将四改为二后两对之和都变成四。原数组尚不互补，因此恰需一次。

### 860 超级洗衣机

**第 860 名 · 1 次**　·　[力扣 517](https://leetcode.cn/problems/super-washing-machines/)　·　[返回索引](#题目索引)

一排洗衣机里各有若干件衣服。每轮可选择任意多台有衣服的机器，各自同时给一台相邻机器送出一件。求使每台衣服数相同的最少轮数，无法均分则返回负一。

#### 输入与输出

一行输入各台洗衣机初始衣服数，用空格分隔。输出最少轮数。

#### 数据范围与约定

演示机器数为 1 至 32，每台初始有 0 至 10000 件衣服。每轮一台机器可以接收多件，但最多送出一件，刚收到的衣服下一轮才能送出。

#### 示例 1

输入

~~~text
1 0 5
~~~

输出

~~~text
3
~~~

三台机器各自目标为两件。最后一台必须送出三件，最少需要三轮。其中一轮中间机器可以同时向第一台转送一件，三轮就能完成。

### 861 数组拆分 I

**第 861 名 · 1 次**　·　[力扣 561](https://leetcode.cn/problems/array-partition/)　·　[返回索引](#题目索引)

将长度为偶数的整数数组分成若干对，每个位置恰好用一次。取出每一对中较小的数，返回这些数之和能够达到的最大值。

#### 输入与输出

一行输入空格分隔的偶数个整数，输出最大和。

#### 数据范围与约定

数组长度为 2 至 40 的偶数，每项为 −10000 至 10000，允许重复与负数。

#### 示例 1

输入

~~~text
1 4 3 2
~~~

输出

~~~text
4
~~~

排序得到 1、2、3、4，按相邻位置配对后较小值为 1 和 3，总和是 4。

### 862 迷宫 III

**第 862 名 · 1 次**　·　[力扣 499](https://leetcode.cn/problems/the-maze-iii/)　·　[返回索引](#题目索引)

迷宫中的球可以向下、左、右、上滚动，分别记为 d、l、r、u。球开始滚动后直到遇墙或落入洞中才停止。求抵达洞口经过格数最少的指令串，距离相同取字典序最小者。无法落入洞时返回 impossible。

#### 输入与输出

第一行输入零一矩阵，行内空格、行间分号。第二、三行分别输入球与洞口的行号和列号。输出指令字符串或 impossible。

#### 数据范围与约定

演示迷宫行列各为 1 至 5，零表示空地，一表示墙。起点和洞口是两个不同的空格，坐标从零开始。不能发出使球原地不动的指令。

#### 示例 1

输入

~~~text
0 0 0 0 0;1 1 0 0 1;0 0 0 0 0;0 1 0 0 1;0 1 0 0 0
4 3
0 1
~~~

输出

~~~text
lul
~~~

球向左滚动一步，再向上滚动四步，最后向左一步落洞。另一条先向上的路线也经过六格，但指令以 u 开头，字典序晚于以 l 开头的路线。

### 863 每台机器的进程平均运行时间

**第 863 名 · 1 次**　·　[力扣 1661](https://leetcode.cn/problems/average-time-of-process-per-machine/)　·　[返回索引](#题目索引)

榜单题名为「Average Time of Process per Machine」（1661）。

一张活动表记录每台机器上各进程的开始和结束时间。每个进程都在同一台机器上开始并结束。按机器分别计算各进程运行时长的平均值，以秒为单位保留三位小数，结果按机器编号升序排列。

#### 输入与输出

一行输入事件矩阵，行间分号，行内依次为空格分隔的机器号、进程号、事件类型和毫秒时间戳。零表示开始，一表示结束，空表写 []。输出机器号及三位小数的平均秒数。

#### 数据范围与约定

演示最多 32 条事件，机器编号为 0 至 32，进程编号、时间戳为非负三十二位整数。每组机器与进程恰好有一次开始和一次结束，结束必须晚于开始。输入顺序不限，半毫秒向上取整。

#### 示例 1

输入

~~~text
0 1 1 3000;1 1 0 5;0 0 0 0;0 1 0 1000;1 1 1 650;0 0 1 1000
~~~

输出

~~~text
[0 1.500, 1 0.645]
~~~

零号机器的两个进程分别用时一千和两千毫秒，平均一点五秒。一号机器的进程用时六百四十五毫秒，所以显示为 0.645 秒。

### 864 魔术索引

**第 864 名 · 1 次**　·　[力扣 面试题 08.03](https://leetcode.cn/problems/magic-index-lcci/)　·　[返回索引](#题目索引)

给定一个按非递减顺序排列的整数数组，求最小的满足元素值恰好等于其下标的位置。下标从零开始，若不存在则返回 −1。

#### 输入与输出

一行输入空格分隔的有序整数，输出最小魔术索引。

#### 数据范围与约定

包含 1 至 40 个有符号 32 位整数，允许重复，可能有多个魔术索引。

#### 示例 1

输入

~~~text
-1 0 2 2 4
~~~

输出

~~~text
2
~~~

位置 0 对应 −1，位置 1 对应 0，位置 2 首次出现值和下标相等，故返回 2。

### 865 形成目标数组的子数组最少增加次数

**第 865 名 · 1 次**　·　[力扣 1526](https://leetcode.cn/problems/minimum-number-of-increments-on-subarrays-to-form-a-target-array/)　·　[返回索引](#题目索引)

初始数组长度与目标数组相同且全为零。每次可以选择一段非空连续下标，将这段中的每个数都增加一。求把初始数组变为目标正整数数组所需的最少操作次数。

#### 输入与输出

输入一行目标正整数数组，输出从全零数组逐段加一达到目标的最少次数。

#### 数据范围与约定

输入 1 至 64 个目标高度，每项在 1 至 100000 之间。每轮只增加选中的连续一段，同一段允许重复选择。

#### 示例 1

输入

~~~text
1 2 3 2 1
~~~

输出

~~~text
3
~~~

先给整个数组加一，再给中间三个位置加一，最后只给中间的峰顶加一。最大目标值为三，少于三次无法达到。

### 866 数组列表中的最大距离

**第 866 名 · 1 次**　·　[力扣 624](https://leetcode.cn/problems/maximum-distance-in-arrays/)　·　[返回索引](#题目索引)

给定多个非空且分别按非递减顺序排列的整数数组。从两个不同数组中各选一个整数，定义距离为两数之差的绝对值。求所有合法选择的最大距离。

#### 输入与输出

首行输入数组数，随后每行输入一个非空非递减整数数组，各数组可以不等长，输出不同数组间最大距离。

#### 数据范围与约定

第一行输入数组数 2 至 32，随后每个数组独占一行，各有 1 至 32 项且长度可以不同。每个数为 −10000 至 10000 之间的整数，允许重复。

#### 示例 1

输入

~~~text
3
1 2 3
4 5
1 2 3
~~~

输出

~~~text
4
~~~

可以从第一组取一，从第二组取五，距离为四。所有数字都在一到五之间，所以不存在更大的距离。

### 867 长按键入

**第 867 名 · 1 次**　·　[力扣 925](https://leetcode.cn/problems/long-pressed-name/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 长按键入](https://programmercarl.com/algo/other/0925-long-pressed-name.html)

键入姓名时，每个字符可能因长按而连续输入多次，但至少出现一次且不能改变顺序。给定姓名与键入结果，判断它是否可能由长按造成。

#### 输入与输出

第一行输入原姓名，第二行输入键入串，输出 true 或 false。

#### 数据范围与约定

两行都由 1 至 40 个小写字母组成。姓名中本来就可能包含连续相同字符。

#### 示例 1

输入

~~~text
alex
aaleex
~~~

输出

~~~text
true
~~~

alex 中的 a 和 e 都额外输入了一次，得到 aaleex，其余字母顺序不变。

### 868 兰顿蚂蚁

**第 868 名 · 1 次**　·　[力扣 面试题 16.22](https://leetcode.cn/problems/langtons-ant-lcci/)　·　[返回索引](#题目索引)

一只蚂蚁在全白的无限棋盘上朝右出发。每步若当前格为白色就右转九十度并涂黑，若为黑色则左转九十度并涂白，随后前进一步。返回走完指定步数后包含所有访问位置的最小矩形，用方向字母覆盖蚂蚁所在格。

#### 输入与输出

一行输入步数，输出按从上到下顺序排列的字符串列表，每个字符串表示一行。

#### 数据范围与约定

演示步数为 0 至 32。白格写下划线，黑格写 X，朝右、下、左、上分别写 R、D、L、U。最小矩形包括最后到达但尚未翻色的格子。

#### 示例 1

输入

~~~text
2
~~~

输出

~~~text
[_X, LX]
~~~

第一步向下，第二步朝左。两个经过并翻色的格子都在右列，终点在左下角，朝向用 L 覆盖。

### 869 好数对的数目

**第 869 名 · 1 次**　·　[力扣 1512](https://leetcode.cn/problems/number-of-good-pairs/)　·　[返回索引](#题目索引)

给定整数数组，统计有多少对下标满足前一个下标严格小于后一个，且这两个位置上的数值相同。返回满足条件的下标对数量。

#### 输入与输出

输入一行空格分隔的整数，输出好数对的数量。

#### 数据范围与约定

课堂输入含 1 至 24 项，值为 1 至 100。相同数值的不同位置应分别计算。

#### 示例 1

输入

~~~text
1 2 3 1 1 3
~~~

输出

~~~text
4
~~~

三个 1 可以组成三对，两个 3 再组成一对，2 没有相同伙伴，总共四对。

### 870 最大休假天数

**第 870 名 · 1 次**　·　[力扣 568](https://leetcode.cn/problems/maximum-vacation-days/)　·　[返回索引](#题目索引)

最初位于零号城市。每周开始可以留在当前城市，或乘一次直达航班去另一城市，随后在所在城市度过整周，获得该市当周可用的休假天数。给定有向航班表和各城市每周休假表，求全部周的最大休假总天数。

#### 输入与输出

首行输入零一航班方阵，次行输入城市乘周数的休假矩阵，行内用空格、行间用分号，输出最多休假总天数。

#### 数据范围与约定

两行分别输入航班方阵和休假矩阵，分号分行。城市数为 1 至 10，周数为 1 至 16。航班第 i 行第 j 列为一表示能从 i 到 j，对角线为零。休假表每行对应城市、每列对应一周，数值为 0 至 7。第一周也可出发。

#### 示例 1

输入

~~~text
0 1 1;1 0 1;1 1 0
1 3 1;6 0 1;3 3 1
~~~

输出

~~~text
10
~~~

三座城市彼此直达，首周去一号城市休六天，次周去二号城市休三天，最后去零号城市休一天。每周都取得当周最大值，合计十天。

### 871 你能从盒子里获得的最大糖果数

**第 871 名 · 1 次**　·　[力扣 1298](https://leetcode.cn/problems/maximum-candies-you-can-get-from-boxes/)　·　[返回索引](#题目索引)

若干盒子中装有糖果、钥匙和其他盒子。给定初始持有的盒子以及每个盒子的开锁状态，只有持有且已解锁的盒子才能打开。打开后能得到其中的糖果、钥匙和盒子。求最多可以得到多少颗糖果。

#### 输入与输出

五行依次为零一开锁状态、一一对应的糖果数、钥匙关系、包含关系、初始盒号。关系写为来源盒号和目标盒号，关系间分号分隔。开锁记一，列表用空格隔开，空表写 []。输出糖果总数。

#### 数据范围与约定

演示有 1 至 10 个盒子，编号从零起。每盒糖果为 1 至 1000 颗。钥匙关系最多 24 条，包含关系最多 10 条，每盒至多被一个其他盒子包含。初始可为空，同一盒子的糖果只能取一次。

#### 示例 1

输入

~~~text
1 0 1 0
7 5 4 100
2 1
0 1;0 2;1 3
0
~~~

输出

~~~text
16
~~~

先打开零号盒获得七颗糖和两个盒子。二号盒已经解锁，里面的钥匙可打开一号盒。三号盒仍被锁住，所以总数为七加四再加五。

### 872 你可以获得的最大硬币数目

**第 872 名 · 1 次**　·　[力扣 1561](https://leetcode.cn/problems/maximum-number-of-coins-you-can-get/)　·　[返回索引](#题目索引)

给定 3n 堆硬币。每轮任选剩余三堆，第一人取最多的一堆，你取第二多的，第三人取剩下一堆。重复至取完，求你能获得的最大硬币总数。

#### 输入与输出

一行输入各堆硬币数量，输出能获得的最大总数。

#### 数据范围与约定

课堂包含 3 至 30 堆，堆数为三的倍数，每堆 1 至 10000 枚，允许相等。

#### 示例 1

输入

~~~text
2 4 1 2 7 8
~~~

输出

~~~text
9
~~~

先选 8、7、1 得到 7，再选 4、2、2 得到 2，总计 9 枚。

### 873 将二叉搜索树变平衡

**第 873 名 · 1 次**　·　[力扣 1382](https://leetcode.cn/problems/balance-a-binary-search-tree/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 将二叉搜索树变平衡](https://programmercarl.com/algo/other/1382-balance-a-binary-search-tree.html)

给定严格二叉搜索树，返回一棵键集合完全相同的高度平衡搜索树。要求每个节点的左右子树高度之差不超过一。课件统一选择靠右的中位数为根。

#### 输入与输出

一行紧凑层序，缺失位置写 null，空树写 []。输出平衡树的紧凑层序。

#### 数据范围与约定

层序至多 63 个位置，键互不相同且在 −10000 至 10000，空树返回空树。

#### 示例 1

输入

~~~text
1 null 2 null 3 null 4
~~~

输出

~~~text
[3, 2, 4, 1]
~~~

原树从 1 到 4 只有右孩子。选择 3 为根，再用 2 承接左侧的 1，根的两侧高度差变为一。

### 874 边框着色

**第 874 名 · 1 次**　·　[力扣 1034](https://leetcode.cn/problems/coloring-a-border/)　·　[返回索引](#题目索引)

给定颜色矩阵和一个指定位置。由上下左右相邻的同色格子构成连通块。将指定位置所在连通块的边框改为给定新颜色，内部和其他连通块保持不变，返回修改后的矩阵。边框格至少有一侧在矩阵外或属于不同颜色。

#### 输入与输出

第一行输入矩阵，行内空格、行间分号。随后三行依次输入起点行、列和新颜色。输出着色后的矩阵。

#### 数据范围与约定

演示矩阵的行列数各为 1 至 6，颜色取 1 至 1000。行列坐标从零开始，允许新颜色与原颜色相同。

#### 示例 1

输入

~~~text
1 1 1;1 1 1;1 1 1
1
1
2
~~~

输出

~~~text
[[2, 2, 2], [2, 1, 2], [2, 2, 2]]
~~~

九个格子原本同色。四周八格至少有一边在矩阵外，因此都要涂成二。正中心四邻都在同一连通块，保持原色。

### 875 根据二叉树创建字符串

**第 875 名 · 1 次**　·　[力扣 606](https://leetcode.cn/problems/construct-string-from-binary-tree/)　·　[返回索引](#题目索引)

将二叉树按先序转换为括号字符串，节点值后依次用括号包住左右子树。省略所有不影响唯一还原的空括号，只有右孩子时须保留空左括号。

#### 输入与输出

一行输入紧凑层序，缺失位置写 null。输出紧凑的括号表示。

#### 数据范围与约定

至多 63 个层序位置，值在 −1000 至 1000。空树 [] 扩展输出空串。

#### 示例 1

输入

~~~text
1 2 3 null 4
~~~

输出

~~~text
1(2()(4))(3)
~~~

节点 2 只有右孩子 4，需写成 2()(4) 才能与只有左孩子的情况区分，右侧叶子 3 只写数字。

### 876 编码最短长度的字符串

**第 876 名 · 1 次**　·　[力扣 471](https://leetcode.cn/problems/encode-string-with-shortest-length/)　·　[返回索引](#题目索引)

把小写字符串编码成最短形式。小写字母可直接保留，重复片段可以写为 k[片段编码]，表示将括号内的内容重复 k 次，允许嵌套和拼接。返回任一能够还原原串的最短编码。

#### 输入与输出

输入一行非空小写字符串，输出任一最短合法编码，不变短时输出原串。

#### 数据范围与约定

输入 1 至 32 个小写英文字母。重复次数是至少为二且无前导零的十进制整数，方括号及数字均计入长度。若无法缩短则保留原文，同样短的有效答案任选。

#### 示例 1

输入

~~~text
aaaaa
~~~

输出

~~~text
5[a]
~~~

原串由五个 a 组成，写成 5[a] 只占四个字符。任何重复编码都至少需要一位数字、两个括号和一个字母，因此不能更短。

### 877 播放列表的数量

**第 877 名 · 1 次**　·　[力扣 920](https://leetcode.cn/problems/number-of-music-playlists/)　·　[返回索引](#题目索引)

共有 n 首不同的歌，要生成长度为 goal 的有序播放列表，每首歌至少出现一次。再次播放同一首歌之前必须已经播放过至少 k 首其他歌曲。求满足要求的列表数对 1000000007 取余的结果。

#### 输入与输出

分别输入歌曲数、播放长度和最小间隔，每项一行，输出合法列表数量对 1000000007 取余的结果。

#### 数据范围与约定

分三行输入歌曲总数 n、列表长度 goal 和间隔 k，满足 1 ≤ n ≤ goal ≤ 100 且 0 ≤ k < n。不同播放顺序分别计数。

#### 示例 1

输入

~~~text
2
3
1
~~~

输出

~~~text
2
~~~

两首歌轮流播放三次才能让同一首歌之间至少间隔一首。可以甲乙甲，也可以乙甲乙，共有两种。

### 878 我能赢吗

**第 878 名 · 1 次**　·　[力扣 464](https://leetcode.cn/problems/can-i-win/)　·　[返回索引](#题目索引)

两名玩家轮流从一到最大可选数之间取一个未使用的整数，加入双方共享的累计和。谁先让累计和达到或超过给定目标谁获胜。两人都采用最优策略时，判断先手能否保证获胜。

#### 输入与输出

首行输入最大可选数，次行输入目标和，先手能保证获胜时输出 true，否则输出 false。

#### 数据范围与约定

第一行输入最大可选数 1 至 12，第二行输入目标和 0 至 300。初始累计和为零，目标为零时先手直接胜。全部数之和仍不够时先手不能获胜。

#### 示例 1

输入

~~~text
4
5
~~~

输出

~~~text
false
~~~

数字一到四、目标为五。无论先手选择哪个数，后手都能选择与它凑成五的另一个数，所以先手无法保证获胜。

### 879 大样本统计

**第 879 名 · 1 次**　·　[力扣 1093](https://leetcode.cn/problems/statistics-from-a-large-sample/)　·　[返回索引](#题目索引)

一组样本的取值为零到二百五十五之间的整数。给出各值的出现次数，依次返回最小值、最大值、算术平均数、中位数和众数。偶数个样本的中位数等于排序后居中两数的平均值。

#### 输入与输出

一行输入稀疏频数表，每项为空格分隔的取值与频数，项间用分号隔开。输出五个浮点数，依次表示最小值、最大值、平均数、中位数、众数。

#### 数据范围与约定

样本总数为 1 至 1000000000。演示最多 128 行，每个输入值只出现一行，频数为正，保证只有一个众数。未给出的值频数为零，结果允许百万分之一误差。

#### 示例 1

输入

~~~text
0 1;1 3;2 2
~~~

输出

~~~text
[0.0, 2.0, 1.1666666666666667, 1.0, 1.0]
~~~

零出现一次，一出现三次，二出现两次。六个数之和为七，中间两个数都是一，众数也是一。最小值为零，最大值为二。

### 880 小张刷题计划

**第 880 名 · 1 次**　·　[力扣 LCP 12](https://leetcode.cn/problems/xiao-zhang-shua-ti-ji-hua/)　·　[返回索引](#题目索引)

给定每道题的用时数组和可用天数 m，必须按原顺序完成全部题目。每天可以请人帮忙做至多一道题，被帮助的题不计入自己的当天耗时。求所有安排中自己最忙的一天的耗时最小可以是多少。

#### 输入与输出

第一行输入按顺序排列的用时数组，第二行输入天数，输出自己单日最大用时的最小值。

#### 数据范围与约定

第一行输入 1 至 32 个正整数，每题耗时为 1 至 10000。第二行输入 1 至 1000 的天数，允许某天不做题。每日负责的题在原序列中连续。

#### 示例 1

输入

~~~text
1 2 3 3
2
~~~

输出

~~~text
3
~~~

前一天做一、二、三并请人完成三，自己耗时三。后一天只安排最后一题并请人完成，自己耗时零。所有切分中每天最多耗时无法低于三。

### 881 两整数之和

**第 881 名 · 1 次**　·　[力扣 371](https://leetcode.cn/problems/sum-of-two-integers/)　·　[返回索引](#题目索引)

给两个整数，不使用加法或减法运算符计算它们的和。按三十二位补码解释运算结果，若数学和超出有符号范围，仅保留低三十二位并转回有符号整数。

#### 输入与输出

分两行各输入一个整数，输出它们的三十二位有符号和。

#### 数据范围与约定

演示支持任意两个三十二位有符号整数。位运算严格限制在三十二位内，最高位是符号位。

#### 示例 1

输入

~~~text
5
3
~~~

输出

~~~text
8
~~~

五的二进制低三位是一零一，三为零一一。先异或得到六，最低位产生的进位为二，继续合并最终得到八。

### 882 验证外星语词典

**第 882 名 · 1 次**　·　[力扣 953](https://leetcode.cn/problems/verifying-an-alien-dictionary/)　·　[返回索引](#题目索引)

一门外星语言也使用二十六个小写英文字母，但字母先后次序由给定排列决定。判断一组单词是否按外星字典序非递减排列。若一个词是另一个词的前缀，较短的应当排在前面。

#### 输入与输出

第一行输入空格分隔的单词，第二行输入从小到大的外星字母表。输出 true 或 false。

#### 数据范围与约定

演示 1 至 16 个小写单词，每个长度 1 至 16。字母表恰好是二十六个小写英文字母的一个排列，允许相同单词相邻出现。

#### 示例 1

输入

~~~text
hello leetcode
hlabcdefgijkmnopqrstuvwxyz
~~~

输出

~~~text
true
~~~

首个不同字符为 h 与 l。外星顺序中 h 早于 l，所以 hello 应当排在 leetcode 之前，给出的顺序符合要求。

### 883 单词频率

**第 883 名 · 1 次**　·　[力扣 面试题 16.02](https://leetcode.cn/problems/words-frequency-lcci/)　·　[返回索引](#题目索引)

给定一本书的单词序列，依次查询若干单词在书中出现的次数。设计可重复查询的统计方法，按顺序返回每次查询结果，未出现的单词返回零。

#### 输入与输出

第一行输入全书单词，第二行输入查询单词，以空格分隔，空序列写 []。输出计数列表。

#### 数据范围与约定

课堂每行至多 40 个单词，每个词由 1 至 16 个小写字母组成，允许重复查询。

#### 示例 1

输入

~~~text
i have a pen have
have a you have
~~~

输出

~~~text
[2, 1, 0, 2]
~~~

书中出现两次 have、一次 a，没有 you。再次查询 have 时书中内容不变，仍然回答 2。

### 884 K 次串联后最大子数组之和

**第 884 名 · 1 次**　·　[力扣 1191](https://leetcode.cn/problems/k-concatenation-maximum-sum/)　·　[返回索引](#题目索引)

将给定整数数组按原顺序连续拼接 k 次。可以在拼接后的数组中选择一段连续子数组，也可选择和为零的空段。求能得到的最大和，最后将它对 1000000007 取余。

#### 输入与输出

首行输入整数数组，次行输入拼接次数，输出最大连续子数组和对 1000000007 取余的结果。

#### 数据范围与约定

第一行输入 1 至 64 个整数，每项范围 −10000 至 10000。第二行输入重复次数 1 至 100000。必须先比较真实的子数组和，再取模返回。

#### 示例 1

输入

~~~text
1 2
3
~~~

输出

~~~text
9
~~~

数组一、二连续出现三次，全部元素为正，整个序列的和等于三乘三，最大值为九。

### 885 部门工资前三高的所有员工

**第 885 名 · 1 次**　·　[力扣 185](https://leetcode.cn/problems/department-top-three-salaries/)　·　[返回索引](#题目索引)

给出部门和员工两张表。每个部门中，工资属于本部门从高到低前三个不同工资档次的员工都应入选。请返回这些员工的部门名、姓名和工资。同一档的并列者全部保留。

#### 输入与输出

五行分别输入部门编号、部门名、员工姓名、工资、员工所属部门编号。每行各项用空格分隔，空列表写 []。输出每项包含部门名、姓名、工资的列表。

#### 数据范围与约定

演示 1 至 8 个部门，编号是 1 至 100 的互异整数，员工数 0 至 20。名称各为 1 至 16 个英文字母，工资是非负三十二位整数。员工按输入顺序编号，结果按部门号、员工号升序排列。

#### 示例 1

输入

~~~text
2 1
Sales IT
Joe Henry Sam Max Janet Randy Will
85000 80000 60000 90000 69000 85000 70000
1 2 2 1 1 1 1
~~~

输出

~~~text
[IT Joe 85000, IT Max 90000, IT Randy 85000, IT Will 70000, Sales Henry 80000, Sales Sam 60000]
~~~

IT 部门的工资档次为九万、八万五千、七万和六万九千。八万五千的两位员工都入选，六万九千被排除。Sales 仅两档，全部入选。

### 886 二叉树的最近公共祖先 II

**第 886 名 · 1 次**　·　[力扣 1644](https://leetcode.cn/problems/lowest-common-ancestor-of-a-binary-tree-ii/)　·　[返回索引](#题目索引)

给定值互异的二叉树和两个不同的目标节点。目标可能不在树中。若两者都存在，返回它们最深的公共祖先，节点可作自身祖先。否则返回空。

#### 输入与输出

首行紧凑层序，缺失写 null，空树写 []。次行两个目标值，用空格分隔。输出节点值或 null。

#### 数据范围与约定

至多 63 个层序位置，所有值为有符号 32 位整数。树中节点值唯一，目标值不同。

#### 示例 1

输入

~~~text
3 5 1 6 2 0 8 null null 7 4
5 4
~~~

输出

~~~text
5
~~~

节点 5 本身就是目标之一，另一个目标 4 位于它的子树内，因此 5 同时是两个目标最近的公共祖先。

### 887 二叉树的最近公共祖先 III

**第 887 名 · 1 次**　·　[力扣 1650](https://leetcode.cn/problems/lowest-common-ancestor-of-a-binary-tree-iii/)　·　[返回索引](#题目索引)

给出同一棵二叉树中的两个不同节点。每个节点保存父指针，解法只接收这两个节点。返回它们最深的公共祖先，节点本身也算祖先。

#### 输入与输出

首行输入紧凑层序，空位用 null。第二行给两个目标值用于定位。适配器建立父指针，输出祖先的值。

#### 数据范围与约定

至多 63 个层序位置，节点值为互不相同的有符号 32 位整数。两个目标都必须在树中。

#### 示例 1

输入

~~~text
3 5 1 6 2 0 8 null null 7 4
6 4
~~~

输出

~~~text
5
~~~

6 的上行路径为 6、5、3，4 的上行路径为 4、2、5、3。最低的共有节点为 5。

### 888 二叉树的最近公共祖先 IV

**第 888 名 · 1 次**　·　[力扣 1676](https://leetcode.cn/problems/lowest-common-ancestor-of-a-binary-tree-iv/)　·　[返回索引](#题目索引)

榜单题名为「Lowest Common Ancestor of a Binary Tree IV」（1676）。

给出一棵二叉树和多个互不相同的目标节点。所有目标都在树内，返回它们最深的公共祖先。节点也可视为自己的祖先，只有一个目标时返回该目标。

#### 输入与输出

第一行紧凑层序，空位写 null。第二行给出以空格分隔的目标值，输出最近公共祖先的值。

#### 数据范围与约定

至多 63 个层序位置，节点值为互不相同的有符号 32 位整数。目标列表非空且各目标存在。

#### 示例 1

输入

~~~text
3 5 1 6 2 0 8 null null 7 4
6 7 4
~~~

输出

~~~text
5
~~~

6 在 5 的左侧，7 与 4 都在 5 的右侧。三个目标共同汇合在 5，无法再向下缩小范围。

### 889 二叉树中的最长交错路径

**第 889 名 · 1 次**　·　[力扣 1372](https://leetcode.cn/problems/longest-zigzag-path-in-a-binary-tree/)　·　[返回索引](#题目索引)

从二叉树任意节点开始，第一步可选左孩子或右孩子，此后每步必须向与上一步相反的方向走到孩子。返回最长交错路径经过的边数。

#### 输入与输出

一行输入紧凑层序，空位写 null。输出最长交错路径长度。

#### 数据范围与约定

至多 63 个层序位置，节点值为 1 至 100。单节点的路径长为零，空树 [] 也约定为零。

#### 示例 1

输入

~~~text
1 null 2 3 null null 4
~~~

输出

~~~text
3
~~~

从 1 开始先右到 2，再左到 3，最后右到 4，方向交替且共走过三条边。

### 890 网络爬虫

**第 890 名 · 1 次**　·　[力扣 1236](https://leetcode.cn/problems/web-crawler/)　·　[返回索引](#题目索引)

离线模拟网页解析器，每个网页的所有链接均已由输入给出。请从起始网页出发，只沿主机名与起点完全相同的链接访问，返回所有能访问到的网址，包括起点。每个网址只保留一次，按输入顺序展示。

#### 输入与输出

第一行输入以空格分开的完整网址，第二行输入链接矩阵，每行用两个从零起的页面编号表示来源和目标，行间分号分隔，无链接写 []。第三行输入起点编号。输出站内可达网址列表。

#### 数据范围与约定

演示用 1 至 12 个互异的 http 网址，主机只含小写字母、数字、点和连字符，路径可含小写字母、数字、斜线、下划线、点和连字符。每个网址最多 80 字符，无端口或查询参数。最多 24 条链接，允许重边和环，完全不联网。

#### 示例 1

输入

~~~text
http://a.io http://a.io/b http://a.io.net http://a.io/c
0 1;0 2;2 3
0
~~~

输出

~~~text
[http://a.io, http://a.io/b]
~~~

从零号页面可以到达同站的一号页面。二号页面的主机虽以相同文字开头，但不是同一主机，因此跳过，也不能借它到达三号页面。

### 891 重新格式化字符串

**第 891 名 · 1 次**　·　[力扣 1417](https://leetcode.cn/problems/reformat-the-string/)　·　[返回索引](#题目索引)

给定只含小写英文字母和十进制数字的字符串，重新排列全部字符，使相邻位置的字符类型都不同。无法做到则返回空串，存在多解时可返回任一合法排列。

#### 输入与输出

输入一行字符串。课件按各类原顺序输出，数量相同时字母在前，无解输出空串。

#### 数据范围与约定

长度为 1 至 40，允许重复字符，不能漏掉任何字符。只有一个字符时也算满足条件。

#### 示例 1

输入

~~~text
a0b1c2
~~~

输出

~~~text
a0b1c2
~~~

a、b、c 和 0、1、2 各有三个，按字母先行并保持各自内部次序，可以得到 a0b1c2。

### 892 安排电影院座位

**第 892 名 · 1 次**　·　[力扣 1386](https://leetcode.cn/problems/cinema-seat-allocation/)　·　[返回索引](#题目索引)

电影院每排十个座位，三与四、七与八之间有过道。每组家庭需要相邻的四个座位，只有两人坐过道左侧、两人坐右侧时才允许跨过道。已预订的座位不可用，求最多还能安排多少组家庭。

#### 输入与输出

第一行输入排数，第二行输入预订矩阵。每个座位写排号与座号，多项用分号隔开，无预订写 []。输出最多家庭组数。

#### 数据范围与约定

排数为 1 至 1000000000，座位编号为 1 至 10。演示最多 32 条预订，座位不重复。每排可以选二至五、四至七或六至九这三个座位区间。

#### 示例 1

输入

~~~text
3
1 2;1 3;1 8;2 6;3 1;3 10
~~~

输出

~~~text
4
~~~

第一排只有中间四个位置可供一组，第二排可以用左侧一组。第三排仅一号和十号被预订，左右各能放一组，所以共四组。

### 893 路径交叉

**第 893 名 · 1 次**　·　[力扣 335](https://leetcode.cn/problems/self-crossing/)　·　[返回索引](#题目索引)

从原点向北行走给定的第一段距离，随后依次向西、向南、向东，再重复这个方向顺序，每步都在前一步基础上左转九十度。判断路径是否与自己相交。触及较早线段的端点或发生重叠也算相交，相邻两段的正常连接点除外。

#### 输入与输出

一行输入各段依次行走的正整数距离，空格分隔。输出 true 或 false。

#### 数据范围与约定

演示包含 1 至 32 段距离，每项为正三十二位整数。距离和累计坐标使用宽整数，避免多段相加溢出。

#### 示例 1

输入

~~~text
2 1 1 2
~~~

输出

~~~text
true
~~~

依次北行两步、西行一步、南行一步和东行两步。最后一段经过原点正上方一格，与最初的北向线段相交。

### 894 TinyURL 的加密与解密

**第 894 名 · 1 次**　·　[力扣 535](https://leetcode.cn/problems/encode-and-decode-tinyurl/)　·　[返回索引](#题目索引)

设计短网址的编码与解码过程。先依次为一批原网址生成短链接，保存本次会话中的映射。再按给定的请求顺序解码此前生成的短链接，返回还原出的完整网址。不同方案的短码可以不同。

#### 输入与输出

第一行是空格分隔的完整网址，第二行是要解码的短链接对应的输入编号序列，无请求写 []。输出按请求顺序还原的网址列表。

#### 数据范围与约定

演示 1 至 24 个以 http 或 https 开头的原网址，每个长度至多 80，允许重复。解码请求 0 至 32 次，编号从零开始，可重复。仅在本地操作字符串，不访问任何网络。短码用于索引，不提供保密性。

#### 示例 1

输入

~~~text
https://a.io/x http://b.io https://a.io/x
2 0 2
~~~

输出

~~~text
[https://a.io/x, https://a.io/x, https://a.io/x]
~~~

先为三个地址编码，再按二、零、二的次序解码。最后一个网址和首个相同，无论为它们分配相同还是不同的短码，三次都必须还原出相同原文。

### 895 吃掉 N 个橘子的最少天数

**第 895 名 · 1 次**　·　[力扣 1553](https://leetcode.cn/problems/minimum-number-of-days-to-eat-n-oranges/)　·　[返回索引](#题目索引)

有 n 个橘子，每天可任选一种合法操作。吃掉一个，或在数量能被二整除时吃掉一半，或在数量能被三整除时吃掉三分之二。求吃完全部橘子需要的最少天数。

#### 输入与输出

输入一行橘子总数 n，输出吃完所需的最少天数。

#### 数据范围与约定

输入一个 1 至 2000000000 的整数，每天只能做一种操作。按比例吃时必须先满足整除条件，不允许对份数进行四舍五入。

#### 示例 1

输入

~~~text
10
~~~

输出

~~~text
4
~~~

十个先吃一个变为九个，再两次各吃三分之二变成三个和一个，最后吃完剩下的一个，共四天。前三天最多只能降到一个。

### 896 一月有多少天

**第 896 名 · 1 次**　·　[力扣 1118](https://leetcode.cn/problems/number-of-days-in-a-month/)　·　[返回索引](#题目索引)

给定公历年份和月份，返回该年该月的天数。公历规定通常每四年有一个闰年，整百年份只有能被四百整除时才是闰年。闰年二月有二十九天。

#### 输入与输出

分两行输入年份和月份，输出当月天数。

#### 数据范围与约定

年份为 1583 至 9999，月份为 1 至 12，使用公历规则。十二月之后进入下一年一月，月份编号始终从一开始。

#### 示例 1

输入

~~~text
2000
2
~~~

输出

~~~text
29
~~~

二零零零年能够被四百整除，属于整百年份中的闰年，所以这一年的二月有二十九天。

### 897 得到山形数组的最少删除次数

**第 897 名 · 1 次**　·　[力扣 1671](https://leetcode.cn/problems/minimum-number-of-removals-to-make-mountain-array/)　·　[返回索引](#题目索引)

从给定数组中删除一些元素，保留其他元素原有的相对顺序。希望剩下至少三项，先严格递增到一个内部峰顶，再严格递减。求最少删除次数。

#### 输入与输出

输入一行正整数数组，输出使保留序列成为严格山形所需的最少删除次数。

#### 数据范围与约定

输入 3 至 48 个整数，每项在 1 至 1000000000 之间。保证能够选出一段严格上升后严格下降的子序列。峰顶两侧都不能为空，相等元素不能连续保留在斜坡上。

#### 示例 1

输入

~~~text
2 1 1 5 6 2 3 1
~~~

输出

~~~text
3
~~~

可以留下 1、5、6、3、1，删去三项。以六为峰顶的两侧最长长度均为三且共用峰顶，最多保留五项，其他位置也无法保留更多。

### 898 数组中的字符串匹配

**第 898 名 · 1 次**　·　[力扣 1408](https://leetcode.cn/problems/string-matching-in-an-array/)　·　[返回索引](#题目索引)

给定若干互不相同的小写单词，找出其中所有作为另一个单词连续子串的单词。一个词即使出现在多个更长词中也只返回一次，不能用自己作为匹配文本。

#### 输入与输出

输入一行以空格分隔的不同小写单词，输出能在其他单词中连续出现的单词列表，按原输入次序排列。

#### 数据范围与约定

输入一行 1 至 24 个互异的小写英文字母串，每个长度 1 至 30，用空格分隔。原题允许任意顺序，演示按输入次序返回匹配到的词，无解返回空列表。

#### 示例 1

输入

~~~text
mass as hero superhero
~~~

输出

~~~text
[as, hero]
~~~

as 在 mass 中连续出现，hero 在 superhero 中连续出现，另外两个单词都不包含于其他单词。按原次序得到 as 与 hero。

### 899 n 的第 k 个因子

**第 899 名 · 1 次**　·　[力扣 1492](https://leetcode.cn/problems/the-kth-factor-of-n/)　·　[返回索引](#题目索引)

对正整数 n，将所有能够整除它的正整数从小到大排列，每个因子只出现一次。给出从一开始的名次 k，返回第 k 个因子。如果 n 的因子不足 k 个，则返回负一。

#### 输入与输出

第一行输入整数 n，第二行输入因子名次 k，输出第 k 个正因子，数量不足时输出负一。

#### 数据范围与约定

分两行输入 n 和 k，二者均在 1 至 1000 范围内。数字一和 n 自身也计入因子，完全平方数的平方根只计一次。

#### 示例 1

输入

~~~text
12
3
~~~

输出

~~~text
3
~~~

十二的全部正因子依次是一、二、三、四、六、十二。从一开始计数，第三项为三。

### 900 用 Read4 读取 N 个字符

**第 900 名 · 1 次**　·　[力扣 157](https://leetcode.cn/problems/read-n-characters-given-read4/)　·　[返回索引](#题目索引)

只能通过 read4 读取文件，它每次向临时区写入至多四个字符并返回实际个数。实现只调用一次的 read，把文件开头至多 n 个字符写入目标缓冲区，返回实际写入数量。

#### 输入与输出

首行文件内容，空文件留空行。第二行请求数量 n。输出实际数量、井号与已写入的字符串。

#### 数据范围与约定

课堂文件含 0 至 60 个英文字母或数字，请求数量为 0 至 64。到文件末尾后 read4 返回零。

#### 示例 1

输入

~~~text
abcdefg
6
~~~

输出

~~~text
6#abcdef
~~~

第一次取到 abcd 并全部写入，第二次取到 efg 但只剩两个位置，写入 ef 后返回 6。

### 901 字符串中的查找与替换

**第 901 名 · 1 次**　·　[力扣 833](https://leetcode.cn/problems/find-and-replace-in-string/)　·　[返回索引](#题目索引)

给定原串以及多组替换操作，每组给出起始下标、源词和目标词。仅当原串在该位置与源词完全匹配时才用目标词替换，所有操作同时生效。

#### 输入与输出

四行依次输入原串、从零起算的下标数组、源词列表、目标词列表。列表用空格分隔，无操作时后三行都写 []。输出新串。

#### 数据范围与约定

原串长 1 至 50，至多 15 组操作，词长 1 至 12，均为小写字母。下标必须有效，实际匹配范围互不重叠。

#### 示例 1

输入

~~~text
abcd
0 2
a cd
eee ffff
~~~

输出

~~~text
eeebffff
~~~

原串下标 0 的 a 换成 eee，下标 2 的 cd 换成 ffff，中间的 b 原样保留，得到 eeebffff。

### 902 带因子的二叉树

**第 902 名 · 1 次**　·　[力扣 823](https://leetcode.cn/problems/binary-trees-with-factors/)　·　[返回索引](#题目索引)

给定互不相同且大于一的整数。用这些值构造非空二叉树，每个值都可以重复使用。非叶结点必须恰有两个孩子，且数值等于左右孩子值的乘积。求所有不同有序二叉树的数量，对 1000000007 取余。

#### 输入与输出

输入一行不重复整数，输出满足父子乘积关系的有序二叉树总数对 1000000007 取余的结果。

#### 数据范围与约定

输入 1 至 48 个不重复整数，每项范围 2 至 1000000000。单个结点也是一棵树，交换不同的左右子树会得到另一棵树。

#### 示例 1

输入

~~~text
2 4 5 10
~~~

输出

~~~text
7
~~~

二、四、五、十都能单独成树。四还可以接两个二，十可以接二和五或五和二，因此共七棵。

### 903 多线程网页爬虫

**第 903 名 · 1 次**　·　[力扣 1242](https://leetcode.cn/problems/web-crawler-multithreaded/)　·　[返回索引](#题目索引)

离线模拟网页链接解析器，从给定页面出发，只可访问与起点主机名完全相同的网页。要求使用多线程搜索所有可达页面，按输入顺序返回每个网址一次。与单线程版本不同，两名工作线程只读固定邻接表，主线程在同步后按固定顺序汇总。

#### 输入与输出

第一行是空格分隔的网址，第二行是用分号分隔的有向边，每项写来源和目标编号，均从零起，无边写 []。第三行输入起点编号。输出站内可达页面列表。

#### 数据范围与约定

演示 1 至 12 个不同的 http 网址，最长 80 个字符，主机由小写字母或数字组成的段以点或连字符连接，路径可含小写字母、数字、斜线、点、下划线和连字符。最多 24 条有向链接，允许重边和环。只读本地数据，不联网。

#### 示例 1

输入

~~~text
http://a.io http://a.io/x http://a.io/y http://a.io/z http://b.io
0 1;0 2;1 3;2 3;3 0;2 4
0
~~~

输出

~~~text
[http://a.io, http://a.io/x, http://a.io/y, http://a.io/z]
~~~

起点链接到两个站内页面，它们都能发现第四个站内页面。两个工作线程可以分别发现相同目标，但汇总只保留一次。最后一个页面主机不同，不能访问。

### 904 中心对称数

**第 904 名 · 1 次**　·　[力扣 246](https://leetcode.cn/problems/strobogrammatic-number/)　·　[返回索引](#题目索引)

给定一个非负整数的十进制字符串，将整个数字旋转一百八十度后，判断它是否仍然与原数字完全相同。旋转后零、一、八保持不变，六和九互换，其他数字没有有效对应。

#### 输入与输出

输入一行无多余前导零的十进制串，中心对称输出 true，否则输出 false。

#### 数据范围与约定

输入一行 1 至 50 个十进制数字，除数字零自身外不允许前导零。旋转后要逐位相同，仅能读成另一个整数并不算成功。

#### 示例 1

输入

~~~text
69
~~~

输出

~~~text
true
~~~

把六十九倒转次序得到九、六，再分别把九旋成六、六旋成九，结果仍是六十九。

### 905 回旋镖的数量

**第 905 名 · 1 次**　·　[力扣 447](https://leetcode.cn/problems/number-of-boomerangs/)　·　[返回索引](#题目索引)

在平面上一组互异点中，统计有序三元组的数量。三个点必须不同，第二个点和第三个点到第一个点的欧氏距离相等。交换后两点算作不同方案。

#### 输入与输出

一行输入多个点，每点两个整数坐标，点之间以分号分隔。输出有序三元组数量。

#### 数据范围与约定

课堂限制 1 至 12 个互异点，各坐标在 −10000 至 10000。少于三点时答案为零。

#### 示例 1

输入

~~~text
0 0;1 0;2 0
~~~

输出

~~~text
2
~~~

以中间的点为中心，左右两点的距离都为一。交换它们后仍合法，所以共有两种顺序。

### 906 课程表 III

**第 906 名 · 1 次**　·　[力扣 630](https://leetcode.cn/problems/course-schedule-iii/)　·　[返回索引](#题目索引)

若干门课分别给出需要的连续天数和最迟完成日。从第一天开始，一次只能上一门课，不得中断，每门课最多选择一次且必须在截止日当天或之前完成。可以任意安排先后，求最多能上几门课。

#### 输入与输出

输入一行课程矩阵，每门以空格分隔持续天数和截止日，各门以分号分隔，输出最多可以按期完成的课程数。

#### 数据范围与约定

输入一行课程矩阵，共 1 至 48 门，每门由持续天数与最迟完成日组成，两个整数均为 1 至 10000。允许放弃课程，课程内容即使相同也按不同记录计数。

#### 示例 1

输入

~~~text
100 200;200 1300;1000 1250;2000 3200
~~~

输出

~~~text
3
~~~

按截止日排列，先上耗时一百、持续一千和持续二百天的课，累计时间为一千三百天，均未超期。四门总耗时超过最晚截止日，因此最多三门。

### 907 查询活跃业务

**第 907 名 · 1 次**　·　[力扣 1126](https://leetcode.cn/problems/active-businesses/)　·　[返回索引](#题目索引)

给定事件表，每行包括业务编号、事件类型和发生次数。对每个事件类型单独计算有记录的业务的平均发生次数。若某业务至少有两种事件发生次数严格大于各自的平均值，则称为活跃业务。请返回所有活跃业务编号。

#### 输入与输出

三行分别输入业务编号、事件类型、发生次数，用空格隔开，按位置组成记录。空表三行均写 []。输出升序排列的活跃业务编号列表。

#### 数据范围与约定

演示最多 32 行，编号和次数为非负三十二位整数，类型由 1 至 16 个英文字母组成并区分大小写。同一业务与类型组合不可重复，只统计已有记录。空表返回空列表。

#### 示例 1

输入

~~~text
1 2 1 2
click click view view
10 2 8 2
~~~

输出

~~~text
[1]
~~~

点击事件的平均次数是六，浏览事件的平均次数是五。业务一在两类中分别达到十次和八次，都严格超过对应均值，所以它是唯一活跃业务。

### 908 按日期分组销售产品

**第 908 名 · 1 次**　·　[力扣 1484](https://leetcode.cn/problems/group-sold-products-by-the-date/)　·　[返回索引](#题目索引)

销售活动表记录每次售出的产品名称及日期。请按日期汇总每天卖出的不同产品数量，并把去重后的产品名按字典序排列，用英文逗号连接。各条汇总记录按日期升序返回。

#### 输入与输出

第一行输入空格分隔的日期，格式为 YYYY-MM-DD，第二行按相同顺序输入产品名。空表两行均写 []。每条结果包含日期、数量、逗号连接的名称，字段间用空格分隔。

#### 数据范围与约定

演示最多 32 条销售记录，公历日期的年份为 0001 至 9999，产品名含 1 至 24 个英文字母或连字符，至少含一个字母，按 ASCII 区分大小写。空表返回空列表。

#### 示例 1

输入

~~~text
2020-05-30 2020-06-01 2020-05-30 2020-05-30 2020-05-30
Headphone Book Basketball T-Shirt Basketball
~~~

输出

~~~text
[2020-05-30 3 Basketball,Headphone,T-Shirt, 2020-06-01 1 Book]
~~~

五月三十日的 Basketball 虽有两条记录，只计一种。与 Headphone 和 T-Shirt 合计三种。六月一日只有 Book，单独形成第二行。

### 909 非重叠矩形中的随机点

**第 909 名 · 1 次**　·　[力扣 497](https://leetcode.cn/problems/random-point-in-non-overlapping-rectangles/)　·　[返回索引](#题目索引)

给出多个互不重叠的轴对齐矩形，设计 pick 方法等概率返回其中任一整数坐标点，包含边界。课堂用给定票号序列复现每次抽取，真实调用从全部票号中独立均匀采样。

#### 输入与输出

首行每个矩形给左下与右上坐标 x1 y1 x2 y2，分号分隔。第二行输入从 1 开始的票号序列，空序列写 []。按矩形输入顺序、矩形内先横再纵从小到大编号，输出点列表。

#### 数据范围与约定

课堂含 1 至 12 个矩形，各坐标在 −1000 至 1000，允许单行单列或单点，不能共享整点。至多 24 张票，可重复，最大票号等于整点总数。

#### 示例 1

输入

~~~text
0 0 1 1;4 2 5 2
1 4 5 6
~~~

输出

~~~text
[[0, 0], [1, 1], [4, 2], [5, 2]]
~~~

第一个矩形有四个点，票 4 对应右上角。第二个矩形只有两个点，票 5 和 6 依次对应横坐标 4 和 5。

### 910 字符串的最大公因子

**第 910 名 · 1 次**　·　[力扣 1071](https://leetcode.cn/problems/greatest-common-divisor-of-strings/)　·　[返回索引](#题目索引)

给定两个非空大写字符串，求最长的非空字符串，使两个输入都能分别由它重复若干次拼成。如果不存在这样的公共重复块，返回空字符串。

#### 输入与输出

分两行输入大写字母串，输出最长公共重复块，无解输出空字符串。

#### 数据范围与约定

两行各输入一个只含大写英文字母的字符串，长度为 1 至 64。每个输入必须能由完整的若干份同一重复块构成，重复一次也允许。

#### 示例 1

输入

~~~text
ABCABC
ABC
~~~

输出

~~~text
ABC
~~~

ABCABC 是 ABC 的两次重复，第二串恰好等于 ABC。公共块不能比第二串更长，所以答案是 ABC。

### 911 拥有最多糖果的孩子

**第 911 名 · 1 次**　·　[力扣 1431](https://leetcode.cn/problems/kids-with-the-greatest-number-of-candies/)　·　[返回索引](#题目索引)

给定每个孩子拥有的糖果数以及一份额外糖果。分别假设把这份糖果全部送给每个孩子，判断他能否成为糖果最多的人，允许并列。

#### 输入与输出

第一行各孩子的糖果数，第二行额外数量。按原顺序输出布尔列表。

#### 数据范围与约定

课堂输入 2 至 24 个孩子，每人有 1 至 100 颗，额外糖果为 1 至 50 颗。

#### 示例 1

输入

~~~text
2 3 5 1 3
3
~~~

输出

~~~text
[true, true, true, false, true]
~~~

原来最多为 5 颗，分别加 3 后只有第四个孩子仍少于 5，其他孩子都能达到或超过门槛。

### 912 我的日程安排表 III

**第 912 名 · 1 次**　·　[力扣 732](https://leetcode.cn/problems/my-calendar-iii/)　·　[返回索引](#题目索引)

从空日程表开始，每次加入一个包含开始时刻但不含结束时刻的预约，允许任意重叠。每加入一次都返回截至该次为止同时进行的预约数量的最大值。

#### 输入与输出

一行按顺序输入预约，每次两个整数表示起止时间，预约之间用分号分隔。空序列写 []。输出各次峰值。

#### 数据范围与约定

课堂至多 20 次预约，起点非负且严格小于终点，终点至多十亿。重复提交的预约分别计数。

#### 示例 1

输入

~~~text
10 20;20 30;15 25;17 18
~~~

输出

~~~text
[1, 1, 2, 3]
~~~

前两次首尾相接，不重叠。第三次从 15 开始同时覆盖前两段的部分时间，峰值为 2，第四次使 17 时达到 3。

### 913 按照频率将数组升序排序

**第 913 名 · 1 次**　·　[力扣 1636](https://leetcode.cn/problems/sort-array-by-increasing-frequency/)　·　[返回索引](#题目索引)

给定整数数组，按每个数在原数组中的出现次数从小到大排序。如果两个不同数出现次数相同，数值较大的排在前面。返回排序后的完整数组。

#### 输入与输出

一行输入空格分隔的整数，输出按要求重排的数组。

#### 数据范围与约定

课堂输入 1 至 40 个数，每项为 −100 至 100。相同的值要按原有次数全部保留。

#### 示例 1

输入

~~~text
1 1 2 2 2 3
~~~

输出

~~~text
[3, 1, 1, 2, 2, 2]
~~~

3 只出现一次，1 出现两次，2 出现三次，因此依次输出 3、两个 1 和三个 2。

### 914 检查「好数组」

**第 914 名 · 1 次**　·　[力扣 1250](https://leetcode.cn/problems/check-if-it-is-a-good-array/)　·　[返回索引](#题目索引)

给定一个正整数数组，可以从中选取非空子集，为每个选中的数指定一个整数系数，再求这些乘积的和。系数可以为负数。若存在一种选择使结果恰好等于一，则称数组为好数组。请判断是否为好数组。

#### 输入与输出

输入一行正整数数组，存在结果为一的整数线性组合时输出 true，否则输出 false。

#### 数据范围与约定

输入一行 1 至 64 个整数，元素均在 1 至 1000000000 之间。未选中的项等价于系数为零，系数大小没有限制。

#### 示例 1

输入

~~~text
12 5 7 23
~~~

输出

~~~text
true
~~~

从十二、五、七、二十三中选择五和七，分别乘三和负二。十五减十四恰为一，所以存在合法选择。

### 915 墙与门

**第 915 名 · 1 次**　·　[力扣 286](https://leetcode.cn/problems/walls-and-gates/)　·　[返回索引](#题目索引)

房间矩阵中的负一表示墙，零表示门，2147483647 表示空房间。每次只能上下左右走到非墙位置。把每个空房间改写为到最近一扇门的最短步数。无法到达门的房间保留原值，墙和门保持不变。

#### 输入与输出

一行输入整数矩阵，行内用空格分隔，行与行之间用分号分隔。输出填好距离的矩阵。

#### 数据范围与约定

演示矩阵行列数各为 1 至 6，初始只允许墙、门和指定的空房间标记。允许没有门、多个门或墙围成的独立区域。

#### 示例 1

输入

~~~text
2147483647 -1 0;2147483647 2147483647 2147483647;0 2147483647 -1
~~~

输出

~~~text
[[2, -1, 0], [1, 2, 1], [0, 1, -1]]
~~~

第一行第二格是墙，左上角无法直接走到右上角的门。向下走两步能到另一扇门。最右列的中间格和两个相邻的空房间都按最近距离填入。

### 916 使数组和能被 P 整除

**第 916 名 · 1 次**　·　[力扣 1590](https://leetcode.cn/problems/make-sum-divisible-by-p/)　·　[返回索引](#题目索引)

给定正整数数组与正整数 p，可以删除一个连续子数组，使剩余所有元素的和能被 p 整除。允许不删，但不能删除整个数组。返回最小删除长度，若做不到，返回负一。

#### 输入与输出

首行输入正整数数组，次行输入除数 p，输出最短删除长度，无法实现时输出负一。

#### 数据范围与约定

输入分两行，第一行包含 1 至 64 个正整数，每项不超过 1000000000。第二行的 p 为 1 至 1000000000。只能删除连续的一段，剩余元素至少有一个。

#### 示例 1

输入

~~~text
3 1 4 2
6
~~~

输出

~~~text
1
~~~

原数组总和为十，除六余四。删去单个四，剩下三、一、二的和为六。一项也不删时总和无法整除，因此最短为一。

### 917 最小绝对差

**第 917 名 · 1 次**　·　[力扣 1200](https://leetcode.cn/problems/minimum-absolute-difference/)　·　[返回索引](#题目索引)

给定一组互不相同的整数，找出所有绝对差等于全局最小值的数对。每对中较小的数排在前面，所有数对按较小的数从小到大排列。

#### 输入与输出

一行输入空格分隔的整数。输出二元整数列表。

#### 数据范围与约定

演示数组有 2 至 36 个互异的三十二位有符号整数。差值可能超过三十二位有符号范围，计算时要加宽。

#### 示例 1

输入

~~~text
4 2 1 3
~~~

输出

~~~text
[[1, 2], [2, 3], [3, 4]]
~~~

排序后依次为一、二、三、四，所有相邻差都等于一，三个数对都应按顺序保留。

### 918 能否连接形成数组

**第 918 名 · 1 次**　·　[力扣 1640](https://leetcode.cn/problems/check-array-formation-through-concatenation/)　·　[返回索引](#题目索引)

给定目标整数数组和若干非空片段。你可以任意调整片段的先后顺序，但必须完整使用每一段且不能改变片段内部的次序。判断这些片段能否恰好拼出目标数组。

#### 输入与输出

第一行输入目标数组，第二行输入各片段长度，第三行按给定片段顺序输入全部元素。每行各项以空格分隔。输出 true 或 false。

#### 数据范围与约定

目标长度为 1 至 32，取值为 1 至 100，目标元素互异。每个片段非空，各片段所有元素合起来也互异且总长度等于目标长度。

#### 示例 1

输入

~~~text
91 85 73 64
1 2 1
85 73 64 91
~~~

输出

~~~text
true
~~~

先选择以九十一开头的单元素片段，再接上八十五，最后接上七十三和六十四组成的完整片段，正好复原目标。

### 919 模式匹配

**第 919 名 · 1 次**　·　[力扣 面试题 16.18](https://leetcode.cn/problems/pattern-matching-lcci/)　·　[返回索引](#题目索引)

模式串只含 a 和 b。为两个符号分别选择不同的小写字母串作为映射，映射可以为空。相同符号必须始终换成相同字符串。判断按顺序替换整个模式后，能否恰好得到目标字符串。

#### 输入与输出

第一行输入仅含 a、b 的模式串，第二行输入小写目标串，空串写 ""。可匹配输出 true，否则输出 false。

#### 数据范围与约定

第一行模式长度 0 至 16，第二行目标长度 0 至 24，只含小写字母。空串写两枚双引号。未出现的模式字符可以任选与另一映射不同的值。

#### 示例 1

输入

~~~text
abba
dogcatcatdog
~~~

输出

~~~text
true
~~~

令 a 对应 dog、b 对应 cat。按照 abba 顺序拼接得到 dogcatcatdog，两个映射不同，恰好满足要求。

### 920 替换子串得到平衡字符串

**第 920 名 · 1 次**　·　[力扣 1234](https://leetcode.cn/problems/replace-the-substring-for-balanced-string/)　·　[返回索引](#题目索引)

给定一个只含 Q、W、E、R 的字符串，若四种字符的数量各等于串长的四分之一，则字符串平衡。可以选一段连续子串并替换成任意等长字符串，求使原串平衡的最短替换长度。

#### 输入与输出

输入一行由大写 Q、W、E、R 组成的字符串，输出最短替换长度。

#### 数据范围与约定

输入长度为 4 至 64 且为四的倍数的字符串，字符只能取大写 Q、W、E、R。若原串已经平衡，可以不修改，返回零。

#### 示例 1

输入

~~~text
QQWE
~~~

输出

~~~text
1
~~~

四个字符应各有一个。原串有两个 Q，缺少 R。把任一 Q 换成 R 就得到平衡串，因此最短长度为一。

### 921 构建回文串检测

**第 921 名 · 1 次**　·　[力扣 1177](https://leetcode.cn/problems/can-make-palindrome-from-substring/)　·　[返回索引](#题目索引)

每个查询给出闭区间和最多可替换的字符数。取出原串该段，可任意重排并将若干字符换成其他小写字母，判断能否得到回文。查询互不影响。

#### 输入与输出

第一行小写字符串，第二行查询 l r k，以分号分隔，下标从零开始，空查询写 []。输出布尔列表。

#### 数据范围与约定

串长 1 至 40，至多 20 组查询，区间非空且有效，k 从零至原串长度。

#### 示例 1

输入

~~~text
abcda
0 2 0;0 2 1;0 4 1
~~~

输出

~~~text
[false, true, true]
~~~

abc 有三个奇数次字母，保留一个作中心，另两个需要一次修改。整串 abcda 也只需一次修改。

### 922 不动点

**第 922 名 · 1 次**　·　[力扣 1064](https://leetcode.cn/problems/fixed-point/)　·　[返回索引](#题目索引)

给定严格递增的整数数组，请找出满足元素值等于自身下标的最小下标。数组下标从零开始，如果没有符合条件的位置则返回负一。

#### 输入与输出

一行输入用空格隔开的严格递增整数，输出最小不动点下标或负一。

#### 数据范围与约定

演示长度为 1 至 48，每项为三十二位有符号整数。数组必须严格递增，可以包含负数，并且可能有多个符合条件的位置。

#### 示例 1

输入

~~~text
-10 -5 0 3 4
~~~

输出

~~~text
3
~~~

下标三和四的元素都等于它们自己的下标。下标三更小，前面各位置的元素都比下标小，因此返回三。

### 923 按位与为零的三元组

**第 923 名 · 1 次**　·　[力扣 982](https://leetcode.cn/problems/triples-with-bitwise-and-equal-to-zero/)　·　[返回索引](#题目索引)

给定非负整数数组，统计使对应三个元素按位与结果为零的有序下标三元组数量。三个下标可以相同，改变下标排列次序通常会产生新的三元组。

#### 输入与输出

输入一行非负整数数组，输出三个下标对应元素按位与为零的有序三元组数量。

#### 数据范围与约定

输入 1 至 64 个整数，每项在 0 至 65535 之间。三个位置均可独立选择数组中的任意下标，同值不同下标分别计数。

#### 示例 1

输入

~~~text
2 1 3
~~~

输出

~~~text
12
~~~

二、一、三共形成二十七个有序三元组。三项都含最低位的有八个，都含次低位的也有八个，两类交集只有全选三这一种，因此有二十七减八减八加一等于十二个合法组合。

### 924 按字典序排在最后的子串

**第 924 名 · 1 次**　·　[力扣 1163](https://leetcode.cn/problems/last-substring-in-lexicographical-order/)　·　[返回索引](#题目索引)

给定一个非空小写字母串，考虑它的所有非空连续子串。按通常字典序比较，返回其中最大的一个。若一个串是另一个的真前缀，则较长的串更大。

#### 输入与输出

输入一行非空小写字母串，输出按字典序最大的连续子串。

#### 数据范围与约定

输入长度为 1 至 64 的小写英文字母串。子串必须由原串中相邻的字符组成，不能重新排列字符，也不能首尾相接。

#### 示例 1

输入

~~~text
abab
~~~

输出

~~~text
bab
~~~

以 b 开头的完整后缀有 bab 和 b。后者是前者的真前缀，因此 bab 更大，所有以 a 开头的片段也都更小。

### 925 设计浏览器历史记录

**第 925 名 · 1 次**　·　[力扣 1472](https://leetcode.cn/problems/design-browser-history/)　·　[返回索引](#题目索引)

模拟浏览器从首页开始的历史记录。visit 访问新页面并清除所有前进记录，back 最多后退给定步数，forward 最多前进给定步数。每次执行后退或前进操作后，按顺序记录当前页面并返回这些结果。

#### 输入与输出

第一行首页名，第二行空格分隔的操作名，第三行依次给出各次操作的网页名称或步数。空操作时后两行都写 []。只输出 back 和 forward 的页面名。

#### 数据范围与约定

演示 0 至 28 条操作，页面名由 1 至 32 个英文字母、数字、点、斜线或连字符组成。步数是 1 至 1000000 的十进制整数。不会越过最早或最晚的可用页面，仅模拟记录，不联网。

#### 示例 1

输入

~~~text
a
visit visit back visit forward back
b c 1 d 1 10
~~~

输出

~~~text
[b, d, a]
~~~

访问 b 和 c 后退到 b，再访问 d 时旧页面 c 被删除。尝试前进仍停在 d，最后后退十步会停在最初的 a。

### 926 串联字符串的最大长度

**第 926 名 · 1 次**　·　[力扣 1239](https://leetcode.cn/problems/maximum-length-of-a-concatenated-string-with-unique-characters/)　·　[返回索引](#题目索引)

从小写单词数组中按原顺序选取若干完整单词，串联后要求每个字母最多出现一次。允许一个也不选，求能够得到的最长串长度。

#### 输入与输出

一行输入空格分隔的单词。输出最长合法串的长度。

#### 数据范围与约定

课堂含 1 至 7 个单词，每个词由 1 至 12 个小写字母组成，单词内部也可能有重复。

#### 示例 1

输入

~~~text
un iq ue
~~~

输出

~~~text
4
~~~

可以选择 un 和 iq 形成四个互异字母，也可选择 iq 和 ue。三个词全取会重复字母 u。

### 927 笨阶乘

**第 927 名 · 1 次**　·　[力扣 1006](https://leetcode.cn/problems/clumsy-factorial/)　·　[返回索引](#题目索引)

将正整数从 n 到 1 降序排列，在相邻数字间循环填入乘、除、加、减四种运算。按普通运算优先级和同级从左到右求值，其中除法对正数向下取整。

#### 输入与输出

一行输入正整数 n，输出笨阶乘的计算结果。

#### 数据范围与约定

课堂输入为 1 至 100，表达式可能在任意运算之后结束，中间乘积可用整数保存。

#### 示例 1

输入

~~~text
10
~~~

输出

~~~text
12
~~~

10 乘 9 除 8 取整得 11，再加 7，减去 6 乘 5 除 4 的整数部分 7，加 3 再减 2 乘 1，结果为 12。

### 928 设计地铁系统

**第 928 名 · 1 次**　·　[力扣 1396](https://leetcode.cn/problems/design-underground-system/)　·　[返回索引](#题目索引)

模拟地铁进站、出站和平均用时查询。旅客凭编号进站，稍后在某个站出站。每次查询给出起始站与终点站，返回目前所有已完成的同方向行程的平均时长。反向行程和仍在途的旅客不参与统计。

#### 输入与输出

第一行输入站点数，第二行输入操作矩阵，行间用分号分隔。进站和出站分别写 0 或 1，随后是旅客号、站号、时间。查询写 2 起点站 终点站 0。无操作写 []。输出查询结果列表。

#### 数据范围与约定

演示有 1 至 10 个站，站号从零开始。最多 32 条操作，旅客编号为 1 至 100。事件时间是非负三十二位整数且不倒退，出站必须晚于对应进站。不能重复进站或未进先出，只允许查询已有完成行程的路线。误差允许在百万分之一以内。

#### 示例 1

输入

~~~text
2
0 1 0 2;0 2 0 3;1 1 1 14;1 2 1 17;2 0 1 0;0 1 1 20;1 1 0 28;2 1 0 0
~~~

输出

~~~text
[13.0, 8.0]
~~~

两名旅客从零号站到一号站，分别用时十二和十四，平均为十三。最后完成的反向行程用时八，单独统计。

### 929 两个相同字符之间的最长子字符串

**第 929 名 · 1 次**　·　[力扣 1624](https://leetcode.cn/problems/largest-substring-between-two-equal-characters/)　·　[返回索引](#题目索引)

在字符串中选取两个不同的相同字母位置，求它们严格之间的子字符串长度的最大值，不计两端字符。不存在相同字母对时返回 −1。

#### 输入与输出

输入一行小写字母串，输出最大内部长度。

#### 数据范围与约定

字符串长 1 至 40，允许两个相同字母紧邻，此时间隔长度为零。

#### 示例 1

输入

~~~text
abca
~~~

输出

~~~text
2
~~~

abca 的首尾均为 a，中间有 b、c 两个字符。没有间隔更大的同字母对。

### 930 销售价值减少的颜色球

**第 930 名 · 1 次**　·　[力扣 1648](https://leetcode.cn/problems/sell-diminishing-valued-colored-balls/)　·　[返回索引](#题目索引)

仓库中有多种颜色的球，某种颜色每卖出一颗球，收入等于出售前该颜色的剩余库存。给定各色初始库存及必须出售的总颗数，求最大总收入，最后对 1000000007 取余。

#### 输入与输出

首行输入各色库存，次行输入订单颗数，输出最大收入对 1000000007 取余的结果。

#### 数据范围与约定

首行输入 1 至 64 个正整数，每项为 1 至 1000000000。次行输入订单数 1 至 1000000000，且不能超过全部库存之和。每次只能出售仍有库存的球。

#### 示例 1

输入

~~~text
2 5
4
~~~

输出

~~~text
14
~~~

两种颜色库存分别为二和五。先卖出第二种的五、四、三价球，第四颗可选任一种价格为二的球。共收入十四，已经选中全部最高报价。

### 931 总持续时间可被 60 整除的歌曲

**第 931 名 · 1 次**　·　[力扣 1010](https://leetcode.cn/problems/pairs-of-songs-with-total-durations-divisible-by-60/)　·　[返回索引](#题目索引)

给定播放列表中每首歌的持续秒数。选取两个不同位置，若两首歌总时长可以被六十整除，则构成一对。请计算符合要求的位置对总数，不区分选择顺序。

#### 输入与输出

一行输入空格分隔的歌曲时长，输出符合条件的数对总数。

#### 数据范围与约定

演示列表长度为 1 至 120，每首歌时长为 1 至 500 秒。即使两首歌时长相同，位置不同就可以配对。

#### 示例 1

输入

~~~text
30 20 150 100 40
~~~

输出

~~~text
3
~~~

三十与一百五十相加得一百八十，二十可以分别与一百和四十配成一百二十与六十，所以共有三对。

### 932 填充书架

**第 932 名 · 1 次**　·　[力扣 1105](https://leetcode.cn/problems/filling-bookcase-shelves/)　·　[返回索引](#题目索引)

按给定次序把书摆到若干层书架上，每层放置若干本连续的书，总厚度不得超过书架宽度，层高等于该层最高的书。所有书都必须放置，求各层高度之和的最小值。

#### 输入与输出

第一行输入书本矩阵，每本写厚度与高度，分号分隔各本。第二行输入书架宽度，输出最小总高度。

#### 数据范围与约定

首行矩阵每行给一本书的厚度与高度，分号分隔，共 1 至 12 本。次行输入宽度。各整数均为 1 至 1000，任一本厚度不超过书架宽度。

#### 示例 1

输入

~~~text
1 1;2 3;2 3;1 1;1 1;1 1;1 2
4
~~~

输出

~~~text
6
~~~

第一本独占一层，高一。第二、三本正好铺满一层，高三。最后四本放在一起，高二，总高度六，比将第一本与第二本同层更优。

### 933 分糖果 II

**第 933 名 · 1 次**　·　[力扣 1103](https://leetcode.cn/problems/distribute-candies-to-people/)　·　[返回索引](#题目索引)

把所有糖果依次发给排成一圈的人。第一次给一颗，以后每次比上一次多给一颗，走完一圈从头继续。若剩余不足就全部给当前人，返回各人总数。

#### 输入与输出

第一行输入糖果总数，第二行输入人数。按收糖人的起始顺序输出每人的总数。

#### 数据范围与约定

课堂糖果总数 1 至 500，人数 1 至 20。糖果不足时有人可能没有收到。

#### 示例 1

输入

~~~text
7
4
~~~

输出

~~~text
[1, 2, 3, 1]
~~~

依次发出 1、2、3 颗后剩一颗，虽然计划给第四个人四颗，实际只能给一颗。

### 934 最长湍流子数组

**第 934 名 · 1 次**　·　[力扣 978](https://leetcode.cn/problems/longest-turbulent-subarray/)　·　[返回索引](#题目索引)

给定整数数组，求最长湍流连续子数组的长度。湍流要求相邻元素比较时严格大于与严格小于交替出现，第一处可以是任一方向。单个元素也视为湍流段。

#### 输入与输出

输入一行整数数组，输出最长连续湍流段的长度。

#### 数据范围与约定

输入 1 至 64 个整数，每个数为 0 至 1000000000。子数组必须连续，相等的相邻元素不能同时留在湍流段中。

#### 示例 1

输入

~~~text
9 4 2 10 7 8 8 1 9
~~~

输出

~~~text
5
~~~

取四、二、十、七、八，比较次序为下、上、下、上，长度五。左边的九接上会连续下降，右边下一个八与前项相等。

### 935 给房子涂色 III

**第 935 名 · 1 次**　·　[力扣 1473](https://leetcode.cn/problems/paint-house-iii/)　·　[返回索引](#题目索引)

一排房子部分已经涂好颜色，不能重涂。为其余房子分别选色并支付对应费用。每个连续同色的极大片段形成一个街区。要求最后恰好形成指定数量的街区，求最小新增费用，无法做到返回负一。

#### 输入与输出

第一行输入初始颜色数组，第二行输入逐房逐色费用矩阵，第三行输入目标街区数，输出最低新增费用或负一。

#### 数据范围与约定

首行输入 1 至 12 间房的初始颜色，零表示未涂，其他颜色从一开始编号。第二行是每间房一行、每种颜色一列的费用矩阵，分号分行，颜色数 1 至 6，费用 1 至 10000。末行目标街区数在一至房数之间。

#### 示例 1

输入

~~~text
0 0 0 0 0
1 10;10 1;10 1;1 10;5 1
3
~~~

输出

~~~text
9
~~~

全部房子未涂，选一、二、二、一、一形成三个街区，各间费用为一、一、一、一、五，合计九。逐间比较所有合法末色后，九是能满足街区数量的最低费用。

### 936 输出二叉树

**第 936 名 · 1 次**　·　[力扣 655](https://leetcode.cn/problems/print-binary-tree/)　·　[返回索引](#题目索引)

将二叉树排版为字符串矩阵。若有 h 层，矩阵有 h 行和二的 h 次方减一列。根在首行中央，左右子树分别在左右半区按相同规则排版，其余格填空字符串。

#### 输入与输出

输入一行紧凑层序，缺失写 null，空树写 []。输出字符串矩阵，空格用下划线表示。

#### 数据范围与约定

课堂高度最多 5 层，节点值在 −99 至 99 之间。空树扩展返回空矩阵。

#### 示例 1

输入

~~~text
1 2
~~~

输出

~~~text
[[_, 1, _], [2, _, _]]
~~~

两层树需要三列，根 1 在首行中间，左孩子 2 在下一行首列，缺失的右孩子位置留空。

### 937 最大整除子集

**第 937 名 · 1 次**　·　[力扣 368](https://leetcode.cn/problems/largest-divisible-subset/)　·　[返回索引](#题目索引)

从互不相同的正整数中选出尽可能多的元素，使任意两项都有其中一项能被另一项整除。返回这样一个元素数最多的子集，若有多个最优子集，返回其中任意一个。

#### 输入与输出

输入一行互异正整数，输出任一最大整除子集，所选数按升序列出。

#### 数据范围与约定

输入一行 1 至 12 个不重复正整数，每项至多 2000000000。输出的是元素原值而非下标，演示把选中的值按升序排列。

#### 示例 1

输入

~~~text
1 2 4 8
~~~

输出

~~~text
[1, 2, 4, 8]
~~~

四个数按一、二、四、八排列，后一个都能被前一个整除，借助传递性任意两项均符合要求，可全部选中。

### 938 区间加法

**第 938 名 · 1 次**　·　[力扣 370](https://leetcode.cn/problems/range-addition/)　·　[返回索引](#题目索引)

给定长度为 n 的全零数组和一组区间更新。每次更新指定左右下标及增量，要求把这个增量同时加到两个端点以及它们之间的每个位置。返回执行完全部更新后的数组。

#### 输入与输出

第一行输入数组长度。第二行输入用分号分隔的更新，每项依次写左端、右端、增量，空操作写 []。输出最终数组。

#### 数据范围与约定

演示长度为 1 至 32，允许 0 至 32 次更新。下标从零起且左端不晚于右端。增量为任意三十二位有符号整数，结果和差分用宽整数保存。

#### 示例 1

输入

~~~text
5
1 3 2;2 4 3;0 2 -2
~~~

输出

~~~text
[-2, 0, 3, 5, 3]
~~~

第一次给下标一到三都加二，第二次给二到四都加三，最后下标零到二都减二。下标二承受了三次更新，结果是三。

### 939 使数组中所有元素相等的最小操作数

**第 939 名 · 1 次**　·　[力扣 1551](https://leetcode.cn/problems/minimum-operations-to-make-array-equal/)　·　[返回索引](#题目索引)

长度为 n 的数组依次包含从一开始的前 n 个正奇数。每次操作选择两个不同下标，将一个位置减一、另一个位置加一。问让所有位置数值相同最少需要多少次操作。

#### 输入与输出

输入一行数组长度 n，输出最少操作数。

#### 数据范围与约定

n 为 1 至 10000 的整数。每次只移动一个单位，数组和不变，最终所有元素都必须等于原平均值。

#### 示例 1

输入

~~~text
6
~~~

输出

~~~text
9
~~~

六个数为一、三、五、七、九、十一，均值是六。左侧三个位置分别缺五、三、一，恰好由右侧三个位置补齐，至少且只需九次。

### 940 最小移动次数使数组元素相等

**第 940 名 · 1 次**　·　[力扣 453](https://leetcode.cn/problems/minimum-moves-to-equal-array-elements/)　·　[返回索引](#题目索引)

给定整数数组。一次操作必须选择恰好比数组长度少一个的位置，将这些位置的值各加一。求使所有元素相等所需的最少操作次数。

#### 输入与输出

一行输入数组，输出最少操作数。

#### 数据范围与约定

课堂输入 1 至 40 个整数，每项在 −1000000 至 1000000 之间。单个元素无需操作。

#### 示例 1

输入

~~~text
1 2 3
~~~

输出

~~~text
3
~~~

数组中 2 比最小值 1 多一，3 多二，差值之和为三。等价地原操作做三次可全部变为 4。

### 941 删列造序

**第 941 名 · 1 次**　·　[力扣 944](https://leetcode.cn/problems/delete-columns-to-make-sorted/)　·　[返回索引](#题目索引)

把一组等长小写字符串按给定顺序逐行排成矩阵。删除若干整列，使剩余每一列从上到下均为非递减，求至少删除几列。

#### 输入与输出

一行输入空格分隔的等长字符串，每个词代表一行。输出最少删除列数。

#### 数据范围与约定

课堂含 1 至 16 行，每行 1 至 24 个小写字母，相邻行的同列字母允许相同。

#### 示例 1

输入

~~~text
cbf dag ech
~~~

输出

~~~text
1
~~~

三列依次为 cde、bac 和 fgh。第二列从 b 降到 a 必须删除，另两列已非递减。

### 942 打砖块

**第 942 名 · 1 次**　·　[力扣 803](https://leetcode.cn/problems/bricks-falling-when-hit/)　·　[返回索引](#题目索引)

矩阵中一表示砖块，零表示空位。位于顶行的砖块稳定，通过上下左右的砖块路径连接顶行也稳定。依次敲掉给定位置的砖块，返回每次因此失去稳定连接而掉落的其他砖块数。敲打空位没有效果，被直接敲掉的砖不计入掉落数。

#### 输入与输出

第一行砖墙矩阵，第二行敲击矩阵，每次给出行号与列号。行内空格分隔，行间以分号分隔，无敲击写 []。输出每次掉落数。

#### 数据范围与约定

演示矩阵行列各为 1 至 5，允许 0 至 12 次敲击，坐标从零起，可重复。只有本次敲击新失去稳定性的砖块才计入，原本未连接顶行的砖块不计。

#### 示例 1

输入

~~~text
1 0 0 0;1 1 1 0
1 0
~~~

输出

~~~text
[2]
~~~

敲掉第二行最左边的砖之后，右边相连的两块砖无法再到达顶行。被直接敲掉的那一块不计，故结果为二。

### 943 交换字符串中的元素

**第 943 名 · 1 次**　·　[力扣 1202](https://leetcode.cn/problems/smallest-string-with-swaps/)　·　[返回索引](#题目索引)

给定小写字符串与若干对下标，每次可以选择其中任意一对交换对应字符。每对可以使用任意多次，求所有可达字符串中字典序最小的一个。

#### 输入与输出

首行字符串，第二行每组两个从零起算的下标，组之间用分号分隔，无交换写 []。输出最小字符串。

#### 数据范围与约定

串长 1 至 20，至多 32 对有效下标。允许重复边、自环和孤立位置。

#### 示例 1

输入

~~~text
dcab
0 3;1 2
~~~

输出

~~~text
bacd
~~~

位置 0 与 3 交换后较小的 b 在前，位置 1 与 2 交换后较小的 a 在前，合起来得到 bacd。

### 944 找到最小生成树里的关键边和伪关键边

**第 944 名 · 1 次**　·　[力扣 1489](https://leetcode.cn/problems/find-critical-and-pseudo-critical-edges-in-minimum-spanning-tree/)　·　[返回索引](#题目索引)

给定连通无向带权图，每条边按输入顺序从零编号。所有最小生成树都含有的边叫关键边，只出现在部分最小生成树中的边叫伪关键边。分别返回这两类边的编号列表，每类内部按编号升序排列。

#### 输入与输出

第一行输入点数，第二行输入以分号分隔的边，每条依次为空格分开的两个端点和权重。输出 [关键边列表, 伪关键边列表]。

#### 数据范围与约定

演示图有 2 至 6 个点，点号从零开始，1 至 9 条边，权重为正三十二位整数。图必须连通，允许等权平行边，不允许自环。总权重使用宽整数计算。

#### 示例 1

输入

~~~text
5
0 1 1;1 2 1;2 3 2;0 3 2;0 4 3;3 4 3;1 4 6
~~~

输出

~~~text
[[0, 1], [2, 3, 4, 5]]
~~~

前两条边是连接前三个点的最低代价选择，去掉任何一条都会增大代价。二、三号边可任选其一接入三号点，四、五号边也可互换。最后一条重边不能进入最小生成树。

### 945 连通网络的操作次数

**第 945 名 · 1 次**　·　[力扣 1319](https://leetcode.cn/problems/number-of-operations-to-make-network-connected/)　·　[返回索引](#题目索引)

有若干台编号从零开始的计算机，网线都是双向连接。一次操作可把一条已有网线拆下，连接原本没有直接连接的两台计算机。求使任意两台计算机之间都可以通信所需的最少操作数，无法完成则返回负一。

#### 输入与输出

第一行输入计算机数量，第二行输入网线矩阵，各行用分号隔开，每条网线写两个端点号，无网线写 []。输出最少操作次数。

#### 数据范围与约定

演示 1 至 12 台计算机，最多 32 条连接。不允许自环，同一对计算机最多有一条网线。可以存在孤立计算机，也允许没有网线。

#### 示例 1

输入

~~~text
4
0 1;0 2;1 2
~~~

输出

~~~text
1
~~~

零、一、二号机组成三角形，三号机孤立。三角形中任取一条网线拆下仍能保持内部连通，用它接入三号机即可，最少一次。

### 946 水位上升的泳池中游泳

**第 946 名 · 1 次**　·　[力扣 778](https://leetcode.cn/problems/swim-in-rising-water/)　·　[返回索引](#题目索引)

正方形网格中每个位置有不同的高度，水位从零开始每单位时间上升一。当前水位不低于某两个相邻格的高度时，便可在它们之间立即游动。只能上下左右移动。求从左上角到右下角最早需要等到的时刻。

#### 输入与输出

一行输入高度矩阵，行内用空格分隔，行间用分号分隔。输出最早可到达时刻。

#### 数据范围与约定

演示边长为 1 至 5，所有高度恰好为零到格数减一的一个排列。起点本身也要等到被水淹没才能出发。

#### 示例 1

输入

~~~text
0 2;1 3
~~~

输出

~~~text
3
~~~

左上角高度为零，右下角高度为三。即使中途可以经过高度更低的格子，也必须至少等到水位三才能进入终点，此时确实可达。

### 947 K 连续位的最小翻转次数

**第 947 名 · 1 次**　·　[力扣 995](https://leetcode.cn/problems/minimum-number-of-k-consecutive-bit-flips/)　·　[返回索引](#题目索引)

给定一个仅含零与一的数组以及整数 k。一次操作选择恰好 k 个连续元素，将其中的零与一全部互换。求使整个数组都变成一的最少操作次数，无法做到则返回负一。

#### 输入与输出

首行输入空格分隔的零一数组，次行输入翻转窗口长度，输出最少次数或负一。

#### 数据范围与约定

第一行输入 1 至 12 个二进制整数，第二行输入 1 至数组长度的窗口宽度 k。每次必须翻转整个窗口，不允许越过右端，窗口可以重叠。

#### 示例 1

输入

~~~text
0 0 0 1 0 1 1 0
3
~~~

输出

~~~text
3
~~~

从下标零、四、五依次翻转三项，数组最终全为一。这三个起点都是从左到右校正零时不得不使用的位置，因此最少三次。

### 948 所有奇数长度子数组的和

**第 948 名 · 1 次**　·　[力扣 1588](https://leetcode.cn/problems/sum-of-all-odd-length-subarrays/)　·　[返回索引](#题目索引)

给定正整数数组，求所有长度为奇数的连续非空子数组的元素和，再将这些和全部相加。即使片段内容相同，位置不同也要分别计入。

#### 输入与输出

输入一行正整数数组，输出全部奇数长度连续子数组的总和。

#### 数据范围与约定

输入一行 1 至 100 个正整数，每个值为 1 至 1000。只计算长度为一、三、五等奇数的片段，输出准确总和。

#### 示例 1

输入

~~~text
1 4 2 5 3
~~~

输出

~~~text
58
~~~

五个单元素片段的和共十五，三个长度三的片段和分别是七、十一、十，整段又贡献十五，合计五十八。

### 949 两数之和 III - 数据结构设计

**第 949 名 · 1 次**　·　[力扣 170](https://leetcode.cn/problems/two-sum-iii-data-structure-design/)　·　[返回索引](#题目索引)

设计一个初始为空的结构，支持添加一个整数，以及查询已有的两个不同位置上的整数之和能否等于给定目标。允许重复添加，查询不消耗元素。

#### 输入与输出

一行按顺序输入 0 x 表示添加、1 t 表示查询，各操作用分号分隔，空操作写 []。仅输出查询的布尔结果。

#### 数据范围与约定

课堂至多 24 条指令，添加值在 −100000 至 100000，目标为有符号 32 位整数。

#### 示例 1

输入

~~~text
0 1;0 3;0 5;1 4;1 7;0 3;1 6
~~~

输出

~~~text
[true, false, true]
~~~

先加入 1、3、5，目标 4 有 1 加 3，目标 7 无解。再加入一个 3 后可以用两次 3 组成 6。

### 950 子数组异或查询

**第 950 名 · 1 次**　·　[力扣 1310](https://leetcode.cn/problems/xor-queries-of-a-subarray/)　·　[返回索引](#题目索引)

给定一个正整数数组及多组下标区间。对每个闭区间，计算其中所有元素的按位异或结果，并按查询原顺序返回这些值。

#### 输入与输出

首行输入正整数数组，次行每对左右端点以空格分隔，不同查询以分号分隔，下标从零开始。输出异或结果列表。

#### 数据范围与约定

课堂数组长 1 至 40，每项在 1 至十亿。查询 1 至 20 组，左右端点有效且允许相等。

#### 示例 1

输入

~~~text
1 3 4 8
0 1;1 2;0 3;3 3
~~~

输出

~~~text
[2, 7, 14, 8]
~~~

第一个区间内 1 异或 3 得到 2，第二个区间 3 异或 4 得到 7，整段异或为 14，单项结果为 8。

### 951 形成两个异或相等数组的三元组数目

**第 951 名 · 1 次**　·　[力扣 1442](https://leetcode.cn/problems/count-triplets-that-can-form-two-arrays-of-equal-xor/)　·　[返回索引](#题目索引)

给定正整数数组，统计满足 0≤i<j≤k 且 k 小于数组长度的三元组个数。要求从 i 到 j 前一项的异或值等于从 j 到 k 的异或值，两段均非空。

#### 输入与输出

一行输入空格分隔的整数，输出符合条件的三元组数量。

#### 数据范围与约定

课堂输入 1 至 24 个整数，每项为 1 至一亿。数组不足两项时没有合法划分。

#### 示例 1

输入

~~~text
2 3 1 6 7
~~~

输出

~~~text
4
~~~

下标 0 到 2 和 2 到 4 的整段异或都为零，各有两个内部切分点，因此总共四组。

### 952 至少有 1 位重复的数字

**第 952 名 · 1 次**　·　[力扣 1012](https://leetcode.cn/problems/numbers-with-repeated-digits/)　·　[返回索引](#题目索引)

给定正整数 n，统计一到 n 的所有正整数中，有多少个数的十进制表示至少包含一位重复数字。每个数无论重复几个数字都只计一次。

#### 输入与输出

输入一行正整数 n，输出不大于 n 且至少有一个数字重复出现的正整数个数。

#### 数据范围与约定

输入一行正整数 n，范围 1 至 1000000000。区间包括 n 本身。数字使用通常十进制形式，不计人为添加的前导零。

#### 示例 1

输入

~~~text
20
~~~

输出

~~~text
1
~~~

一到二十中只有十一的两个数位相同，二十的二和零不同，其余两位数的数字也都不同，因此计数为一。

### 953 分隔数组以得到最大和

**第 953 名 · 1 次**　·　[力扣 1043](https://leetcode.cn/problems/partition-array-for-maximum-sum/)　·　[返回索引](#题目索引)

把数组分成若干个非空连续子数组，每一段的长度都不超过 k。每段内的所有元素会同时改成该段原本的最大值。求选择最佳切分后整个数组能达到的最大和。

#### 输入与输出

第一行输入非负整数数组，第二行输入每段长度上限 k，输出替换后的最大数组和。

#### 数据范围与约定

首行输入 1 至 12 个非负整数，每项不超过 100000000，次行输入 1 至数组长度的 k。必须恰好覆盖全部元素，不能跳过或重复使用，最终和在整数范围内。

#### 示例 1

输入

~~~text
1 15 7 9 2 5 10
3
~~~

输出

~~~text
84
~~~

将数组分成一、十五、七，单独的九，以及二、五、十这三段。替换后分别贡献四十五、九和三十，总和八十四。

### 954 可见点的最大数目

**第 954 名 · 1 次**　·　[力扣 1610](https://leetcode.cn/problems/maximum-number-of-visible-points/)　·　[返回索引](#题目索引)

平面上有一组点和一个固定观察位置。观察者可以自由转向，视野覆盖给定角度的闭扇形。位于扇形边界的点也能看见，重合点分别计数，与观察者位置相同的点始终可见。求同时能看见的最多点数。

#### 输入与输出

第一行是点矩阵，行内横纵坐标用空格隔开，点间以分号隔开。第二行输入视角度数，第三行输入观察者坐标。输出最多可见点数。

#### 数据范围与约定

演示点数为 1 至 24，点和观察者的两个整数坐标均为 0 至 100。视角为 0 至 359 的整数度。重复坐标合法，角度比较允许 1e-12 弧度的舍入误差。

#### 示例 1

输入

~~~text
2 1;2 2;1 2
90
1 1
~~~

输出

~~~text
3
~~~

观察者在一、一处，三个目标分别位于正右、右上和正上。把视野左端放在正右方向，九十度闭扇形能覆盖全部三个点。

### 955 爱生气的书店老板

**第 955 名 · 1 次**　·　[力扣 1052](https://leetcode.cn/problems/grumpy-bookstore-owner/)　·　[返回索引](#题目索引)

给定每分钟顾客数以及老板是否生气的标记。老板不生气时该分钟所有顾客满意，否则都不满意。可选择一次连续 minutes 分钟保持不生气，求一天最多能让多少顾客满意。

#### 输入与输出

第一行每分钟顾客数，第二行等长的生气标记，1 表示生气，0 表示不生气。第三行技巧持续分钟数。输出最大满意人数。

#### 数据范围与约定

课堂共 1 至 30 分钟，每分钟 0 至 1000 人，技巧时长在 1 与总分钟数之间。

#### 示例 1

输入

~~~text
1 0 1 2 1 1 7 5
0 1 0 1 0 1 0 1
3
~~~

输出

~~~text
16
~~~

原本满意的有 1、1、1、7 共十人。最后三分钟能额外挽回 1 和 5 两组共六人，最终十六人。

### 956 最大平均子段和 II

**第 956 名 · 1 次**　·　[力扣 644](https://leetcode.cn/problems/maximum-average-subarray-ii/)　·　[返回索引](#题目索引)

给定整数数组和正整数 k，请在所有长度至少为 k 的连续非空子数组中，找出最大平均值并返回。子数组的长度可以严格大于 k。

#### 输入与输出

第一行输入整数数组，第二行输入最短长度 k。输出最大平均值，原题允许十万分之一以内的误差。

#### 数据范围与约定

课堂长度 1 至 24，每项为 −10000 至 10000，k 在 1 和数组长度之间，允许全负数组。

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

下标 1 至 4 的四项为 12、−5、−6、50，和为 51，平均值 12.75，符合至少四项的要求且最大。

### 957 猜字谜

**第 957 名 · 1 次**　·　[力扣 1178](https://leetcode.cn/problems/number-of-valid-words-for-each-puzzle/)　·　[返回索引](#题目索引)

给出一批小写单词和若干由七个互异小写字母组成的谜面。若单词包含谜面的首字母，且单词的每个字母都在谜面中出现，就算作一条谜底。返回每道谜面的谜底数量，重复单词按输入次数计算。

#### 输入与输出

第一行空格分隔单词，第二行空格分隔谜面。输出与谜面原顺序对应的整数列表。

#### 数据范围与约定

演示包含 1 至 32 个长度为 4 至 50 的小写单词，谜面数量为 1 至 12，每个恰有七个互不重复的小写字母。单词中的字母允许重复。

#### 示例 1

输入

~~~text
aaaa asas able ability actt actor access
aboveyz abrodyz abslute absoryz actresz gaswxyz
~~~

输出

~~~text
[1, 1, 3, 2, 4, 0]
~~~

第一道谜面要求包含 a。单词 aaaa 满足条件，而含有 s 或 l 等谜面以外字母的单词不合格，所以第一项为一。

### 958 矩形区域不超过 K 的最大数值和

**第 958 名 · 1 次**　·　[力扣 363](https://leetcode.cn/problems/max-sum-of-rectangle-no-larger-than-k/)　·　[返回索引](#题目索引)

给定一个矩形整数矩阵和整数上界 K。请在矩阵中选择一个至少包含一个格子且行列都连续的子矩形，使其中所有数字之和不超过 K 并尽可能大。返回这个最大的和。

#### 输入与输出

第一行输入整数矩阵，行内空格、行间分号。第二行输入上界 K。输出最大可行和或 null。

#### 数据范围与约定

演示矩阵行列各为 1 至 6，每格取值为负一百至一百，K 在负十万到十万之间。额外支持无解输入，若没有合法的非空矩形则返回 null。

#### 示例 1

输入

~~~text
1 0 1;0 -2 3
2
~~~

输出

~~~text
2
~~~

选择第一行的三个元素，和是一加零再加一，刚好达到上界二。任何更大的值都不满足限制，所以最优结果就是二。

### 959 最后一块石头的重量

**第 959 名 · 1 次**　·　[力扣 1046](https://leetcode.cn/problems/last-stone-weight/)　·　[返回索引](#题目索引)

有一批正整数重量的石头，每次必须选最重的两块碰撞。若重量相同则两块都消失，否则留下重量等于两者之差的一块。不断操作直到至多剩一块，返回最后的重量，若全部消失则返回零。

#### 输入与输出

一行输入各石头重量，数字用空格隔开。输出剩余重量。

#### 数据范围与约定

演示 1 至 30 块石头，每块重量为 1 至 1000 的整数。相同重量的不同石头都要保留并分别参与碰撞。

#### 示例 1

输入

~~~text
2 7 4 1 8 1
~~~

输出

~~~text
1
~~~

先碰撞八和七，留下一。再碰撞四和二，留下二。此时一、二、一、一继续碰撞，最终余下一块重量为一的石头。

### 960 统计所有可行路径

**第 960 名 · 1 次**　·　[力扣 1575](https://leetcode.cn/problems/count-all-possible-routes/)　·　[返回索引](#题目索引)

给出一组城市在数轴上互不相同的位置，以及起点、终点和初始燃料。每步可以从当前城市前往任意另一座城市，消耗等于两城坐标差的绝对值。城市允许重复经过，终点也可以离开后再返回。统计所有在终点结束且燃料不为负的路线数，对 1000000007 取余。

#### 输入与输出

首行输入不同城市坐标，随后三行依次输入零基起点下标、零基终点下标和燃料，输出所有合法路线数对 1000000007 取余的结果。

#### 数据范围与约定

首行输入 2 至 20 个互不相同的城市坐标，范围 1 至 1000000000。随后三行分别输入从零计数的起点下标、终点下标和 0 至 200 的燃料。起点与终点可以相同，此时不移动也算一种。

#### 示例 1

输入

~~~text
2 3 6 8 5
1
3
5
~~~

输出

~~~text
4
~~~

起点坐标三、终点坐标八，五单位燃料刚好够向右行驶。途中坐标五和六都可以独立决定是否停靠，直接到达、只停五、只停六、两处都停，共四条路线。

### 961 出界的路径数

**第 961 名 · 1 次**　·　[力扣 576](https://leetcode.cn/problems/out-of-boundary-paths/)　·　[返回索引](#题目索引)

给定 m 行 n 列网格和一个起点，每步可以向上、下、左、右移动一格。球首次移出边界时立即停止。求不超过 maxMove 步能够出界的不同路径数，结果对 1000000007 取余。

#### 输入与输出

依次分五行输入行数、列数、最多步数、零基起始行号和列号，输出出界路径数对 1000000007 取余的结果。

#### 数据范围与约定

依次分五行输入行数、列数、允许步数、零基起始行和列。行列数均为 1 至 50，步数为 0 至 50，起点在网格内。不同方向序列分别计数，出界后不再移动。

#### 示例 1

输入

~~~text
2
2
2
0
0
~~~

输出

~~~text
6
~~~

从二乘二网格的左上角出发，向上或向左一步就出界。向下或向右后各有两个方向可以在第二步出界，共二加四等于六条。

### 962 下降路径最小和  II

**第 962 名 · 1 次**　·　[力扣 1289](https://leetcode.cn/problems/minimum-falling-path-sum-ii/)　·　[返回索引](#题目索引)

给定一个整数方阵，从每行恰好选择一个数字，要求任意相邻两行选择的列号不同，非相邻行不受此限制。求所选数字的最小总和。

#### 输入与输出

输入一行整数方阵，矩阵各行用分号分隔，元素用空格分隔，输出相邻行不同列的最小路径和。

#### 数据范围与约定

矩阵为 1 至 24 阶方阵，每项是 −99 至 99 的整数。相邻行可以移动任意列数，只要不在同一列。只有一行时直接取唯一元素。

#### 示例 1

输入

~~~text
1 2 3;4 5 6;7 8 9
~~~

输出

~~~text
13
~~~

可以选择第一行的一、第二行的五和第三行的七，列号为零、一、零。这样总和为十三，若改从第二列出发也不能取得更小的和。

### 963 最大得分的路径数目

**第 963 名 · 1 次**　·　[力扣 1301](https://leetcode.cn/problems/number-of-paths-with-max-score/)　·　[返回索引](#题目索引)

正方形棋盘右下角为起点 S，左上角为终点 E，其余位置为数字或障碍 X。每步只能向上、向左或向左上走一格，不能越过障碍。求路径上的最大数字和及达到最大和的路径数，路径数对十亿零七取余。无解时返回两个零。

#### 输入与输出

一行输入棋盘，每行写成连续字符串，各行之间用空格分开。输出 [最高分, 路径数]。

#### 数据范围与约定

演示棋盘边长为 2 至 7，数字为一至九，起点和终点的分值均为零，二者各出现一次且位置固定。路径数仅在最高分相等时相加。

#### 示例 1

输入

~~~text
E23 2X2 12S
~~~

输出

~~~text
[7, 1]
~~~

从右下角沿底边经过一和二，再向上经过二和终点，合计五分。更优的路线经右侧的二、三、二到达终点，共七分，且只有这一条。

### 964 数位成本和为目标值的最大数字

**第 964 名 · 1 次**　·　[力扣 1449](https://leetcode.cn/problems/form-largest-integer-with-digits-that-add-up-to-target/)　·　[返回索引](#题目索引)

数字一至九各有一个正整数书写成本，每个数字可以任意重复。请组成一个不含零的十进制正整数，使书写总成本恰好为 target，并且数值最大。结果以字符串给出，若无法做到则返回字符串零。

#### 输入与输出

首行依次列出数字一到九的成本，次行输入目标成本，输出最大数字串，无法恰好用完预算时输出 0。

#### 数据范围与约定

首行输入恰好九个整数，按数字一到九排列，每项成本为 1 至 5000。次行输入 1 至 160 的目标成本。必须用完全部预算，输出可能超出机器整数范围。

#### 示例 1

输入

~~~text
4 3 2 5 6 7 2 5 5
9
~~~

输出

~~~text
7772
~~~

成本最低为二，预算九最多写四位。数字七的成本也是二，先取三个七后，剩余成本三只能写二，得到最大的四位数 7772。

### 965 寻找数组的错位排列

**第 965 名 · 1 次**　·　[力扣 634](https://leetcode.cn/problems/find-the-derangement-of-an-array/)　·　[返回索引](#题目索引)

把一到 n 这 n 个整数重新排列，要求任意位置都不能出现原本位于该处的数，也就是第 i 项不等于 i。求符合要求的排列数量，对 1000000007 取余。

#### 输入与输出

输入一个正整数 n，输出没有任何固定位置的排列数量对 1000000007 取余的结果。

#### 数据范围与约定

输入一个 1 至 4000 的整数 n，位置从一开始编号。各数字恰好使用一次，不限制排列中其他元素的先后关系。

#### 示例 1

输入

~~~text
4
~~~

输出

~~~text
9
~~~

当 n 为四时，数字一有三种新去向。固定一种后，和目标位置元素互换有一种补全，形成更长循环有两种补全，合计九种。

### 966 统计子串中的唯一字符

**第 966 名 · 1 次**　·　[力扣 828](https://leetcode.cn/problems/count-unique-characters-of-all-substrings-of-a-given-string/)　·　[返回索引](#题目索引)

给定大写字母串。对每个非空连续子串，统计其中恰好出现一次的字母种类数，返回所有子串统计值之和。内容相同但起止位置不同的子串分别计数。

#### 输入与输出

输入一行大写字母，输出所有子串中唯一字母数量的总和。

#### 数据范围与约定

课堂长度 1 至 50，只含 A 至 Z。单个字母子串贡献一，同一个字母重复出现时不计入该段。

#### 示例 1

输入

~~~text
ABA
~~~

输出

~~~text
8
~~~

ABA 的三个单字串贡献三，AB 和 BA 各贡献二，整串中只有 B 唯一，再贡献一，合计八。

### 967 字符串轮转

**第 967 名 · 1 次**　·　[力扣 面试题 01.09](https://leetcode.cn/problems/string-rotation-lcci/)　·　[返回索引](#题目索引)

判断第二个字符串能否通过把第一个字符串开头的一段移到末尾得到。允许移动零个字符，区分大小写，要求最多调用一次判断子串的函数。

#### 输入与输出

前两行各输入一个字符串，空串留空行。输出 true 或 false。

#### 数据范围与约定

每行 0 至 40 个可打印 ASCII 字符，两条空串互为轮转，不同长度一定失败。

#### 示例 1

输入

~~~text
waterbottle
erbottlewat
~~~

输出

~~~text
true
~~~

把 waterbottle 的前 3 个字符 wat 移到最后，剩余 erbottle 与 wat 连接得到 erbottlewat。

### 968 错误的集合

**第 968 名 · 1 次**　·　[力扣 645](https://leetcode.cn/problems/set-mismatch/)　·　[返回索引](#题目索引)

集合中原有从一到 n 的全部整数各一次。由于录入出错，其中一个数被替换成了另一个已经存在的数。根据错误数组返回重复出现的数和因此丢失的数，重复项排在前面。

#### 输入与输出

一行输入空格分隔的整数。输出 [重复数, 缺失数]。

#### 数据范围与约定

演示长度为 2 至 48，每个数在 1 至 n 之间。恰有一个数出现两次、一个数没有出现，其他数都只出现一次。

#### 示例 1

输入

~~~text
1 2 2 4
~~~

输出

~~~text
[2, 3]
~~~

原集合应当包含一、二、三、四。二被登记了两次而三未出现，所以先输出二，再输出三。

### 969 IPO 项目选择

**第 969 名 · 1 次**　·　[力扣 502](https://leetcode.cn/problems/ipo/)　·　[返回索引](#题目索引)

榜单题名为「IPO」（502）。

企业拥有初始资本，每个项目都有启动所需的最低资本和完成后可以获取的净利润。启动项目只检查门槛，完成后把利润加入资本。每个项目至多做一次，最多选择 k 个项目，返回最终可以拥有的最大资本。

#### 输入与输出

第一行输入项目数上限 k，第二行初始资本，第三行空格分隔利润，第四行按相同次序输入项目门槛。输出最终最大资本。

#### 数据范围与约定

演示有 1 至 9 个项目，初始资本与门槛在 0 至 1000000000 之间，利润为 0 至 10000，允许选择 0 至 100 个项目，也允许一开始就没有可选项目。

#### 示例 1

输入

~~~text
2
0
1 2 3
0 1 1
~~~

输出

~~~text
4
~~~

初始资本为零时只能先做第一个项目，得到一单位资本。此时后两个项目都可启动，选择利润为三的项目后总资本为四。

### 970 合法二叉搜索树

**第 970 名 · 1 次**　·　[力扣 面试题 04.05](https://leetcode.cn/problems/legal-binary-search-tree-lcci/)　·　[返回索引](#题目索引)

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

### 971 重新排列日志文件

**第 971 名 · 1 次**　·　[力扣 937](https://leetcode.cn/problems/reorder-data-in-log-files/)　·　[返回索引](#题目索引)

给定若干条日志，每条由一个标识符和若干词组成。字母日志按正文的字典序排列，正文相同按标识符排序。数字日志排在最后并保持原顺序。返回全部重排后的日志。

#### 输入与输出

一行输入日志，分号分隔，日志内部单空格分词。输出重排后的日志列表。

#### 数据范围与约定

1 至 15 条日志，每条至多 64 个字符。标识由小写字母或数字组成，正文非空且词均为小写字母或均为数字。

#### 示例 1

输入

~~~text
d2 8 1;l3 art can;d1 3;l1 art can;l2 zoo
~~~

输出

~~~text
[l1 art can, l3 art can, l2 zoo, d2 8 1, d1 3]
~~~

两条 art can 的正文相同，l1 先于 l3。数字日志 d2 的正文虽大于 d1，仍按原顺序排在它前面。

### 972 最后一个能上公交车的人

**第 972 名 · 1 次**　·　[力扣 1204](https://leetcode.cn/problems/last-person-to-fit-in-the-bus/)　·　[返回索引](#题目索引)

榜单题名为「最后一个能进入电梯的人」（1204）。

一辆公共汽车最多承载一千单位重量。排队表给出乘客编号、姓名、重量和上车轮次。必须按轮次依次上车，不允许跳过前面的人。请找出最后一名可以上车的人并返回姓名。

#### 输入与输出

四行分别输入乘客编号、姓名、重量和上车轮次，行内空格分隔。各列同一位置表示同一位乘客。输出最后上车者的姓名。

#### 数据范围与约定

演示 1 至 32 人，编号为互异三十二位整数，姓名由 1 至 16 个英文字母组成，重量为正三十二位整数。轮次恰为从一到人数的一个排列，保证第一位乘客能上车。

#### 示例 1

输入

~~~text
4 2 1 3
Dan Bob Alice Cara
200 350 250 300
4 2 1 3
~~~

输出

~~~text
Cara
~~~

虽然录入顺序不同，依轮次先后上车的是 Alice、Bob、Cara，累计重量分别为二百五十、六百、九百。下一位 Dan 会使总重超过一千，故返回 Cara。

### 973 元素和小于等于阈值的正方形的最大边长

**第 973 名 · 1 次**　·　[力扣 1292](https://leetcode.cn/problems/maximum-side-length-of-a-square-with-sum-less-than-or-equal-to-threshold/)　·　[返回索引](#题目索引)

在给定的非负整数矩阵中寻找边平行于行列且内部所有数之和不超过阈值的正方形，输出最大边长。若连一个格子都不合格则输出零。

#### 输入与输出

首行给出矩阵，各行用分号分隔，同一行的数字用空格分隔。次行给出阈值，输出最大合格正方形的边长。

#### 数据范围与约定

首行是矩阵，行列数分别为 1 至 16，元素均为 0 至 10000 的整数。次行阈值为 0 至 100000 的整数，等于阈值也算合格。

#### 示例 1

输入

~~~text
1 1 3;1 1 3;1 1 3
4
~~~

输出

~~~text
2
~~~

最左两列的前两行组成和为四的正方形，恰好符合阈值。边长为三时必须覆盖第三列，总和超标，所以答案是二。

### 974 缺失的区间

**第 974 名 · 1 次**　·　[力扣 163](https://leetcode.cn/problems/missing-ranges/)　·　[返回索引](#题目索引)

给定整数闭区间和其中一个严格递增的整数数组。用尽可能少的互不重叠的闭区间覆盖所有未出现在数组中的整数，不能包含已出现的数。按起点升序返回每段的两个端点。

#### 输入与输出

首行输入有序整数，空数组写 []。第二、三行分别为下界、上界。输出闭区间列表。

#### 数据范围与约定

课堂至多 40 个数，范围的上下界在负十亿至十亿之间，允许上下界相等，数组值必须在范围内。

#### 示例 1

输入

~~~text
0 1 3 50 75
0
99
~~~

输出

~~~text
[[2, 2], [4, 49], [51, 74], [76, 99]]
~~~

0、1 连续，3 之前缺少 2，随后 4 至 49、51 至 74 和 76 至 99 也分别形成不可再合并的缺口。

### 975 员工的重要性

**第 975 名 · 1 次**　·　[力扣 690](https://leetcode.cn/problems/employee-importance/)　·　[返回索引](#题目索引)

给出员工编号、各自的重要值以及直接上下级关系。请计算指定员工及其所有直接、间接下属的重要值之和。不属于该员工管理范围的人不计入。

#### 输入与输出

四行依次为员工编号、重要值、直接上级编号和查询员工号。前三行各项用空格分隔，同一列表示同一人。输出管理范围内的重要值总和。

#### 数据范围与约定

演示有 1 至 20 名员工，编号为 1 至 2000 的互异整数，重要值为负一百至一百。每人最多有一位直接上级，管理关系无环，零表示没有上级。目标员工必须存在。

#### 示例 1

输入

~~~text
1 2 3
5 3 3
0 1 1
1
~~~

输出

~~~text
11
~~~

编号一的员工自身重要值是五，直接管理编号二和三，后两人的重要值均为三。将三人相加得到十一。

### 976 两地调度

**第 976 名 · 1 次**　·　[力扣 1029](https://leetcode.cn/problems/two-city-scheduling/)　·　[返回索引](#题目索引)

公司要把偶数名候选人派往甲乙两个城市，每人只能去一地，且两个城市最后的人数必须一样多。给出每个人去两地的费用，求最小总费用。

#### 输入与输出

输入费用矩阵，每人两笔费用以空格分隔，不同人用分号分隔。输出两地人数相同时的最低总费用。

#### 数据范围与约定

输入 2 至 32 行两列的矩阵，行数是偶数，每行按甲地、乙地顺序给出两个 1 至 1000 的整数费用。

#### 示例 1

输入

~~~text
10 20;30 200;400 50;30 20
~~~

输出

~~~text
110
~~~

前两人去甲地分别花十和三十，后两人去乙地分别花五十和二十。四人合计一百一十，改派会使费用增加。

### 977 词典中最长的单词

**第 977 名 · 1 次**　·　[力扣 720](https://leetcode.cn/problems/longest-word-in-dictionary/)　·　[返回索引](#题目索引)

给出一组小写单词。从空串开始，每次只能在末尾添加一个字母，且每次添加后得到的单词必须在词典中。返回能构造的最长单词，长度相同取字典序最小者，没有可构造单词则返回空串。

#### 输入与输出

一行输入空格分隔的单词，输出可逐字构造的最长单词，并列取字典序最小。没有答案时输出空串。

#### 数据范围与约定

词典有 1 至 32 项，单词由 1 至 16 个小写英文字母组成。相同单词重复出现不增加可构造长度，不要求按输入顺序取词。

#### 示例 1

输入

~~~text
world w wo wor worl
~~~

输出

~~~text
world
~~~

可以依次构造 w、wo、wor、worl 和 world。虽然 world 在输入中出现得更早，也可以用完整前缀链逐步构造它。

### 978 N叉树的后序遍历

**第 978 名 · 1 次**　·　[力扣 590](https://leetcode.cn/problems/n-ary-tree-postorder-traversal/)　·　[返回索引](#题目索引)

给定一棵有序 N 叉树，返回节点值的后序遍历结果。先从左到右完整遍历所有孩子子树，最后访问当前节点。

#### 输入与输出

一行输入层序，根后按父节点顺序给出各组孩子，组首写 null，末尾空组可省略。输出后序列表。

#### 数据范围与约定

层序至多 48 项，空树写 []。连续两个 null 表示前一组没有孩子，相同节点值按各自位置输出。

#### 示例 1

输入

~~~text
1 null 3 2 4 null 5 6
~~~

输出

~~~text
[5, 6, 3, 2, 4, 1]
~~~

先按顺序处理 3 的两个孩子 5 和 6，再记录 3。接着记录 2、4，最后才是根 1。

### 979 序列重建

**第 979 名 · 1 次**　·　[力扣 444](https://leetcode.cn/problems/sequence-reconstruction/)　·　[返回索引](#题目索引)

给定一个由一到 n 组成的排列以及若干整数序列，判断原排列是不是唯一的最短公共超序列。每个序列的所有元素都要按原有次序出现，可以不连续。缺少目标元素或存在矛盾时返回假。

#### 输入与输出

三行分别输入目标排列、各序列长度、按给定顺序拼接的全部元素。行内空格分隔，无序列时后两行写 []。输出 true 或 false。

#### 数据范围与约定

演示排列长度为 1 至 10，序列至多 16 条，非空且每个值都在 1 至 n 之间，总长度至多 64。允许重复给出相同的先后约束，无序列时返回假。

#### 示例 1

输入

~~~text
1 2 3
2 2
1 2 1 3
~~~

输出

~~~text
false
~~~

两条序列只规定一在二和三前面，没有规定二和三谁先出现。因此一二三和一三二都成立，原排列并不唯一。

### 980 冗余连接

**第 980 名 · 1 次**　·　[力扣 684](https://leetcode.cn/problems/redundant-connection/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 冗余连接](https://programmercarl.com/algo/other/0684-redundant-connection.html)

一棵无向树额外增加了一条连接不同节点的边，边的输入顺序可能已被打乱。请删除恰好一条边使图恢复为树。若有多条可选边，返回它们中在输入列表里最晚出现的那条，端点顺序沿用原记录。

#### 输入与输出

一行输入无向边矩阵，每条边写两个端点，以分号分隔多条边。输出应删除的端点对。

#### 数据范围与约定

演示图有 3 至 12 个节点，与边数相等，节点号从一开始。输入必须连通，无自环或重复无向边。最终恰好只有一个环。

#### 示例 1

输入

~~~text
1 2;1 3;2 3
~~~

输出

~~~text
[2, 3]
~~~

前三条边形成三角形，删除任一条都能保留连通性并消去环。二号与三号之间的边在输入中最后出现，因此返回它。

### 981 相似字符串组

**第 981 名 · 1 次**　·　[力扣 839](https://leetcode.cn/problems/similar-string-groups/)　·　[返回索引](#题目索引)

给定一组由相同字母重新排列而成的字符串。若两个词相同，或交换其中一个词的两个字符后可以得到另一个词，则称它们直接相似。能通过若干次直接相似关系连接的词属于同组。求共有多少个组。

#### 输入与输出

一行输入空格分隔的单词，输出相似字符串组数。

#### 数据范围与约定

演示有 1 至 14 个字符串，每个串长 1 至 9，均为小写英文字母且互为字母异位词。允许出现相同字符串，也允许有重复字母。

#### 示例 1

输入

~~~text
tars rats arts star
~~~

输出

~~~text
2
~~~

tars 与 rats 相似，rats 与 arts 也相似，所以三者属于同组。star 无法通过给定词与它们连接，单独成为第二组。

### 982 将字符串翻转到单调递增

**第 982 名 · 1 次**　·　[力扣 926](https://leetcode.cn/problems/flip-string-to-monotone-increasing/)　·　[返回索引](#题目索引)

给出一个只包含零和一的字符串，每次可以把一个字符从零改成一或从一改成零。求使所有零都在所有一之前的最少修改次数。

#### 输入与输出

一行输入非空二进制字符串，输出使其单调不降的最少单字符翻转次数。

#### 数据范围与约定

输入一行由 1 至 120 个半角数字零或一组成的字符串。结果可以全零或全一，已经单调时不必修改。

#### 示例 1

输入

~~~text
00110
~~~

输出

~~~text
1
~~~

在 00110 中，末尾的零位于一之后。把它改成一即可得到 00111，至少需要一次修改，因此答案是一。

### 983 从字符串生成二叉树

**第 983 名 · 1 次**　·　[力扣 536](https://leetcode.cn/problems/construct-binary-tree-from-string/)　·　[返回索引](#题目索引)

给定一个表示二叉树的字符串，返回树根。先写节点的有符号整数值，随后最多两个括号组依次表示左右子树，空括号表示该孩子缺失。空字符串表示空树。

#### 输入与输出

一行输入树表达式，空树留空行。输出紧凑层序列表，缺失位置用 null 表示。

#### 数据范围与约定

课堂表达式至多 80 个字符，节点值为一至四位十进制数字，可有负号，不含空格。一个非空孩子组默认是左孩子。

#### 示例 1

输入

~~~text
4(2(3)(1))(6(5))
~~~

输出

~~~text
[4, 2, 6, 3, 1, 5]
~~~

4 后第一组以 2 为根，下面依次有 3 和 1。第二组以 6 为根，只有左孩子 5，所以得到六个层序节点。

### 984 K 次取反后最大化的数组和

**第 984 名 · 1 次**　·　[力扣 1005](https://leetcode.cn/problems/maximize-sum-of-array-after-k-negations/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · K 次取反后最大化的数组和](https://programmercarl.com/algo/greedy/1005-maximize-sum-of-array-after-k-negations.html)

给定整数数组与整数 k，每次任选一个下标将该数变为它的相反数，允许重复选择同一位置。要求恰好操作 k 次，返回最终数组和的最大值。

#### 输入与输出

首行输入整数数组，第二行输入操作次数，输出最大的最终总和。

#### 数据范围与约定

课堂长度为 1 至 24，每项在 −100 至 100，k 为 1 至 30。零取反后仍是零。

#### 示例 1

输入

~~~text
-3 -1 2
3
~~~

输出

~~~text
4
~~~

先取反 −3 和 −1 得到 3 和 1，第三次必须取反，选择绝对值最小的 1，只损失两分，最终和为 4。

### 985 实现一个魔法字典

**第 985 名 · 1 次**　·　[力扣 676](https://leetcode.cn/problems/implement-magic-dictionary/)　·　[返回索引](#题目索引)

用一组互不相同的单词建立魔法字典。对每个查询词，判断能否恰好修改其中一个字符得到字典中的某个单词，不能增加或删除字符。

#### 输入与输出

首行字典，次行查询，单词之间用空格分隔，空查询写 []。输出各次查询的布尔值。

#### 数据范围与约定

字典含 1 至 12 个不同单词，查询至多 12 次。每个单词为 1 至 10 个小写字母，可重复查询。

#### 示例 1

输入

~~~text
hello leetcode
hello hhllo hell
~~~

输出

~~~text
[false, true, false]
~~~

hello 本身没有改动且找不到相差一位的其他词，hhllo 可把第二位改为 e。hell 和长度不同的 hello 不能只靠替换匹配。

### 986 甲板上的战舰

**第 986 名 · 1 次**　·　[力扣 419](https://leetcode.cn/problems/battleships-in-a-board/)　·　[返回索引](#题目索引)

字符矩阵表示甲板，X 为战舰占用格，英文句点为空格。每艘战舰是一格宽的连续水平或竖直线段，不同战舰不能在上下左右方向紧邻。请返回甲板上战舰的数量。

#### 输入与输出

一行输入甲板的各行字符串，行间用空格隔开。输出战舰总数。

#### 数据范围与约定

演示矩阵行列各为 1 至 8，允许单格战舰、全空甲板和仅在对角线接触的不同战舰。出现拐弯或分叉的形状将被拒绝。

#### 示例 1

输入

~~~text
X..X ...X ...X
~~~

输出

~~~text
2
~~~

从左上角出发能找到一艘单格战舰，右侧一列的三个 X 属于同一艘竖直战舰，所以总数为二。

### 987 我的日程安排表 I

**第 987 名 · 1 次**　·　[力扣 729](https://leetcode.cn/problems/my-calendar-i/)　·　[返回索引](#题目索引)

从空日程表开始依次预约半开区间，开始时刻包含，结束时刻不含。若与已接受预约有重叠则拒绝并保持原状，否则接受。按预约顺序返回每次是否成功。

#### 输入与输出

一行输入预约序列，各次用分号分隔，每次给出开始与结束时间，空序列写 []。输出布尔列表。

#### 数据范围与约定

课堂至多 20 次预约，开始时间非负，严格小于结束时间，结束时间不超过十亿。相接但不交叠的预约可以共存。

#### 示例 1

输入

~~~text
10 20;15 25;20 30
~~~

输出

~~~text
[true, false, true]
~~~

第一段 10 至 20 可登记，第二段与其有重叠而失败。第三段恰从 20 开始，不受被拒绝的第二段影响。

### 988 等差数列中缺失的数字

**第 988 名 · 1 次**　·　[力扣 1228](https://leetcode.cn/problems/missing-number-in-arithmetic-progression/)　·　[返回索引](#题目索引)

原有一列等差数，删除了其中一项但保留了原来的首项与末项。给出按原顺序排列的剩余整数，求被删除的数字。公差可以为正数、负数或零。

#### 输入与输出

一行输入按原顺序保留的数字，以空格分隔。输出缺失数字。

#### 数据范围与约定

演示剩余长度为 3 至 40，元素在三十二位有符号整数范围内，保证可以由一个整数等差数列删除一个内部项得到。用宽整数计算和与差。

#### 示例 1

输入

~~~text
5 9 13 21 25
~~~

输出

~~~text
17
~~~

首项五，末项二十五，原来共有六项，因此公差为四。十三和二十一之间缺少了十七，补回后相邻差重新相同。

### 989 最小不兼容性

**第 989 名 · 1 次**　·　[力扣 1681](https://leetcode.cn/problems/minimum-incompatibility/)　·　[返回索引](#题目索引)

把整数数组的所有元素分到 k 个等大的非空组中，每组内部不能含相同的数。每组的不兼容性为最大值减最小值，求各组不兼容性总和的最小值。若无合法划分返回负一。

#### 输入与输出

首行输入空格分隔的正整数，次行输入组数 k，输出各组极差之和的最小值。无法划分时输出 -1。

#### 数据范围与约定

数组长度 n 为 1 至 10，元素值在 1 到 n 之间。次行正整数 k 能整除 n。相同数的不同出现分别使用，每个位置恰好属于一组。

#### 示例 1

输入

~~~text
1 2 1 4
2
~~~

输出

~~~text
4
~~~

把两个一分开，分别配上二和四，两组极差是一和三。两个一不能同组，因此总和四已经最小。

### 990 设置交集大小至少为2

**第 990 名 · 1 次**　·　[力扣 757](https://leetcode.cn/problems/set-intersection-size-at-least-two/)　·　[返回索引](#题目索引)

给定若干整数闭区间，选择一个整数集合，使每个区间内都至少包含集合中两个不同的数。相同的数可以同时满足多个区间，求集合大小的最小值。

#### 输入与输出

输入若干闭区间，每对左右端点用空格分隔，区间之间用分号分隔。输出满足双重覆盖所需的最少不同整数个数。

#### 数据范围与约定

输入 1 至 24 行，每行给出一个闭区间的左右整数端点，范围为 0 至 80，左端点严格小于右端点。两个端点都属于区间。

#### 示例 1

输入

~~~text
1 3;1 4;2 3;3 5
~~~

输出

~~~text
3
~~~

区间二到三要求同时选二和三，区间三到五还需要补一个数。选二、三、五即可兼顾其他区间，所以最少三个。

### 991 四因数

**第 991 名 · 1 次**　·　[力扣 1390](https://leetcode.cn/problems/four-divisors/)　·　[返回索引](#题目索引)

给定若干正整数。对每个恰好拥有四个不同正因数的数，计算这四个因数之和，再把所有符合条件的和相加。若没有符合条件的数则返回零。

#### 输入与输出

一行输入用空格分隔的正整数数组，输出符合条件的所有因数和。

#### 数据范围与约定

演示数组长度为 1 至 24，每个数在 1 至 100000 之间。不同位置上的同一个数应分别计入结果。一个数的平方根若为整数只能计算一次。

#### 示例 1

输入

~~~text
21 4 7
~~~

输出

~~~text
32
~~~

二十一的因数是一、三、七和二十一，总和为三十二。四和七分别只有三个和两个因数，因此这两项不贡献结果。

### 992 抛掷硬币

**第 992 名 · 1 次**　·　[力扣 1230](https://leetcode.cn/problems/toss-strange-coins/)　·　[返回索引](#题目索引)

独立抛掷若干枚硬币，每枚只抛一次，给定各自出现正面的概率和目标次数。求全部硬币中恰好有目标次数为正面的概率。

#### 输入与输出

首行输入以空格分隔的十进制正面概率，次行给出目标正面个数，输出恰好达到目标的概率。

#### 数据范围与约定

首行输入 1 至 12 个介于 0 和 1 之间的概率，保留整数部分，小数点后至多六位。次行目标为从零到硬币总数的整数，绝对误差在十的负六次方以内即可。

#### 示例 1

输入

~~~text
0.25 0.75
1
~~~

输出

~~~text
0.625
~~~

两枚硬币恰好一枚正面，可能是先正后反或先反后正。两种概率分别为十六分之一和十六分之九，相加为 0.625。

### 993 查询球队积分

**第 993 名 · 1 次**　·　[力扣 1212](https://leetcode.cn/problems/team-scores-in-football-tournament/)　·　[返回索引](#题目索引)

给出球队编号、球队名称和比赛结果。每场比赛胜方获得三分，败方零分，平局双方各得一分。请汇总所有球队的积分，包括没有参加任何比赛的队伍。按总积分降序排列，同分时按球队编号升序排列。

#### 输入与输出

第一行球队编号，第二行对应队名，第三行比赛矩阵。每场写主队编号、客队编号、主队进球、客队进球，场次之间用分号分隔，无比赛写 []。输出各项为编号、名称和积分的列表。

#### 数据范围与约定

演示 1 至 16 支球队，编号是互异的三十二位整数，队名由 1 至 16 个英文字母组成。最多 32 场比赛，双方编号均有效且不同，进球数为非负三十二位整数。相同对阵的不同场次都要计入。

#### 示例 1

输入

~~~text
2 3 4
Bears Fox Lions
4 3 2 0;2 4 1 1
~~~

输出

~~~text
[4 Lions 4, 2 Bears 1, 3 Fox 0]
~~~

四号队先战胜三号队获得三分，随后与二号队战平再得一分。二号队得到一分，三号队为零分，积分榜依次是四、二、三。

### 994 生命游戏

**第 994 名 · 1 次**　·　[力扣 289](https://leetcode.cn/problems/game-of-life/)　·　[返回索引](#题目索引)

给出由零和一组成的矩形棋盘，分别表示死亡和存活。每格有上下左右及四个对角方向的邻居，越界位置忽略。活细胞在恰有两个或三个活邻居时存活，死细胞在恰有三个活邻居时复活，其他情况下一代均死亡。求同时更新一次后的棋盘。

#### 输入与输出

一行输入矩阵，行内数字以空格分隔，行间用分号分隔。输出更新后的二维数组。

#### 数据范围与约定

演示棋盘有 1 至 6 行和 1 至 6 列。边角处只有部分邻居，邻居数不含格子自身。所有格子先一起判断，再进入新的一代。

#### 示例 1

输入

~~~text
0 1 0;0 1 0;0 1 0
~~~

输出

~~~text
[[0, 0, 0], [1, 1, 1], [0, 0, 0]]
~~~

三格竖线中间的活格有两个活邻居，可以存活。它左右的死格都有三个活邻居，各自复活，上下端点因邻居太少而死亡。

### 995 摘樱桃

**第 995 名 · 1 次**　·　[力扣 741](https://leetcode.cn/problems/cherry-pickup/)　·　[返回索引](#题目索引)

在方形网格中从左上角只向下或向右走到右下角，再只向上或向左回到起点。负一格是不可通行的障碍，零格为空，一格有一颗樱桃，每颗只能采一次。求最多能采几颗，无法往返则为零。

#### 输入与输出

输入一行方阵，矩阵行之间用分号分隔，行内数字用空格分隔。输出一次完整往返能采到的最多樱桃数。

#### 数据范围与约定

输入 1 至 6 阶方阵，只含 -1、0、1，起点和终点都不是障碍。可以原路返回，已经采过的格子再次经过不增加收益。

#### 示例 1

输入

~~~text
0 1 -1;1 0 -1;1 1 1
~~~

输出

~~~text
5
~~~

去程向右、下、下、右采到三颗。返程沿底行向左两格再向上两格，可以再采两颗，五颗樱桃全部采完。

### 996 栅栏涂色

**第 996 名 · 1 次**　·　[力扣 276](https://leetcode.cn/problems/paint-fence/)　·　[返回索引](#题目索引)

给一排 n 根依次编号的栅栏涂色，每根可以选 k 种颜色中的一种。要求不能有连续三根或更多的栅栏颜色相同，求不同涂色方案的数量。

#### 输入与输出

首行输入栅栏根数 n，次行输入颜色数 k，输出没有连续三根同色的涂法数量。

#### 数据范围与约定

分两行输入整数 n 和 k，分别为 1 至 10 和 1 至 8。颜色可以重复使用，只要不形成三个连续同色位置。范围内方案数不超过有符号整数上限。

#### 示例 1

输入

~~~text
3
2
~~~

输出

~~~text
6
~~~

三根栅栏、两种颜色原有八种方案，去掉三根全部为第一种色和全部为第二种色的两种方案，剩下六种。

### 997 回文排列 II

**第 997 名 · 1 次**　·　[力扣 267](https://leetcode.cn/problems/palindrome-permutation-ii/)　·　[返回索引](#题目索引)

将给定字符串中的全部字符重新排列，返回所有互不相同的回文排列。每个输入字符都必须被使用一次，若没有合法排列就返回空列表。

#### 输入与输出

输入一行小写字母串。课件统一按字典序输出所有不同的回文串。

#### 数据范围与约定

课堂串长 1 至 8。最多只有一种字母的次数可以是奇数，奇数次字母放在回文中央。

#### 示例 1

输入

~~~text
aabb
~~~

输出

~~~text
[abba, baab]
~~~

aabb 可用一个 a 和一个 b 组成左半串 ab 或 ba，镜像后得到 abba 和 baab 两种排列。

### 998 时钟指针的夹角

**第 998 名 · 1 次**　·　[力扣 1344](https://leetcode.cn/problems/angle-between-hands-of-a-clock/)　·　[返回索引](#题目索引)

在一只正常走动的十二小时制时钟上，给定整点小时数和当前分钟数。时针随分钟持续前进，求时针与分针形成的较小角度，以度为单位。

#### 输入与输出

第一行输入小时，第二行输入分钟，输出较小角度。

#### 数据范围与约定

小时为 1 至 12，分钟为 0 至 59。结果在零至一百八十度之间，可能包含半度。

#### 示例 1

输入

~~~text
3
30
~~~

输出

~~~text
75.0
~~~

3 点 30 分时，分针指向 180 度，时针已移动到 105 度，两者的较小夹角是 75 度。

### 999 地下城游戏

**第 999 名 · 1 次**　·　[力扣 174](https://leetcode.cn/problems/dungeon-game/)　·　[返回索引](#题目索引)

骑士从地下城左上角出发，每次只能向右或向下移动一格，目标是右下角。进入任意房间时立刻加上格子内的整数，生命值在出发前和每次变化后都必须严格为正。求可完成旅程的最小初始生命值。

#### 输入与输出

输入地下城矩阵，用分号分隔各行，行内整数以空格分隔。输出能活着到达右下角的最小初始生命值。

#### 数据范围与约定

输入 1 至 12 行、1 至 12 列的矩阵，每格是 −1000 至 1000 的整数。起点和终点也会触发生命变化。

#### 示例 1

输入

~~~text
-2 -3 3;-5 -10 1;10 30 -5
~~~

输出

~~~text
7
~~~

以七点生命沿上边向右两次再向下两次，生命依次为五、二、五、六、一。更少的初始生命无论走哪条路都会降到零或更低。

### 1000 数组的相对排序

**第 1000 名 · 1 次**　·　[力扣 1122](https://leetcode.cn/problems/relative-sort-array/)　·　[返回索引](#题目索引)

给定两个整数数组，第二个数组中的值互异且均在第一个数组中出现。重排第一个数组，先按第二个数组顺序排列所有指定值，未指定的值放在最后并按升序排列。

#### 输入与输出

第一行输入待排数组，第二行输入指定次序数组。输出排好的完整数组。

#### 数据范围与约定

第一行 1 至 40 项，每项在 0 至 1000。第二行至少一项，指定值互不重复，第一行的重复值不能删去。

#### 示例 1

输入

~~~text
2 3 1 3 2 4 6 7 9 2 19
2 1 4 3 9 6
~~~

输出

~~~text
[2, 2, 2, 1, 4, 3, 3, 9, 6, 7, 19]
~~~

先写出三个 2，再按次序写入 1、4、两个 3、9、6，剩下的 7 和 19 按数值升序放到最后。

### 1001 统计重复个数

**第 1001 名 · 1 次**　·　[力扣 466](https://leetcode.cn/problems/count-the-repetitions/)　·　[返回索引](#题目索引)

把 s1 连续拼接 n1 次得到源串，把 s2 连续拼接 n2 次得到一组目标串。允许从源串中任意删除字符，保留字符的顺序不变。求最多能得到连续拼接的多少组目标串。

#### 输入与输出

依次分四行输入源串、源重复次数、目标串、每组目标串的重复次数。输出能作为子序列得到的最大整组数。

#### 数据范围与约定

依次分四行输入 s1、n1、s2、n2。两个字符串均由 1 至 32 个小写英文字母组成，两个重复次数均为 1 至 1000000 的整数。允许跨越相邻源串的边界匹配。

#### 示例 1

输入

~~~text
acb
4
ab
2
~~~

输出

~~~text
2
~~~

每个 acb 保留 a 和 b 可得到一个 ab，四份源串最多得到四个 ab。每两个 ab 构成一组，故可得到两组。

### 1002 课程安排 IV

**第 1002 名 · 1 次**　·　[力扣 1462](https://leetcode.cn/problems/course-schedule-iv/)　·　[返回索引](#题目索引)

有 n 门编号从零开始的课程。每条关系 a b 表示学习 b 前要先修 a，先修条件可间接传递。按查询顺序判断第一门课是否为第二门课的直接或间接先修课，返回布尔值列表。

#### 输入与输出

三行依次输入课程数、先修关系矩阵、查询矩阵。每行记录写两个编号，记录之间用分号分隔，空矩阵写 []。输出按查询排列的布尔值列表。

#### 数据范围与约定

演示范围为 2 至 10 门课程，至多 24 条关系、12 条查询。原题无环，演示还允许重复边、重复查询和环。先修关系按至少一条边的有向路径判定，只有能沿环返回的课程才可达自身。

#### 示例 1

输入

~~~text
3
0 1;1 2
0 2;2 0;1 2
~~~

输出

~~~text
[true, false, true]
~~~

课程零指向一，一指向二，因此零是二的间接先修课。二无法反向回到零，而一到二的直接关系也应返回真。

### 1003 传递信息

**第 1003 名 · 1 次**　·　[力扣 LCP 07](https://leetcode.cn/problems/chuan-di-xin-xi/)　·　[返回索引](#题目索引)

编号从零到 n 减一的玩家之间存在若干单向传递关系。消息最初在零号玩家手中，每轮都必须沿一条关系传给下一名玩家。经过恰好 k 轮后，消息到达最后一名玩家的不同传递方案有多少种？允许多次经过同一玩家。

#### 输入与输出

依次输入玩家数、传递关系矩阵和轮数。每条关系用起点和终点表示，多条关系用分号分隔，无边写 []。输出整数方案数。

#### 数据范围与约定

演示有 2 至 10 名玩家，1 至 5 轮和至多 20 条有向关系。重复记录视为可区分的通道，单轮选择至多二十种。即使提前到达终点，也必须继续传完剩余轮次。

#### 示例 1

输入

~~~text
4
0 1;0 2;1 3;2 3;0 3
2
~~~

输出

~~~text
2
~~~

两轮内可以从零经一到三，也可以经二到三。零直接到三仅用一轮，三没有出边，因而这条路线不计入答案。

### 1004 节点间通路

**第 1004 名 · 1 次**　·　[力扣 面试题 04.01](https://leetcode.cn/problems/route-between-nodes-lcci/)　·　[返回索引](#题目索引)

给定 n 个编号从零开始的顶点和一组有向边，每条边只允许从第一个顶点走向第二个顶点。判断是否存在从指定起点到指定终点的有向路径。起终点相同允许不走任何边。

#### 输入与输出

四行依次输入顶点数、边矩阵、起点和终点。每条边用两个编号表示，边与边之间用分号分隔，空图的边写 []。输出布尔值。

#### 数据范围与约定

演示范围为 1 至 16 个顶点，至多 36 条有向边，允许重边、自环以及不连通的顶点。起点和终点均在零至 n 减一之间。

#### 示例 1

输入

~~~text
3
0 1;1 2;0 1
0
2
~~~

输出

~~~text
true
~~~

从零沿边到一，再从一到二，因而零能到二。重复的零到一只提供同一方向的选择，不能用来反向通行。

### 1005 按字典序排列最小的等效字符串

**第 1005 名 · 1 次**　·　[力扣 1061](https://leetcode.cn/problems/lexicographically-smallest-equivalent-string/)　·　[返回索引](#题目索引)

给定两个等长字符串，将同一位置的两个字母视为等价。等价关系满足自反、对称和传递性。另给一个基础串，可以把其中每个字母替换为任意等价字母。请返回能够组成的字典序最小的字符串。

#### 输入与输出

三行依次输入两个配对字符串和基础串，输出最小的等效字符串。

#### 数据范围与约定

三个字符串均由 1 至 40 个小写英文字母组成。前两个串必须等长，基础串长度可以不同。没有与其他字母发生联系的字符保持原样。

#### 示例 1

输入

~~~text
ab
bc
cabd
~~~

输出

~~~text
aaad
~~~

配对 a 与 b，再配对 b 与 c，三个字母即可互换。基础串 cabd 的前三位都能选择 a，末位 d 不变。

### 1006 柠檬水找零

**第 1006 名 · 1 次**　·　[力扣 860](https://leetcode.cn/problems/lemonade-change/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 柠檬水找零](https://programmercarl.com/algo/greedy/0860-lemonade-change.html)

每杯柠檬水售价五元，顾客按顺序各买一杯并支付一张五元、十元或二十元钞票。开始没有零钱，必须在每位顾客付款时立刻找足零钱。判断能否按顺序服务所有顾客。

#### 输入与输出

一行输入按到店顺序排列的付款面额，输出能否依次找零，能则为 true，否则为 false。

#### 数据范围与约定

输入 1 至 32 张钞票的面额，只能是 5、10、20。可以使用此前收下且还未找出的钞票，不能改变顺序或借用之后顾客的付款。

#### 示例 1

输入

~~~text
5 5 5 10 20
~~~

输出

~~~text
true
~~~

前面三人各付五元，第四人付十元并找回一张五元。最后收到二十元时，用一张十元和一张五元找足十五元即可。

### 1007 最大宽度坡

**第 1007 名 · 1 次**　·　[力扣 962](https://leetcode.cn/problems/maximum-width-ramp/)　·　[返回索引](#题目索引)

在整数数组中选择一对下标 i 和 j，使 i 小于 j 且左端值不大于右端值，称距离 j 减 i 为坡的宽度。求能得到的最大宽度，如果不存在这样的下标对则返回零。

#### 输入与输出

一行输入空格分隔的非负整数，输出满足左端值不大于右端值的最大下标差，若不存在则输出 0。

#### 数据范围与约定

输入 2 至 100 个介于 0 和 50000 之间的整数，重复值允许配对，下标从零开始，两端之间的数没有大小限制。

#### 示例 1

输入

~~~text
6 0 8 2 1 5
~~~

输出

~~~text
4
~~~

第二个元素零与末尾的五满足不大于关系，下标差为四。唯一宽度为五的首尾组合不满足条件，所以最大宽度为四。

### 1008 从根到叶的二进制数之和

**第 1008 名 · 1 次**　·　[力扣 1022](https://leetcode.cn/problems/sum-of-root-to-leaf-binary-numbers/)　·　[返回索引](#题目索引)

给定节点值只有 0 和 1 的二叉树。每条根到叶子的路径按根为最高位、叶子为最低位组成一个二进制数，返回所有这些数的十进制和。

#### 输入与输出

一行输入紧凑层序，缺失写 null。输出各根叶路径代表的数值总和。

#### 数据范围与约定

课堂限制层序至多 31 个位置，值为 0 或 1，允许前导零。空树 [] 扩展返回零。

#### 示例 1

输入

~~~text
1 0 1 0 1 0 1
~~~

输出

~~~text
22
~~~

四条路径分别是 100、101、110 和 111，对应十进制 4、5、6、7，相加得到 22。

### 1009 从叶结点开始的最小字符串

**第 1009 名 · 1 次**　·　[力扣 988](https://leetcode.cn/problems/smallest-string-starting-from-leaf/)　·　[返回索引](#题目索引)

二叉树每个节点值为 0 至 25，依次表示字母 a 至 z。从任意叶子出发沿父节点上行到根，每个节点提供一个字母。返回所有这些完整字符串中字典序最小的一个。

#### 输入与输出

一行输入紧凑层序，缺失写 null，输出从叶子到根的最小字符串。

#### 数据范围与约定

层序至多 63 个位置，允许重复值。一个串是另一个串的真前缀时较短者更小，空树 [] 扩展返回空串。

#### 示例 1

输入

~~~text
0 1 2 3 4 3 4
~~~

输出

~~~text
dba
~~~

四条叶到根的字符串为 dba、eba、dca、eca。两个 d 开头的串中，第二个字母 b 小于 c，因此选择 dba。

### 1010 在区间范围内统计奇数数目

**第 1010 名 · 1 次**　·　[力扣 1523](https://leetcode.cn/problems/count-odd-numbers-in-an-interval-range/)　·　[返回索引](#题目索引)

给定两个非负整数 low 和 high，且 low 不大于 high。返回闭区间内所有奇数的数量，两个端点都参与计数。

#### 输入与输出

两行分别输入整数 low 和 high，输出奇数个数。

#### 数据范围与约定

满足 0 ≤ low ≤ high ≤ 10⁹。相同端点只检查这个数，零为偶数。

#### 示例 1

输入

~~~text
3
7
~~~

输出

~~~text
3
~~~

从三到七共有五个整数，三、五、七都为奇数，答案是三。

### 1011 重复至少 K 次且长度为 M 的模式

**第 1011 名 · 1 次**　·　[力扣 1566](https://leetcode.cn/problems/detect-pattern-of-length-m-repeated-k-or-more-times/)　·　[返回索引](#题目索引)

给定正整数数组 arr 和整数 m、k。能否找到某个长度恰为 m 的连续子数组，在原数组中首尾相接地重复出现至少 k 次？

#### 输入与输出

第一行输入数组，第二行输入块长 m，第三行输入重复次数 k。输出 true 或 false。

#### 数据范围与约定

数组有 2 至 100 项，每项及 m 在 1 至 100 之间，k 在 2 至 100 之间。长度不足直接返回 false。

#### 示例 1

输入

~~~text
1 2 3 4 3 4 3 4
2
3
~~~

输出

~~~text
true
~~~

从第三个数开始，3 和 4 组成的块紧接着重复出现三次，因此返回 true。

### 1012 设计有限阻塞队列

**第 1012 名 · 1 次**　·　[力扣 1188](https://leetcode.cn/problems/design-bounded-blocking-queue/)　·　[返回索引](#题目索引)

设计容量固定、初始为空的线程安全队列。入队把整数放到尾部，满时等待。出队移除并返回队首，空时等待。查询长度返回当前元素个数。按给定操作回放，依次输出所有出队值和长度查询值，入队没有返回值。

#### 输入与输出

第一行容量，第二行操作矩阵，操作间用分号分隔，空操作写 []。每条写两个整数，0 x 表示入队 x，1 0 表示出队，2 0 表示查询长度。输出读操作的结果列表。

#### 数据范围与约定

容量为 1 至 6，操作至多 18 条，入队值为三十二位整数。通常逐条在线程中执行。若下一条操作会等待，必须紧跟一个相反的读写操作，这两条交给两个线程并发执行，完成后再继续。无法成对解除等待的输入会被拒绝。

#### 示例 1

输入

~~~text
2
0 4;0 5;0 6;1 0;2 0;1 0
~~~

输出

~~~text
[4, 2, 5]
~~~

容量为二时先装入四和五。第三次入队需要等出队腾出位置，这一对操作完成后，四已经出队，队内依次为五和六，长度为二。再出队得到五。

### 1013 分割数组为连续子序列

**第 1013 名 · 1 次**　·　[力扣 659](https://leetcode.cn/problems/split-array-into-consecutive-subsequences/)　·　[返回索引](#题目索引)

给定一个非递减整数数组，判断能否把所有元素分配给一条或多条子序列。每个位置恰好用一次，每条子序列至少有三项，且后一项必须比前一项恰好多一。

#### 输入与输出

一行输入非递减的整数数组。能分成若干长度至少为三的连续整数子序列则输出 true，否则输出 false。

#### 数据范围与约定

首行输入 1 至 100 个非递减整数，每个值介于 −1000 到 1000 之间。相同数值的不同位置可以分到不同子序列中，子序列的项不必在原数组中相邻。

#### 示例 1

输入

~~~text
1 2 3 3 4 5
~~~

输出

~~~text
true
~~~

可以把第一个三接到一、二之后，把第二个三与四、五组成另一条链。两条链长度均为三，所有位置恰好用完。

### 1014 N 天后的牢房

**第 1014 名 · 1 次**　·　[力扣 957](https://leetcode.cn/problems/prison-cells-after-n-days/)　·　[返回索引](#题目索引)

八间牢房排成一列，一表示有人，零表示空置。每天同时更新全部牢房，若某间的左右两邻都有人或都无人，下一天它就有人，否则为空。两端因缺少邻居，更新后必为空。求经过指定天数后各牢房的状态。

#### 输入与输出

第一行输入空格分隔的八个状态，第二行输入天数。输出八个整数的数组。

#### 数据范围与约定

第一行恰有八个零或一，第二行天数为 1 至 1000000000。初始两端可能有人。当天的所有判断必须读取前一天的邻居状态，不能在同一天里连锁更新。

#### 示例 1

输入

~~~text
0 0 0 0 0 0 0 0
1
~~~

输出

~~~text
[0, 1, 1, 1, 1, 1, 1, 0]
~~~

初始全空时，每个内部位置的左右邻居相同，第一天这六间都会有人。两个端点没有完整邻居，因此仍然为空。

### 1015 栈的最小值

**第 1015 名 · 1 次**　·　[力扣 面试题 03.02](https://leetcode.cn/problems/min-stack-lcci/)　·　[返回索引](#题目索引)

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

### 1016 URL化

**第 1016 名 · 1 次**　·　[力扣 面试题 01.03](https://leetcode.cn/problems/string-to-url-lcci/)　·　[返回索引](#题目索引)

给定字符串 S 和有效长度 length。只把前 length 个字符中的每个普通空格替换成 %20，其他有效字符保持原样，返回处理后的字符串。

#### 输入与输出

首行原样输入可打印 ASCII 字符串，空串写 ""。下一行输入有效长度。输出替换后的文本。

#### 数据范围与约定

课堂限制输入最多 80 个字符，长度从零到整行长度。有效范围内的行首、行尾和连续空格全部编码，多余后缀忽略。

#### 示例 1

输入

~~~text
Mr John Smith____
13
~~~

输出

~~~text
Mr%20John%20Smith
~~~

前十三个字符为 Mr John Smith，其中两处空格都要替换，末尾四个占位符不参与编码。

### 1017 迷你语法分析器

**第 1017 名 · 1 次**　·　[力扣 385](https://leetcode.cn/problems/mini-parser/)　·　[返回索引](#题目索引)

给定一个整数或嵌套列表的字符串表示。列表用方括号包围，元素用逗号分隔，每个元素仍可以是整数或列表。请反序列化为保留类型与层级的 NestedInteger 对象。

#### 输入与输出

一行输入无空白的嵌套表达式。方法返回对象，课堂入口遍历其整数或子列表并输出无空格的规范文本。

#### 数据范围与约定

课堂长度为 1 至 80，整数范围为负一百万到一百万。支持单个整数、负数及空列表。空输入、缺项、括号不配对均拒绝。

#### 示例 1

输入

~~~text
[12,[-3,[]],0]
~~~

输出

~~~text
[12,[-3,[]],0]
~~~

外层依次装入整数 12、包含负三和空列表的子列表、整数零。最内层空列表必须保留其独立位置。

### 1018 使序列递增的最小交换次数

**第 1018 名 · 1 次**　·　[力扣 801](https://leetcode.cn/problems/minimum-swaps-to-make-sequences-increasing/)　·　[返回索引](#题目索引)

给出两个长度相等的整数数组。一次操作可以选择一个下标，交换两个数组在这个下标处的数。求让两个数组都严格递增的最少交换次数。

#### 输入与输出

分两行输入两个等长非负整数数组，输出使二者都严格递增的最少同列交换次数。无解时输出 -1。

#### 数据范围与约定

依次输入两行等长数组，每个数组有 1 至 100 项，数值介于 0 和 200000 之间。两个数组内部都要求后一项严格更大。原题保证有解，演示额外约定无解时输出负一。

#### 示例 1

输入

~~~text
1 3 5 4
1 2 3 7
~~~

输出

~~~text
1
~~~

只交换末列的四和七，得到一、三、五、七以及一、二、三、四。原数组末尾不满足严格递增，所以至少交换一次。

### 1019 使网格图至少有一条有效路径的最小代价

**第 1019 名 · 1 次**　·　[力扣 1368](https://leetcode.cn/problems/minimum-cost-to-make-at-least-one-valid-path-in-a-grid/)　·　[返回索引](#题目索引)

一个矩形网格中，每格有一个箭头，数字一至四依次表示右、左、下、上。沿箭头前进一格，箭头可能指向网格外。每花费一单位可把某格的箭头修改为任意方向，每格至多修改一次。求从左上角沿箭头到达右下角所需的最小总代价。

#### 输入与输出

一行输入数字矩阵，同行数字用空格隔开，不同行用分号分隔。输出最少修改次数。

#### 数据范围与约定

演示网格为 1 至 5 行、1 至 5 列，只能在网格内上下左右移动，不能沿对角线前进。起点和终点重合时不需修改，终点本身的箭头不影响答案。

#### 示例 1

输入

~~~text
1 1;4 2
~~~

输出

~~~text
1
~~~

两行两列的棋盘中，起点箭头向右，右上角箭头也向右。改为向下就能到达终点。原本没有零代价路径，所以最少修改一次。

### 1020 只有两个键的键盘

**第 1020 名 · 1 次**　·　[力扣 650](https://leetcode.cn/problems/2-keys-keyboard/)　·　[返回索引](#题目索引)

屏幕上最初只有一个字符 A，剪贴板为空。每步可以复制屏幕上的全部字符覆盖剪贴板，或者将剪贴板内容粘贴到屏幕末尾。求恰好得到 n 个 A 所需的最少操作次数。

#### 输入与输出

输入一个正整数 n，输出从一个 A 开始只用全选复制和粘贴得到恰好 n 个 A 的最少步数。

#### 数据范围与约定

输入目标个数 n，为 1 至 1000 的整数。每次复制和每次粘贴都各算一步，不允许复制部分字符或删除字符。

#### 示例 1

输入

~~~text
6
~~~

输出

~~~text
5
~~~

先复制一个 A 并粘贴一次得到两个，再复制两个并粘贴两次得到六个。两段分别用两步和三步，总共五步。

### 1021 根到叶路径上的不足节点

**第 1021 名 · 1 次**　·　[力扣 1080](https://leetcode.cn/problems/insufficient-nodes-in-root-to-leaf-paths/)　·　[返回索引](#题目索引)

给定一棵二叉树和阈值 limit。若经过某个节点的所有原始根到叶路径之和都严格小于阈值，就删除该节点。一次性删除所有这样的节点，返回剩余树的根。

#### 输入与输出

首行输入紧凑层序，缺位用 null，空树用 []。次行输入阈值。输出剪枝后的紧凑层序。

#### 数据范围与约定

层序最多 63 个位置，节点值绝对值至多十万，阈值绝对值至多一百万。恰好等于阈值的路径保留。

#### 示例 1

输入

~~~text
5 4 8 -7 null -3
10
~~~

输出

~~~text
[5, null, 8, -3]
~~~

路径 5、4、负七总和只有二，左侧整支删除。右侧 5、8、负三之和等于十，因此这三个节点保留。

### 1022 不相交的握手

**第 1022 名 · 1 次**　·　[力扣 1259](https://leetcode.cn/problems/handshakes-that-dont-cross/)　·　[返回索引](#题目索引)

偶数个人依次围坐在圆周上，每个人都要与另一个人握手且只握一次。要求表示握手的弦两两不相交，求不同配对方案数，对 1000000007 取余。

#### 输入与输出

输入圆周上的偶数人数，输出所有握手弦互不相交的配对数量对 1000000007 取余的值。

#### 数据范围与约定

输入偶数 numPeople，范围为 2 至 160。每个人有固定座位，配对对象不同就算不同方案，握手先后顺序不计。

#### 示例 1

输入

~~~text
6
~~~

输出

~~~text
5
~~~

按顺序给六人编号，第一人只能与二、四、六号之一握手。三种选择分别留下二、一、二种配对，因此共有五种。

### 1023 二叉树着色游戏

**第 1023 名 · 1 次**　·　[力扣 1145](https://leetcode.cn/problems/binary-tree-coloring-game/)　·　[返回索引](#题目索引)

节点编号从 1 到奇数 n 且互不重复。红方先染红 x，蓝方选另一点染蓝。此后双方轮流把与己方相邻的未染色点染成己色，无处可染则跳过。蓝方能否保证最后占据更多节点？

#### 输入与输出

首行输入紧凑层序，缺位写 null，节点数 n 自动统计。次行输入红方首选编号 x。输出 true 或 false。

#### 数据范围与约定

最多 63 个层序位置，节点总数须为正奇数，x 必须存在。单节点没有可供蓝方选择的点，返回 false。

#### 示例 1

输入

~~~text
1 2 3 4 5 6 7
2
~~~

输出

~~~text
true
~~~

红方选择二号节点，左、右各一个节点，父亲方向有四个节点。蓝方占住根就能获得七个点中的四个。

### 1024 寻找右区间

**第 1024 名 · 1 次**　·　[力扣 436](https://leetcode.cn/problems/find-right-interval/)　·　[返回索引](#题目索引)

给定若干闭区间，各区间起点互不相同。对每个区间，寻找起点不小于它的终点且起点最小的右区间。按输入顺序返回右区间在原数组中的下标，找不到时填负一。

#### 输入与输出

一行输入区间矩阵，每个区间写起点和终点，区间间用分号分隔。输出原下标数组。

#### 数据范围与约定

输入 1 至 32 个区间，端点是有符号三十二位整数，起点不大于终点。下标从零开始。零长度区间可以成为自己的右区间。

#### 示例 1

输入

~~~text
3 4;2 3;1 2
~~~

输出

~~~text
[-1, 0, 1]
~~~

第一个区间的终点是四，没有合适的起点。第二个区间终点为三，可接上第零个区间，第三个区间则可接上第一个区间。

### 1025 金币路径

**第 1025 名 · 1 次**　·　[力扣 656](https://leetcode.cn/problems/coin-path/)　·　[返回索引](#题目索引)

依次编号一到 n 的格子中，负一表示不能落脚，其余数是踩上去的金币费用。从第一格出发，每次向前跳一至 maxJump 格，求到达末格的最小费用路径，起终点也要付费。费用相同选编号序列字典序最小者，无法到达返回空列表。

#### 输入与输出

首行输入各格费用，次行输入最大跳距。输出最省钱路径的一基编号列表，同价取字典序最小者，无路输出 []。

#### 数据范围与约定

首行给出 1 至 64 个费用，每项为 -1 或 0 至 100 的整数，第一格非负。次行输入 1 至 64 的最大跳距。中间的障碍可以跨过，末格也可能是障碍。

#### 示例 1

输入

~~~text
1 2 4 -1 2
2
~~~

输出

~~~text
[1, 3, 5]
~~~

从第一格跳到第三格再到第五格，总费用为一加四加二等于七。第四格不能落脚，经过第二格再到第三格会增加费用。

### 1026 连接所有点的最小费用

**第 1026 名 · 1 次**　·　[力扣 1584](https://leetcode.cn/problems/min-cost-to-connect-all-points/)　·　[返回索引](#题目索引)

给出平面上若干点，连接任意两点的费用为横坐标差的绝对值加上纵坐标差的绝对值。请选择一些连接，使任意两点间恰有一条简单路径，并返回所有连接费用之和的最小值。

#### 输入与输出

一行输入点坐标矩阵，每点写横纵坐标，点之间用分号分隔。输出最小总费用。

#### 数据范围与约定

演示 1 至 12 个互异的整数坐标点，每个坐标在负一百万至正一百万之间。只有一个点时不需要连接。最优边集可能不唯一，只返回费用。

#### 示例 1

输入

~~~text
0 0;0 2;2 0
~~~

输出

~~~text
4
~~~

沿两个坐标轴各连接一条长度为二的边，就能把三个点连通。斜对角的费用为四，使用它会让总费用更高。

### 1027 统计不同回文子序列

**第 1027 名 · 1 次**　·　[力扣 730](https://leetcode.cn/problems/count-different-palindromic-subsequences/)　·　[返回索引](#题目索引)

给出仅包含 a、b、c、d 的非空字符串，统计其中不同的非空回文子序列数。子序列可删除任意位置但保留原相对顺序。相同内容只计一次，答案对 1000000007 取余。

#### 输入与输出

输入由 a、b、c、d 组成的非空字符串，输出不同非空回文子序列数对 1000000007 取余的结果。

#### 数据范围与约定

输入一行长度为 1 至 96 的小写字符串，只能含前四个英文字母。回文从左往右和从右往左读相同，单个字母也算回文。

#### 示例 1

输入

~~~text
bccb
~~~

输出

~~~text
6
~~~

字符串 bccb 有 b、c、bb、cc、bcb 和 bccb 六个不同回文子序列。两个位置上的 c 虽然都可以单独取出，却只统计一次。

### 1028 分隔链表

**第 1028 名 · 1 次**　·　[力扣 725](https://leetcode.cn/problems/split-linked-list-in-parts/)　·　[返回索引](#题目索引)

将单链表原地分为 k 个连续部分，节点保持原顺序。各段长度相差至多一，较长的段必须在前。返回恰好 k 个头指针，允许末尾出现空段。

#### 输入与输出

第一行输入链表值，空链表用 []。下一行输入段数 k。按顺序输出各段的节点值列表。

#### 数据范围与约定

课堂最多 40 个节点，值的绝对值至多一百万，段数为 1 到 50。各段仅复用原节点，尾指针必须为空。

#### 示例 1

输入

~~~text
1 2 3 4 5 6 7 8
3
~~~

输出

~~~text
[[1, 2, 3], [4, 5, 6], [7, 8]]
~~~

八个节点分成三段，先给每段两个，再将多出的两个节点分给前两段，长度依次为三、三、二。

### 1029 第 N 个神奇数字

**第 1029 名 · 1 次**　·　[力扣 878](https://leetcode.cn/problems/nth-magical-number/)　·　[返回索引](#题目索引)

能够被正整数 a 或 b 整除的正整数称为神奇数字。把所有神奇数字去重后从小到大排列，求第 n 个数字。结果可能很大，请返回它对十亿零七取余后的值。

#### 输入与输出

三行依次输入 n、a、b，输出第 n 个神奇数字对 1000000007 取余的结果。

#### 数据范围与约定

n 从一开始，最大为十亿，a 和 b 均为 2 至 40000 的整数。两个除数可以相等，也可能存在倍数关系。排名以取余前的数字为准。

#### 示例 1

输入

~~~text
7
3
5
~~~

输出

~~~text
15
~~~

能被三或五整除的正整数依次从三、五、六、九、十、十二开始。十五同时是两者的倍数，只算一次，恰好排在第七位。

### 1030 在受污染的二叉树中查找元素

**第 1030 名 · 1 次**　·　[力扣 1261](https://leetcode.cn/problems/find-elements-in-a-contaminated-binary-tree/)　·　[返回索引](#题目索引)

二叉树的所有节点值都被改为负一。请实现 FindElements，构造时将根恢复为零，值为 x 的节点左右孩子分别恢复为 2x+1 和 2x+2。对每个目标调用 find，判断树中是否存在该值。

#### 输入与输出

首行输入非空树的紧凑层序，所有实节点写 -1，空位写 null。次行输入目标数组，空数组为 []。输出各次查询的布尔值。

#### 数据范围与约定

课堂限制层序至多 41 个位置，因此最大深度为 20 条边。至多 32 次查询，目标在零至一百万之间。

#### 示例 1

输入

~~~text
-1 null -1 -1
1 2 5 0
~~~

输出

~~~text
[false, true, true, true]
~~~

根编号零，右孩子编号二，右孩子的左孩子编号五。因此一不存在，二和五都存在，根也能查到。

### 1031 猜数字大小

**第 1031 名 · 1 次**　·　[力扣 374](https://leetcode.cn/problems/guess-number-higher-or-lower/)　·　[返回索引](#题目索引)

从一到 n 中选择一个秘密整数。解法只能调用本地猜测接口，每次提交范围内的整数，猜大返回负一，猜小返回一，命中返回零。请在三十一次询问内猜中并返回秘密整数。

#### 输入与输出

第一行输入上界 n，第二行输入供本地裁判使用的秘密数。输出猜中的整数。

#### 数据范围与约定

n 为 1 至 2147483647 的整数。本地裁判单独读取秘密数，保证秘密数在范围内。算法只获得 n 和猜测回调，裁判检查猜测是否合法并累计调用次数。

#### 示例 1

输入

~~~text
10
6
~~~

输出

~~~text
6
~~~

可选数字为一至十，秘密数为六。猜五得到偏小反馈，猜八又偏大，剩下六与七，下一次就能确认六。

### 1032 最小高度树

**第 1032 名 · 1 次**　·　[力扣 面试题 04.02](https://leetcode.cn/problems/minimum-height-tree-lcci/)　·　[返回索引](#题目索引)

给定一个严格递增的整数数组，把每个数恰好用一次，构造高度尽可能小的二叉搜索树。对每个节点，左子树的键都更小，右子树的键都更大，两棵子树的高度相差至多 1。按紧凑层序返回节点值，缺失的孩子用 null 占位，末尾空位省略。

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

### 1033 仅仅反转字母

**第 1033 名 · 1 次**　·　[力扣 917](https://leetcode.cn/problems/reverse-only-letters/)　·　[返回索引](#题目索引)

给定一个由可见 ASCII 字符组成的非空字符串。只反转其中大小写英文字母出现的顺序，数字和标点等非字母仍留在原位置。返回按此规则处理后的字符串，各字母保持原有大小写。

#### 输入与输出

一行输入一个字符串，输出仅反转英文字母后的字符串。

#### 数据范围与约定

输入 1 至 64 个 ASCII 码在 33 至 122 的字符。演示不含竖线、空格和双引号。大小写字母都要移动，夹在两个字母区间之间的符号不能移动。

#### 示例 1

输入

~~~text
a-b
~~~

输出

~~~text
b-a
~~~

字母依次为小写 a 和 b，反向写入后得到 b 和 a。中间的短横线不参与交换，仍在原来的位置。

### 1034 通知所有员工所需的时间

**第 1034 名 · 1 次**　·　[力扣 1376](https://leetcode.cn/problems/time-needed-to-inform-all-employees/)　·　[返回索引](#题目索引)

公司有 n 名员工，编号从零开始。总负责人在零时刻收到消息，每位经理收到消息后用自己的通知时间同时告知所有直属下属。求全员都收到消息的最早时刻。

#### 输入与输出

第一行输入每人的直属经理编号，总负责人写 -1。次行输入每人的通知分钟数。输出全员收到消息需要的分钟数。

#### 数据范围与约定

1 到 40 人，管理关系是一棵树。每个耗时在 0 到 1000 分钟间，叶子员工的耗时必须为零。

#### 示例 1

输入

~~~text
-1 0 0 1 2
2 3 1 0 0
~~~

输出

~~~text
5
~~~

零号在第二分钟通知一号和二号。一号再花三分钟，二号花一分钟，最晚到达时刻是第五分钟。

### 1035 排列硬币

**第 1035 名 · 1 次**　·　[力扣 441](https://leetcode.cn/problems/arranging-coins/)　·　[返回索引](#题目索引)

将 n 枚硬币从第一行开始依次排列，第 i 行需要 i 枚。最后一行允许不完整，求从第一行起一共能排满多少行。

#### 输入与输出

输入一行正整数 n，输出能排满的行数。

#### 数据范围与约定

硬币数为正的 32 位整数。恰好排满最后一行时也计入，乘法要预先提升到长整数。

#### 示例 1

输入

~~~text
8
~~~

输出

~~~text
3
~~~

八枚硬币先后排出一、二、三枚的三整行，还剩两枚，无法排满第四行。

### 1036 两个子序列的最大点积

**第 1036 名 · 1 次**　·　[力扣 1458](https://leetcode.cn/problems/max-dot-product-of-two-subsequences/)　·　[返回索引](#题目索引)

分别从两个整数数组中选出非空且等长的子序列，保持每个数组原有的先后顺序。将对应位置的数相乘再求和得到点积，求可能的最大点积。

#### 输入与输出

分两行输入两个整数数组，输出从中各取等长非空子序列能得到的最大点积。

#### 数据范围与约定

两行各输入 1 至 40 个整数，数组长度可以不同，每项均在 −1000 到 1000 之间。必须至少选择一对元素，即使全部乘积都为负。

#### 示例 1

输入

~~~text
2 1 -2 5
3 0 -6
~~~

输出

~~~text
18
~~~

选择第一个数组中的二和负二，与第二个数组中的三和负六配对，贡献分别为六和十二，总和十八。跳过中间项仍然保留原顺序。

### 1037 猜猜这个单词

**第 1037 名 · 1 次**　·　[力扣 843](https://leetcode.cn/problems/guess-the-word/)　·　[返回索引](#题目索引)

若干互不相同的六字母单词中隐藏着一个秘密词。算法每次向本地裁判提交词表内的一个单词，获得与秘密词同一位置且相同的字母数。请在允许的猜测次数内实际猜中秘密词并返回它。

#### 输入与输出

第一行是用空格分隔的候选词，第二行是裁判保管的秘密词，第三行是猜测次数上限。输出被裁判确认的秘密词。

#### 数据范围与约定

演示使用 1 至 10 个六位小写英文单词，允许 10 至 30 次猜测。秘密词由本地裁判保管且属于词表。算法仅通过回调获得匹配数。演示中词数不超过预算，因此每次排除至少一个错误词即可保证成功。

#### 示例 1

输入

~~~text
acckzz ccbazz eiowzz abcczz
acckzz
10
~~~

输出

~~~text
acckzz
~~~

以 acckzz 为秘密词时，若提交 ccbazz，第二、五、六位相同，反馈为三。只保留与猜测词恰有三处同位相等的候选，直到反馈为六。

### 1038 保证文件名唯一

**第 1038 名 · 1 次**　·　[力扣 1487](https://leetcode.cn/problems/making-file-names-unique/)　·　[返回索引](#题目索引)

按输入顺序创建文件夹。若想用的名称尚未使用，则原样分配。若已存在，就在原名后追加括号包围的最小正整数，使新名称尚未被使用。按创建顺序返回所有实际分配的名称。

#### 输入与输出

一行输入用空格分隔的文件夹名称，输出按创建顺序排列的名称列表。

#### 数据范围与约定

演示 1 至 32 个请求，原名由 1 至 20 个小写字母、数字或圆括号构成。带括号的名称也按完整原名处理，因此可能生成多层括号后缀。

#### 示例 1

输入

~~~text
a a(1) a a(1)
~~~

输出

~~~text
[a, a(1), a(2), a(1)(1)]
~~~

先分配 a 和 a(1)。再次申请 a 时第一个后缀已占用，只能改用 a(2)。重复申请 a(1) 则从这个完整名字开始追加新后缀。

### 1039 有序数组中差绝对值之和

**第 1039 名 · 1 次**　·　[力扣 1685](https://leetcode.cn/problems/sum-of-absolute-differences-in-a-sorted-array/)　·　[返回索引](#题目索引)

给出一个按非递减顺序排列的整数数组。为每个下标计算该数与数组中所有元素的差的绝对值之和，按原下标顺序返回这些和。

#### 输入与输出

一行输入非递减的正整数数组，输出各位置到全部元素的绝对差之和组成的数组。

#### 数据范围与约定

输入 1 至 100 个介于 1 和 10000 之间的整数，允许相同数值重复出现。自己与自己的差为零，重复的元素仍按位置计数。

#### 示例 1

输入

~~~text
2 3 5
~~~

输出

~~~text
[4, 3, 5]
~~~

对于二、三、五，二到三和五的距离分别是一和三，相加为四。三的距离和为三，五的距离和为五，因此结果依次为四、三、五。

### 1040 全局倒置与局部倒置

**第 1040 名 · 1 次**　·　[力扣 775](https://leetcode.cn/problems/global-and-local-inversions/)　·　[返回索引](#题目索引)

给出零到 n 减一的一个排列。若 i 小于 j 且 nums[i] 大于 nums[j]，则这对位置构成全局倒置。当两个位置还相邻时也算局部倒置。判断全局倒置和局部倒置的数量是否相等。

#### 输入与输出

一行输入从零开始的排列，两类倒置数相等则输出 true，否则输出 false。

#### 数据范围与约定

输入长度 n 为 1 至 100 的整数排列，每个从零到 n 减一的数都恰好出现一次。相邻是指两个位置的下标差为一。

#### 示例 1

输入

~~~text
1 0 2
~~~

输出

~~~text
true
~~~

排列一、零、二中只有首两个位置构成逆序，恰好也相邻。两个计数都为一，所以返回真。

### 1041 在二叉树中分配硬币

**第 1041 名 · 1 次**　·　[力扣 979](https://leetcode.cn/problems/distribute-coins-in-binary-tree/)　·　[返回索引](#题目索引)

二叉树有 n 个节点，共放有 n 枚硬币，节点值表示当前硬币数。每次允许把一枚硬币移到相邻父节点或孩子。求使每个节点恰有一枚硬币所需的最少移动次数。

#### 输入与输出

一行输入紧凑层序，空位写 null。输出最少移动次数。

#### 数据范围与约定

课堂限制至多 63 个层序位置，硬币数均非负且总和等于节点数，空树 [] 按零次处理。

#### 示例 1

输入

~~~text
3 0 0
~~~

输出

~~~text
2
~~~

根有三枚，两个孩子各缺一枚。沿两条边分别向下移动一枚，恰好需要两次。

### 1042 最小化去加油站的最大距离

**第 1042 名 · 1 次**　·　[力扣 774](https://leetcode.cn/problems/minimize-max-distance-to-gas-station/)　·　[返回索引](#题目索引)

沿直线已经建有若干加油站，位置严格递增。再增加 k 座站，新站的位置可以是实数。把所有站按位置排列，求相邻站之间最大距离能够达到的最小值。允许绝对误差不超过百万分之一。

#### 输入与输出

第一行输入原站位置数组，第二行输入新增站数 k。输出最小化后的最大间距。

#### 数据范围与约定

演示有 2 至 20 座原站，位置为零至一亿的整数。新增站数 k 为 1 至 60。输出向上取整到千万分之一距离单位的结果，允许省略末尾零。

#### 示例 1

输入

~~~text
0 10 14
1
~~~

输出

~~~text
5.0
~~~

原站在零、十、十四。新增一站均分第一段，两段长度变为五，最后一段仍为四。原长十的区间最多分两段，因此最优值为五。

### 1043 有序转化数组

**第 1043 名 · 1 次**　·　[力扣 360](https://leetcode.cn/problems/sort-transformed-array/)　·　[返回索引](#题目索引)

给出已按非递减顺序排列的整数数组与三个整数系数 a、b、c，将每个元素 x 变为 a 乘以 x 的平方加 b 乘以 x 再加 c，返回所有变换值按非递减顺序排列的数组。

#### 输入与输出

首行输入非递减数组，接着三行分别输入系数 a、b、c，输出二次变换值排序后的数组。

#### 数据范围与约定

首行输入 1 至 100 个非递减整数，接着三行依次给出 a、b、c。数组元素和三个系数都在 −100 至 100 之间，重复值需要保留。

#### 示例 1

输入

~~~text
-4 -2 2 4
1
3
5
~~~

输出

~~~text
[3, 9, 15, 33]
~~~

对负四、负二、二、四使用平方加三倍原数再加五，依次得到九、三、十五、三十三。按非递减顺序排列后得到三、九、十五、三十三。

### 1044 最小化舍入误差以满足目标

**第 1044 名 · 1 次**　·　[力扣 1058](https://leetcode.cn/problems/minimize-rounding-error-to-meet-target/)　·　[返回索引](#题目索引)

每个价格可以向下或向上舍入到相邻整数，恰为整数的价格保持不变。要求整数总和恰好等于目标值，最小化各项舍入前后差的绝对值之和。返回固定三位小数的最小误差字符串，无法做到时返回 -1。

#### 输入与输出

首行给出以空格分隔的三位小数价格，次行输入目标整数。输出固定三位小数的最小总误差，无可行方案输出 -1。

#### 数据范围与约定

首行是 1 至 48 个十进制价格，介于 0.000 和 1000.000，整数部分一至三位或恰为 1000.000，均含三位小数。次行为 0 至 48000 的整数目标。

#### 示例 1

输入

~~~text
0.700 2.800 4.900
8
~~~

输出

~~~text
1.000
~~~

全部向下取整得零、二、四，总和六。将零点七和四点九向上取整可达八，误差依次为零点三、零点八、零点一。若改为将二点八和四点九向上取整，误差为零点七、零点二、零点一，合计最小为一点零。

### 1045 锯齿迭代器

**第 1045 名 · 1 次**　·　[力扣 281](https://leetcode.cn/problems/zigzag-iterator/)　·　[返回索引](#题目索引)

实现 ZigzagIterator，给定两个整数数组，按第一行、第二行交替各取一个数，某行耗尽后继续读取另一行。用 hasNext 判断是否还有数据，用 next 返回下一项。

#### 输入与输出

两行各输入一个整数数组，空数组为 []。输出依次调用 next 所得的整数列表。

#### 数据范围与约定

课堂限制两行合计至多 60 项，元素为 32 位整数。两行都空时没有任何结果，仅在仍有元素时调用 next。

#### 示例 1

输入

~~~text
1 2
3 4 5 6
~~~

输出

~~~text
[1, 3, 2, 4, 5, 6]
~~~

先读第一行的一和第二行的三，再分别读二和四。第一行耗尽，剩下五、六按原顺序读出。

### 1046 二倍数对数组

**第 1046 名 · 1 次**　·　[力扣 954](https://leetcode.cn/problems/array-of-doubled-pairs/)　·　[返回索引](#题目索引)

给出偶数个整数。能否重新排列数组，使每一对相邻的第一个数与第二个数满足后者等于前者的两倍？从下标零开始每两项组成一对，每个元素都必须恰好用一次。

#### 输入与输出

一行输入空格分隔的整数数组，输出是否能完整配对的布尔值。

#### 数据范围与约定

演示长度为 2 至 40 的偶数数组，值在负十万至十万之间。元素可以重复和为负，零只可与另一个零配对。只需判定是否存在合法重排。

#### 示例 1

输入

~~~text
4 -2 2 -4
~~~

输出

~~~text
true
~~~

四可以与二配成一对，负四也可与负二配为一对。按二、四、负二、负四排列即可满足全部要求。

### 1047 删列造序 II

**第 1047 名 · 1 次**　·　[力扣 955](https://leetcode.cn/problems/delete-columns-to-make-sorted-ii/)　·　[返回索引](#题目索引)

给定按固定次序排列的若干等长字符串，可以选择一些列并从每个字符串中共同删除这些列。要求剩余各字符串从上到下按字典序非递减，求最少需要删除的列数。

#### 输入与输出

一行输入用空格分隔的等长小写字符串，输出使各行按字典序非递减所需删除的最少列数。

#### 数据范围与约定

输入 1 至 24 个等长单词，长度为 1 至 10，字符均为小写英文字母。允许删除全部列，允许相邻单词相同，不能调换行序。

#### 示例 1

输入

~~~text
ca bb ac
~~~

输出

~~~text
1
~~~

单词 ca、bb、ac 的首列从上到下逆序，必须删去。剩下 a、b、c 按字典序递增，只删一列就够。

### 1048 最长定差子序列

**第 1048 名 · 1 次**　·　[力扣 1218](https://leetcode.cn/problems/longest-arithmetic-subsequence-of-given-difference/)　·　[返回索引](#题目索引)

给出一个整数数组和一个指定差值，选择保持原有顺序的非空子序列，使每一项减去前一项都等于该差值。求能选出的最大长度。

#### 输入与输出

首行输入整数数组，次行输入指定的相邻差值。输出符合条件的最长子序列长度。

#### 数据范围与约定

首行输入 1 至 100 个整数，次行输入指定差值，数组元素和差值都在 −10000 至 10000 之间。子序列无需连续，单项始终符合要求。

#### 示例 1

输入

~~~text
1 5 7 8 5 3 4 2 1
-2
~~~

输出

~~~text
4
~~~

取七、五、三、一，后一项都比前一项小二，原下标严格增加。数组中找不到同一顺序的五项链，因此最大长度是四。

### 1049 二叉树的堂兄弟节点

**第 1049 名 · 1 次**　·　[力扣 993](https://leetcode.cn/problems/cousins-in-binary-tree/)　·　[返回索引](#题目索引)

给定节点值互不相同的二叉树和其中两个不同节点值 x、y。如果两者深度相同且父节点不同，就称为堂兄弟节点。判断这两个节点是否为堂兄弟。

#### 输入与输出

第一行输入紧凑层序，缺位写 null。第二、三行分别输入 x 和 y。输出 true 或 false。

#### 数据范围与约定

课堂层序最多 63 个位置，节点值在 1 至 100 之间且唯一。两个目标不同且都存在，根不能成为堂兄弟节点。

#### 示例 1

输入

~~~text
1 2 3 null 4 null 5
4
5
~~~

输出

~~~text
true
~~~

四和五都位于根下方两层，父节点分别为二和三，因此满足堂兄弟的两个条件。

### 1050 删除重复的电子邮箱

**第 1050 名 · 1 次**　·　[力扣 196](https://leetcode.cn/problems/delete-duplicate-emails/)　·　[返回索引](#题目索引)

人员表中每行包含唯一编号和一个电子邮箱。删除邮箱重复的记录，使每个邮箱只保留编号最小的那行。原题需要在练习表中执行删除操作，这里用数组模拟并按编号从小到大返回删除后留下的全部行。

#### 输入与输出

两行分别输入人员编号数组和对应邮箱数组，空表两行都写 []。每条结果写编号、空格、邮箱，按编号升序输出列表。

#### 数据范围与约定

演示 0 至 32 行。编号为互异正三十二位整数。邮箱采用简化的小写格式，长度最多 64，域名含点，地址按完整文本精确比较。程序只处理本地输入，不连接数据库。

#### 示例 1

输入

~~~text
3 2 1
john@example.com bob@example.com john@example.com
~~~

输出

~~~text
[1 john@example.com, 2 bob@example.com]
~~~

第一、三行的邮箱相同，虽然编号三先出现，但应删除它并留下编号一。编号二的邮箱只出现一次，两条剩余记录按一、二排列。

### 1051 消除游戏

**第 1051 名 · 1 次**　·　[力扣 390](https://leetcode.cn/problems/elimination-game/)　·　[返回索引](#题目索引)

把一到 n 依次排成一行。首轮从左到右删去第一个数及其后每隔一个数遇到的数。下一轮从右到左做同样删除，以后交替方向，直到只剩一个数，求它的值。

#### 输入与输出

输入初始序列长度 n，输出左右交替隔位删除后留下的整数。

#### 数据范围与约定

输入一个 1 至 1000000000 的整数 n。每轮都从当前方向的首个剩余数开始删除，剩一个数时不再操作。

#### 示例 1

输入

~~~text
9
~~~

输出

~~~text
6
~~~

九个数第一轮留下二、四、六、八，第二轮从右删去八和四，剩下二和六。第三轮从左删去二，最后留下六。

### 1052 字符串中的单词数

**第 1052 名 · 1 次**　·　[力扣 434](https://leetcode.cn/problems/number-of-segments-in-a-string/)　·　[返回索引](#题目索引)

给定一个字符串，将其中每段极大的连续非空格字符视为一个单词。统计一共有多少个单词，标点和数字也属于非空格字符。

#### 输入与输出

一行原样输入字符串，空串用 ""。输出单词数。

#### 数据范围与约定

课堂允许至多 80 个可打印 ASCII 字符。只有普通空格分隔单词，连续空格、开头和结尾的空格都不产生空单词。

#### 示例 1

输入

~~~text
Hello,  world!
~~~

输出

~~~text
2
~~~

Hello, 后面的逗号属于第一个单词。连续两个空格只起分隔作用，world! 是第二个单词。

### 1053 上升的温度

**第 1053 名 · 1 次**　·　[力扣 197](https://leetcode.cn/problems/rising-temperature/)　·　[返回索引](#题目索引)

天气表的每条记录包含唯一编号、观测日期和当天温度。找出气温严格高于前一个自然日的所有记录，按编号升序返回它们的编号。若没有前一自然日的记录，这一天不参与比较。

#### 输入与输出

三行依次输入编号数组、yyyy-MM-dd 格式的公历日期数组、温度数组。空表三行都写 []。按编号升序输出升温记录编号。

#### 数据范围与约定

演示最多 32 条记录，日期互不重复，年份为 0001 至 9999，月份和日均需合法。编号互异，编号与温度都是有符号三十二位整数。日期与编号都可能乱序。

#### 示例 1

输入

~~~text
1 2 3 4
2015-01-01 2015-01-02 2015-01-03 2015-01-04
10 25 20 30
~~~

输出

~~~text
[2, 4]
~~~

第二天温度二十五高于首日的十，第四天温度三十高于第三天的二十。对应编号分别为二和四，其余记录不满足升温条件。

### 1054 找出最长的超赞子字符串

**第 1054 名 · 1 次**　·　[力扣 1542](https://leetcode.cn/problems/find-longest-awesome-substring/)　·　[返回索引](#题目索引)

给出一串十进制数字。若某个连续非空子串的字符可以重新排列成回文，就称它为超赞子串。求这种子串的最大长度。

#### 输入与输出

输入一行十进制数字字符串，输出可通过重排形成回文的最长连续子串长度。

#### 数据范围与约定

输入长度为 1 至 120 的数字字符串，允许前导零。每个子串内部可以任意重排，但取出子串时不能跳过中间字符。

#### 示例 1

输入

~~~text
3242415
~~~

输出

~~~text
5
~~~

在 3242415 中取连续的 24241，可重排为 24142。更长的任一子串都有至少两个出现奇数次的数字，故最大长度为五。

### 1055 分数排名

**第 1055 名 · 1 次**　·　[力扣 178](https://leetcode.cn/problems/rank-scores/)　·　[返回索引](#题目索引)

成绩表中每行给出一个精确到百分之一的分数。请按分数降序返回全部分数及其名次。最高分为第一名，同分者名次相同，下一个不同分数的名次只增加一。所有同分记录都要保留。

#### 输入与输出

一行输入按百分之一分计量的整数数组，空表写 []。列表每项写还原后的分数、空格和名次。

#### 数据范围与约定

最多 40 行，分数用有符号三十二位整数表示，以百分之一分为单位。输出分数固定保留两位小数。相同分数只占一档名次，但每次出现都应单独输出。

#### 示例 1

输入

~~~text
350 400 325 400
~~~

输出

~~~text
[4.00 1, 4.00 1, 3.50 2, 3.25 3]
~~~

输入的四百表示四点零零分。两条四分记录并列第一，三点五分排第二，三点二五分排第三。

### 1056 第N高的薪水

**第 1056 名 · 1 次**　·　[力扣 177](https://leetcode.cn/problems/nth-highest-salary/)　·　[返回索引](#题目索引)

给出员工薪水数组，求其中第 N 高的不同薪水。多名员工薪水相同时只占据一个档次，最高一档记为第一。若不同薪水总数不足 N 个，则返回空值标记 null。

#### 输入与输出

第一行输入薪水数组，空表写 []。第二行输入 N。输出十进制薪水或 null。

#### 数据范围与约定

演示 0 至 40 条薪水记录，金额为有符号三十二位整数。N 为正三十二位整数。零和负数也是可比较的实际数据，不能用作无结果的标记。

#### 示例 1

输入

~~~text
100 300 200 300
2
~~~

输出

~~~text
200
~~~

薪水三百出现两次但共同构成第一档，二百为第二档。跳过所有三百后，第一条不同的记录就是二百。

### 1057 超过经理收入的员工

**第 1057 名 · 1 次**　·　[力扣 181](https://leetcode.cn/problems/employees-earning-more-than-their-managers/)　·　[返回索引](#题目索引)

员工表包含编号、姓名、工资和直属经理编号。找出工资严格高于自己直属经理的员工，按员工编号升序返回姓名。无直属经理的员工不参与比较，不同员工可以同名。

#### 输入与输出

依次输入四行，分别是正整数员工编号、英文姓名、整数工资和直属经理编号，无经理用 0。输出符合条件的姓名列表。

#### 数据范围与约定

课堂最多 40 人。四行等长，空表每行写 []。编号唯一，经理编号为零或其他员工编号，姓名为 1 至 32 个英文字母。

#### 示例 1

输入

~~~text
1 2 3 4
Joe Henry Sam Max
70000 80000 60000 90000
3 4 0 0
~~~

输出

~~~text
[Joe]
~~~

Joe 的工资为七万，高于直属经理 Sam 的六万。Henry 的工资只有八万，低于经理 Max 的九万，所以只有 Joe 入选。

### 1058 花括号展开 II

**第 1058 名 · 1 次**　·　[力扣 1096](https://leetcode.cn/problems/brace-expansion-ii/)　·　[返回索引](#题目索引)

给定由小写字母、花括号和逗号组成的表达式。单个字母表示一个字符串，花括号内用逗号分隔的多个表达式表示并集，相邻表达式将左右集合的每对字符串依次拼接。求展开后所有不同字符串，按字典序升序输出。

#### 输入与输出

一行输入含小写字母、花括号和逗号的表达式。输出展开并去重后按字典序升序排列的字符串列表。

#### 数据范围与约定

输入一个长度为 1 至 40 的合法表达式，最多八个逗号。每对花括号中至少有两个非空分支，逗号只能出现在花括号内，可以嵌套，表达式中无空格。

#### 示例 1

输入

~~~text
{a,b}{c,{d,e}}
~~~

输出

~~~text
[ac, ad, ae, bc, bd, be]
~~~

左侧能得到 a 或 b，右侧内层能得到 d 或 e，与 c 合并后有三个选择。两侧逐对拼接得到 ac、ad、ae、bc、bd 和 be。

### 1059 BiNode

**第 1059 名 · 1 次**　·　[力扣 面试题 17.12](https://leetcode.cn/problems/binode-lcci/)　·　[返回索引](#题目索引)

给定一棵二叉搜索树，原地把它转换成递增的单向链表。必须复用每个原节点，将所有左指针置空，用右指针链接后继，返回链表头。

#### 输入与输出

输入紧凑层序，缺位写 null。输出沿右指针依次访问的数值列表。

#### 数据范围与约定

课堂层序至多 63 个位置，中序必须严格递增。空树 [] 返回空链表，最后一个节点的右指针为空。

#### 示例 1

输入

~~~text
4 2 5 1 3
~~~

输出

~~~text
[1, 2, 3, 4, 5]
~~~

中序读取先经过一、二、三，再经过根四和右侧五。改接后这一顺序成为从一开始的右链。

### 1060 种花问题

**第 1060 名 · 1 次**　·　[力扣 605](https://leetcode.cn/problems/can-place-flowers/)　·　[返回索引](#题目索引)

给定一排花坛，零表示空位，一表示已有花，初始没有相邻的花。现在还想种入 n 朵花，已有花不能移动。请判断是否能在不产生相邻花的前提下完成种植。

#### 输入与输出

第一行输入由零和一组成的花坛数组，第二行输入新增数量。输出是否可以完成种植。

#### 数据范围与约定

演示 1 至 48 个花位，需要新增的花数在零至花坛长度之间。两端只需检查存在的邻格，空位不能重复使用。新增数量为零时一定可行。

#### 示例 1

输入

~~~text
1 0 0 0 1
1
~~~

输出

~~~text
true
~~~

两个已有花之间隔了三个空位。只有中间一格与已有花都不相邻，能种入一朵，无法再种第二朵。

### 1061 一维数组的动态和

**第 1061 名 · 1 次**　·　[力扣 1480](https://leetcode.cn/problems/running-sum-of-1d-array/)　·　[返回索引](#题目索引)

给定一个整数数组，返回等长的新数组，其中第 i 项是原数组从第一项到第 i 项的全部元素之和，包含当前位置。

#### 输入与输出

首行输入空格分隔的整数，输出包含当前位置自身的逐项前缀和数组。

#### 数据范围与约定

输入 1 至 100 个介于 −1000000 和 1000000 之间的整数。保留原来的先后次序和重复元素，所有前缀和均可用有符号三十二位整数表示。

#### 示例 1

输入

~~~text
1 2 3 4
~~~

输出

~~~text
[1, 3, 6, 10]
~~~

第一个数一直接成为首项，接着依次加二、三、四，得到三、六和十，故新数组为一、三、六、十。

### 1062 二叉搜索树的范围和

**第 1062 名 · 1 次**　·　[力扣 938](https://leetcode.cn/problems/range-sum-of-bst/)　·　[返回索引](#题目索引)

给定键值互异的二叉搜索树和整数 low、high，求所有满足 low ≤ 节点值 ≤ high 的节点值之和。没有符合条件的节点时返回零。

#### 输入与输出

首行输入紧凑层序，缺位用 null。次行输入 low，第三行输入 high。输出闭区间内的键值和。

#### 数据范围与约定

课堂层序至多 63 个位置，树键和两个端点均为 1 至十万的整数，左端点不大于右端点。空树 [] 也可以查询。

#### 示例 1

输入

~~~text
10 5 15 3 7 null 18
7
15
~~~

输出

~~~text
32
~~~

区间包含七、十、十五，和为三十二。三和五都太小，十八太大，三个数不计入。

### 1063 二维区域和检索 - 可变

**第 1063 名 · 1 次**　·　[力扣 308](https://leetcode.cn/problems/range-sum-query-2d-mutable/)　·　[返回索引](#题目索引)

给出一个整数矩阵和若干按顺序执行的操作。修改把指定位置的值设为新值，查询计算从给定左上角到右下角的闭矩形内所有元素的和。请依次返回每次查询时的实际区域和，修改不产生输出。

#### 输入与输出

第一行是矩阵，第二行是操作矩阵，矩阵行之间用分号分隔，无操作写 []。修改用 0 行 列 新值 0，查询用 1 上行 左列 下行 右列。输出所有查询结果列表。

#### 数据范围与约定

演示矩阵为 1 至 6 行、1 至 6 列，元素和新值在负一百万至正一百万之间。下标从零开始，最多 16 条操作，查询的两角可以相同，左上角坐标不能超过右下角。

#### 示例 1

输入

~~~text
1 2;3 4
1 0 0 1 1;0 0 0 5 0;1 0 0 1 1;1 0 1 1 1
~~~

输出

~~~text
[10, 14, 6]
~~~

初始全矩阵和为十。把左上角从一改为五，和增加四，变成十四。再查右列时，只需计算二与四的和。

### 1064 栈排序

**第 1064 名 · 1 次**　·　[力扣 面试题 03.05](https://leetcode.cn/problems/sort-of-stacks-lcci/)　·　[返回索引](#题目索引)

实现 SortedStack，仅可借助一个额外栈。push 后应保持最小值位于栈顶，pop 删除最小值，peek 查看最小值，isEmpty 判断是否为空。空栈弹出无效果，查看时返回负一。

#### 输入与输出

一行输入空格分隔的操作，整数表示压栈，pop 表示删除，peek 表示查询，empty 表示判空。输出所有查询结果，判空用 1 表示真、0 表示假。

#### 数据范围与约定

至多 32 项操作，整数在 32 位有符号范围内。允许重复值，空操作序列用 [] 表示。

#### 示例 1

输入

~~~text
3 1 peek 2 peek pop peek empty
~~~

输出

~~~text
[1, 1, 2, 0]
~~~

先放三和一，查询得到一。再压二后最小值仍是一，删除一后最小值变为二，判空结果为零。

### 1065 石子游戏 VII

**第 1065 名 · 1 次**　·　[力扣 1690](https://leetcode.cn/problems/stone-game-vii/)　·　[返回索引](#题目索引)

一排石子各有正整数价值。甲先手，双方轮流移走最左或最右一颗，移走后立即获得所有剩余石子的价值总和，直至石子全部移走。甲希望最大化自己的总分减乙的总分，乙希望最小化该差。求双方最优时的分差。

#### 输入与输出

一行输入按位置排列的石子价值，输出双方最优策略下先手比分减后手比分。

#### 数据范围与约定

输入 2 至 48 颗石子的价值，均为 1 至 1000 的整数，次序固定。最后一颗移走后剩余价值为零，本回合不再得分。

#### 示例 1

输入

~~~text
5 3 1 4 2
~~~

输出

~~~text
6
~~~

面对五、三、一、四、二，甲先移右端二，乙移左端五，甲再移左端三，乙移左端一，末颗得零。双方分别得到十八和十二，最终相差六。

### 1066 连接词

**第 1066 名 · 1 次**　·　[力扣 472](https://leetcode.cn/problems/concatenated-words/)　·　[返回索引](#题目索引)

给定一个单词词典，找出其中能由至少两个较短词依次拼接而成的所有单词。拼接使用的较短词必须在词典中，允许重复使用同一个较短词，不允许打乱字母。

#### 输入与输出

输入一行空格分隔的不同小写单词，输出全部连接词组成的列表，按字典序升序排列，没有结果输出 []。

#### 数据范围与约定

输入 1 至 32 个互不相同的小写英文字母单词，每个长度为 1 至 16。返回全部符合条件的词，每个输出一次，本课统一按字典序升序排列。

#### 示例 1

输入

~~~text
cat cats dog catsdog dogcats
~~~

输出

~~~text
[catsdog, dogcats]
~~~

catsdog 可以分为 cats 和 dog，而 dogcats 可以分为 dog 和 cats。其他三个词均无法分为两个或更多词典词，因此按序输出这两个连接词。

### 1067 找不同

**第 1067 名 · 1 次**　·　[力扣 389](https://leetcode.cn/problems/find-the-difference/)　·　[返回索引](#题目索引)

给定一个小写字符串 s，将其中的字符任意重排后再在任意位置添加一个小写字母，得到字符串 t。请找出添加的那个字母，即使同一个字母原本已经出现也要正确判断。

#### 输入与输出

两行分别输入原字符串 s 和添加字母后的字符串 t。输出新增字母。

#### 数据范围与约定

s 长度为 0 至 63，t 必须恰好多一个字母，且包含 s 中每个字符的全部出现次数。两个字符串只含小写英文字母。空串用一对英文双引号表示。

#### 示例 1

输入

~~~text
abcd
deabc
~~~

输出

~~~text
e
~~~

第一个字符串中的四个字母重排后仍各出现一次，第二个字符串另外出现了一个 e，因此结果为 e。

### 1068 汇总区间

**第 1068 名 · 1 次**　·　[力扣 228](https://leetcode.cn/problems/summary-ranges/)　·　[返回索引](#题目索引)

给定一个严格递增且没有重复整数的数组。用最少的闭区间恰好覆盖其中所有整数，不能包含数组以外的整数。按区间起点从小到大输出字符串列表，单个整数写其本身，多个连续整数用起点和终点表示。

#### 输入与输出

一行输入严格升序整数数组，空数组写 []。多元素区间记作 a->b，单元素记作 a，输出区间字符串列表。

#### 数据范围与约定

演示最多 48 个有符号三十二位整数，空数组返回空列表。相邻两项之间可能跨越超过三十二位整数的距离，判断连续性要避免溢出。

#### 示例 1

输入

~~~text
0 1 2 4 5 7
~~~

输出

~~~text
[0->2, 4->5, 7]
~~~

零、一、二可以合成一段。三没有出现，四和五需要另成一段。最后的七与前一段不连续，以单独数字输出。

### 1069 和相同的二元子数组

**第 1069 名 · 1 次**　·　[力扣 930](https://leetcode.cn/problems/binary-subarrays-with-sum/)　·　[返回索引](#题目索引)

给定只含零和一的数组及目标和，求元素和恰好为目标的非空连续子数组数量。两个子数组即使内容相同，只要起点或终点不同就分别计数。

#### 输入与输出

首行输入零和一组成的数组，次行输入目标和，输出元素和恰好达到目标的非空连续子数组个数。

#### 数据范围与约定

首行输入 1 至 100 个二进制整数，次行输入介于零和数组长度之间的整数目标。允许全零数组和零目标，不能使用空区间。

#### 示例 1

输入

~~~text
1 0 1 0 1
2
~~~

输出

~~~text
4
~~~

在一、零、一、零、一中，下标零到二、零到三、一到四和二到四的四个区间都恰有两个一，其他区间不满足条件。

### 1070 查找两棵二叉搜索树之和

**第 1070 名 · 1 次**　·　[力扣 1214](https://leetcode.cn/problems/two-sum-bsts/)　·　[返回索引](#题目索引)

给定两棵二叉搜索树和整数目标 target，能否从第一棵树中选一个节点，再从第二棵树中选一个节点，使两个节点值之和恰好等于目标？

#### 输入与输出

前两行分别输入两棵树的紧凑层序，空位写 null，第三行输入目标。输出 true 或 false。

#### 数据范围与约定

每棵树至多 63 个层序位置，中序各自严格递增，两树间允许相同值。键和目标均为 32 位有符号整数，空树 [] 无法配对。

#### 示例 1

输入

~~~text
2 1 4
5 4 7
6
~~~

输出

~~~text
true
~~~

第一棵树可选二，第二棵树可选四，相加得到六。选择两个来自同一棵树的节点不符合要求。

### 1071 T9键盘

**第 1071 名 · 1 次**　·　[力扣 面试题 16.20](https://leetcode.cn/problems/t9-lcci/)　·　[返回索引](#题目索引)

旧式手机的数字 2 到 9 依次对应 abc、def、ghi、jkl、mno、pqrs、tuv、wxyz。给定数字串与单词列表，找出按下该串时可以逐位拼出的所有单词。

#### 输入与输出

首行输入数字串，第二行输入空格分隔的候选词，空列表用 []。按原列表顺序输出全部匹配项。

#### 数据范围与约定

数字串和每个词长度为 1 至 24，最多 20 个小写英文单词。只接受 2 至 9，保留重复单词。

#### 示例 1

输入

~~~text
8733
tree used true
~~~

输出

~~~text
[tree, used]
~~~

tree 的四个字母依次位于 8、7、3、3，used 的四个字母也在相同按键上，两个词都符合条件。

### 1072 完成所有任务的最少初始能量

**第 1072 名 · 1 次**　·　[力扣 1665](https://leetcode.cn/problems/minimum-initial-energy-to-finish-tasks/)　·　[返回索引](#题目索引)

每个任务给出实际消耗的能量和开始该任务所需的最低能量。开始前必须达到门槛，完成后只扣除实际消耗。任务可自由排序且必须全部完成，每项恰好一次，求最少需要多少初始能量。

#### 输入与输出

输入一行任务矩阵，每个任务用空格分隔实际消耗与能量门槛，任务之间用分号分隔。输出最少初始能量。

#### 数据范围与约定

输入 1 至 10 行两列的任务矩阵，每行依次给出实际消耗和最低门槛，均为 1 至 10000 的整数。消耗不大于门槛，过程中没有能量补充。

#### 示例 1

输入

~~~text
1 2;2 4;4 8
~~~

输出

~~~text
8
~~~

以八点能量先做消耗四、门槛八的任务，再做消耗二、门槛四的任务，剩余两点可做最后一项。第一项高门槛也说明少于八点不可能完成全部任务。

### 1073 重新排列句子中的单词

**第 1073 名 · 1 次**　·　[力扣 1451](https://leetcode.cn/problems/rearrange-words-in-a-sentence/)　·　[返回索引](#题目索引)

给出一个英文句子，只有首字母大写，单词之间恰有一个空格。将所有单词按长度从小到大重新排列，长度相同的单词保持原来的先后顺序。返回重排后的句子，只有新句子的首字母大写。

#### 输入与输出

一行输入首字母大写的英文句子，输出按词长稳定重排后的完整句子。

#### 数据范围与约定

演示句子包含 1 至 64 个字符，单词仅由英文字母组成，词间只有一个空格。句首句尾不能有空格，不含标点和连续空格。单个词也需要保留首字母大写。

#### 示例 1

输入

~~~text
Leetcode is cool
~~~

输出

~~~text
Is cool leetcode
~~~

原句中 is 最短，cool 次之，Leetcode 最长。重排后 is 位于开头，要把首字母改成大写，原先句首单词则恢复小写。

### 1074 和为奇数的子数组数目

**第 1074 名 · 1 次**　·　[力扣 1524](https://leetcode.cn/problems/number-of-sub-arrays-with-odd-sum/)　·　[返回索引](#题目索引)

给定一个正整数数组，求元素之和为奇数的非空连续子数组个数，结果对 1000000007 取余。子数组由起点和终点确定，取值相同但位置不同的子数组分别统计。

#### 输入与输出

输入一行用空格分隔的正整数，输出和为奇数的非空连续子数组数量对 1000000007 取余的结果。

#### 数据范围与约定

输入 1 至 100 个正整数，每项为 1 至 100。只考虑连续的区间，不要求组成区间的每个数都是奇数。

#### 示例 1

输入

~~~text
1 3 5
~~~

输出

~~~text
4
~~~

一、三、五三个单元素区间的和都是奇数，整个数组之和九也是奇数。两个长度为二的区间和都是偶数，所以一共有四个。

### 1075 到最近的人的最大距离

**第 1075 名 · 1 次**　·　[力扣 849](https://leetcode.cn/problems/maximize-distance-to-closest-person/)　·　[返回索引](#题目索引)

一排座位用零表示空位，用一表示已经有人。现在要选一个空位坐下，使它到最近一个人的距离尽可能大。座位距离为下标差的绝对值，返回可达到的最大最近距离。

#### 输入与输出

一行输入由零和一组成的座位数组，输出最大最近距离。

#### 数据范围与约定

演示座位数为 2 至 64，至少有一个空位和一个已有人座位。两端可以是空位。多个位置可能同样好，只返回最大的距离，不要求输出具体下标。

#### 示例 1

输入

~~~text
1 0 0 0 1 0 1
~~~

输出

~~~text
2
~~~

在零号与四号两个有人座位之间，坐在二号位到两侧的距离都是二。其余可选位置离某个人更近，因此答案为二。

### 1076 键值映射

**第 1076 名 · 1 次**　·　[力扣 677](https://leetcode.cn/problems/map-sum-pairs/)　·　[返回索引](#题目索引)

实现 MapSum，insert 将字符串键映射到给定整数，已有同名键时覆盖旧值。sum 返回所有以指定前缀开头的键对应的当前值之和。按顺序执行操作并返回所有查询结果。

#### 输入与输出

一行输入空格分隔的操作。apple=3 表示插入或覆盖，ap 表示查询前缀。输出各次查询得到的整数列表。

#### 数据范围与约定

最多 32 项，键和前缀由 1 至 20 个小写字母构成。值为 1 至 1000 的正整数，十进制写法至多四位，空操作用 []。

#### 示例 1

输入

~~~text
apple=3 ap app=2 ap apple=1 ap
~~~

输出

~~~text
[3, 5, 3]
~~~

先插入 apple 得到前缀和三，加入 app 后总和为五，再把 apple 的值改为一，总和回到三。

### 1077 验证二叉树

**第 1077 名 · 1 次**　·　[力扣 1361](https://leetcode.cn/problems/validate-binary-tree-nodes/)　·　[返回索引](#题目索引)

现有编号从零到 n−1 的节点。两个数组分别记录每个节点的左、右孩子编号，负一表示该位置为空。判断这些连接是否构成恰好一棵包含所有节点的二叉树。

#### 输入与输出

首行和次行分别输入左孩子数组和右孩子数组，节点数由数组长度确定。输出 true 或 false。

#### 数据范围与约定

课堂限制 1 至 40 个节点。两个数组长度相同，编号范围为负一到 n−1。共享孩子、环、自环和多棵独立树都是待判定的反例。

#### 示例 1

输入

~~~text
1 -1 3 -1
2 -1 -1 -1
~~~

输出

~~~text
true
~~~

零号连接一号和二号，二号再连接三号。只有零号没有父节点，且四个节点均可从零号访问。

### 1078 包含min函数的栈

**第 1078 名 · 1 次**　·　[力扣 LCR 147](https://leetcode.cn/problems/bao-han-minhan-shu-de-zhan-lcof/)　·　[返回索引](#题目索引)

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

### 1079 最多能完成排序的块 II

**第 1079 名 · 1 次**　·　[力扣 768](https://leetcode.cn/problems/max-chunks-to-make-sorted-ii/)　·　[返回索引](#题目索引)

把整数数组按原顺序分成若干个非空连续块，分别对每个块按非递减顺序排序，再按原块顺序连接。要求连接后的数组整体非递减，求最多可以分为多少块。

#### 输入与输出

一行输入非负整数数组，输出各块分别排序后能得到整体非递减序列的最多分块数。

#### 数据范围与约定

输入 1 至 100 个介于 0 和 100000000 之间的整数，允许出现相等元素。各块不重叠且覆盖全部元素，不能在块之间移动元素。

#### 示例 1

输入

~~~text
2 1 3 4 4
~~~

输出

~~~text
4
~~~

将二和一放在同一个块内，后三个数三、四、四各自成块。局部排序后整体有序，前两个数如果分开就会保持逆序，因此最多四块。

### 1080 图像重叠

**第 1080 名 · 1 次**　·　[力扣 835](https://leetcode.cn/problems/image-overlap/)　·　[返回索引](#题目索引)

给定两张同样大小的正方形二值图像。可以将第一张沿水平、竖直方向平移任意整数距离，超出边界的部分丢弃，不能旋转或翻转。求平移后两图对应位置都为一的最大格子数量。

#### 输入与输出

两行各输入一张图，同行数字用空格分开，矩阵各行之间用分号分隔。输出最大重叠亮点数。

#### 数据范围与约定

两张图边长相同，为 1 至 6，元素只有零和一。可以不移动，也可向左或向上移动。若有多种最佳位移，只返回最大重叠数量。任一张全零时结果为零。

#### 示例 1

输入

~~~text
1 1 0;0 1 0;0 1 0
0 0 0;0 1 1;0 0 1
~~~

输出

~~~text
3
~~~

第一张图向下和向右各移动一格，原先左上角的一对相邻亮点以及下一行的一个亮点分别重叠。另一张图只有三个亮点，因此三就是上界。

### 1081 分割连接字符串

**第 1081 名 · 1 次**　·　[力扣 555](https://leetcode.cn/problems/split-concatenated-strings/)　·　[返回索引](#题目索引)

给定一列字符串，每个字符串可以独立选择保持原样或将字符顺序反转。按输入顺序首尾相接成一个环，再任选一处字符间隙切开并顺着原方向读完一圈，求能得到的字典序最大的字符串。

#### 输入与输出

输入一行以空格分隔的小写单词，输出独立反转各词并切开环后可得到的字典序最大字符串。

#### 数据范围与约定

输入 1 至 8 个长度为 1 至 12 的小写英文字母单词。可以在词内或词间切开，单词之间不能交换次序，每个字符恰好读一次。

#### 示例 1

输入

~~~text
abc xyz
~~~

输出

~~~text
zyxcba
~~~

把 abc 和 xyz 分别反转为 cba 和 zyx，在 z 前切开得到 zyxcba。要取得最大首字符 z 且接着读到 y，只能从反转的第二个词开头读起。

### 1082 用户分组

**第 1082 名 · 1 次**　·　[力扣 1282](https://leetcode.cn/problems/group-the-people-given-the-group-size-they-belong-to/)　·　[返回索引](#题目索引)

给定数组 sizes，下标是用户编号，值是该用户所在组的人数。将所有用户分组，每人恰好出现一次，且每个人所在组的实际人数等于自己的要求。

#### 输入与输出

一行输入人数要求。输出分组后的用户编号，编号从零开始。课堂按编号递增加入同类组，按满员先后输出各组。

#### 数据范围与约定

1 至 40 人，每种要求人数为正整数且相应用户数必须能整除这一人数。原题允许任意合法分组。

#### 示例 1

输入

~~~text
3 3 3 3 3 1 3
~~~

输出

~~~text
[[0, 1, 2], [5], [3, 4, 6]]
~~~

编号零、一、二先凑齐三人组，五号独自成组，三、四、六号最后凑齐另一个三人组。

### 1083 二叉树寻路

**第 1083 名 · 1 次**　·　[力扣 1104](https://leetcode.cn/problems/path-in-zigzag-labelled-binary-tree/)　·　[返回索引](#题目索引)

无限满二叉树从根标签一开始逐层编号，第一层从左向右，第二层从右向左，此后交替方向。给定一个正整数标签，返回根到该节点路径上的全部标签。

#### 输入与输出

一行输入标签 label。输出从根开始到目标结束的标签列表。

#### 数据范围与约定

标签为 1 至十亿的整数，根自身对应单项路径。层号从一算起，偶数层的标签从右向左增加。

#### 示例 1

输入

~~~text
14
~~~

输出

~~~text
[1, 3, 4, 14]
~~~

十四位于第四层，镜像为九，对应父标签四。继续向上分别找到三和一，倒序得到所求路径。

### 1084 生存人数

**第 1084 名 · 1 次**　·　[力扣 面试题 16.10](https://leetcode.cn/problems/living-people-lcci/)　·　[返回索引](#题目索引)

给定每个人的出生年份和死亡年份，出生当年与死亡当年都算在世。求在世人数最多的年份，若有多个并列年份，返回其中最早的一个。

#### 输入与输出

第一行输入出生年份，第二行输入对应死亡年份。输出最早达到最大人数的年份。

#### 数据范围与约定

课堂输入 1 至 40 对年份，均在 1900 至 2000 年之间，出生不得晚于死亡。允许出生与死亡同年。

#### 示例 1

输入

~~~text
1900 1950
1950 2000
~~~

输出

~~~text
1950
~~~

第一人于一九五零年去世，第二人同年出生。这一年两人都在世，正好达到最大人数。

### 1085 两球之间的磁力

**第 1085 名 · 1 次**　·　[力扣 1552](https://leetcode.cn/problems/magnetic-force-between-two-balls/)　·　[返回索引](#题目索引)

在数轴上给出若干位置互不相同的篮子。把 m 个球分别放到不同的篮子中，两个球之间的磁力等于它们的距离。希望所有球对中最小的磁力尽可能大，求这个最大值。

#### 输入与输出

第一行输入篮子位置数组，第二行输入球数 m。输出最大最小间距。

#### 数据范围与约定

演示 2 至 20 个篮子，位置为 1 至 1000000000 的互异整数，球数从 2 到篮子总数。只要求最大最小间距，达到该间距的放置方案可以不唯一。

#### 示例 1

输入

~~~text
1 2 3 4 7
3
~~~

输出

~~~text
3
~~~

把三个球放在一、四、七，最小间距达到三。全部跨度只有六，两段间距不可能同时大于三。

### 1086 平面上的最近距离

**第 1086 名 · 1 次**　·　[力扣 612](https://leetcode.cn/problems/shortest-distance-in-a-plane/)　·　[返回索引](#题目索引)

平面坐标表包含若干个互不相同的整数坐标点。求两个不同点之间最短的欧几里得距离，按四舍五入保留两位小数。即使有多组最近点对，也只返回距离。

#### 输入与输出

一行输入坐标矩阵，每个点写横纵坐标，点之间用分号分隔。输出最短距离，固定两位小数。

#### 数据范围与约定

演示 2 至 32 个互异点，两坐标在负一万到一万之间，允许横坐标或纵坐标单独相同。结果为固定两位小数的字符串，末尾零需要保留。

#### 示例 1

输入

~~~text
0 0;1 1;4 3
~~~

输出

~~~text
1.41
~~~

原点到一、一位置的距离为二的平方根。另两组之间的距离都更大，因此四舍五入后得到一点四一。

### 1087 统计全 1 子矩形

**第 1087 名 · 1 次**　·　[力扣 1504](https://leetcode.cn/problems/count-submatrices-with-all-ones/)　·　[返回索引](#题目索引)

给出一个只含零和一的矩阵，统计其中所有元素均为一的非空子矩形个数。子矩形由连续若干行和连续若干列组成，边与矩阵的行列平行。

#### 输入与输出

输入一行零一矩阵，用分号分隔各行，行内数字用空格分隔，输出全一子矩形的个数。

#### 数据范围与约定

输入 1 至 20 行、1 至 20 列的矩阵，每格为 0 或 1。位置、尺寸中任一不同就分别计数，单个值为一的格子也算一个矩形。

#### 示例 1

输入

~~~text
1 0 1;1 1 0;1 1 0
~~~

输出

~~~text
13
~~~

以第一、二、三行作为下边的全一矩形分别有二、四、七个。例如末行前两列可共同向上延伸到第二行，第一列还可向上延伸到第一行。

### 1088 可以攻击国王的皇后

**第 1088 名 · 1 次**　·　[力扣 1222](https://leetcode.cn/problems/queens-that-can-attack-the-king/)　·　[返回索引](#题目索引)

在八行八列的棋盘上放有一个国王和若干皇后。皇后沿同行、同列或对角线移动，途中不能穿过其他棋子。找出所有能够在一步内攻击国王的皇后，返回它们所在的坐标。

#### 输入与输出

第一行输入皇后坐标矩阵，每个坐标写行列号，以分号分隔。第二行输入国王所在行列号。按行列升序输出皇后坐标列表。

#### 数据范围与约定

行列下标为零至七，所有位置互异，皇后有 1 至 63 枚。原题允许任意输出顺序，演示统一按行号再按列号升序。如果没有可攻击者就返回空列表。

#### 示例 1

输入

~~~text
0 1;1 0;4 0;0 4;3 3;2 4
0 0
~~~

输出

~~~text
[[0, 1], [1, 0], [3, 3]]
~~~

零行一列和一行零列的皇后分别沿水平和竖直方向攻击，三行三列沿对角线攻击。零行四列的皇后被前方棋子挡住。

### 1089 字符频次唯一的最小删除次数

**第 1089 名 · 1 次**　·　[力扣 1647](https://leetcode.cn/problems/minimum-deletions-to-make-character-frequencies-unique/)　·　[返回索引](#题目索引)

给定一个非空小写字符串，每次可以删除任意一个字符。求最少删除多少次，才能使剩余字符串中任意两种不同字符的出现次数都不同。

#### 输入与输出

输入一行非空小写字符串，输出使所有正频次互不相同的最少删除次数。

#### 数据范围与约定

输入 1 至 120 个小写英文字母。只比较仍在字符串中出现的字符，删除后频次为零的多种字符不会产生冲突。字符的相对顺序不影响频次。

#### 示例 1

输入

~~~text
aaabbbcc
~~~

输出

~~~text
2
~~~

a 和 b 各有三次，c 有两次。保留三、二、一这三个不同频次可得到六个字符，从八个字符中删去两个就是最优结果。

### 1090 黑名单中的随机数

**第 1090 名 · 1 次**　·　[力扣 710](https://leetcode.cn/problems/random-pick-with-blacklist/)　·　[返回索引](#题目索引)

给定零至 n 减一中的若干禁用数字，设计可以重复调用的随机选择器，每次 pick 都要等概率返回一个非禁用整数。演示额外接收固定票号，复用同一解码逻辑逐票回放。不同解法允许采用不同的一一映射。

#### 输入与输出

三行依次输入 n、黑名单数组和固定票号数组，空名单写 []。按票序输出解码结果。前段合法票号直接返回，按黑名单输入次序，把前段禁号依次对应到尾段从大到小的合法数。

#### 数据范围与约定

n 为 1 至十亿，黑名单有 0 至 32 个互异合法范围内的数，至少剩一个允许值。给出 1 至 32 张票，票号从零开始，小于允许值总数，允许重复。固定票的回放不是随机抽样，实际抽样用带参数的构造器和 pick。

#### 示例 1

输入

~~~text
7
2 3 5
0 1 2 3 2
~~~

输出

~~~text
[0, 1, 6, 4, 6]
~~~

七个数中禁用二、三、五后，零、一、四、六各有一张票。前四张不同票会各自命中一个允许值，第五张与第三张同号，因此应得到相同的结果。

### 1091 天际线问题

**第 1091 名 · 1 次**　·　[力扣 218](https://leetcode.cn/problems/the-skyline-problem/)　·　[返回索引](#题目索引)

每栋矩形建筑由左边界、右边界和高度表示，底部位于横轴上。求所有建筑从远处看到的上轮廓，按横坐标升序输出高度发生变化的关键点。每个点的高度表示从该点开始向右的高度，最后一个点应回到零。

#### 输入与输出

一行输入建筑矩阵，每栋写左端、右端、高度，建筑间用分号分隔。输出按横坐标排列的关键点坐标列表。

#### 数据范围与约定

演示 1 至 18 栋建筑，横坐标为非负三十二位整数，左端严格小于右端，高度为正三十二位整数。允许乱序、重叠或共享端点。同一横坐标只保留一次最终高度，连续等高线段合并。

#### 示例 1

输入

~~~text
2 9 10;3 7 15;5 12 12
~~~

输出

~~~text
[[2, 10], [3, 15], [7, 12], [12, 0]]
~~~

第一栋楼从二开始，高度十。横坐标三处更高的楼出现，轮廓抬升到十五。七处这栋楼结束，高度降到十二，直至十二处回到地面。

### 1092 缀点成线

**第 1092 名 · 1 次**　·　[力扣 1232](https://leetcode.cn/problems/check-if-it-is-a-straight-line/)　·　[返回索引](#题目索引)

给出二维平面上的若干个互不相同的整数坐标点，判断是否存在一条直线经过全部点。直线可以水平、竖直或倾斜，点不必按直线上的顺序给出。

#### 输入与输出

输入一行坐标矩阵，点之间用分号分隔，每点两个坐标用空格分隔。共线输出 true，否则输出 false。

#### 数据范围与约定

输入 2 至 40 个互不重复的点，每个点依次给出横坐标和纵坐标，均为 −10000 至 10000 之间的整数。

#### 示例 1

输入

~~~text
1 2;2 3;3 4;4 5
~~~

输出

~~~text
true
~~~

第一点到第二点横纵坐标都增加一，之后每个点的纵坐标都比横坐标大一，所以全部点在同一条直线上。

### 1093 重塑矩阵

**第 1093 名 · 1 次**　·　[力扣 566](https://leetcode.cn/problems/reshape-the-matrix/)　·　[返回索引](#题目索引)

给定一个整数矩阵和目标行数、列数。尝试把矩阵按行从左到右、从上到下重新排列到目标形状，所有元素的先后顺序保持不变。如果新旧元素总数不同，则原样返回原矩阵。

#### 输入与输出

第一行输入矩阵，矩阵各行用分号隔开。第二行输入目标行数，第三行输入目标列数。输出重塑后的矩阵。

#### 数据范围与约定

原矩阵的行列数及目标行列数均为 1 至 8，元素为有符号三十二位整数。无需改变形状和无法改变形状时，结果都与原矩阵相同。

#### 示例 1

输入

~~~text
1 2;3 4
1
4
~~~

输出

~~~text
[[1, 2, 3, 4]]
~~~

把两行两列的四个元素依次读成一、二、三、四，再从左到右放进一行四列，位置次序不变。

### 1094 自然数数组的排序

**第 1094 名 · 1 次 · 补充题15**　·　[力扣练习 912](https://leetcode.cn/problems/sort-an-array/)　·　[返回索引](#题目索引)

补充题15。力扣链接用于相关练习，输入和任务可能与本题不同。

给定长度为 n 的整数数组，其中一到 n 各出现一次。请在原数组中将它们按从小到大的顺序重排，要求用线性时间和常数额外空间，按输入中的实际数值移动元素，不直接覆盖成目标序列。

#### 输入与输出

输入一行由一至 n 各出现一次组成的排列，输出在原数组中按升序排好后的序列。

#### 数据范围与约定

输入 1 至 100 个整数，恰好构成一到数组长度的排列，不能缺失或重复。课程展示原地变换后的完整数组。关联的排序数组练习取值范围更宽。

#### 示例 1

输入

~~~text
3 1 4 2
~~~

输出

~~~text
[1, 2, 3, 4]
~~~

三、一、四、二中，先把三放到第三个位置，再将换出的四放到第四个位置，最后把二移到第二个位置，即可得到一、二、三、四。

### 1095 删除中间节点

**第 1095 名 · 1 次**　·　[力扣 面试题 02.03](https://leetcode.cn/problems/delete-middle-node-lcci/)　·　[返回索引](#题目索引)

给定一条值互不相同的单链表，只把需要删除的那个非首非尾节点交给解法，不能访问头指针或它的前驱。修改节点使原链表少一个元素，待删值不再出现，其他值及次序保持不变。

#### 输入与输出

第一行给出整条链表，第二行为要删除的值。平台负责定位节点并展示修改后的全表，算法只收到该节点。

#### 数据范围与约定

链表长 3 至 40，节点值为互异的有符号整数。目标节点确实存在且不能是头或尾节点。按删除后的值序列判断结果。

#### 示例 1

输入

~~~text
4 5 1 9
5
~~~

输出

~~~text
[4, 1, 9]
~~~

删除中间的五后，原来在它之后的一和九各前移一个位置，值序列为四、一、九。

### 1096 后继者

**第 1096 名 · 1 次**　·　[力扣 面试题 04.06](https://leetcode.cn/problems/successor-lcci/)　·　[返回索引](#题目索引)

给定二叉搜索树的根和树中一个节点 p，返回按中序遍历紧跟在 p 之后的原节点。如果 p 是最后一个节点，则返回空指针。

#### 输入与输出

第一行输入紧凑层序，缺位写 null。第二行输入目标值，入口会定位原节点。输出后继值，不存在时输出 null。

#### 数据范围与约定

课堂层序最多 63 个位置，键为互异的 32 位整数，中序严格递增。目标必须存在，允许其没有右孩子。

#### 示例 1

输入

~~~text
5 3 6 2 4 null null 1
4
~~~

输出

~~~text
5
~~~

节点四没有右孩子。回到祖先五时，五是中序遍历中紧随四的第一个更大键。

### 1097 检查替换后的词是否有效

**第 1097 名 · 1 次**　·　[力扣 1003](https://leetcode.cn/problems/check-if-word-is-valid-after-substitutions/)　·　[返回索引](#题目索引)

从空串开始，每次都能在任意位置插入连续的三个字符 abc，包括整个字符串之前或之后。给定非空目标字符串，判断能否经过若干次这样的插入得到它。

#### 输入与输出

输入一行仅由 a、b、c 组成的非空字符串，可以从空串反复插入 abc 构造则输出 true，否则输出 false。

#### 数据范围与约定

输入 1 至 120 个小写字符，只含 a、b、c。每次必须把 abc 作为整体插入，之后的操作可以进入之前插入的三个字符之间。

#### 示例 1

输入

~~~text
aabcbc
~~~

输出

~~~text
true
~~~

先从空串得到 abc，再在第一个 a 之后插入完整的 abc，即可得到 aabcbc，因此这个字符串有效。

### 1098 设计文件系统

**第 1098 名 · 1 次**　·　[力扣 1166](https://leetcode.cn/problems/design-file-system/)　·　[返回索引](#题目索引)

实现仅在内存中保存路径和值的 FileSystem。createPath 仅在目标不存在且直接父路径存在时创建，顶层路径可直接创建。get 查询路径值，不存在返回负一。

#### 输入与输出

一行输入空格分隔的操作，/a/b=3 表示创建，/a/b 表示读取。输出每次结果，创建成功记 1，失败记 0。

#### 数据范围与约定

最多 24 项，每项至多 60 个字符。绝对路径的每段是非空小写英文串，不能单独操作根。值为 1 至 8 位无前导零的正整数。

#### 示例 1

输入

~~~text
/a/b=2 /a=1 /a/b=2 /a/b=3 /a/b
~~~

输出

~~~text
[0, 1, 1, 0, 2]
~~~

先建子路径因缺少父路径失败。创建父路径后即可创建子路径，重复创建失败，原值仍为二。

### 1099 单词替换

**第 1099 名 · 1 次**　·　[力扣 648](https://leetcode.cn/problems/replace-words/)　·　[返回索引](#题目索引)

给定小写英文词根列表和一句以单个空格分隔的句子。对每个单词，若有多个词根是它的前缀，则用其中最短的替换，否则保留原词。返回替换后的句子。

#### 输入与输出

第一行输入词根数组，空列表写 []。第二行原样输入句子。输出每个词按规则替换后的句子。

#### 数据范围与约定

最多 24 个词根，每个由 1 至 20 个小写字母组成。非空句子至多 80 个字符，只在词间保留单个普通空格。

#### 示例 1

输入

~~~text
cat bat rat
the cattle was rattled by the battery
~~~

输出

~~~text
the cat was rat by the bat
~~~

cattle 能用 cat 替换，rattled 用 rat 替换，battery 用 bat 替换，其他单词原样保留。

### 1100 无向图中连通分量的数目

**第 1100 名 · 1 次**　·　[力扣 323](https://leetcode.cn/problems/number-of-connected-components-in-an-undirected-graph/)　·　[返回索引](#题目索引)

[代码随想录 · 专题 · 并查集](https://programmercarl.com/algo/graph/union-find-basics.html)

给定 n 个起初互不相连的顶点和一组依次加入的无向边。所有能沿边互相到达的顶点属于同一个连通分量，孤立顶点单独算一个分量。求加入全部边之后图中共有多少个连通分量。

#### 输入与输出

第一行点数 n（1～16），第二行无向边 u v，分号分隔，至多 48 条，无边写 []。按顺序合并，输出最终连通分量数。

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

### 1101 漂亮数组

**第 1101 名 · 1 次**　·　[力扣 932](https://leetcode.cn/problems/beautiful-array/)　·　[返回索引](#题目索引)

给出一个正整数 n，构造一个由一到 n 各出现一次组成的排列。要求任意三个下标 i 小于 k 小于 j 时，左右两项之和都不等于中间项的两倍。满足条件的排列称为漂亮数组。

#### 输入与输出

输入正整数 n，输出一到 n 的任意漂亮排列。示例使用奇数组在前的构造顺序。

#### 数据范围与约定

输入 1 至 100 的整数 n。任意合规排列均可，本课示例按奇数在前并递归细分同奇偶组的顺序展示。需要排除所有三项等差子序列，不限连续位置。

#### 示例 1

输入

~~~text
4
~~~

输出

~~~text
[1, 3, 2, 4]
~~~

四个数分为奇数组一、三与偶数组二、四。组内只有两项，跨组两端之和为奇数，不可能等于某个整数的两倍，所以排列合法。

### 1102 三个无重叠子数组的最大和

**第 1102 名 · 1 次**　·　[力扣 689](https://leetcode.cn/problems/maximum-sum-of-3-non-overlapping-subarrays/)　·　[返回索引](#题目索引)

从给定的正整数数组中选出恰好三个互不重叠且长度都为 k 的连续子数组，使它们的元素总和最大。返回从小到大排列的三个起始下标。最大和相同时，选择下标序列字典序最小的一组。

#### 输入与输出

首行输入正整数数组，次行输入每段长度 k，输出总和最大的三个不重叠窗口的零基起点列表，同和取字典序最小。

#### 数据范围与约定

首行输入 3 至 100 个介于 1 和 65535 的正整数。次行输入正整数 k，三倍 k 不超过数组长度。下标从零开始，两个子数组可以紧邻但不能重叠。

#### 示例 1

输入

~~~text
1 2 1 2 6 7 5 1
2
~~~

输出

~~~text
[0, 3, 5]
~~~

从下标零、三、五开始取长度二的窗口，和分别为三、八、十二，总和二十三。第一段从下标一开始也能得到相同的和，但字典序不如从零开始小。

### 1103 单词接龙 II

**第 1103 名 · 1 次**　·　[力扣 126](https://leetcode.cn/problems/word-ladder-ii/)　·　[返回索引](#题目索引)

给定起始词、目标词和词典。每次只能改变一个字母，变换后的词必须在词典中。请返回从起始词到目标词的全部最短转换序列，每条序列都要包含首尾两个词。无法到达时返回空列表。

#### 输入与输出

三行依次输入起始词、目标词和空格分隔的词典，空词典写 []。输出按字典序排列的全部最短序列。

#### 数据范围与约定

首尾是不同的小写单词，所有单词等长且长度为 1 至 6。词典包含 0 至 10 个互异小写单词，起始词可以不在词典中，目标词必须在词典中才能到达。原题允许任意顺序，演示按路径中字母的字典序输出。

#### 示例 1

输入

~~~text
hit
cog
hot dot dog lot log cog
~~~

输出

~~~text
[[hit, hot, dot, dog, cog], [hit, hot, lot, log, cog]]
~~~

从 hit 先变为 hot，之后可经 dot、dog 或经 lot、log 到达 cog。两条序列都恰好变换四次，且没有更短的转换方式。

### 1104 定长子串中元音的最大数目

**第 1104 名 · 1 次**　·　[力扣 1456](https://leetcode.cn/problems/maximum-number-of-vowels-in-a-substring-of-given-length/)　·　[返回索引](#题目索引)

给出一个由小写英文字母组成的字符串和一个固定长度 k。求串中长度恰好为 k 的连续子串最多包含多少个元音。元音指 a、e、i、o、u，重复出现分别计数。

#### 输入与输出

首行输入小写字母字符串，次行输入固定窗口长度，输出任一该长度子串中的最大元音数量。

#### 数据范围与约定

首行输入长度为 1 至 120 的小写字符串，次行输入 1 至字符串长度之间的整数 k。必须取连续的 k 个字符，不区分不同元音的种类数。

#### 示例 1

输入

~~~text
abciiidef
3
~~~

输出

~~~text
3
~~~

字符串 abciiidef 的子串 iii 长度为三，三个字母都是元音，一个长度三的窗口不可能超过三个，因此答案为三。

### 1105 在LR字符串中交换相邻字符

**第 1105 名 · 1 次**　·　[力扣 777](https://leetcode.cn/problems/swap-adjacent-in-lr-string/)　·　[返回索引](#题目索引)

给定等长的 start、end，字符只含 L、R、X。每次可以把相邻的 XL 换成 LX，或把 RX 换成 XR。判断能否经过若干次操作从 start 变成 end。

#### 输入与输出

两行分别输入起始串与目标串。输出 true 或 false。

#### 数据范围与约定

两串等长，课堂限制 1 至 40 个字符。只允许给出的两个方向，初始相同可零次完成。

#### 示例 1

输入

~~~text
RXXLRXRXL
XRLXXRRLX
~~~

输出

~~~text
true
~~~

起始的两个 L 都只需向左，三个 R 只向右或保持原位，去掉 X 后两串的字符顺序也一致，因此可以转换。

### 1106 可怜的小猪

**第 1106 名 · 1 次**　·　[力扣 458](https://leetcode.cn/problems/poor-pigs/)　·　[返回索引](#题目索引)

若干桶液体中恰有一桶有毒。小猪喝下毒液后会在固定分钟数后死亡。每轮可让每只存活的小猪喝任意多桶的样品，再等待这个时长观察结果。问在限定总时间内确定唯一毒桶至少需要几只小猪。

#### 输入与输出

三行依次输入桶数、饮用后死亡所需分钟数和总实验时间。输出最少需要的小猪数。

#### 数据范围与约定

桶数为 1 至 1000，每轮耗时和总时间均为 1 至 100 分钟，总时间不少于一轮。只能利用完整轮次。只有一桶时无需安排小猪。

#### 示例 1

输入

~~~text
1000
15
60
~~~

输出

~~~text
5
~~~

一小时内可以完成四轮，每只小猪有五种观测结果。四只最多区分六百二十五桶，五只可以区分三千一百二十五桶，足以覆盖一千桶。

### 1107 交换字符使得字符串相同

**第 1107 名 · 1 次**　·　[力扣 1247](https://leetcode.cn/problems/minimum-swaps-to-make-strings-equal/)　·　[返回索引](#题目索引)

给定只含 x、y 的两个等长字符串。每次可任选第一串和第二串各一个位置交换字符，两个位置的下标可相同。求使两串相同的最少交换次数，不能达成时返回负一。

#### 输入与输出

两行分别输入两个等长的小写字符串。输出最少交换次数或 -1。

#### 数据范围与约定

每串由 1 至 40 个字符组成，只包含 x 和 y。已相同返回零，两个串的某种字符总频次为奇数时无解。

#### 示例 1

输入

~~~text
xy
yx
~~~

输出

~~~text
2
~~~

上面先是 x 后是 y，下面刚好相反。先交换同一列把方向调整为一致，再交叉交换一次，两串就相同了。

### 1108 最佳的碰头地点

**第 1108 名 · 1 次**　·　[力扣 296](https://leetcode.cn/problems/best-meeting-point/)　·　[返回索引](#题目索引)

矩形网格中的一表示有一位居民，零表示空地。在任意格子选一个碰头地点，所有居民都从各自位置沿横竖方向到该点，每步距离为一。请返回所有居民所走距离之和的最小值。

#### 输入与输出

一行输入零一矩阵，行内数字用空格分隔，行间用分号分隔。输出最小总距离。

#### 数据范围与约定

演示 1 至 8 行、1 至 8 列，至少有一位居民。允许在已有居民的格子碰头。最优地点可能不唯一，只需输出总距离。

#### 示例 1

输入

~~~text
1 0 0 0 1;0 0 0 0 0;0 0 1 0 0
~~~

输出

~~~text
6
~~~

第一行两端各有一人，第三行中央还有一人。在第一行中央集合，三人各走两步，总距离为六。

### 1109 最长数对链

**第 1109 名 · 1 次**　·　[力扣 646](https://leetcode.cn/problems/maximum-length-of-pair-chain/)　·　[返回索引](#题目索引)

给定一组数对，每个数对的第一个数都小于第二个数。可以任选若干数对并重新排列组成一条链，要求前一个数对的第二个数严格小于后一个数对的第一个数。求最长链包含的数对个数。

#### 输入与输出

输入一行数对，各对之间以分号分隔，每对两个数用空格分隔。输出能组成的最长严格数对链长度。

#### 数据范围与约定

输入 1 至 40 个数对，每项为 −1000 到 1000 的整数。每个数对最多使用一次，不必保持输入次序，两个端点相等时不能相接。

#### 示例 1

输入

~~~text
1 2;2 3;3 4
~~~

输出

~~~text
2
~~~

可选一和二构成的数对，接上三和四构成的数对。二和三构成的数对与其他两对都在端点处相等，不能同时接入，所以长度为二。

### 1110 相似度为 K 的字符串

**第 1110 名 · 1 次**　·　[力扣 854](https://leetcode.cn/problems/k-similar-strings/)　·　[返回索引](#题目索引)

两个等长字符串由相同的字母多重集合组成。一次操作可以任选两个不同位置，互换这两个位置上的字符。求把第一个字符串变为第二个字符串最少需要多少次互换。

#### 输入与输出

两行分别输入原串和目标串，输出最少交换次数。

#### 数据范围与约定

演示长度为 1 至 8，字符仅为 a 至 f，两个串各字母出现次数必须相同。允许重复字母。若两串已经相同则返回零，最优交换方案不唯一时只返回次数。

#### 示例 1

输入

~~~text
abc
cab
~~~

输出

~~~text
2
~~~

把 abc 的首尾互换得到 cba，再交换后两位就得到 cab。起初三处都不相同，一次交换最多修复两处，因此两次已经最少。

### 1111 破坏回文串

**第 1111 名 · 1 次**　·　[力扣 1328](https://leetcode.cn/problems/break-a-palindrome/)　·　[返回索引](#题目索引)

给定一个只含小写英文字母的回文字符串。必须恰好把一个位置换成另一个小写英文字母，使结果不再是回文且字典序尽量小。若不存在这样的字符串则返回空串。

#### 输入与输出

输入一个非空小写回文串，输出改动一个字符后字典序最小的非回文串。无解时输出空串。

#### 数据范围与约定

输入 1 至 48 个小写字母，原字符串从左向右和从右向左读完全一致。不能增加或删除字符，替换后必须与原串不同。

#### 示例 1

输入

~~~text
abccba
~~~

输出

~~~text
aaccba
~~~

在 abccba 的第二个位置把 b 改成 a，得到 aaccba。首字母已经是 a，第二个位置是最早能降低的字符，且它与倒数第二个字符不再相同。

### 1112 递增顺序查找树

**第 1112 名 · 1 次**　·　[力扣 897](https://leetcode.cn/problems/increasing-order-search-tree/)　·　[返回索引](#题目索引)

给定一棵二叉搜索树，请按中序遍历顺序重新排列节点。新根是最小节点，每个节点均没有左孩子，右孩子是中序后继。返回重排后的树根。

#### 输入与输出

一行输入紧凑层序，空位写 null。输出重排后的紧凑层序，中间的空左孩子显示为 null。

#### 数据范围与约定

课堂层序至多 63 个位置，中序严格递增，需复用所有原节点。允许 32 位有符号整数和空树 []。

#### 示例 1

输入

~~~text
4 2 5 1 3
~~~

输出

~~~text
[1, null, 2, null, 3, null, 4, null, 5]
~~~

中序读取先经过一、二、三，再经过根四和右侧五。改接后这一顺序成为从一开始的右链。

### 1113 翻转矩阵后的得分

**第 1113 名 · 1 次**　·　[力扣 861](https://leetcode.cn/problems/score-after-flipping-matrix/)　·　[返回索引](#题目索引)

给出一个零一矩阵。每步可以选择任意一整行或一整列，将其中的零和一互换，操作次数不限。把每一行从左到右当作高位到低位的二进制整数，求各行整数之和可以达到的最大值。

#### 输入与输出

输入零一矩阵，各行之间用分号分隔，同一行数字以空格分隔，输出能得到的最大二进制行值总和。

#### 数据范围与约定

输入 1 至 8 行、1 至 16 列的矩阵，每个元素只能为零或一。允许不做任何翻转，也可以同时使用行翻转和列翻转。

#### 示例 1

输入

~~~text
0 0 1 1;1 0 1 0;1 1 0 0
~~~

输出

~~~text
39
~~~

翻转第一行后，再翻转第三列和第四列，三行分别表示十五、九和十五，合计三十九。此时各行最高位为一，各列也都选择了最多的一。

### 1114 连续字符

**第 1114 名 · 1 次**　·　[力扣 1446](https://leetcode.cn/problems/consecutive-characters/)　·　[返回索引](#题目索引)

字符串的能量定义为只含同一种字符的非空连续子串的最大长度。给定小写字母串，返回它的能量。

#### 输入与输出

一行输入小写字母串，输出最长连续相同字符的长度。

#### 数据范围与约定

课堂限定 1 至 50 个小写英文字母。单字符能量为一，相同字母分布在不连续区间时不能合并计算。

#### 示例 1

输入

~~~text
leet
~~~

输出

~~~text
2
~~~

leet 中相邻的两个 e 构成长度二的最长段，其他字母均只连续出现一次。

### 1115 有效的山脉数组

**第 1115 名 · 1 次**　·　[力扣 941](https://leetcode.cn/problems/valid-mountain-array/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 有效的山脉数组](https://programmercarl.com/algo/other/0941-valid-mountain-array.html)

一个有效山脉数组需要至少三个元素，且存在一个严格位于内部的峰顶下标。从开头到峰顶逐项严格递增，从峰顶到末尾逐项严格递减。判断给定数组是否符合条件。

#### 输入与输出

首行输入空格分隔的非负整数数组，是有效山脉数组则输出 true，否则输出 false。

#### 数据范围与约定

输入 1 至 100 个介于 0 到 10000 的整数。上坡和下坡都不能为空，任意相邻元素相等的平地不允许出现在坡上或峰顶。

#### 示例 1

输入

~~~text
0 3 2 1
~~~

输出

~~~text
true
~~~

零到三严格上升，随后三、二、一严格下降。峰顶位于第二个位置，既不在开头也不在末尾，所以符合条件。

### 1116 比较含退格的字符串

**第 1116 名 · 1 次**　·　[力扣 844](https://leetcode.cn/problems/backspace-string-compare/)　·　[返回索引](#题目索引)

[代码随想录 · 题解 · 比较含退格的字符串](https://programmercarl.com/algo/other/0844-backspace-string-compare.html)

两个字符串分别表示在空白编辑器中输入的小写字母及退格键 #。每次退格删除当前末尾一个字母，若已为空则无效果。判断两次输入最终得到的文字是否相同。

#### 输入与输出

两行分别输入两个按键串。输出 true 或 false。

#### 数据范围与约定

每串由 1 至 40 个小写字母或 # 构成，两串允许不同长度。开头或连续退格都不能删除未来输入的字符。

#### 示例 1

输入

~~~text
ab#c
ad#c
~~~

输出

~~~text
true
~~~

第一串删除 b 后得到 ac，第二串删除 d 后也得到 ac，所以两次编辑结果相同。

### 1117 数组的最小偏移量

**第 1117 名 · 1 次**　·　[力扣 1675](https://leetcode.cn/problems/minimize-deviation-in-array/)　·　[返回索引](#题目索引)

正整数数组中可以任选元素反复操作，偶数可除以二，奇数可乘以二。数组偏移量定义为最大值减最小值。求经过任意次操作可得到的最小偏移量。

#### 输入与输出

一行输入正整数数组，输出允许操作后的最小最大值与最小值之差。

#### 数据范围与约定

输入 2 至 48 个正整数，范围为 1 至 1000000000。操作次数不限，可以不操作，每次只根据所选元素当前的奇偶性决定操作。

#### 示例 1

输入

~~~text
1 2 3 4
~~~

输出

~~~text
1
~~~

将一变成二，把四变为二，可得到二、二、三、二。三所能取得的值与一的可达值没有交集，故最小偏移量是一。

### 1118 可以被一步捕获的棋子数

**第 1118 名 · 1 次**　·　[力扣 999](https://leetcode.cn/problems/available-captures-for-rook/)　·　[返回索引](#题目索引)

八行八列的棋盘上有一辆白车，另有白象、黑兵和空格。车可沿行或列向四个方向移动，不能穿过任何棋子，也不能吃掉己方棋子。统计白车在下一步可直接吃到的不同黑兵的数量。

#### 输入与输出

一行输入八个长度为八的棋盘行串，用空格分隔。输出白车一步可吃的黑兵数。

#### 数据范围与约定

棋盘恰有一个 R 表示白车，B 表示白象，小写 p 表示黑兵，英文句点表示空格。每个方向最多贡献一个目标。没有可吃的兵时输出零。

#### 示例 1

输入

~~~text
...p.... ........ ........ ...R...p ........ ...B.... ...p.... ........
~~~

输出

~~~text
2
~~~

车的上方和右侧各有一名兵，下方的兵被白象挡住，左边没有目标。因此车有两种一步吃兵选择。

### 1119 按递增顺序显示卡牌

**第 1119 名 · 1 次**　·　[力扣 950](https://leetcode.cn/problems/reveal-cards-in-increasing-order/)　·　[返回索引](#题目索引)

给定一副数值各异的牌，请安排从顶到底的初始顺序。每轮翻开并移去顶牌，如果还有牌，再把下一张顶牌移到牌底。要求翻开序列严格递增。

#### 输入与输出

一行输入全部牌值。输出初始牌堆从顶到底的排列。

#### 数据范围与约定

课堂允许 1 至 40 张不同的牌，牌值在 1 至一百万之间。翻完最后一张无需再移牌。

#### 示例 1

输入

~~~text
17 13 11 2 3 5 7
~~~

输出

~~~text
[2, 13, 3, 11, 5, 17, 7]
~~~

第一张翻出二，把十三移到底，接着翻出三。继续执行后依次看到五、七、十一、十三、十七。

### 1120 至少有5名直接下属的经理

**第 1120 名 · 1 次**　·　[力扣 570](https://leetcode.cn/problems/managers-with-at-least-5-direct-reports/)　·　[返回索引](#题目索引)

员工表中每行包含唯一编号、姓名、部门和直接上级编号。请找出至少有五名直接下属的经理，按经理编号从小到大返回姓名。间接下属不计入，部门不影响汇报关系。

#### 输入与输出

四行分别输入员工编号、姓名、部门和上级编号数组，空表四行均写 []。输出按经理编号升序的姓名列表。

#### 数据范围与约定

演示 0 至 32 名员工，编号为互异正三十二位整数，姓名和部门分别为 1 至 20 个英文字母。上级编号为零代表无上级，否则必须指向另一名员工。不同经理同名时各保留一项。

#### 示例 1

输入

~~~text
1 2 3 4 5 6
Ann B C D E F
Dev Dev Dev Dev UX QA
0 1 1 1 1 1
~~~

输出

~~~text
[Ann]
~~~

编号一的员工有五名直接下属，其中有人属于不同部门，但上级编号相同，因此应当返回经理 Ann 的姓名。

### 1121 设计推特

**第 1121 名 · 1 次**　·　[力扣 355](https://leetcode.cn/problems/design-twitter/)　·　[返回索引](#题目索引)

实现 Twitter，支持发推、关注、取消关注和获取动态。获取动态时，返回自己及当前关注用户的最近十条推文编号，按发布时间从新到旧排列。关注后之前发布的推文也可见。

#### 输入与输出

一行输入分号分隔的三列操作。1 u t 发推，2 u 0 查询，3 u v 关注，4 u v 取消。输出各次查询的编号列表。

#### 数据范围与约定

课堂最多 40 次操作，用户编号 1 至 500，推文编号 1 至 10000 且唯一。禁止自己关注或取关自己。重复关注、取消不存在的关系都无额外影响。

#### 示例 1

输入

~~~text
1 1 5;2 1 0;3 1 2;1 2 6;2 1 0;4 1 2;2 1 0
~~~

输出

~~~text
[[5], [6, 5], [5]]
~~~

一号发布五号推文后先看到自己。关注二号后又看到更新的六号推文，取关二号后只剩自己的五号。

### 1122 商品折扣后的最终价格

**第 1122 名 · 1 次**　·　[力扣 1475](https://leetcode.cn/problems/final-prices-with-a-special-discount-in-a-shop/)　·　[返回索引](#题目索引)

给定商品原价数组 prices。每件商品享受右侧第一件价格小于等于自身原价的商品所对应的折扣，若不存在就按原价结算。按原顺序返回各件商品的实付价格。

#### 输入与输出

一行输入各商品原价。输出同长度的实付价格数组。

#### 数据范围与约定

课堂限制 1 至 40 项，价格为 1 至 1000 的整数。相等价格也能触发折扣，最后一件始终按原价。

#### 示例 1

输入

~~~text
8 4 6 2 3
~~~

输出

~~~text
[4, 2, 4, 2, 3]
~~~

八元遇到右边第一件四元商品后实付四元。四元和六元都等到两元才打折，最后两件没有合适的折扣。

### 1123 翻转对

**第 1123 名 · 1 次**　·　[力扣 493](https://leetcode.cn/problems/reverse-pairs/)　·　[返回索引](#题目索引)

给定一个整数数组，统计所有满足 i 小于 j 且 nums[i] 严格大于两倍 nums[j] 的下标对数量。数组中可以包含相等的数以及负数，按各自的位置分别统计。

#### 输入与输出

输入一行整数数组，输出左侧数严格大于右侧数两倍的有序下标对个数。

#### 数据范围与约定

首行输入 1 至 100 个有符号三十二位整数。比较时把第二个数乘以二后按真实数学值判断，不允许发生三十二位整数回绕。

#### 示例 1

输入

~~~text
1 3 2 3 1
~~~

输出

~~~text
2
~~~

一、三、二、三、一中，两个三都与最后一个一构成翻转对。二等于最后一个一的两倍，因要求严格大于，不能计入。

### 1124 速算机器人

**第 1124 名 · 1 次**　·　[力扣 LCP 17](https://leetcode.cn/problems/nGK0Fy/)　·　[返回索引](#题目索引)

速算机器人初始 x 为一，y 为零。指令 A 只将 x 更新为 2x+y，指令 B 只将 y 更新为 2y+x。按给定顺序执行所有指令，返回最终的 x+y。

#### 输入与输出

一行输入由 A、B 组成的指令串，输出最后两数之和。

#### 数据范围与约定

允许 0 至 10 条指令。空串用 "" 表示，未执行操作时两数之和仍为一。

#### 示例 1

输入

~~~text
AB
~~~

输出

~~~text
4
~~~

执行 A 后两数变为二和零，接着执行 B 后变为二和二，最后的和为四。

### 1125 三等分

**第 1125 名 · 1 次**　·　[力扣 927](https://leetcode.cn/problems/three-equal-parts/)　·　[返回索引](#题目索引)

将一个二进制数组切成连续且非空的三段，每段按高位在前的二进制数解释，允许前导零。若三段的数值相同，返回第一段的末下标 i 和第三段的首下标 j，否则返回两个负一。

#### 输入与输出

输入一行零一数组。输出第一段末下标和第三段首下标组成的列表，允许任意有效切法，无解输出 [-1, -1]。

#### 数据范围与约定

数组长度为 3 至 80，每项是 0 或 1。下标从零开始，中间段从 i 加一到 j 减一，两端均包含。多解时任取一组合法切点，全零示例取零和二。

#### 示例 1

输入

~~~text
1 0 1 0 1
~~~

输出

~~~text
[0, 3]
~~~

在一、零、一、零、一中取 i 等于零、j 等于三，三段依次为一、零一、零一。忽略前导零后都表示一。

### 1126 最长快乐字符串

**第 1126 名 · 1 次**　·　[力扣 1405](https://leetcode.cn/problems/longest-happy-string/)　·　[返回索引](#题目索引)

分别给出小写字母 a、b、c 的可用数量。构造一个只含这三种字母的最长字符串，要求每种字母的使用量不超过给定上限，且不能有三个连续相同的字符。数量不要求用完。

#### 输入与输出

三行依次输入 a、b、c 的数量上限，输出任意最长的、不含三个连续相同字符的字符串。

#### 数据范围与约定

分三行输入 a、b、c 各自的上限，分别为 0 至 12，至少一种字母的上限为正。最长结果可能不唯一，任取一个均可。本课并列时优先剩余数量较多者，再按字母顺序。

#### 示例 1

输入

~~~text
7
1
0
~~~

输出

~~~text
aabaa
~~~

有七个 a 和一个 b，单个 b 至多分隔出两段 a，每段最多两个。使用四个 a 和一个 b 得到 aabaa，共五个字符，已经达到上限。

### 1127 跳跃游戏 III

**第 1127 名 · 1 次**　·　[力扣 1306](https://leetcode.cn/problems/jump-game-iii/)　·　[返回索引](#题目索引)

给定非负整数数组和一个起始下标。站在下标 i 时，可以向左或向右恰好跳动当前位置数值那么多格，不能跳出数组。请判断是否可以到达任意一个值为零的位置。

#### 输入与输出

第一行输入整数数组，第二行输入起始下标。输出能否到达零值位置的布尔值。

#### 数据范围与约定

数组长度 n 为 1 至 40，每个值在零至 n 减一之间。起点是合法的零基下标。可以不跳就成功，也可能反复进入同一个环且永远到不了零。

#### 示例 1

输入

~~~text
4 2 3 0 3 1 2
5
~~~

输出

~~~text
true
~~~

从五号位置先向左跳到四号，再跳到一号，一号的数值为二，向右跳两格就能到达数值为零的三号位置。

### 1128 有效的完全平方数

**第 1128 名 · 1 次**　·　[力扣 367](https://leetcode.cn/problems/valid-perfect-square/)　·　[返回索引](#题目索引)

给定一个正整数，判断它是否恰好是某个整数的平方。请避免调用现成的平方根函数，直接通过整数运算确定是否存在一个没有余数的整数平方根。

#### 输入与输出

一行输入正整数，输出是否为完全平方数的布尔值。

#### 数据范围与约定

输入为 1 至 2147483647 的整数。一是完全平方数。临近平方数但不相等时返回假。不能依赖浮点数的近似相等。

#### 示例 1

输入

~~~text
16
~~~

输出

~~~text
true
~~~

四乘以四恰好得到十六，因此返回真。只有精确相等才算命中，不能把向下取整得到的平方根直接当作证据。

### 1129 堆盘子

**第 1129 名 · 1 次**　·　[力扣 面试题 03.03](https://leetcode.cn/problems/stack-of-plates-lcci/)　·　[返回索引](#题目索引)

实现 StackOfPlates。每堆容量为 cap，push 只向最后一堆添加，已满则新建。pop 从末堆弹出，popAt 从指定下标的堆弹出。空堆立即移除，其他堆不补位，失败返回负一。

#### 输入与输出

首行输入容量。次行输入分号分隔的两列操作，1 x 压入，2 0 弹出末堆顶部，3 i 弹出第 i 堆顶部。输出所有弹出结果。

#### 数据范围与约定

容量 0 至 20，最多 40 项。容量零时压入无效。盘子为 32 位整数，下标从零开始且至多一百万，超出当前堆数返回负一。

#### 示例 1

输入

~~~text
2
1 1;1 2;1 3;3 0;2 0;2 0;2 0
~~~

输出

~~~text
[2, 3, 1, -1]
~~~

压入一、二、三后形成两堆。先从第零堆弹出二，再从末堆弹出三和一，最后一次已无盘可取。

### 1130 覆盖

**第 1130 名 · 1 次**　·　[力扣 LCP 04](https://leetcode.cn/problems/broken-board-dominoes/)　·　[返回索引](#题目索引)

一个矩形棋盘上有若干破损格子。每张骨牌可以横放或竖放，恰好覆盖相邻的两格。骨牌不能重叠、越界或覆盖破损格子。求最多能放多少张骨牌。

#### 输入与输出

前三行分别输入行数、列数、破损坐标矩阵，坐标之间用分号分隔，没有破损格写 []。输出最大骨牌数。

#### 数据范围与约定

棋盘行数和列数均为 1 至 6，破损格用互异的零基行列坐标表示。可以没有破损格，也可以全部破损。最优摆法可能不唯一，输出最大数量即可。

#### 示例 1

输入

~~~text
2
3
0 0;1 0
~~~

输出

~~~text
2
~~~

两行三列棋盘的左上角和左下角破损。其余四格恰好组成两行两列区域，可以竖放两张骨牌，无法再多放。

### 1131 水资源分配优化

**第 1131 名 · 1 次**　·　[力扣 1168](https://leetcode.cn/problems/optimize-water-distribution-in-a-village/)　·　[返回索引](#题目索引)

村庄有 n 户人家，编号从一到 n。可以在各家打井，也可以铺设给定费用的双向管道，让尚未打井的人家从已通水的其他人家获得水。求让所有人家都通水需要的最小总费用。

#### 输入与输出

第一行输入户数 n，第二行是 n 个打井费用，第三行是管道矩阵，每条写两端编号与费用，以分号分隔，无管道写 []。输出最小费用。

#### 数据范围与约定

演示 1 至 12 户，至多 32 条管道，两端为不同的有效编号，费用均为零至十万的整数。同一对房屋可有多条报价，管道图可以不连通。最优方案不唯一时只输出最小总费用。

#### 示例 1

输入

~~~text
3
1 2 2
1 2 1;2 3 1
~~~

输出

~~~text
3
~~~

第一户花一打井，再用两条各花一的管道把水送到第二户和第三户，总费用为三。直接逐户打井则需要五。

### 1132 电影评分

**第 1132 名 · 1 次**　·　[力扣 1341](https://leetcode.cn/problems/movie-rating/)　·　[返回索引](#题目索引)

找出评分电影数最多的用户，再找出 2020 年二月平均分最高的电影。两个问题各自遇到平局时取字典序最小的名称。用户统计不限月份，电影只统计指定月份。

#### 输入与输出

前两行依次输入电影标题数组和用户姓名数组，编号各从一开始。第三行用分号分隔记录，每条依次为电影号、用户号、评分和八位日期 yyyymmdd。先输出用户，再输出电影。

#### 数据范围与约定

电影与用户各 1 至 24 项，每行名称唯一且为 1 至 32 个英文字母，按大小写区分。至多 40 条评分，每对用户与电影至多一条，评分 1 至 5，日期有效且二月有记录。

#### 示例 1

输入

~~~text
Avengers Frozen Joker
Daniel Monica James
1 1 3 20200201;2 1 4 20200202;3 1 5 20200101;2 2 5 20200229;3 3 2 20200210
~~~

输出

~~~text
[Daniel, Frozen]
~~~

Daniel 共评价三部电影，其他用户各评价一部。二月 Frozen 的均分为四点五，超过 Avengers 的三分与 Joker 的两分。

### 1133 自由之路

**第 1133 名 · 1 次**　·　[力扣 514](https://leetcode.cn/problems/freedom-trail/)　·　[返回索引](#题目索引)

圆环上顺时针排列着字符串 ring，初始时下标零处的字母对准指针。每步可以顺时针或逆时针转动一格，也可以按一次按钮输入指针处的字母。求依次输入完整 key 所需的最少操作数。

#### 输入与输出

首行输入圆环字符串，次行输入待拼出的字符串，输出所需旋转与按键操作的最小总次数。

#### 数据范围与约定

首行输入长度 1 至 20 的小写圆环字符串，次行输入长度 1 至 20 的小写目标串。目标中的每种字母都在圆环上，字母允许反复输入。

#### 示例 1

输入

~~~text
godding
gd
~~~

输出

~~~text
4
~~~

初始就对着 g，按一次输入它。再转两格到下标二的 d，按一次输入 d。共两次旋转和两次按键，最少四步。

### 1134 两个稀疏向量的点积

**第 1134 名 · 1 次**　·　[力扣 1570](https://leetcode.cn/problems/dot-product-of-two-sparse-vectors/)　·　[返回索引](#题目索引)

设计 SparseVector，构造时接收普通数组并压缩存储。dotProduct 计算与另一个等长稀疏向量的点积，也就是每对相同下标元素乘积的总和。

#### 输入与输出

两行分别输入两个等长整数数组，输出它们的点积。

#### 数据范围与约定

课堂每行 1 至 60 个整数，绝对值至多 100。允许全零、负值及两个向量的非零位置完全错开。

#### 示例 1

输入

~~~text
1 0 0 2 3
3 0 0 4 0
~~~

输出

~~~text
11
~~~

仅下标零和三同时非零，贡献分别为一乘三和二乘四，总和为十一。

### 1135 最大网络秩

**第 1135 名 · 1 次**　·　[力扣 1615](https://leetcode.cn/problems/maximal-network-rank/)　·　[返回索引](#题目索引)

给出编号从零开始的 n 座城市和若干双向道路。两座不同城市的网络秩，是至少一端连接这两座城市之一的不同道路总数。直接连接它们的路只算一次。求所有城市对中的最大网络秩。

#### 输入与输出

第一行输入城市数，第二行输入道路端点矩阵，边之间用分号分隔，无道路写 []。输出最大网络秩。

#### 数据范围与约定

演示 2 至 16 座城市，至多 40 条无向边，不允许自环和重复道路。可以没有道路。若多个城市对并列，只返回最大的道路数。

#### 示例 1

输入

~~~text
4
0 1;0 3;1 2;1 3
~~~

输出

~~~text
4
~~~

零号城市连到一号和三号，一号还连到二号、三号。选零号与一号可以覆盖四条不同的道路，两者之间的那条只算一次。

### 1136 子数组最大平均数 I

**第 1136 名 · 1 次**　·　[力扣 643](https://leetcode.cn/problems/maximum-average-subarray-i/)　·　[返回索引](#题目索引)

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

### 1137 各位相加

**第 1137 名 · 1 次**　·　[力扣 258](https://leetcode.cn/problems/add-digits/)　·　[返回索引](#题目索引)

给出一个非负整数，把它替换为所有十进制数位的和，重复这一步直到得到只有一位的非负整数。返回最后得到的数字。

#### 输入与输出

输入一个非负整数，输出反复按十进制数位相加后得到的一位数字。

#### 数据范围与约定

输入 0 至 2147483647 之间的一个整数。原数已经是一位时无需进行操作，零的结果也是零。

#### 示例 1

输入

~~~text
38
~~~

输出

~~~text
2
~~~

三十八的两位相加等于十一，再将十一的两个一相加得二，结果已经只有一位，所以最终返回二。

### 1138 范围求和 II

**第 1138 名 · 1 次**　·　[力扣 598](https://leetcode.cn/problems/range-addition-ii/)　·　[返回索引](#题目索引)

一个 m 行 n 列的全零矩阵将依次执行若干次操作。每次给出 a 和 b，把前 a 行与前 b 列交叉部分的所有元素都加一。完成后求整个矩阵中等于最大值的格子数量。

#### 输入与输出

三行依次输入 m、n 和操作矩阵，每次操作用两个整数表示，多次之间用分号隔开，无操作写 []。输出最大值出现次数。

#### 数据范围与约定

行列数均在 1 至 40000 之间。演示最多 20 次操作，a 和 b 为正且不超过相应尺寸。重复操作分别生效，没有操作时所有格子都等于最大值零。

#### 示例 1

输入

~~~text
3
3
2 2;3 3
~~~

输出

~~~text
4
~~~

第一条操作覆盖左上角两行两列，第二条覆盖整个三行三列矩阵。两次都加一的恰好是左上角四格，因此返回四。

### 1139 情侣牵手

**第 1139 名 · 1 次**　·　[力扣 765](https://leetcode.cn/problems/couples-holding-hands/)　·　[返回索引](#题目索引)

偶数个人坐成一排，编号从零开始，每两个连续座位组成一组。零和一、二和三等编号分别是一对情侣。一次可以交换任意两个人的位置。求使每对情侣坐在同一组中的最少交换次数。

#### 输入与输出

一行输入各座位上的人员编号，输出最少交换次数。

#### 数据范围与约定

人数为 2 至 40 的偶数，座位数组是从零到人数减一的一个排列。每组从偶数下标开始，组内先后不限。若存在多种最优交换方式，只返回次数。

#### 示例 1

输入

~~~text
0 2 1 3
~~~

输出

~~~text
1
~~~

第一组中零号的伴侣是一号，但一号坐在第三个座位。交换一号和二号后两对情侣都已坐在一起，只需一次。

### 1140 自除数

**第 1140 名 · 1 次**　·　[力扣 728](https://leetcode.cn/problems/self-dividing-numbers/)　·　[返回索引](#题目索引)

一个正整数若不含数字零，且能被自身十进制表示中的每一个数位整除，就称为自除数。给出闭区间的左右端点，返回区间内所有自除数，按从小到大排列。

#### 输入与输出

首行输入闭区间左端点，次行输入右端点，输出区间内的全部自除数，按升序排列。

#### 数据范围与约定

分两行输入正整数 left 和 right，要求 1 至 10000 且 left 不大于 right。两端都要参与检查，没有符合要求的数时返回空列表。

#### 示例 1

输入

~~~text
1
22
~~~

输出

~~~text
[1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 15, 22]
~~~

一到九都能被自身整除。十与二十含零不合格，十一、十二、十五和二十二能被各自的每一位整除，合起来即为完整答案。

### 1141 每日新用户统计

**第 1141 名 · 1 次**　·　[力扣 1107](https://leetcode.cn/problems/new-users-daily-count/)　·　[返回索引](#题目索引)

每条访问记录包含用户编号、活动类型和活动日期。用户第一次登录当天计为新用户。请统计首次登录发生在 2019 年 4 月 1 日至 2019 年 6 月 30 日之间的每日新用户人数，包含两个端点，只列出有新用户的日期。

#### 输入与输出

三行分别输入用户编号数组、活动类型数组、yyyy-MM-dd 日期数组。活动编号 0 至 4 依次代表登录、退出、职位、群组、主页。空表三行均写 []。每项输出日期和人数，空格分隔。

#### 数据范围与约定

演示最多 36 条记录，可乱序和重复。用户编号为三十二位整数，公历年份为 0001 至 9999。同一人同日多次登录只计一次，非登录活动不影响首次日期。输出按日期升序。

#### 示例 1

输入

~~~text
1 1 2 3 4 4
0 0 0 0 0 0
2019-04-01 2019-04-01 2019-04-01 2019-06-30 2019-03-31 2019-05-01
~~~

输出

~~~text
[2019-04-01 2, 2019-06-30 1]
~~~

用户一在四月一日同日登录两次，用户二也在当天首次登录，因此共有两名新用户。用户三于六月三十日首次登录，用户四在三月就登录过，不能重复统计。

### 1142 生成数组

**第 1142 名 · 1 次**　·　[力扣 1420](https://leetcode.cn/problems/build-array-where-you-can-find-the-maximum-exactly-k-comparisons/)　·　[返回索引](#题目索引)

生成长度为 n 的整数数组，每项都在一到 m 之间。从左到右扫描，初始最大值为零，若当前项严格大于此前最大值就更新最大值并计一次。求恰好更新 k 次的不同数组个数，对 1000000007 取余。

#### 输入与输出

分三行输入数组长度 n、取值上界 m、目标刷新次数 k。输出满足条件的数组总数对 1000000007 取余的结果。

#### 数据范围与约定

分三行输入正整数 n、m 和非负整数 k，n、m 均为 1 至 20，k 为 0 至 n。数组非空，所以第一项一定会产生一次更新，相等不刷新。

#### 示例 1

输入

~~~text
2
3
1
~~~

输出

~~~text
6
~~~

长度为二且取值一至三时，若只更新一次，第二项不得大于第一项。首项分别为一、二、三时有一、二、三种选择，共六种。

### 1143 1比特与2比特字符

**第 1143 名 · 1 次**　·　[力扣 717](https://leetcode.cn/problems/1-bit-and-2-bit-characters/)　·　[返回索引](#题目索引)

有两种编码，一位字符编码为 0，两位字符编码为 10 或 11。给定一个以 0 结尾的二进制数组，判断最后一个字符是否一定是一位字符。

#### 输入与输出

一行输入用空格分隔的二进制位，输出 true 或 false。

#### 数据范围与约定

课堂允许 1 至 60 位，每项只能为零或一，末位必须为零。单个零本身就是一位字符。

#### 示例 1

输入

~~~text
1 0 0
~~~

输出

~~~text
true
~~~

首位为一，开头两位组成 10。最后的零只能单独编码，所以结果为 true。

### 1144 石子游戏 V

**第 1144 名 · 1 次**　·　[力扣 1563](https://leetcode.cn/problems/stone-game-v/)　·　[返回索引](#题目索引)

一排正整数石子，每次把当前连续区间切分成两段非空连续区间。丢弃总和较大的一段，将留下部分的总和加入分数，然后只对留下的部分继续切分。两段等和时可自行决定留下哪段。只剩一颗时结束，求能得到的最大累计分数。

#### 输入与输出

首行输入按顺序排列的正整数石子价值，输出每轮保留较小和一段时可获得的最大累计分数。

#### 数据范围与约定

输入 1 至 40 个正整数，每项为 1 至 1000000。切点必须在两颗石子之间，不能调整石子次序。留下部分后续获得的分数仍会累加。

#### 示例 1

输入

~~~text
6 2 3 4 5 5
~~~

输出

~~~text
18
~~~

先把六、二、三与四、五、五分开，留下较小的十一。再把六与二、三分开，留下五。最后二和三留下二，总计十一加五加二等于十八。

### 1145 设计内存文件系统

**第 1145 名 · 1 次**　·　[力扣 588](https://leetcode.cn/problems/design-in-memory-file-system/)　·　[返回索引](#题目索引)

设计一个纯内存文件系统。mkdir 递归创建各级目录，addContentToFile 创建文件或在末尾追加内容，readContentFromFile 读取全文。ls 对文件返回文件名，对目录按字典序列出直属名称。

#### 输入与输出

一行输入以空格分隔的 mkdir:/a、add:/a/f:hi、read:/a/f 或 ls:/。每次 ls 输出名称列表，每次 read 输出只含全文的一项列表，按查询顺序收集。

#### 数据范围与约定

至多 24 项，绝对路径至多 48 字符，每段仅小写字母，每次追加 1 至 24 个小写字母。根为 /。写入时父目录已存在，查询目标必须存在，文件与目录不可重名。

#### 示例 1

输入

~~~text
ls:/ mkdir:/a/b add:/a/b/f:he add:/a/b/f:llo ls:/ read:/a/b/f ls:/a/b/f
~~~

输出

~~~text
[[], [a], [hello], [f]]
~~~

开始根目录为空。创建 a 与它的子目录 b 后，根只列出 a。两次写入 f 形成 hello，单独列出文件时只返回 f。

### 1146 轰炸敌人

**第 1146 名 · 1 次**　·　[力扣 361](https://leetcode.cn/problems/bomb-enemy/)　·　[返回索引](#题目索引)

一个矩形网格中，W 表示墙，E 表示敌人，数字零表示空地。只能在一格空地放置一枚炸弹。它会消灭所在行和列中四个方向上直到遇到墙之前的所有敌人。求最多能消灭多少敌人。

#### 输入与输出

一行输入由 W、E、0 构成的各行字符串，行之间用空格分隔。输出最大击中人数。

#### 数据范围与约定

演示 1 至 8 行、1 至 8 列。敌人不会阻挡冲击，墙会阻断所在方向。没有空地或没有能击中的敌人时返回零。多个位置同样最优时只输出数量。

#### 示例 1

输入

~~~text
0E00 E0WE 0E00
~~~

输出

~~~text
3
~~~

将炸弹放在第二行第二列，向上和向下各能击中一名敌人，左侧再击中一名。右侧被墙挡住，因此最多为三。

### 1147 二叉树中最长的连续序列

**第 1147 名 · 1 次**　·　[力扣 549](https://leetcode.cn/problems/binary-tree-longest-consecutive-sequence-ii/)　·　[返回索引](#题目索引)

给定二叉树，求最长连续路径的节点数。沿路径相邻节点值必须始终递增一或始终递减一，允许路径由孩子经过父节点再进入另一侧子树。

#### 输入与输出

一行输入紧凑层序，缺位用 null。输出路径上的节点数。

#### 数据范围与约定

课堂层序至多 63 个位置，值在负三万至三万之间。空树 [] 返回零，单节点路径长度为一。

#### 示例 1

输入

~~~text
2 1 3
~~~

输出

~~~text
3
~~~

连接一、二、三时，先从左孩子走到父亲，再走到右孩子，连续增加一，总长为三个节点。

### 1148 在系统中查找重复文件

**第 1148 名 · 1 次**　·　[力扣 609](https://leetcode.cn/problems/find-duplicate-file-in-system/)　·　[返回索引](#题目索引)

给定若干目录描述，每个文件由文件名和括号内的内容表示。将内容完全相同的文件归为一组，返回所有至少有两个文件的组，组内列出文件完整路径。所有信息都来自输入。

#### 输入与输出

一行输入以分号分隔的目录描述，格式为 root/a 1.txt(abc) 2.txt(x)。组内按路径出现次序输出，组间按内容第一次出现的次序排列。

#### 数据范围与约定

最多 500 个字符、16 条目录描述、32 个唯一文件路径。每段目录、文件主名、扩展名和正文由非空英文字母或数字组成。目录和文件间用单空格。

#### 示例 1

输入

~~~text
root/a 1.txt(ab) 2.txt(cd);root/b 3.txt(ab) 4.txt(cd) 5.txt(x)
~~~

输出

~~~text
[[root/a/1.txt, root/b/3.txt], [root/a/2.txt, root/b/4.txt]]
~~~

两个目录下内容为 ab 的两条路径成组，内容为 cd 的另外两条路径成组，最后的独有内容不输出。

### 1149 直方图的水量

**第 1149 名 · 1 次**　·　[力扣 面试题 17.21](https://leetcode.cn/problems/volume-of-histogram-lcci/)　·　[返回索引](#题目索引)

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

### 1150 员工薪水中位数

**第 1150 名 · 1 次**　·　[力扣 569](https://leetcode.cn/problems/median-employee-salary/)　·　[返回索引](#题目索引)

给出每位员工的唯一编号、公司名和整数工资。每家公司先按工资从低到高排列，同薪时按编号升序。若人数为奇数，返回正中员工，偶数则返回中间两名员工的记录。公司间按名称升序输出。

#### 输入与输出

三行依次输入员工编号数组、公司名数组和工资数组，空表各行写 []。按公司名、工资和编号排序后，输出各入选行的编号、公司名与工资。

#### 数据范围与约定

演示最多 32 名员工。编号互异，编号和工资都是有符号三十二位整数。公司名为 1 至 16 个英文字母，区分大小写并按 ASCII 顺序比较。中间两人即使同薪也都要返回，不计算平均数。

#### 示例 1

输入

~~~text
1 2 5 6 7
A A A A B
10 25 25 50 10
~~~

输出

~~~text
[2 A 25, 5 A 25, 7 B 10]
~~~

A 公司员工按工资、编号排序，中间两行是编号二和五的员工，两人工资均为二十五。B 公司只有一名员工，直接输出编号七的记录。

### 1151 区域和检索 - 数组可修改

**第 1151 名 · 1 次**　·　[力扣 307](https://leetcode.cn/problems/range-sum-query-mutable/)　·　[返回索引](#题目索引)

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

### 1152 独特的电子邮件地址

**第 1152 名 · 1 次**　·　[力扣 929](https://leetcode.cn/problems/unique-email-addresses/)　·　[返回索引](#题目索引)

给定一批电子邮件地址。本地名中的句点被忽略，首个加号及其后的本地名内容也被忽略。域名不应用这些规则。求最终收到邮件的不同地址数。

#### 输入与输出

一行输入用空格分隔的地址列表，输出不同收件地址数量。

#### 数据范围与约定

课堂允许 1 至 40 个长度至多 100 的地址。本地名以小写字母开始，只含小写字母、句点和加号。域名由小写字母段组成并以 .com 结尾。

#### 示例 1

输入

~~~text
a.b+one@x.com ab+two@x.com ab@y.com
~~~

输出

~~~text
2
~~~

前两项去掉本地名的点和加号后缀后都投递到 ab@x.com，第三项的域名不同，所以有两个实际地址。

### 1153 矩阵区域和

**第 1153 名 · 1 次**　·　[力扣 1314](https://leetcode.cn/problems/matrix-block-sum/)　·　[返回索引](#题目索引)

给定整数矩阵和半径 k，求同样大小的结果矩阵。每个位置的结果等于原矩阵中与该位置行号之差、列号之差的绝对值都不超过 k 的所有元素之和。超出矩阵边界的部分忽略。

#### 输入与输出

首行输入整数矩阵，行之间以分号分隔，行内元素用空格分隔。次行输入半径 k，输出各格邻域和组成的矩阵。

#### 数据范围与约定

首行输入矩阵，行数、列数分别在 1 至 16 之间，每项为 1 至 100 的整数。第二行输入 1 至 100 的整数 k，中心格本身也要计入。

#### 示例 1

输入

~~~text
1 2 3;4 5 6;7 8 9
1
~~~

输出

~~~text
[[12, 21, 16], [27, 45, 33], [24, 39, 28]]
~~~

半径为一时左上角只能覆盖一、二、四、五，和为十二。中心格覆盖完整三乘三区域，九个数总和为四十五，其他位置也按相同方式截取边界。

### 1154 完全二叉树插入器

**第 1154 名 · 1 次**　·　[力扣 919](https://leetcode.cn/problems/complete-binary-tree-inserter/)　·　[返回索引](#题目索引)

设计完全二叉树插入器 CBTInserter。以一棵非空完全二叉树初始化，每次 insert 插入给定值并保持完全性，返回新节点父亲的值。get_root 返回当前树根。

#### 输入与输出

首行输入无缺位的完全树层序，第二行输入依次插入的值。输出两项列表，分别是每次插入得到的父值、调用 get_root 后读出的最终层序。

#### 数据范围与约定

初始 1 至 31 个节点，至多插入 24 次，值在零至五千之间且可以重复。无插入时第二行写 []。

#### 示例 1

输入

~~~text
1 2
3 4
~~~

输出

~~~text
[[1, 2], [1, 2, 3, 4]]
~~~

初始根一已有左孩子二。插入三补齐根的右边，再插入四成为二的左孩子，因此返回的父值依次为一和二。

### 1155 具有所有最深结点的最小子树

**第 1155 名 · 1 次**　·　[力扣 865](https://leetcode.cn/problems/smallest-subtree-with-all-the-deepest-nodes/)　·　[返回索引](#题目索引)

给定一棵二叉树，返回包含所有最深节点的最小子树的根。子树包括根自身和它的全部后代，答案必须是原树中的节点。若只有一个最深节点，就返回它本身。

#### 输入与输出

一行输入紧凑层序，空位写 null，空树写 []。将返回节点对应的子树按层序输出。

#### 数据范围与约定

层序最多 63 个位置，值为有符号 32 位整数。按节点身份判断，允许同值，空树返回空树。

#### 示例 1

输入

~~~text
3 5 1 6 2 0 8 null null 7 4
~~~

输出

~~~text
[2, 7, 4]
~~~

7 与 4 是最深的两个节点，向上追溯首次在节点 2 汇合，输出它和它的两个孩子。

### 1156 最高的广告牌

**第 1156 名 · 1 次**　·　[力扣 956](https://leetcode.cn/problems/tallest-billboard/)　·　[返回索引](#题目索引)

给出若干根钢筋的长度，给一块广告牌焊接两个等高的支架。每根钢筋只能完整用于其中一侧或放弃不用，允许多根首尾相接。求两侧能达到的最大相同高度。不能搭出正高度时返回零。

#### 输入与输出

一行输入所有钢筋长度，输出左右等高时单侧最高可以达到的高度。没有正高度方案时输出 0。

#### 数据范围与约定

输入 1 至 14 根正整数长度的钢筋，每根不超过 1000，长度总和不超过 5000。即使两根长度相同，也按两个独立物件使用。

#### 示例 1

输入

~~~text
1 2 3 6
~~~

输出

~~~text
6
~~~

把一、二、三焊成长度六的左支架，右支架使用长度六的一根钢筋。两侧都为六，并且已经使用全部十二的总长度，所以不可能更高。

### 1157 矩阵中最长的连续1线段

**第 1157 名 · 1 次**　·　[力扣 562](https://leetcode.cn/problems/longest-line-of-consecutive-one-in-matrix/)　·　[返回索引](#题目索引)

给定一个只含零和一的矩形矩阵。找出其中全部元素均为一的最长连续直线段，返回线段包含的格子数。允许水平、垂直、左上到右下和右上到左下四种方向，中途不能拐弯或跳过零。

#### 输入与输出

一行输入零一矩阵，行内数字用空格分隔，行间用分号分隔。输出最长连续一线段的长度。

#### 数据范围与约定

演示 1 至 8 行、1 至 8 列。全零时返回零，孤立的一也构成长为一的线段。若有多条最长线段，只输出长度。

#### 示例 1

输入

~~~text
0 1 1 0;0 1 1 0;0 0 0 1
~~~

输出

~~~text
3
~~~

第一行第二列、第二行第三列和第三行第四列形成一条长为三的斜线。其他方向没有更长的连续一，因此答案为三。

### 1158 段式回文

**第 1158 名 · 1 次**　·　[力扣 1147](https://leetcode.cn/problems/longest-chunked-palindrome-decomposition/)　·　[返回索引](#题目索引)

把一个小写字符串分割为若干个连续非空片段，拼接顺序保持不变。要求第一个片段与最后一个片段完全相同，第二个与倒数第二个相同，依次类推。求能得到的最多片段数。

#### 输入与输出

一行输入非空小写字符串，输出两端片段依次相同的最大分段数。

#### 数据范围与约定

输入 1 至 80 个小写英文字母。对称的片段按原方向逐字比较，不需要将其中一段反转。正中间若有单独一段，内容不受限制。

#### 示例 1

输入

~~~text
ghiabcdefhelloadamhelloabcdefghi
~~~

输出

~~~text
7
~~~

可以分成 ghi、abcdef、hello、adam、hello、abcdef、ghi 七段。每一对外段都逐字相同，中间的 adam 无法再拆出相同的非空前后缀。

### 1159 函数的独占时间

**第 1159 名 · 1 次**　·　[力扣 636](https://leetcode.cn/problems/exclusive-time-of-functions/)　·　[返回索引](#题目索引)

一台单线程处理器依次记录函数调用的开始与结束，允许递归和嵌套调用。函数在开始时间戳的起点运行，在结束时间戳的末尾返回。请按函数编号汇总实际占用处理器的时间，不包含运行其子调用的时间。

#### 输入与输出

第一行输入函数总数 n，第二行输入空格分隔的日志。每项按 编号:start:时间 或 编号:end:时间 书写。输出按编号排列的独占时间数组。

#### 数据范围与约定

函数总数为 1 至 16，编号从零开始。演示 1 至 20 次完整调用，时间戳为 0 至 1000000000，记录按实际事件顺序排列且嵌套匹配。两个开始事件或两个结束事件不能同刻，一个调用可在同一时间单位开始并结束。

#### 示例 1

输入

~~~text
2
0:start:0 1:start:2 1:end:5 0:end:7
~~~

输出

~~~text
[4, 4]
~~~

零号函数在时刻零和一运行，随后一号函数占用二至五共四个时间单位。零号函数在六和七继续运行，因此两者的独占时间都是四。

### 1160 将 N 叉树编码为二叉树

**第 1160 名 · 1 次**　·　[力扣 431](https://leetcode.cn/problems/encode-n-ary-tree-to-binary-tree/)　·　[返回索引](#题目索引)

实现 encode 将有序 N 叉树转换成二叉树，再用 decode 将二叉树还原为 N 叉树。二叉树不得借助额外标签保存孩子个数，往返后每个值、父子关系和孩子次序均应保持一致。

#### 输入与输出

一行输入 N 叉树层序。根之后依次为各父节点的孩子组，每组以 null 开始，尾部空组可省略。输出解码后的规范层序，空树写 []。

#### 数据范围与约定

课堂层序最多 48 个位置，值为 32 位整数，允许重复。采用左孩子右兄弟表示，往返后创建独立节点，不改原树。

#### 示例 1

输入

~~~text
1 null 3 2 4 null 5 6
~~~

输出

~~~text
[1, null, 3, 2, 4, null, 5, 6]
~~~

根一的三个孩子是三、二、四，编码时从左孩子三开始沿右链连接二和四。三的左孩子五再向右连接六，解码恢复原层序。

## 关联练习

### 1161 顺序查找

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

### 1162 upperBound · 右边界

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

### 1163 普通栈操作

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

### 1164 普通队列操作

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

### 1165 哈希表与冲突链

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

### 1166 冒泡排序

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

### 1167 大根堆与小根堆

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

### 1168 插入排序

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

### 1169 选择排序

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

### 1170 递归求阶乘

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

### 1171 lowerBound · 左边界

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

### 1172 差分数组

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

### 1173 数组插入与删除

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

### 1174 前缀和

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

### 1175 Dijkstra 最短路径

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

### 1176 二叉搜索树 · 插入、查找与删除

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

### 1177 0-1 背包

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

### 1178 完全背包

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

### 1179 二维前缀和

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

### 1180 Bellman-Ford 最短路径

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

### 1181 Floyd 全源最短路径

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

### 1182 单链表操作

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

### 1183 双向链表操作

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

### 1184 循环单链表操作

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

### 1185 红黑树基础操作 · 左倾红黑树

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

### 1186 AVL 树 · 高度平衡与旋转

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

### 1187 Kruskal 最小生成树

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

### 1188 Prim 最小生成树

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

### 1189 双端队列操作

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

### 1190 图的广度优先搜索 BFS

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

### 1191 图的深度优先搜索 DFS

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

### 1192 并查集路径压缩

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

### 1193 离散化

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
