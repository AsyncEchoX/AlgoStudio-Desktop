from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def isCousins(self,root,x,y):  # @10
        depth=[0,0]  # @11
        parent=[0,0]  # @12
        count=self.visit(root,0,0,x,y,depth,parent)  # @13
        return count==2 and depth[0]==depth[1] and parent[0]!=parent[1]  # @14
    def visit(self,node,d,prev,x,y,depth,parent):  # @16
        if not node:  # @17
            return 0  # @18
        count=0  # @20
        if node.val==x or node.val==y:  # @21
            i=0 if node.val==x else 1  # @22
            depth[i]=d  # @23
            parent[i]=prev  # @24
            count=1  # @25
        count+=self.visit(node.left,d+1,node.val,x,y,depth,parent)  # @27
        count+=self.visit(node.right,d+1,node.val,x,y,depth,parent)  # @28
        return count  # @29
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
            data.range(data.integer(token), 1, 100)
    vals=[data.integer(v) for v in rootTokens if v!="null"]
    data.check(len(set(vals))==len(vals),"节点值不能重复。")
    x=data.num()
    y=data.num()
    data.check(x!=y and x in vals and y in vals,"两个目标应不同且都存在。")
    return s.isCousins(root,x,y)
