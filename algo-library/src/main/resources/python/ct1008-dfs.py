from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def sumRootToLeaf(self,root):  # @10
        total = self.visit(root,0)  # @11
        return total  # @12
    def visit(self,node,prefix):  # @14
        if not node:  # @15
            return 0  # @16
        value = (prefix<<1)|node.val  # @18
        if not node.left and not node.right:  # @19
            return value  # @20
        left = self.visit(node.left,value)  # @22
        right = self.visit(node.right,value)  # @23
        return left+right  # @24
# %%
def solve(data, s):
    rootTokens = data.words()
    data.check(len(rootTokens) <= 31, "每棵树最多 31 个位置。")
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
            data.range(data.integer(token), 0, 1)
    return s.sumRootToLeaf(root)
