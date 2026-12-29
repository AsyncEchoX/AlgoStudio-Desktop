from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def levelOrderBottom(self, root: TreeNode | None) -> list[list[int]]:  # @10
        ans = []  # @11
        self.visit(root, 0, ans)  # @12
        ans.reverse()  # @13
        return ans  # @14

    def visit(self, node: TreeNode | None, depth: int, ans: list[list[int]]) -> None:  # @17
        if node is None:  # @18
            return  # @19
        if len(ans) == depth:  # @21
            ans.append([])  # @22
        ans[depth].append(node.val)  # @24
        self.visit(node.left, depth + 1, ans)  # @25
        self.visit(node.right, depth + 1, ans)  # @26
        return  # @27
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
    return s.levelOrderBottom(root)
