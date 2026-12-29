from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def averageOfLevels(self,root):  # @10
        out = []  # @11
        if not root:  # @12
            return out  # @13
        sums = []  # @15
        counts = []  # @16
        h = self.visit(root,0,sums,counts)  # @17
        for i in range(h):  # @18
            mean = sums[i]/counts[i]  # @19
            out.append(mean)  # @20
        return out  # @22
    def visit(self,node,d,sums,counts):  # @24
        if not node:  # @25
            return 0  # @26
        if d==len(sums):  # @28
            sums.append(0)  # @29
            counts.append(0)  # @30
        sums[d] += node.val  # @32
        counts[d] += 1  # @33
        left = self.visit(node.left,d+1,sums,counts)  # @34
        right = self.visit(node.right,d+1,sums,counts)  # @35
        return max(left,right)+1  # @36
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
    return s.averageOfLevels(root)
