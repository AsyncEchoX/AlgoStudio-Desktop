from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def longestConsecutive(self,root):  # @10
        state=self.visit(root)  # @11
        return state[2]  # @12
    def visit(self,node):  # @14
        if not node:  # @15
            return [0,0,0]  # @16
        state=[1,1,1]  # @18
        kids=[node.left,node.right]  # @19
        for child in kids:  # @20
            if child:  # @21
                part=self.visit(child)  # @22
                state[2]=max(state[2],part[2])  # @23
                delta=child.val-node.val  # @24
                if abs(delta)==1:  # @25
                    k=0 if delta==1 else 1  # @26
                    state[k]=max(state[k],1+part[k])  # @27
        span=state[0]+state[1]-1  # @31
        state[2]=max(state[2],span)  # @32
        return state  # @33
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
            data.range(data.integer(token), -30000, 30000)
    return s.longestConsecutive(root)
