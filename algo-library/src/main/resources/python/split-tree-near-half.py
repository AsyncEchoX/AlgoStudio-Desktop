from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def maxProduct(self, root: TreeNode | None) -> int:  # @10
        sums = []  # @11
        total = self.collectSums(root, sums)  # @12
        choice = sums[0]  # @13
        for i in range(1, len(sums) - 1):  # @14
            value = sums[i]  # @15
            if abs(total - 2 * value) < abs(total - 2 * choice):  # @16
                choice = value  # @17
        product = choice * (total - choice)  # @20
        return product % 1000000007  # @21

    def collectSums(self, node: TreeNode | None, sums: list[int]) -> int:  # @24
        if node is None:  # @25
            return 0  # @26
        first = self.collectSums(node.left, sums)  # @28
        second = self.collectSums(node.right, sums)  # @29
        value = first + second + node.val  # @30
        sums.append(value)  # @31
        return value  # @32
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
    data.check(root is not None and (root.left is not None or root.right is not None), "至少需要两个节点。")
    todoIn = []
    todoIn.append(root)
    while len(todoIn) > 0:
        nodeIn = todoIn[-1]
        todoIn.pop()
        data.check(1 <= nodeIn.val and nodeIn.val <= 10000, "节点值要在 1 至 10000 之间。")
        if nodeIn.left is not None:
            todoIn.append(nodeIn.left)
        if nodeIn.right is not None:
            todoIn.append(nodeIn.right)
    return s.maxProduct(root)
