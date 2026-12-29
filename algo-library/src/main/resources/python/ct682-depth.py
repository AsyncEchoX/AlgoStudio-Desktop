from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def largestValues(self,root):  # @10
        out = []  # @11
        if root is None:  # @12
            return out  # @13
        self.visit(root,0,out)  # @15
        return out  # @16
    def visit(self,node,depth,out):  # @18
        if node is None:  # @19
            return  # @20
        if depth == len(out):  # @22
            out.append(node.val)  # @23
        else:  # @24
            out[depth] = max(out[depth],node.val)  # @25
        self.visit(node.left,depth+1,out)  # @27
        self.visit(node.right,depth+1,out)  # @28
        return  # @29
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
    return s.largestValues(root)
