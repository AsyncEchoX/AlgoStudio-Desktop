from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def maximumAverageSubtree(self, root: TreeNode | None) -> float:  # @10
        roots = []  # @11
        roots.append(root)  # @12
        bestSum = 0  # @13
        bestCount = 1  # @14
        while len(roots) > 0:  # @15
            start = roots[-1]  # @16
            roots.pop()  # @17
            if start.left is not None:  # @18
                roots.append(start.left)  # @19
            if start.right is not None:  # @21
                roots.append(start.right)  # @22
            queue = deque()  # @24
            queue.append(start)  # @25
            total = 0  # @26
            size = 0  # @27
            while len(queue) > 0:  # @28
                node = queue[0]  # @29
                queue.popleft()  # @30
                total += node.val  # @31
                size += 1  # @32
                if node.left is not None:  # @33
                    queue.append(node.left)  # @34
                if node.right is not None:  # @36
                    queue.append(node.right)  # @37
            if total * bestCount > bestSum * size:  # @40
                bestSum = total  # @41
                bestCount = size  # @42
        return bestSum / bestCount  # @45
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
