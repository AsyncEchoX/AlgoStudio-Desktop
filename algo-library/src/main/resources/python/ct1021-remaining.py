from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def sufficientSubset(self,root,limit):  # @10
        kept=self.visit(root,limit)  # @11
        return kept  # @12
    def visit(self,root,limit):  # @14
        if not root:  # @15
            return None  # @16
        if not root.left and not root.right:  # @18
            return root if root.val>=limit else None  # @19
        need=limit-root.val  # @21
        root.left=self.visit(root.left,need)  # @22
        root.right=self.visit(root.right,need)  # @23
        if not root.left and not root.right:  # @24
            return None  # @25
        return root  # @27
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
            data.range(data.integer(token), -100000, 100000)
    limit=data.range(data.num(),-1000000,1000000)
    result=s.sufficientSubset(root,limit)
    out=[]
    nodes=[result]
    for v in nodes:
        out.append(v.val if v else None)
        if v:
            nodes.extend([v.left,v.right])
    while out and out[-1] is None:
        out.pop()
    return out
