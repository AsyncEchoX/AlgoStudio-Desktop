from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def isCompleteTree(self, root: TreeNode | None) -> bool:  # @10
        if root is None:  # @11
            return True  # @12
        queue = deque()  # @14
        queue.append(root)  # @15
        gap = False  # @16
        while len(queue) > 0:  # @17
            node = queue[0]  # @18
            queue.popleft()  # @19
            for side in range(2):  # @20
                child = node.left if side == 0 else node.right  # @21
                if child is None:  # @22
                    gap = True  # @23
                else:  # @24
                    if gap:  # @25
                        return False  # @26
                    queue.append(child)  # @28
        return True  # @32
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
    return s.isCompleteTree(root)
