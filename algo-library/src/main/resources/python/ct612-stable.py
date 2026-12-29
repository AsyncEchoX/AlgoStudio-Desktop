from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def verticalOrder(self, root):  # @10
        items = {}  # @11
        self.visit(root, 0, 0, items)  # @12
        result = []  # @13
        for bucket in (items[k] for k in sorted(items)):  # @14
            bucket.sort(key=lambda item: item[0])  # @15
            values = []  # @16
            for pair in bucket:  # @17
                values.append(pair[1])  # @18
            result.append(values)  # @20
        return result  # @22

    def visit(self, node, col, row, items):  # @25
        if not node:  # @26
            return  # @27
        items.setdefault(col, []).append([row, node.val])  # @29
        self.visit(node.left, col - 1, row + 1, items)  # @30
        self.visit(node.right, col + 1, row + 1, items)  # @31
        return  # @32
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
