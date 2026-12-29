from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def verticalOrder(self, root):  # @10
        result = []  # @11
        if not root:  # @12
            return result  # @13
        nodes = []  # @15
        cols = []  # @16
        nodes.append(root)  # @17
        cols.append(0)  # @18
        lo = hi = 0  # @19
        buckets = {}  # @20
        for i, _ in enumerate(nodes):  # @21
            node = nodes[i]  # @22
            col = cols[i]  # @23
            buckets.setdefault(col, []).append(node.val)  # @24
            lo = min(lo, col)  # @25
            hi = max(hi, col)  # @26
            if node.left:  # @27
                nodes.append(node.left)  # @28
                cols.append(col - 1)  # @29
            if node.right:  # @31
                nodes.append(node.right)  # @32
                cols.append(col + 1)  # @33
        for c in range(lo, hi + 1):  # @36
            result.append(buckets[c])  # @37
        return result  # @39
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
            data.range(data.integer(token), -1000, 1000)
    return s.verticalOrder(root)
