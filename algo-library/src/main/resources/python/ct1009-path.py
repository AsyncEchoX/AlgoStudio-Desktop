from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def smallestFromLeaf(self,root):  # @10
        best = [""]  # @11
        path = []  # @12
        leaves = self.visit(root,path,best)  # @13
        return best[0]  # @14
    def visit(self,node,path,best):  # @16
        if not node:  # @17
            return 0  # @18
        ch = chr(ord("a")+node.val)  # @20
        path.append(ch)  # @21
        leaves = 1  # @22
        if not node.left and not node.right:  # @23
            candidate = "".join(reversed(path))  # @24
            if not best[0] or candidate<best[0]:  # @25
                best[0] = candidate  # @26
        else:  # @28
            leaves = self.visit(node.left,path,best)  # @29
            leaves += self.visit(node.right,path,best)  # @30
        path.pop()  # @32
        return leaves  # @33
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
            data.range(data.integer(token), 0, 25)
    return s.smallestFromLeaf(root)
