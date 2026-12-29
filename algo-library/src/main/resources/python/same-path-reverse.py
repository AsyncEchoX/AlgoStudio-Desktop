from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def longestUnivaluePath(self, root: TreeNode | None) -> int:  # @10
        if root is None:  # @11
            return 0  # @12
        stack = []  # @14
        order = []  # @15
        stack.append(root)  # @16
        while len(stack) > 0:  # @17
            node = stack[-1]  # @18
            stack.pop()  # @19
            order.append(node)  # @20
            if node.left is not None:  # @21
                stack.append(node.left)  # @22
            if node.right is not None:  # @24
                stack.append(node.right)  # @25
        arm = {}  # @28
        best = 0  # @29
        for i in range(len(order) - 1, -1, -1):  # @30
            node = order[i]  # @31
            left = 0  # @32
            right = 0  # @33
            if node.left is not None and node.left.val == node.val:  # @34
                left = arm[node.left] + 1  # @35
            if node.right is not None and node.right.val == node.val:  # @37
                right = arm[node.right] + 1  # @38
            best = max(best, left + right)  # @40
            arm[node] = max(left, right)  # @41
        return best  # @43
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
    return s.longestUnivaluePath(root)
