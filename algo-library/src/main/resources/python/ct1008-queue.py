from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def sumRootToLeaf(self,root):  # @10
        total = 0  # @11
        q = deque()  # @12
        values = deque()  # @13
        if root:  # @14
            q.append(root)  # @15
            values.append(root.val)  # @16
        while q:  # @18
            node = q.popleft()  # @19
            value = values.popleft()  # @20
            if not node.left and not node.right:  # @21
                total += value  # @22
            if node.left:  # @24
                q.append(node.left)  # @25
                values.append(2*value+node.left.val)  # @26
            if node.right:  # @28
                q.append(node.right)  # @29
                values.append(2*value+node.right.val)  # @30
        return total  # @33
# %%
def solve(data, s):
    rootTokens = data.words()
    data.check(len(rootTokens) <= 31, "每棵树最多 31 个位置。")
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
            data.range(data.integer(token), 0, 1)
    return s.sumRootToLeaf(root)
