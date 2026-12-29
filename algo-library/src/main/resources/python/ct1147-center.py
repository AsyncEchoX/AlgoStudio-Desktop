from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def longestConsecutive(self,root):  # @10
        if not root:  # @11
            return 0  # @12
        best=1  # @14
        q=deque()  # @15
        q.append(root)  # @16
        while q:  # @17
            node=q.popleft()  # @18
            down=self.arm(node,-1)  # @19
            up=self.arm(node,1)  # @20
            best=max(best,down+up-1)  # @21
            if node.left:  # @22
                q.append(node.left)  # @23
            if node.right:  # @25
                q.append(node.right)  # @26
        return best  # @29
    def arm(self,node,step):  # @31
        length=1  # @32
        if node.left and node.left.val-node.val==step:  # @33
            nxt=self.arm(node.left,step)  # @34
            length=max(length,nxt+1)  # @35
        if node.right and node.right.val-node.val==step:  # @37
            nxt=self.arm(node.right,step)  # @38
            length=max(length,nxt+1)  # @39
        return length  # @41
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
