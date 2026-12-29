from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def longestUnivaluePath(self, root: TreeNode | None) -> int:  # @10
        best = [0] * 1  # @11
        longest = self.extend(root, best)  # @12
        return best[0]  # @13

    def extend(self, node: TreeNode | None, best: list[int]) -> int:  # @16
        if node is None:  # @17
            return 0  # @18
        left = self.extend(node.left, best)  # @20
        right = self.extend(node.right, best)  # @21
        first = left + 1 if node.left is not None and node.left.val == node.val else 0  # @22
        second = right + 1 if node.right is not None and node.right.val == node.val else 0  # @23
        best[0] = max(best[0], first + second)  # @24
        return max(first, second)  # @25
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
    return s.longestUnivaluePath(root)
