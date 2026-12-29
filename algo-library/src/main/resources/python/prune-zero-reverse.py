from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def pruneTree(self, root: TreeNode | None) -> TreeNode | None:  # @10
        if root is None:  # @11
            return None  # @12
        order = []  # @14
        order.append(root)  # @15
        i = 0  # @16
        while i < len(order):  # @17
            node = order[i]  # @18
            if node.left is not None:  # @19
                order.append(node.left)  # @20
            if node.right is not None:  # @22
                order.append(node.right)  # @23
            i += 1  # @25
        for j in range(len(order) - 1, -1, -1):  # @27
            node = order[j]  # @28
            left = node.left  # @29
            right = node.right  # @30
            if left is not None and left.val == 0 and left.left is None and left.right is None:  # @31
                node.left = None  # @32
            if right is not None and right.val == 0 and right.left is None and right.right is None:  # @34
                node.right = None  # @35
        if root.val == 0 and root.left is None and root.right is None:  # @38
            return None  # @39
        return root  # @41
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
    todoIn = []
    if root is not None:
        todoIn.append(root)
    while len(todoIn) > 0:
        nodeIn = todoIn[-1]
        todoIn.pop()
        data.check(nodeIn.val == 0 or nodeIn.val == 1, "节点值只能是零或一。")
        if nodeIn.left is not None:
            todoIn.append(nodeIn.left)
        if nodeIn.right is not None:
            todoIn.append(nodeIn.right)
    result = []
    level = deque([s.pruneTree(root)])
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
