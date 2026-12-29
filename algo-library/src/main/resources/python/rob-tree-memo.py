from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def rob(self, root: TreeNode | None) -> int:  # @10
        memo = {}  # @11
        result = self.best(root, memo)  # @12
        return result  # @13

    def best(self, node: TreeNode | None, memo: dict[TreeNode | None, int]) -> int:  # @16
        if node is None:  # @17
            return 0  # @18
        if node in memo:  # @20
            return memo[node]  # @21
        take = node.val  # @23
        if node.left is not None:  # @24
            take += self.best(node.left.left, memo)  # @25
            take += self.best(node.left.right, memo)  # @26
        if node.right is not None:  # @28
            take += self.best(node.right.left, memo)  # @29
            take += self.best(node.right.right, memo)  # @30
        skip = self.best(node.left, memo)  # @32
        skip += self.best(node.right, memo)  # @33
        memo[node] = max(skip, take)  # @34
        return memo[node]  # @35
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
