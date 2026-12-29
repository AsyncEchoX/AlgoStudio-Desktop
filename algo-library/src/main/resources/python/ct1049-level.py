from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def isCousins(self,root,x,y):  # @10
        if root.val==x or root.val==y:  # @11
            return False  # @12
        q=deque()  # @14
        q.append(root)  # @15
        while q:  # @16
            width=len(q)  # @17
            px=None  # @18
            py=None  # @19
            for i in range(width):  # @20
                node=q.popleft()  # @21
                kids=[node.left,node.right]  # @22
                for child in kids:  # @23
                    if child:  # @24
                        if child.val==x:  # @25
                            px=node  # @26
                        if child.val==y:  # @28
                            py=node  # @29
                        q.append(child)  # @31
            if px or py:  # @35
                return px is not None and py is not None and px is not py  # @36
        return False  # @39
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
