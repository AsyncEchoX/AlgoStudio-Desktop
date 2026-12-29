from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def pathSum(self, root: TreeNode | None, target: int) -> int:  # @10
        result = self.pathSumRec(root, target)  # @11
        return result  # @12

    def pathSumRec(self, root: TreeNode | None, target: int) -> int:  # @15
        if root is None:  # @16
            return 0  # @17
        result = self.count(root, target)  # @19
        result += self.pathSumRec(root.left, target)  # @20
        result += self.pathSumRec(root.right, target)  # @21
        return result  # @22

    def count(self, node: TreeNode | None, remain: int) -> int:  # @25
        if node is None:  # @26
            return 0  # @27
        remain -= node.val  # @29
        hits = 1 if remain == 0 else 0  # @30
        hits += self.count(node.left, remain)  # @31
        hits += self.count(node.right, remain)  # @32
        return hits  # @33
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
    target = data.num()
    return s.pathSum(root, target)
