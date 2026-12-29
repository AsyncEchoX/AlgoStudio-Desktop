from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:  # @10
        order = []  # @11
        self.visit(root, order)  # @12
        if not (k <= len(order)): raise ValueError("k 超出了节点数量。")  # @13
        return order[k - 1]  # @14

    def visit(self, node: TreeNode | None, order: list[int]) -> None:  # @17
        if node is None:  # @18
            return  # @19
        self.visit(node.left, order)  # @21
        order.append(node.val)  # @22
        self.visit(node.right, order)  # @23
        return  # @24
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
    k = data.num()
    data.check(k > 0, "k 从一开始编号。")
    return s.kthSmallest(root, k)
