from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def minCameraCover(self, root):  # @10
        count = [0]  # @11
        state = self.visit(root, count)  # @12
        if state == 0:  # @13
            count[0] += 1  # @14
        return count[0]  # @16

    def visit(self, node, count):  # @19
        if not node:  # @20
            return 2  # @21
        a = self.visit(node.left, count)  # @23
        b = self.visit(node.right, count)  # @24
        if a == 0 or b == 0:  # @25
            count[0] += 1  # @26
            return 1  # @27
        state = 2 if a == 1 or b == 1 else 0  # @29
        return state  # @30
# %%
def solve(data, s):
    rootTokens = data.words()
    data.check(len(rootTokens) <= 63, "每棵树最多 63 个位置。")
    root = None if not rootTokens or rootTokens[0] == "null" else Solution.TreeNode(data.integer(rootTokens[0]))
    rootQueue = deque([root]) if root else deque()
    rootIndex = 1
    while rootIndex < len(rootTokens) and rootQueue:
        rootParent = rootQueue.popleft()
        for rootSide in range(2):
            if rootIndex == len(rootTokens):
                break
            rootToken = rootTokens[rootIndex]
            rootIndex += 1
            if rootToken == "null":
                continue
            rootChild = Solution.TreeNode(data.integer(rootToken))
            if rootSide == 0:
                rootParent.left = rootChild
            else:
                rootParent.right = rootChild
            rootQueue.append(rootChild)
    data.check(all(v == "null" for v in rootTokens[rootIndex:]), "树中有节点缺少父节点。")
    for token in rootTokens:
        if token != "null":
            data.range(data.integer(token), 0, 0)
    return s.minCameraCover(root)
