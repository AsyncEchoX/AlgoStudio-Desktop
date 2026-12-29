from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def btreeGameWinningMove(self,root,n,x):  # @10
        sides=[0,0]  # @11
        total=self.visit(root,x,sides)  # @12
        outside=total-1-sides[0]-sides[1]  # @13
        best=max(outside,max(sides))  # @14
        return 2*best>n  # @15
    def visit(self,node,x,sides):  # @17
        if not node:  # @18
            return 0  # @19
        left=self.visit(node.left,x,sides)  # @21
        right=self.visit(node.right,x,sides)  # @22
        if node.val==x:  # @23
            sides[0]=left  # @24
            sides[1]=right  # @25
        return left+right+1  # @27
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
            data.range(data.integer(token), 1, 63)
    vals=[data.integer(tok) for tok in rootTokens if tok!="null"]
    n=len(vals)
    data.check(n%2==1 and set(vals)==set(range(1,n+1)),"节点数须为奇数，编号为 1 至节点数且无重复。")
    return s.btreeGameWinningMove(root,n,data.range(data.num(),1,n))
