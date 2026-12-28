# CodeTop 前 100 · 按最优解分类

[按出现次数查看完整排名](../ALGORITHM_COVERAGE.md#codetop-100)　·　[图文指南](../USER_GUIDE.md)　·　[下载桌面版和练习包](https://github.com/AsyncEchoX/AlgoStudio-Desktop/releases/latest)

**36 个分类 · 279 种解法**　简单 29 题、中等 61 题、困难 10 题。

题目来自 [CodeTop](https://codetop.cc/) 2026-12-28 默认总榜。CT 后为名次，“次”对应当天的频度。类别按题量排列，组内保留原排名。标有“新增”的题是这次补齐的 26 题。应用题名与榜单有措辞差异时列出原名。

每题按收录方法的时间和辅助空间选一个最优解，同阶时标记一个推荐方法。下方列出选择理由及其他思路。Java、C++ 和 Python 链接指向带教学标记的源文件。可独立运行的版本在练习包和应用的导出菜单中。

在应用中按 Ctrl+F 搜 `ct20` 可定位到第 20 名，搜 `68次` 可一次找出同频的三道题。选择“按最优解分类”可按以下分组学习。

## 分类索引

| 分类与题数 | 分类与题数 | 分类与题数 |
|---|---|---|
| [深度优先搜索](#深度优先搜索) · 12 | [链表](#链表) · 10 | [动态规划](#动态规划) · 8 |
| [双指针](#双指针) · 7 | [二分查找](#二分查找) · 5 | [栈与队列](#栈与队列) · 5 |
| [字符串](#字符串) · 4 | [快慢指针](#快慢指针) · 4 | [回溯](#回溯) · 4 |
| [Morris 遍历](#morris-遍历) · 4 | [滑动窗口](#滑动窗口) · 3 | [广度优先搜索](#广度优先搜索) · 3 |
| [数学](#数学) · 3 | [排序](#排序) · 2 | [哈希表](#哈希表) · 2 |
| [字典序](#字典序) · 2 | [贪心](#贪心) · 2 | [矩阵模拟](#矩阵模拟) · 2 |
| [哈希表与链表](#哈希表与链表) · 1 | [选择算法](#选择算法) · 1 | [贪心与二分](#贪心与二分) · 1 |
| [分治](#分治) · 1 | [单调队列](#单调队列) · 1 | [双向扫描](#双向扫描) · 1 |
| [归并排序](#归并排序) · 1 | [有限状态机](#有限状态机) · 1 | [原地哈希](#原地哈希) · 1 |
| [拒绝采样](#拒绝采样) · 1 | [前缀和与哈希](#前缀和与哈希) · 1 | [基数排序](#基数排序) · 1 |
| [矩阵搜索](#矩阵搜索) · 1 | [字典树与动态规划](#字典树与动态规划) · 1 | [拓扑排序](#拓扑排序) · 1 |
| [后缀自动机](#后缀自动机) · 1 | [表达式求值](#表达式求值) · 1 | [摩尔投票](#摩尔投票) · 1 |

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

**CT 67 · 97 次**　[695 · 岛屿的最大面积](https://leetcode.cn/problems/max-area-of-island/)　·　中等　·　新增　·　[题目与示例](QUESTIONS.md#067-岛屿的最大面积)　·　[代码随想录](https://programmercarl.com/algo/other/0695-max-area-of-island.html)

- **最优解**　原地深搜与方向标记回退　[Java](../algo-library/src/main/resources/lessons/max-island.algo) · [C++](../algo-library/src/main/resources/cpp/max-island.cpp) · [Python](../algo-library/src/main/resources/python/max-island.py)
  - 能改写网格时，陆地格本身可以保存来路。只访问每个格子常数次，避免大岛带来的递归栈增长。
- 广搜统计连通块　[Java](../algo-library/src/main/resources/lessons/area-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/area-bfs.cpp) · [Python](../algo-library/src/main/resources/python/area-bfs.py)
- 递归淹没陆地　[Java](../algo-library/src/main/resources/lessons/area-dfs.algo) · [C++](../algo-library/src/main/resources/cpp/area-dfs.cpp) · [Python](../algo-library/src/main/resources/python/area-dfs.py)

**CT 72 · 92 次**　[104 · 二叉树的最大深度](https://leetcode.cn/problems/maximum-depth-of-binary-tree/)　·　简单　·　[题目与示例](QUESTIONS.md#072-二叉树的最大深度)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/0104-maximum-depth-of-binary-tree.html)

- **最优解**　合并两侧子树高度　[Java](../algo-library/src/main/resources/lessons/depth.algo) · [C++](../algo-library/src/main/resources/cpp/depth.cpp) · [Python](../algo-library/src/main/resources/python/depth.py)
  - 每个父节点只要左右两棵子树的高度就能算出自身高度。后序访问每个节点一次，额外状态沿当前路径保存。
- 逐层统计树高　[Java](../algo-library/src/main/resources/lessons/depth-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/depth-bfs.cpp) · [Python](../algo-library/src/main/resources/python/depth-bfs.py)
- 显式栈记录深度　[Java](../algo-library/src/main/resources/lessons/depth-stack.algo) · [C++](../algo-library/src/main/resources/cpp/depth-stack.cpp) · [Python](../algo-library/src/main/resources/python/depth-stack.py)

**CT 74 · 90 次**　[110 · 平衡二叉树](https://leetcode.cn/problems/balanced-binary-tree/)　·　简单　·　新增　·　[题目与示例](QUESTIONS.md#074-平衡二叉树)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/0110-balanced-binary-tree.html)

- **最优解**　后序求高与失衡短路　[Java](../algo-library/src/main/resources/lessons/balanced-tree.algo) · [C++](../algo-library/src/main/resources/cpp/balanced-tree.cpp) · [Python](../algo-library/src/main/resources/python/balanced-tree.py)
  - 求高和判断失衡可以在同一趟后序遍历中完成。一旦某个子树失衡就向上返回标记，无需重新求高或保存全树高度表。
- 自顶向下反复求高　[Java](../algo-library/src/main/resources/lessons/balance-top.algo) · [C++](../algo-library/src/main/resources/cpp/balance-top.cpp) · [Python](../algo-library/src/main/resources/python/balance-top.py)
- 显式后序高度表　[Java](../algo-library/src/main/resources/lessons/balance-stack.algo) · [C++](../algo-library/src/main/resources/cpp/balance-stack.cpp) · [Python](../algo-library/src/main/resources/python/balance-stack.py)

**CT 82 · 84 次**　[662 · 二叉树最大宽度](https://leetcode.cn/problems/maximum-width-of-binary-tree/)　·　中等　·　新增　·　[题目与示例](QUESTIONS.md#082-二叉树最大宽度)

- **最优解**　深搜记录每层最左位置　[Java](../algo-library/src/main/resources/lessons/width-dfs.algo) · [C++](../algo-library/src/main/resources/cpp/width-dfs.cpp) · [Python](../algo-library/src/main/resources/python/width-dfs.py)
  - 先向左访问，以每层首个节点为参照保留空位跨度。线性处理真实节点，辅助空间只随树高增长，适合很宽的树。
- 分层广搜与相对编号　[Java](../algo-library/src/main/resources/lessons/tree-width.algo) · [C++](../algo-library/src/main/resources/cpp/tree-width.cpp) · [Python](../algo-library/src/main/resources/python/tree-width.py)

**CT 85 · 83 次**　[543 · 二叉树的直径](https://leetcode.cn/problems/diameter-of-binary-tree/)　·　简单　·　[题目与示例](QUESTIONS.md#085-二叉树的直径)　·　[代码随想录](https://programmercarl.com/hot100/0543.diameter-of-binary-tree.html)

- **最优解**　后序合并两侧深度　[Java](../algo-library/src/main/resources/lessons/diameter.algo) · [C++](../algo-library/src/main/resources/cpp/diameter.cpp) · [Python](../algo-library/src/main/resources/python/diameter.py)
  - 每个节点同时提供向下的最大高度和经过它的候选直径。一次后序遍历就能处理所有拐点，无需重复求高。
- 枚举拐点并求子树高度　[Java](../algo-library/src/main/resources/lessons/diameter-top.algo) · [C++](../algo-library/src/main/resources/cpp/diameter-top.cpp) · [Python](../algo-library/src/main/resources/python/diameter-top.py)
- 显式后序合并高度　[Java](../algo-library/src/main/resources/lessons/diameter-stack.algo) · [C++](../algo-library/src/main/resources/cpp/diameter-stack.cpp) · [Python](../algo-library/src/main/resources/python/diameter-stack.py)

**CT 87 · 78 次**　[113 · 路径总和 II](https://leetcode.cn/problems/path-sum-ii/)　·　中等　·　新增　·　[题目与示例](QUESTIONS.md#087-路径总和-ii)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/0112-path-sum.html#_113-%E8%B7%AF%E5%BE%84%E6%80%BB%E5%92%8Cii)

- **最优解**　深度优先回溯与命中时复制　[Java](../algo-library/src/main/resources/lessons/path-sum-list.algo) · [C++](../algo-library/src/main/resources/cpp/path-sum-list.cpp) · [Python](../algo-library/src/main/resources/python/path-sum-list.py)
  - 复用一条当前路径，只有命中叶子才复制给结果。时间与访问节点数、输出总长度之和同阶，栈上只保存活跃路径。
- 广搜保存路径与累加和　[Java](../algo-library/src/main/resources/lessons/paths-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/paths-bfs.cpp) · [Python](../algo-library/src/main/resources/python/paths-bfs.py)

**CT 93 · 72 次**　[112 · 路径总和](https://leetcode.cn/problems/path-sum/)　·　简单　·　[题目与示例](QUESTIONS.md#093-路径总和)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/0112-path-sum.html)

- **最优解**　递归传递剩余目标　[Java](../algo-library/src/main/resources/lessons/path-sum.algo) · [C++](../algo-library/src/main/resources/cpp/path-sum.cpp) · [Python](../algo-library/src/main/resources/python/path-sum.py)
  - 沿路径扣除已访问的值，叶子处检查剩余值是否为零。找到一条就能结束，栈空间随树高变化，无需复制整条路径。
- 广搜累计路径和　[Java](../algo-library/src/main/resources/lessons/path-sum-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/path-sum-bfs.cpp) · [Python](../algo-library/src/main/resources/python/path-sum-bfs.py)
- 显式栈传递剩余值　[Java](../algo-library/src/main/resources/lessons/path-sum-stack.algo) · [C++](../algo-library/src/main/resources/cpp/path-sum-stack.cpp) · [Python](../algo-library/src/main/resources/python/path-sum-stack.py)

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

**CT 20 · 276 次**　[92 · 反转链表 II](https://leetcode.cn/problems/reverse-linked-list-ii/)　·　中等　·　新增　·　[题目与示例](QUESTIONS.md#020-反转链表-ii)

- **最优解**　区间头插原地翻转　[Java](../algo-library/src/main/resources/lessons/reverse-between.algo) · [C++](../algo-library/src/main/resources/cpp/reverse-between.cpp) · [Python](../algo-library/src/main/resources/python/reverse-between.py)
  - 固定区间之前的节点，逐个把后面的节点提到区间首部。只改变局部连接，一遍扫描且不需要数组或递归栈。
- 区间逐边反转再拼接　[Java](../algo-library/src/main/resources/lessons/reverse-between-cut.algo) · [C++](../algo-library/src/main/resources/cpp/reverse-between-cut.cpp) · [Python](../algo-library/src/main/resources/python/reverse-between-cut.py)
- 栈存区间节点　[Java](../algo-library/src/main/resources/lessons/reverse-between-stack.algo) · [C++](../algo-library/src/main/resources/cpp/reverse-between-stack.cpp) · [Python](../algo-library/src/main/resources/python/reverse-between-stack.py)

**CT 25 · 260 次**　[143 · 重排链表](https://leetcode.cn/problems/reorder-list/)　·　中等　·　新增　·　[题目与示例](QUESTIONS.md#025-重排链表)　·　[代码随想录](https://programmercarl.com/algo/other/0143-reorder-list.html)

- **最优解**　快慢指针分半、原地逆序与交织　[Java](../algo-library/src/main/resources/lessons/reorder-list.algo) · [C++](../algo-library/src/main/resources/cpp/reorder-list.cpp) · [Python](../algo-library/src/main/resources/python/reorder-list.py)
  - 从中点断开后，后半段原地逆序，再交错接回。每个阶段都是线性扫描，额外只用常数个指针。
- 节点表两端交织　[Java](../algo-library/src/main/resources/lessons/reorder-buffer.algo) · [C++](../algo-library/src/main/resources/cpp/reorder-buffer.cpp) · [Python](../algo-library/src/main/resources/python/reorder-buffer.py)

**CT 34 · 188 次**　[82 · 删除排序链表中的重复元素 II](https://leetcode.cn/problems/remove-duplicates-from-sorted-list-ii/)　·　中等　·　新增　·　[题目与示例](QUESTIONS.md#034-删除排序链表中的重复元素-ii)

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

**CT 97 · 69 次**　[83 · 删除排序链表中的重复元素](https://leetcode.cn/problems/remove-duplicates-from-sorted-list/)　·　简单　·　新增　·　[题目与示例](QUESTIONS.md#097-删除排序链表中的重复元素)

- **最优解**　相邻比较与原地旁路　[Java](../algo-library/src/main/resources/lessons/dedup-list.algo) · [C++](../algo-library/src/main/resources/cpp/dedup-list.cpp) · [Python](../algo-library/src/main/resources/python/dedup-list.py)
  - 相同值在有序链中连续出现。相邻比较后原地改边，每个节点至多跳过一次，额外空间为常数。
- 递归合并相邻等值节点　[Java](../algo-library/src/main/resources/lessons/dedup-rec.algo) · [C++](../algo-library/src/main/resources/cpp/dedup-rec.cpp) · [Python](../algo-library/src/main/resources/python/dedup-rec.py)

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

**CT 75 · 89 次**　[221 · 最大正方形](https://leetcode.cn/problems/maximal-square/)　·　中等　·　新增　·　[题目与示例](QUESTIONS.md#075-最大正方形)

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

**CT 39 · 167 次**　[165 · 比较版本号](https://leetcode.cn/problems/compare-version-numbers/)　·　中等　·　新增　·　[题目与示例](QUESTIONS.md#039-比较版本号)

- **最优解**　双指针逐段去零比较　[Java](../algo-library/src/main/resources/lessons/compare-version.algo) · [C++](../algo-library/src/main/resources/cpp/compare-version.cpp) · [Python](../algo-library/src/main/resources/python/compare-version.py)
  - 版本段可能长于整数类型的范围。跳过前导零，按有效长度和字符顺序比较，每个字符只需访问常数次，避免数值溢出。
- 分段后按长度和字典序比较　[Java](../algo-library/src/main/resources/lessons/version-split.algo) · [C++](../algo-library/src/main/resources/cpp/version-split.cpp) · [Python](../algo-library/src/main/resources/python/version-split.py)

**CT 59 · 107 次**　[151 · 反转字符串中的单词](https://leetcode.cn/problems/reverse-words-in-a-string/)　·　中等　·　新增　·　[题目与示例](QUESTIONS.md#059-反转字符串中的单词)　·　[代码随想录](https://programmercarl.com/algo/string/0151-reverse-words-in-a-string.html)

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

**CT 86 · 80 次**　[162 · 寻找峰值](https://leetcode.cn/problems/find-peak-element/)　·　中等　·　新增　·　[题目与示例](QUESTIONS.md#086-寻找峰值)

- **最优解**　斜率二分　[Java](../algo-library/src/main/resources/lessons/find-peak.algo) · [C++](../algo-library/src/main/resources/cpp/find-peak.cpp) · [Python](../algo-library/src/main/resources/python/find-peak.py)
  - 上升方向一侧必有峰，下降时可保留另一侧。每次排除约半个区间，时间为对数级，题目允许返回任意峰。
- 线性寻找首个下降沿　[Java](../algo-library/src/main/resources/lessons/peak-linear.algo) · [C++](../algo-library/src/main/resources/cpp/peak-linear.cpp) · [Python](../algo-library/src/main/resources/python/peak-linear.py)
- 扫描全局最高点　[Java](../algo-library/src/main/resources/lessons/peak-max.algo) · [C++](../algo-library/src/main/resources/cpp/peak-max.cpp) · [Python](../algo-library/src/main/resources/python/peak-max.py)

## 栈与队列

[返回分类索引](#分类索引)

**CT 17 · 303 次**　[20 · 有效的括号](https://leetcode.cn/problems/valid-parentheses/)　·　简单　·　[题目与示例](QUESTIONS.md#017-有效的括号)　·　[代码随想录](https://programmercarl.com/algo/stack-queue/0020-valid-parentheses.html)

- **最优解**　预存闭括号的栈匹配　[Java](../algo-library/src/main/resources/lessons/valid-brackets.algo) · [C++](../algo-library/src/main/resources/cpp/valid-brackets.cpp) · [Python](../algo-library/src/main/resources/python/valid-brackets.py)
  - 未闭合的括号有后进先出的顺序。直接把期待的右括号压栈，读到闭括号时比较一次即可确定当前配对。
- 相邻括号反复消去　[Java](../algo-library/src/main/resources/lessons/valid-reduce.algo) · [C++](../algo-library/src/main/resources/cpp/valid-reduce.cpp) · [Python](../algo-library/src/main/resources/python/valid-reduce.py)

**CT 48 · 143 次**　[232 · 用栈实现队列](https://leetcode.cn/problems/implement-queue-using-stacks/)　·　简单　·　新增　·　[题目与示例](QUESTIONS.md#048-用栈实现队列)　·　[代码随想录](https://programmercarl.com/algo/stack-queue/0232-implement-queue-using-stacks.html)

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

## 字符串

[返回分类索引](#分类索引)

**CT 8 · 367 次**　[5 · 最长回文子串](https://leetcode.cn/problems/longest-palindromic-substring/)　·　中等　·　[题目与示例](QUESTIONS.md#008-最长回文子串)　·　[代码随想录](https://programmercarl.com/algo/other/0005-longest-palindromic-substring.html)

- **最优解**　Manacher 镜像半径　[Java](../algo-library/src/main/resources/lessons/pal-manacher.algo) · [C++](../algo-library/src/main/resources/cpp/pal-manacher.cpp) · [Python](../algo-library/src/main/resources/python/pal-manacher.py)
  - 镜像位置已经验证过的半径可以复用。只有越过最右边界才需要继续逐字符扩张，总时间为线性。
- 区间动态规划　[Java](../algo-library/src/main/resources/lessons/longest-palindrome.algo) · [C++](../algo-library/src/main/resources/cpp/longest-palindrome.cpp) · [Python](../algo-library/src/main/resources/python/longest-palindrome.py)
- 按中心扩展　[Java](../algo-library/src/main/resources/lessons/pal-center.algo) · [C++](../algo-library/src/main/resources/cpp/pal-center.cpp) · [Python](../algo-library/src/main/resources/python/pal-center.py)

**CT 28 · 246 次**　[415 · 字符串相加](https://leetcode.cn/problems/add-strings/)　·　简单　·　新增　·　[题目与示例](QUESTIONS.md#028-字符串相加)

- **最优解**　逆向双指针逐位进位　[Java](../algo-library/src/main/resources/lessons/add-strings.algo) · [C++](../algo-library/src/main/resources/cpp/add-strings.cpp) · [Python](../algo-library/src/main/resources/python/add-strings.py)
  - 从两串的最低位对齐，直接处理缺失位和进位。按顺序读完两串即可，不必先创建补零副本。
- 补齐位数再进位　[Java](../algo-library/src/main/resources/lessons/add-strings-pad.algo) · [C++](../algo-library/src/main/resources/cpp/add-strings-pad.cpp) · [Python](../algo-library/src/main/resources/python/add-strings-pad.py)

**CT 50 · 136 次**　[43 · 字符串相乘](https://leetcode.cn/problems/multiply-strings/)　·　中等　·　新增　·　[题目与示例](QUESTIONS.md#050-字符串相乘)

- **最优解**　按位权合并部分积与单次进位　[Java](../algo-library/src/main/resources/lessons/multiply-strings.algo) · [C++](../algo-library/src/main/resources/cpp/multiply-strings.cpp) · [Python](../algo-library/src/main/resources/python/multiply-strings.py)
  - 在本题的十进制逐位乘法中，按位权累积本列的乘积，每个输出列只结算一次进位。结果之外无需保存多行部分积。
- 竖式逐行相乘并相加　[Java](../algo-library/src/main/resources/lessons/multiply-rows.algo) · [C++](../algo-library/src/main/resources/cpp/multiply-rows.cpp) · [Python](../algo-library/src/main/resources/python/multiply-rows.py)
- 乘积数组归并进位　[Java](../algo-library/src/main/resources/lessons/multiply-cells.algo) · [C++](../algo-library/src/main/resources/cpp/multiply-cells.cpp) · [Python](../algo-library/src/main/resources/python/multiply-cells.py)

**CT 79 · 85 次**　[14 · 最长公共前缀](https://leetcode.cn/problems/longest-common-prefix/)　·　简单　·　新增　·　[题目与示例](QUESTIONS.md#079-最长公共前缀)

- **最优解**　逐列比较并在首个分歧处停止　[Java](../algo-library/src/main/resources/lessons/common-prefix.algo) · [C++](../algo-library/src/main/resources/cpp/common-prefix.cpp) · [Python](../algo-library/src/main/resources/python/common-prefix.py)
  - 按列检查，发现首个不同字符或词尾时即可停止。总读取量受所有单词总长限制，也不改变输入顺序。
- 横向缩短公共前缀　[Java](../algo-library/src/main/resources/lessons/prefix-shrink.algo) · [C++](../algo-library/src/main/resources/cpp/prefix-shrink.cpp) · [Python](../algo-library/src/main/resources/python/prefix-shrink.py)
- 排序后比较首尾　[Java](../algo-library/src/main/resources/lessons/prefix-sort.algo) · [C++](../algo-library/src/main/resources/cpp/prefix-sort.cpp) · [Python](../algo-library/src/main/resources/python/prefix-sort.py)
- 二分可行前缀长度　[Java](../algo-library/src/main/resources/lessons/prefix-binary.algo) · [C++](../algo-library/src/main/resources/cpp/prefix-binary.cpp) · [Python](../algo-library/src/main/resources/python/prefix-binary.py)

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

**CT 62 · 103 次**　[LCR 140 · 链表中倒数第 k 个节点](https://leetcode.cn/problems/lian-biao-zhong-dao-shu-di-kge-jie-dian-lcof/)　·　简单　·　新增　·　[题目与示例](QUESTIONS.md#062-链表中倒数第-k-个节点)

- **最优解**　快慢指针固定间距　[Java](../algo-library/src/main/resources/lessons/kth-from-end.algo) · [C++](../algo-library/src/main/resources/cpp/kth-from-end.cpp) · [Python](../algo-library/src/main/resources/python/kth-from-end.py)
  - 快指针先走 k 步，之后两支同步移动。快指针到末尾时，慢指针恰好离末端 k 步。只需一遍和常数额外空间。
- 先数长度再定位　[Java](../algo-library/src/main/resources/lessons/kth-length.algo) · [C++](../algo-library/src/main/resources/cpp/kth-length.cpp) · [Python](../algo-library/src/main/resources/python/kth-length.py)
- 栈逆向计数　[Java](../algo-library/src/main/resources/lessons/kth-stack.algo) · [C++](../algo-library/src/main/resources/cpp/kth-stack.cpp) · [Python](../algo-library/src/main/resources/python/kth-stack.py)

## 回溯

[返回分类索引](#分类索引)

**CT 35 · 188 次**　[93 · 复原 IP 地址](https://leetcode.cn/problems/restore-ip-addresses/)　·　中等　·　新增　·　[题目与示例](QUESTIONS.md#035-复原-ip-地址)　·　[代码随想录](https://programmercarl.com/algo/backtracking/0093-restore-ip-addresses.html)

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

## Morris 遍历

[返回分类索引](#分类索引)

**CT 47 · 144 次**　[94 · 中序遍历](https://leetcode.cn/problems/binary-tree-inorder-traversal/)　·　简单　·　[题目与示例](QUESTIONS.md#047-中序遍历)　·　[代码随想录](https://programmercarl.com/hot100/0094.binary-tree-inorder-traversal.html)

榜单原名为“二叉树的中序遍历”。

- **最优解**　Morris 中序遍历　[Java](../algo-library/src/main/resources/lessons/inorder-morris.algo) · [C++](../algo-library/src/main/resources/cpp/inorder-morris.cpp) · [Python](../algo-library/src/main/resources/python/inorder-morris.py)
  - 暂时把中序前驱的空右指针连回祖先，第二次遇到时再恢复。线性访问且没有额外栈。只读树可选显式栈。
- 递归中序遍历　[Java](../algo-library/src/main/resources/lessons/inorder.algo) · [C++](../algo-library/src/main/resources/cpp/inorder.cpp) · [Python](../algo-library/src/main/resources/python/inorder.py)
- 显式栈中序　[Java](../algo-library/src/main/resources/lessons/inorder-stack.algo) · [C++](../algo-library/src/main/resources/cpp/inorder-stack.cpp) · [Python](../algo-library/src/main/resources/python/inorder-stack.py)

**CT 63 · 100 次**　[129 · 求根节点到叶节点数字之和](https://leetcode.cn/problems/sum-root-to-leaf-numbers/)　·　中等　·　新增　·　[题目与示例](QUESTIONS.md#063-求根节点到叶节点数字之和)　·　[代码随想录](https://programmercarl.com/algo/other/0129-sum-root-to-leaf-numbers.html)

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

## 广度优先搜索

[返回分类索引](#分类索引)

**CT 12 · 334 次**　[102 · 二叉树层序遍历](https://leetcode.cn/problems/binary-tree-level-order-traversal/)　·　中等　·　[题目与示例](QUESTIONS.md#012-二叉树层序遍历)　·　[代码随想录](https://programmercarl.com/algo/binary-tree/0102-binary-tree-level-order-traversal.html#_102-%E4%BA%8C%E5%8F%89%E6%A0%91%E7%9A%84%E5%B1%82%E5%BA%8F%E9%81%8D%E5%8E%86)

榜单原名为“二叉树的层序遍历”。

- **最优解**　队列分层遍历　[Java](../algo-library/src/main/resources/lessons/level.algo) · [C++](../algo-library/src/main/resources/cpp/level.cpp) · [Python](../algo-library/src/main/resources/python/level.py)
  - 输出本身就是从上到下的一层层节点。队列每轮锁定一层的数量，访问一次即可按目标顺序收集。
- 递归按深度分组　[Java](../algo-library/src/main/resources/lessons/level-dfs.algo) · [C++](../algo-library/src/main/resources/cpp/level-dfs.cpp) · [Python](../algo-library/src/main/resources/python/level-dfs.py)

**CT 21 · 273 次**　[103 · 二叉树的锯齿形层序遍历](https://leetcode.cn/problems/binary-tree-zigzag-level-order-traversal/)　·　中等　·　新增　·　[题目与示例](QUESTIONS.md#021-二叉树的锯齿形层序遍历)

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

## 数学

[返回分类索引](#分类索引)

**CT 45 · 150 次**　[69 · x 的平方根](https://leetcode.cn/problems/sqrtx/)　·　简单　·　新增　·　[题目与示例](QUESTIONS.md#045-x-的平方根)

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

## 排序

[返回分类索引](#分类索引)

**CT 9 · 361 次**　[关联练习 912 · 手撕快速排序](https://leetcode.cn/problems/sort-an-array/)　·　中等　·　[题目与示例](QUESTIONS.md#009-手撕快速排序)

- **最优解**　三路快速排序　[Java](../algo-library/src/main/resources/lessons/quick.algo) · [C++](../algo-library/src/main/resources/cpp/quick.cpp) · [Python](../algo-library/src/main/resources/python/quick.py)
  - 题目要求手写快排。三路分区能一次排定所有等于基准的元素，重复值密集时尤其有利。遇到极不均衡的划分仍可能退化。
- 挖坑填数分区　[Java](../algo-library/src/main/resources/lessons/quick-hole.algo) · [C++](../algo-library/src/main/resources/cpp/quick-hole.cpp) · [Python](../algo-library/src/main/resources/python/quick-hole.py)
- 双向扫描分区　[Java](../algo-library/src/main/resources/lessons/quick-hoare.algo) · [C++](../algo-library/src/main/resources/cpp/quick-hoare.cpp) · [Python](../algo-library/src/main/resources/python/quick-hoare.py)

**CT 27 · 251 次**　[56 · 合并区间](https://leetcode.cn/problems/merge-intervals/)　·　中等　·　[题目与示例](QUESTIONS.md#027-合并区间)　·　[代码随想录](https://programmercarl.com/algo/greedy/0056-merge-intervals.html)

- **最优解**　排序后扫描合并　[Java](../algo-library/src/main/resources/lessons/merge-intervals.algo) · [C++](../algo-library/src/main/resources/cpp/merge-intervals.cpp) · [Python](../algo-library/src/main/resources/python/merge-intervals.py)
  - 按起点排序后，已合并区间只需与下一项比较。排序占主要开销，扫描时无需将区间拆成额外的事件表。
- 端点事件扫描　[Java](../algo-library/src/main/resources/lessons/intervals-events.algo) · [C++](../algo-library/src/main/resources/cpp/intervals-events.cpp) · [Python](../algo-library/src/main/resources/python/intervals-events.py)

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

## 哈希表与链表

[返回分类索引](#分类索引)

**CT 2 · 973 次**　[146 · LRU 缓存](https://leetcode.cn/problems/lru-cache/)　·　中等　·　[题目与示例](QUESTIONS.md#002-lru-缓存)　·　[代码随想录](https://programmercarl.com/hot100/0146.lru-cache.html)

榜单原名为“LRU缓存机制”。

- **最优解**　哈希索引与双向链表　[Java](../algo-library/src/main/resources/lessons/lru.algo) · [C++](../algo-library/src/main/resources/cpp/lru.cpp) · [Python](../algo-library/src/main/resources/python/lru.py)
  - 哈希表定位节点，双向链表把它移到最近使用端。两项操作的期望时间都为常数，淘汰时也无需扫描缓存。
- 时间戳扫描淘汰　[Java](../algo-library/src/main/resources/lessons/lru-time.algo) · [C++](../algo-library/src/main/resources/cpp/lru-time.cpp) · [Python](../algo-library/src/main/resources/python/lru-time.py)
- 有序访问记录　[Java](../algo-library/src/main/resources/lessons/lru-order.algo) · [C++](../algo-library/src/main/resources/cpp/lru-order.cpp) · [Python](../algo-library/src/main/resources/python/lru-order.py)

## 选择算法

[返回分类索引](#分类索引)

**CT 4 · 610 次**　[215 · 数组中的第 K 个最大元素](https://leetcode.cn/problems/kth-largest-element-in-an-array/)　·　中等　·　[题目与示例](QUESTIONS.md#004-数组中的第-k-个最大元素)　·　[代码随想录](https://programmercarl.com/hot100/0215.kth-largest-element-in-an-array.html)

- **最优解**　中位数的中位数（BFPRT）　[Java](../algo-library/src/main/resources/lessons/kth-largest-bfprt.algo) · [C++](../algo-library/src/main/resources/cpp/kth-largest-bfprt.cpp) · [Python](../algo-library/src/main/resources/python/kth-largest-bfprt.py)
  - 对最坏情况也要求线性时间时，用五个一组的中位数控制分区规模。随机快速选择通常更短，流式数据则适合容量为 k 的堆。
- 快速选择　[Java](../algo-library/src/main/resources/lessons/kth-largest.algo) · [C++](../algo-library/src/main/resources/cpp/kth-largest.cpp) · [Python](../algo-library/src/main/resources/python/kth-largest.py)
- 容量为 k 的小根堆　[Java](../algo-library/src/main/resources/lessons/kth-largest-heap.algo) · [C++](../algo-library/src/main/resources/cpp/kth-largest-heap.cpp) · [Python](../algo-library/src/main/resources/python/kth-largest-heap.py)
- 排序定位　[Java](../algo-library/src/main/resources/lessons/kth-largest-sort.algo) · [C++](../algo-library/src/main/resources/cpp/kth-largest-sort.cpp) · [Python](../algo-library/src/main/resources/python/kth-largest-sort.py)

## 贪心与二分

[返回分类索引](#分类索引)

**CT 19 · 278 次**　[300 · 最长递增子序列](https://leetcode.cn/problems/longest-increasing-subsequence/)　·　中等　·　[题目与示例](QUESTIONS.md#019-最长递增子序列)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/0300-longest-increasing-subsequence.html)

榜单原名为“最长上升子序列”。

- **最优解**　贪心维护最小末尾与二分　[Java](../algo-library/src/main/resources/lessons/lis.algo) · [C++](../algo-library/src/main/resources/cpp/lis.cpp) · [Python](../algo-library/src/main/resources/python/lis.py)
  - 相同长度下末尾越小越容易接续。用二分定位要替换的末尾，将逐项比较缩减到每步对数时间。
- 以每项结尾的动态规划　[Java](../algo-library/src/main/resources/lessons/lis-dp.algo) · [C++](../algo-library/src/main/resources/cpp/lis-dp.cpp) · [Python](../algo-library/src/main/resources/python/lis-dp.py)

## 分治

[返回分类索引](#分类索引)

**CT 23 · 266 次**　[23 · 合并 K 个升序链表](https://leetcode.cn/problems/merge-k-sorted-lists/)　·　困难　·　[题目与示例](QUESTIONS.md#023-合并-k-个升序链表)　·　[代码随想录](https://programmercarl.com/hot100/0023.merge-k-sorted-lists.html)

榜单原名为“合并K个排序链表”。

- **最优解**　自底向上两两归并　[Java](../algo-library/src/main/resources/lessons/merge-k-pair.algo) · [C++](../algo-library/src/main/resources/cpp/merge-k-pair.cpp) · [Python](../algo-library/src/main/resources/python/merge-k-pair.py)
  - 每轮把链数减半，共只需对数轮归并。允许改写链头数组时，复用原节点和数组就能完成，不额外分配堆。
- 小根堆多路归并　[Java](../algo-library/src/main/resources/lessons/merge-k-lists.algo) · [C++](../algo-library/src/main/resources/cpp/merge-k-lists.cpp) · [Python](../algo-library/src/main/resources/python/merge-k-lists.py)
- 逐条累加归并　[Java](../algo-library/src/main/resources/lessons/merge-k-linear.algo) · [C++](../algo-library/src/main/resources/cpp/merge-k-linear.cpp) · [Python](../algo-library/src/main/resources/python/merge-k-linear.py)

## 单调队列

[返回分类索引](#分类索引)

**CT 40 · 162 次**　[239 · 滑动窗口最大值](https://leetcode.cn/problems/sliding-window-maximum/)　·　困难　·　[题目与示例](QUESTIONS.md#040-滑动窗口最大值)　·　[代码随想录](https://programmercarl.com/algo/stack-queue/0239-sliding-window-maximum.html)

- **最优解**　单调双端队列　[Java](../algo-library/src/main/resources/lessons/window-max.algo) · [C++](../algo-library/src/main/resources/cpp/window-max.cpp) · [Python](../algo-library/src/main/resources/python/window-max.py)
  - 双端队列只保留仍有机会成为最大值的下标。每个下标入队一次、出队至多一次，时间线性，空间受窗口大小限制。
- 逐窗扫描　[Java](../algo-library/src/main/resources/lessons/window-slow.algo) · [C++](../algo-library/src/main/resources/cpp/window-slow.cpp) · [Python](../algo-library/src/main/resources/python/window-slow.py)
- 堆与惰性删除　[Java](../algo-library/src/main/resources/lessons/window-heap.algo) · [C++](../algo-library/src/main/resources/cpp/window-heap.cpp) · [Python](../algo-library/src/main/resources/python/window-heap.py)
- 分块前后缀最大值　[Java](../algo-library/src/main/resources/lessons/window-block.algo) · [C++](../algo-library/src/main/resources/cpp/window-block.cpp) · [Python](../algo-library/src/main/resources/python/window-block.py)

## 双向扫描

[返回分类索引](#分类索引)

**CT 44 · 151 次**　[32 · 最长有效括号](https://leetcode.cn/problems/longest-valid-parentheses/)　·　困难　·　[题目与示例](QUESTIONS.md#044-最长有效括号)　·　[代码随想录](https://programmercarl.com/hot100/0032.longest-valid-parentheses.html)

- **最优解**　双向计数扫描　[Java](../algo-library/src/main/resources/lessons/parens-scan.algo) · [C++](../algo-library/src/main/resources/cpp/parens-scan.cpp) · [Python](../algo-library/src/main/resources/python/parens-scan.py)
  - 从两个方向各做一次计数，可以分别处理右括号过多和左括号过多的情形。总时间线性，只用常数个计数器。
- 以右括号结尾的动态规划　[Java](../algo-library/src/main/resources/lessons/valid-parens-length.algo) · [C++](../algo-library/src/main/resources/cpp/valid-parens-length.cpp) · [Python](../algo-library/src/main/resources/python/valid-parens-length.py)
- 未匹配位置栈　[Java](../algo-library/src/main/resources/lessons/parens-stack.algo) · [C++](../algo-library/src/main/resources/cpp/parens-stack.cpp) · [Python](../algo-library/src/main/resources/python/parens-stack.py)

## 归并排序

[返回分类索引](#分类索引)

**CT 46 · 149 次**　[148 · 排序链表](https://leetcode.cn/problems/sort-list/)　·　中等　·　[题目与示例](QUESTIONS.md#046-排序链表)　·　[代码随想录](https://programmercarl.com/hot100/0148.sort-list.html)

- **最优解**　自底向上链表归并　[Java](../algo-library/src/main/resources/lessons/sort-list.algo) · [C++](../algo-library/src/main/resources/cpp/sort-list.cpp) · [Python](../algo-library/src/main/resources/python/sort-list.py)
  - 自底向上归并让有序段每轮翻倍。整个过程只改动链表连接，可以同时实现 O(n log n) 时间和常数辅助空间。
- 快慢指针递归归并　[Java](../algo-library/src/main/resources/lessons/sort-list-rec.algo) · [C++](../algo-library/src/main/resources/cpp/sort-list-rec.cpp) · [Python](../algo-library/src/main/resources/python/sort-list-rec.py)
- 节点数组排序接回　[Java](../algo-library/src/main/resources/lessons/sort-list-array.algo) · [C++](../algo-library/src/main/resources/cpp/sort-list-array.cpp) · [Python](../algo-library/src/main/resources/python/sort-list-array.py)

## 有限状态机

[返回分类索引](#分类索引)

**CT 54 · 135 次**　[8 · 字符串转换整数 (atoi)](https://leetcode.cn/problems/string-to-integer-atoi/)　·　中等　·　新增　·　[题目与示例](QUESTIONS.md#054-字符串转换整数-atoi)

- **最优解**　有限状态机与饱和截断　[Java](../algo-library/src/main/resources/lessons/atoi-state.algo) · [C++](../algo-library/src/main/resources/cpp/atoi-state.cpp) · [Python](../algo-library/src/main/resources/python/atoi-state.py)
  - 逐字符转移只需要固定的状态和计数，线性时间、常数空间。普通分段扫描也同阶，这里选状态表以明确符号、空格和非法字符的边界。
- 单次扫描与乘加前溢出检查　[Java](../algo-library/src/main/resources/lessons/parse-int.algo) · [C++](../algo-library/src/main/resources/cpp/parse-int.cpp) · [Python](../algo-library/src/main/resources/python/parse-int.py)

## 原地哈希

[返回分类索引](#分类索引)

**CT 57 · 116 次**　[41 · 缺失的第一个正数](https://leetcode.cn/problems/first-missing-positive/)　·　困难　·　[题目与示例](QUESTIONS.md#057-缺失的第一个正数)　·　[代码随想录](https://programmercarl.com/hot100/0041.first-missing-positive.html)

- **最优解**　原地按值归位　[Java](../algo-library/src/main/resources/lessons/first-missing.algo) · [C++](../algo-library/src/main/resources/cpp/first-missing.cpp) · [Python](../algo-library/src/main/resources/python/first-missing.py)
  - 缺失值必在 1 到 n+1 之间。把有效数字直接放到对应下标，每次成功交换至少归位一个数，线性时间且不另开集合。
- 下标符号标记　[Java](../algo-library/src/main/resources/lessons/first-missing-sign.algo) · [C++](../algo-library/src/main/resources/cpp/first-missing-sign.cpp) · [Python](../algo-library/src/main/resources/python/first-missing-sign.py)
- 正数哈希集合　[Java](../algo-library/src/main/resources/lessons/first-missing-set.algo) · [C++](../algo-library/src/main/resources/cpp/first-missing-set.cpp) · [Python](../algo-library/src/main/resources/python/first-missing-set.py)

## 拒绝采样

[返回分类索引](#分类索引)

**CT 68 · 97 次**　[470 · 用 Rand7() 实现 Rand10()](https://leetcode.cn/problems/implement-rand10-using-rand7/)　·　中等　·　新增　·　[题目与示例](QUESTIONS.md#068-用-rand7-实现-rand10)

- **最优解**　余数回收的等概率拒绝采样　[Java](../algo-library/src/main/resources/lessons/rand10.algo) · [C++](../algo-library/src/main/resources/cpp/rand10.cpp) · [Python](../algo-library/src/main/resources/python/rand10.py)
  - 复用前一轮未被接受的均匀状态，再引入新的七进制数位。三种方案都均匀，这个版本平均只需约 2.1933 次 rand7 调用。
- 四十九取四十　[Java](../algo-library/src/main/resources/lessons/rand10-basic.algo) · [C++](../algo-library/src/main/resources/cpp/rand10-basic.cpp) · [Python](../algo-library/src/main/resources/python/rand10-basic.py)
- 独立生成奇偶组和组内位置　[Java](../algo-library/src/main/resources/lessons/rand10-bits.algo) · [C++](../algo-library/src/main/resources/cpp/rand10-bits.cpp) · [Python](../algo-library/src/main/resources/python/rand10-bits.py)

## 前缀和与哈希

[返回分类索引](#分类索引)

**CT 77 · 85 次**　[560 · 和为 K 的子数组](https://leetcode.cn/problems/subarray-sum-equals-k/)　·　中等　·　[题目与示例](QUESTIONS.md#077-和为-k-的子数组)　·　[代码随想录](https://programmercarl.com/hot100/0560.subarray-sum-equals-k.html)

- **最优解**　前缀和出现次数表　[Java](../algo-library/src/main/resources/lessons/subarray-k.algo) · [C++](../algo-library/src/main/resources/cpp/subarray-k.cpp) · [Python](../algo-library/src/main/resources/python/subarray-k.py)
  - 每次只查询比当前前缀少 k 的历史前缀有多少个。期望线性时间，重复前缀和负数都能直接处理。
- 枚举起点滚动求和　[Java](../algo-library/src/main/resources/lessons/subarray-enum.algo) · [C++](../algo-library/src/main/resources/cpp/subarray-enum.cpp) · [Python](../algo-library/src/main/resources/python/subarray-enum.py)

## 基数排序

[返回分类索引](#分类索引)

**CT 78 · 85 次**　[179 · 最大数](https://leetcode.cn/problems/largest-number/)　·　中等　·　新增　·　[题目与示例](QUESTIONS.md#078-最大数)

- **最优解**　拼接顺序与循环数字稳定基数排序　[Java](../algo-library/src/main/resources/lessons/largest-number.algo) · [C++](../algo-library/src/main/resources/cpp/largest-number.cpp) · [Python](../algo-library/src/main/resources/python/largest-number.py)
  - 本题每个整数的十进制位数有小上界。按循环数字做稳定的分位排序，可把逐对拼接比较改为有限轮线性分桶，代价是额外缓冲。
- 按拼接优先级比较排序　[Java](../algo-library/src/main/resources/lessons/largest-sort.algo) · [C++](../algo-library/src/main/resources/cpp/largest-sort.cpp) · [Python](../algo-library/src/main/resources/python/largest-sort.py)

## 矩阵搜索

[返回分类索引](#分类索引)

**CT 81 · 85 次**　[240 · 搜索二维矩阵 II](https://leetcode.cn/problems/search-a-2d-matrix-ii/)　·　中等　·　[题目与示例](QUESTIONS.md#081-搜索二维矩阵-ii)　·　[代码随想录](https://programmercarl.com/hot100/0240.search-a-2d-matrix-ii.html)

- **最优解**　从右上角排除行列　[Java](../algo-library/src/main/resources/lessons/search-matrix-ii.algo) · [C++](../algo-library/src/main/resources/cpp/search-matrix-ii.cpp) · [Python](../algo-library/src/main/resources/python/search-matrix-ii.py)
  - 在右上角比较一次就能排除一整行或一整列。两边各至多走完一次，时间为行数加列数，额外空间为常数。
- 逐行二分　[Java](../algo-library/src/main/resources/lessons/matrix-rows.algo) · [C++](../algo-library/src/main/resources/cpp/matrix-rows.cpp) · [Python](../algo-library/src/main/resources/python/matrix-rows.py)
- 按中列分治　[Java](../algo-library/src/main/resources/lessons/matrix-split.algo) · [C++](../algo-library/src/main/resources/cpp/matrix-split.cpp) · [Python](../algo-library/src/main/resources/python/matrix-split.py)

## 字典树与动态规划

[返回分类索引](#分类索引)

**CT 92 · 72 次**　[139 · 单词拆分](https://leetcode.cn/problems/word-break/)　·　中等　·　[题目与示例](QUESTIONS.md#092-单词拆分)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/0139-word-break.html)

- **最优解**　字典树匹配可达前缀　[Java](../algo-library/src/main/resources/lessons/word-break-trie.algo) · [C++](../algo-library/src/main/resources/cpp/word-break-trie.cpp) · [Python](../algo-library/src/main/resources/python/word-break-trie.py)
  - 字典共享前缀时，从每个可达位置只需沿一条树路径匹配，直到失配或遇到最长词边界。建树多占空间，但避免逐词重复比对。
- 有效前缀可达性　[Java](../algo-library/src/main/resources/lessons/word-break.algo) · [C++](../algo-library/src/main/resources/cpp/word-break.cpp) · [Python](../algo-library/src/main/resources/python/word-break.py)
- 可达位置广搜　[Java](../algo-library/src/main/resources/lessons/word-break-bfs.algo) · [C++](../algo-library/src/main/resources/cpp/word-break-bfs.cpp) · [Python](../algo-library/src/main/resources/python/word-break-bfs.py)

## 拓扑排序

[返回分类索引](#分类索引)

**CT 94 · 71 次**　[207 · 课程表](https://leetcode.cn/problems/course-schedule/)　·　中等　·　[题目与示例](QUESTIONS.md#094-课程表)　·　[代码随想录](https://programmercarl.com/algo/other/0207-course-schedule.html)

- **最优解**　入度队列拓扑排序　[Java](../algo-library/src/main/resources/lessons/courses-kahn.algo) · [C++](../algo-library/src/main/resources/cpp/courses-kahn.cpp) · [Python](../algo-library/src/main/resources/python/courses-kahn.py)
  - 每门课入队至多一次，每条依赖只消除一次。与三色搜索同为线性时间，入度队列能直接展示哪些课已就绪，也避开递归深度。
- 三色深度优先判环　[Java](../algo-library/src/main/resources/lessons/courses.algo) · [C++](../algo-library/src/main/resources/cpp/courses.cpp) · [Python](../algo-library/src/main/resources/python/courses.py)

## 后缀自动机

[返回分类索引](#分类索引)

**CT 95 · 71 次**　[718 · 最长重复子数组](https://leetcode.cn/problems/maximum-length-of-repeated-subarray/)　·　中等　·　新增　·　[题目与示例](QUESTIONS.md#095-最长重复子数组)　·　[代码随想录](https://programmercarl.com/algo/dynamic-programming/0718-maximum-length-of-repeated-subarray.html)

- **最优解**　短数组建后缀自动机，长数组线性匹配　[Java](../algo-library/src/main/resources/lessons/repeated-subarray.algo) · [C++](../algo-library/src/main/resources/cpp/repeated-subarray.cpp) · [Python](../algo-library/src/main/resources/python/repeated-subarray.py)
  - 值域固定为 0 到 100 时，在较短数组上建后缀自动机后，匹配另一数组的总时间为线性。转移表的常数开销较大，短输入也可用滚动表。
- 滚动最长公共后缀　[Java](../algo-library/src/main/resources/lessons/repeat-table.algo) · [C++](../algo-library/src/main/resources/cpp/repeat-table.cpp) · [Python](../algo-library/src/main/resources/python/repeat-table.py)
- 滑动对齐连续计数　[Java](../algo-library/src/main/resources/lessons/repeat-diagonal.algo) · [C++](../algo-library/src/main/resources/cpp/repeat-diagonal.cpp) · [Python](../algo-library/src/main/resources/python/repeat-diagonal.py)
- 二分长度与滚动哈希核验　[Java](../algo-library/src/main/resources/lessons/repeat-hash.algo) · [C++](../algo-library/src/main/resources/cpp/repeat-hash.cpp) · [Python](../algo-library/src/main/resources/python/repeat-hash.py)

## 表达式求值

[返回分类索引](#分类索引)

**CT 96 · 70 次**　[227 · 基本计算器 II](https://leetcode.cn/problems/basic-calculator-ii/)　·　中等　·　新增　·　[题目与示例](QUESTIONS.md#096-基本计算器-ii)

- **最优解**　单次扫描与延迟结算末项　[Java](../algo-library/src/main/resources/lessons/calculator-ii.algo) · [C++](../algo-library/src/main/resources/cpp/calculator-ii.cpp) · [Python](../algo-library/src/main/resources/python/calculator-ii.py)
  - 表达式只有两层优先级且不含括号。保留一个可继续乘除的活动项就足够，所有字符只向前读，额外空间为常数。
- 按优先级先算乘除　[Java](../algo-library/src/main/resources/lessons/calc-stack.algo) · [C++](../algo-library/src/main/resources/cpp/calc-stack.cpp) · [Python](../algo-library/src/main/resources/python/calc-stack.py)
- 递归下降解析　[Java](../algo-library/src/main/resources/lessons/calc-parser.algo) · [C++](../algo-library/src/main/resources/cpp/calc-parser.cpp) · [Python](../algo-library/src/main/resources/python/calc-parser.py)

## 摩尔投票

[返回分类索引](#分类索引)

**CT 100 · 68 次**　[169 · 多数元素](https://leetcode.cn/problems/majority-element/)　·　简单　·　[题目与示例](QUESTIONS.md#100-多数元素)　·　[代码随想录](https://programmercarl.com/hot100/0169.majority-element.html)

- **最优解**　摩尔投票　[Java](../algo-library/src/main/resources/lessons/majority-element.algo) · [C++](../algo-library/src/main/resources/cpp/majority-element.cpp) · [Python](../algo-library/src/main/resources/python/majority-element.py)
  - 题设保证严格多数存在，成对抵消不同值后仍会留下多数元素。一次扫描只需一个候选和一个计数器。
- 哈希统计票数　[Java](../algo-library/src/main/resources/lessons/majority-map.algo) · [C++](../algo-library/src/main/resources/cpp/majority-map.cpp) · [Python](../algo-library/src/main/resources/python/majority-map.py)
- 排序后取中位数　[Java](../algo-library/src/main/resources/lessons/majority-sort.algo) · [C++](../algo-library/src/main/resources/cpp/majority-sort.cpp) · [Python](../algo-library/src/main/resources/python/majority-sort.py)
- 分治合并多数候选　[Java](../algo-library/src/main/resources/lessons/majority-divide.algo) · [C++](../algo-library/src/main/resources/cpp/majority-divide.cpp) · [Python](../algo-library/src/main/resources/python/majority-divide.py)
