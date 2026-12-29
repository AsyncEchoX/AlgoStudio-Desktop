from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def removeLeafNodes(self, root: TreeNode | None, target: int) -> TreeNode | None:  # @10
        result = self.removeLeafNodesRec(root, target)  # @11
        return result  # @12

    def removeLeafNodesRec(self, root: TreeNode | None, target: int) -> TreeNode | None:  # @15
        if root is None:  # @16
            return None  # @17
        root.left = self.removeLeafNodesRec(root.left, target)  # @19
        root.right = self.removeLeafNodesRec(root.right, target)  # @20
        if root.val == target and root.left is None and root.right is None:  # @21
            return None  # @22
        return root  # @24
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
    target = data.num()
    data.check(-1000000 <= target and target <= 1000000, "target 取值为 -1000000 至 1000000。")
    result = []
    level = deque([s.removeLeafNodes(root, target)])
    while level:
        node = level.popleft()
        if not node:
            result.append("null")
        else:
            data.check(len(result) <= 512, "返回的结构不是树。")
            result.append(str(node.val))
            level.extend((node.left, node.right))
    while result and result[-1] == "null":
        result.pop()
    return result
