from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def rob(self, root: TreeNode | None) -> int:  # @10
        dp = self.collect(root)  # @11
        return max(dp[0], dp[1])  # @12

    def collect(self, node: TreeNode | None) -> list[int]:  # @15
        if node is None:  # @16
            return [0, 0]  # @17
        left = self.collect(node.left)  # @19
        right = self.collect(node.right)  # @20
        skip = max(left[0], left[1]) + max(right[0], right[1])  # @21
        take = node.val + left[0] + right[0]  # @22
        return [skip, take]  # @23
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
    nodesIn = []
    if root is not None:
        nodesIn.append(root)
    while len(nodesIn) > 0:
        vIn = nodesIn[-1]
        nodesIn.pop()
        data.check(0 <= vIn.val and vIn.val <= 10000, "金额应在零到一万之间。")
        if vIn.left is not None:
            nodesIn.append(vIn.left)
        if vIn.right is not None:
            nodesIn.append(vIn.right)
    return s.rob(root)
