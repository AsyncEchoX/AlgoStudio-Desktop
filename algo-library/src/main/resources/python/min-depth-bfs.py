from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def minDepth(self, root: TreeNode | None) -> int:  # @10
        if root is None:  # @11
            return 0  # @12
        queue = deque()  # @14
        queue.append(root)  # @15
        depth = 0  # @16
        while len(queue) > 0:  # @17
            size = len(queue)  # @18
            depth += 1  # @19
            for i in range(size):  # @20
                node = queue[0]  # @21
                queue.popleft()  # @22
                if node.left is None and node.right is None:  # @23
                    return depth  # @24
                if node.left is not None:  # @26
                    queue.append(node.left)  # @27
                if node.right is not None:  # @29
                    queue.append(node.right)  # @30
        return depth  # @34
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
    return s.minDepth(root)
