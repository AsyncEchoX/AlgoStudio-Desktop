from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def printTree(self,root):  # @10
        h = 0  # @11
        q = deque()  # @12
        if root:  # @13
            q.append(root)  # @14
        while q:  # @16
            h += 1  # @17
            for k in range(len(q),0,-1):  # @18
                v = q.popleft()  # @19
                if v.left:  # @20
                    q.append(v.left)  # @21
                if v.right:  # @23
                    q.append(v.right)  # @24
        w = (1<<h)-1  # @28
        grid = []  # @29
        for r in range(h):  # @30
            grid.append([""]*w)  # @31
        placed = self.visit(root,0,0,w-1,grid)  # @33
        out = []  # @34
        for row in grid:  # @35
            out.append(row)  # @36
        return out  # @38
    def visit(self,node,r,l,end,grid):  # @40
        if not node:  # @41
            return 0  # @42
        mid = (l+end)//2  # @44
        grid[r][mid] = str(node.val)  # @45
        a = self.visit(node.left,r+1,l,mid-1,grid)  # @46
        b = self.visit(node.right,r+1,mid+1,end,grid)  # @47
        return a+b+1  # @48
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
            data.range(data.integer(token), -99, 99)
    todo=[root] if root else []
    depth=0
    while todo:
        depth+=1
        data.check(depth<=5,"课堂树高至多五层。")
        todo=[child for v in todo for child in (v.left,v.right) if child]
    return [[x or "_" for x in row] for row in s.printTree(root)]
