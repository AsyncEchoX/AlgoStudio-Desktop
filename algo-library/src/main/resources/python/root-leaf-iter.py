from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def binaryTreePaths(self, root: TreeNode | None) -> list[str]:  # @10
        ans = []  # @11
        stack = []  # @12
        paths = []  # @13
        if root is None:  # @14
            return ans  # @15
        stack.append(root)  # @17
        paths.append(str(root.val))  # @18
        while len(stack) > 0:  # @19
            node = stack[-1]  # @20
            path = paths[-1]  # @21
            stack.pop()  # @22
            paths.pop()  # @23
            if node.left is None and node.right is None:  # @24
                ans.append(path)  # @25
            if node.right is not None:  # @27
                stack.append(node.right)  # @28
                paths.append(path + "->" + str(node.right.val))  # @29
            if node.left is not None:  # @31
                stack.append(node.left)  # @32
                paths.append(path + "->" + str(node.left.val))  # @33
        return ans  # @36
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
    return s.binaryTreePaths(root)
