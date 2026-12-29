from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def mergeTrees(self, a: TreeNode | None, b: TreeNode | None) -> TreeNode | None:  # @10
        result = self.mergeTreesRec(a, b)  # @11
        return result  # @12

    def mergeTreesRec(self, a: TreeNode | None, b: TreeNode | None) -> TreeNode | None:  # @15
        if a is None:  # @16
            return b  # @17
        if b is None:  # @19
            return a  # @20
        a.val += b.val  # @22
        a.left = self.mergeTreesRec(a.left, b.left)  # @23
        a.right = self.mergeTreesRec(a.right, b.right)  # @24
        return a  # @25
# %%
def solve(data, s):
    aTokens = data.words()
    data.check(len(aTokens) <= 63, "每棵树最多 63 个位置。")
    a = None if not aTokens or aTokens[0] == "null" else Solution.TreeNode(data.integer(aTokens[0]))
    aQueue = deque([a]) if a else deque()
    aIndex = 1
    while aIndex < len(aTokens) and aQueue:
        aParent = aQueue.popleft()
        for aSide in range(2):
            if aIndex == len(aTokens):
                break
            aToken = aTokens[aIndex]
            aIndex += 1
            if aToken == "null":
                continue
            aChild = Solution.TreeNode(data.integer(aToken))
            if aSide == 0:
                aParent.left = aChild
            else:
                aParent.right = aChild
            aQueue.append(aChild)
    data.check(all(v == "null" for v in aTokens[aIndex:]), "树中有节点缺少父节点。")
    bTokens = data.words()
    data.check(len(bTokens) <= 63, "每棵树最多 63 个位置。")
    b = None if not bTokens or bTokens[0] == "null" else Solution.TreeNode(data.integer(bTokens[0]))
    bQueue = deque([b]) if b else deque()
    bIndex = 1
    while bIndex < len(bTokens) and bQueue:
        bParent = bQueue.popleft()
        for bSide in range(2):
            if bIndex == len(bTokens):
                break
            bToken = bTokens[bIndex]
            bIndex += 1
            if bToken == "null":
                continue
            bChild = Solution.TreeNode(data.integer(bToken))
            if bSide == 0:
                bParent.left = bChild
            else:
                bParent.right = bChild
            bQueue.append(bChild)
    data.check(all(v == "null" for v in bTokens[bIndex:]), "树中有节点缺少父节点。")
    allNodes = []
    if a is not None:
        allNodes.append(a)
    if b is not None:
        allNodes.append(b)
    while len(allNodes) > 0:
        nodeIn = allNodes[-1]
        allNodes.pop()
        data.check(-1000000 <= nodeIn.val and nodeIn.val <= 1000000, "节点值的绝对值不超过一百万。")
        if nodeIn.left is not None:
            allNodes.append(nodeIn.left)
        if nodeIn.right is not None:
            allNodes.append(nodeIn.right)
    result = []
    level = deque([s.mergeTrees(a, b)])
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
