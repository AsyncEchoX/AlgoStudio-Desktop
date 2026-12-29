from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def sumOfLeftLeaves(self, root: TreeNode | None) -> int:  # @10
        total = 0  # @11
        queue = deque()  # @12
        if root is not None:  # @13
            queue.append(root)  # @14
        while len(queue) > 0:  # @16
            node = queue[0]  # @17
            queue.popleft()  # @18
            left = node.left  # @19
            if left is not None:  # @20
                if left.left is None and left.right is None:  # @21
                    total += left.val  # @22
                else:  # @23
                    queue.append(left)  # @24
            if node.right is not None:  # @27
                queue.append(node.right)  # @28
        return total  # @31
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
    return s.sumOfLeftLeaves(root)
