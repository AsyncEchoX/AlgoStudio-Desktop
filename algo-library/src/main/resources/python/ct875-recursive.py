from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def tree2str(self,root):  # @10
        out = []  # @11
        if not root:  # @12
            return ""  # @13
        size = self.visit(root,out)  # @15
        return "".join(out)  # @16
    def visit(self,node,out):  # @18
        size = 1  # @19
        out.append(str(node.val))  # @20
        if node.left or node.right:  # @21
            out.append("(")  # @22
            if node.left:  # @23
                size += self.visit(node.left,out)  # @24
            out.append(")")  # @26
        if node.right:  # @28
            out.append("(")  # @29
            size += self.visit(node.right,out)  # @30
            out.append(")")  # @31
        return size  # @33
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
            data.range(data.integer(token), -1000, 1000)
    return s.tree2str(root)
