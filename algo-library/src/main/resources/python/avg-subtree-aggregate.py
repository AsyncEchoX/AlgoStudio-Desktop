from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def maximumAverageSubtree(self, root: TreeNode | None) -> float:  # @10
        best = [0.0] * 1  # @11
        summary = self.collect(root, best)  # @12
        return best[0]  # @13

    def collect(self, node: TreeNode | None, best: list[float]) -> list[int]:  # @16
        if node is None:  # @17
            return [0, 0]  # @18
        left = self.collect(node.left, best)  # @20
        right = self.collect(node.right, best)  # @21
        total = left[0] + right[0] + node.val  # @22
        size = left[1] + right[1] + 1  # @23
        average = total / size  # @24
        best[0] = max(best[0], average)  # @25
        return [total, size]  # @26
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
    data.check(root is not None, "树不能为空。")
    todoIn = []
    todoIn.append(root)
    while len(todoIn) > 0:
        curIn = todoIn[-1]
        todoIn.pop()
        data.check(0 <= curIn.val and curIn.val <= 1000000, "节点值应在零至一百万之间。")
        if curIn.left is not None:
            todoIn.append(curIn.left)
        if curIn.right is not None:
            todoIn.append(curIn.right)
    return f"{s.maximumAverageSubtree(root):.6f}"
