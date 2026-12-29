from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def constructFromPrePost(self, pre: list[int], post: list[int]) -> TreeNode | None:  # @10
        where = {}  # @11
        for i in range(len(post)):  # @12
            where[post[i]] = i  # @13
        root = self.build(pre, where, 0, 0, len(pre))  # @15
        return root  # @16

    def build(self, pre: list[int], where: dict[int, int], start: int, offset: int, size: int) -> TreeNode | None:  # @19
        if size == 0:  # @20
            return None  # @21
        root = Solution.TreeNode(pre[start])  # @23
        if size > 1:  # @24
            leftSize = where[pre[start + 1]] - offset + 1  # @25
            root.left = self.build(pre, where, start + 1, offset, leftSize)  # @26
            root.right = self.build(pre, where, start + 1 + leftSize, offset + leftSize, size - 1 - leftSize)  # @27
        return root  # @29
# %%
def solve(data, s):
    pre = data.ints()
    post = data.ints()
    data.check(0 <= len(pre) and len(pre) <= 30, "pre 长度应在 0 到 30 之间。")
    for item in pre:
        data.check(-1000000 <= item and item <= 1000000, "pre 每个值应在 -1000000 至 1000000 之间。")
    data.check(len(pre) == len(post), "两个遍历长度必须一样。")
    unique = set()
    counts = [0] * (len(pre))
    parents = []
    indexIn = 0
    for iIn in range(len(pre)):
        data.check(pre[iIn] not in unique, "节点值必须互异。")
        unique.add(pre[iIn])
        if iIn > 0:
            data.check(len(parents) > 0, "只能有一棵树。")
            parentIn = parents[-1]
            counts[parentIn] += 1
            data.check(counts[parentIn] <= 2, "二叉树节点最多有两个孩子。")
        parents.append(iIn)
        while len(parents) > 0 and indexIn < len(post) and post[indexIn] == pre[parents[-1]]:
            parents.pop()
            indexIn += 1
    data.check(indexIn == len(post), "无法同时匹配前序和后序。")
    result = []
    level = deque([s.constructFromPrePost(pre, post)])
    while level:
        node = level.popleft()
        if not node:
            result.append("null")
        else:
            data.check(len(result) <= 512, "返回的结构不是树。")
            result.append(str(node.val))
            level.extend((node.left, node.right))
    while result and result[-1] == "null":
        result.pop()
    return result
