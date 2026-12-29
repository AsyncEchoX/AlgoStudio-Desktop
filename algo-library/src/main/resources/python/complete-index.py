from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def isCompleteTree(self, root: TreeNode | None) -> bool:  # @10
        size = self.count(root)  # @11
        valid = self.checkIndex(root, 1, size)  # @12
        return valid  # @13

    def count(self, node: TreeNode | None) -> int:  # @16
        if node is None:  # @17
            return 0  # @18
        left = self.count(node.left)  # @20
        right = self.count(node.right)  # @21
        return 1 + left + right  # @22

    def checkIndex(self, node: TreeNode | None, pos: int, size: int) -> bool:  # @25
        if node is None:  # @26
            return True  # @27
        if pos > size:  # @29
            return False  # @30
        ok = self.checkIndex(node.left, pos * 2, size)  # @32
        if not ok:  # @33
            return False  # @34
        ok = self.checkIndex(node.right, pos * 2 + 1, size)  # @36
        return ok  # @37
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
    return s.isCompleteTree(root)
