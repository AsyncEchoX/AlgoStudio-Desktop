from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def constructFromPrePost(self, pre: list[int], post: list[int]) -> TreeNode | None:  # @10
        if len(pre) == 0:  # @11
            return None  # @12
        root = Solution.TreeNode(pre[0])  # @14
        stack = []  # @15
        stack.append(root)  # @16
        pos = 0  # @17
        for i in range(1, len(pre)):  # @18
            parent = stack[-1]  # @19
            child = Solution.TreeNode(pre[i])  # @20
            if parent.left is None:  # @21
                parent.left = child  # @22
            else:  # @23
                parent.right = child  # @24
            stack.append(child)  # @26
            while len(stack) > 0 and stack[-1].val == post[pos]:  # @27
                stack.pop()  # @28
                pos += 1  # @29
        return root  # @32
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
