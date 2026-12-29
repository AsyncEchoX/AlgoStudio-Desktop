from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def distributeCoins(self,root):  # @10
        moves=[0]  # @11
        net=self.visit(root,moves)  # @12
        return moves[0]  # @13
    def visit(self,node,moves):  # @15
        if not node:  # @16
            return 0  # @17
        left=self.visit(node.left,moves)  # @19
        right=self.visit(node.right,moves)  # @20
        moves[0]+=abs(left)+abs(right)  # @21
        net=node.val-1+left+right  # @22
        return net  # @23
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
            data.range(data.integer(token), 0, 63)
    data.check(sum(data.integer(a)-1 for a in rootTokens if a!="null")==0,"硬币总数应等于节点数。")
    return s.distributeCoins(root)
