from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def removeLeafNodes(self, root: TreeNode | None, target: int) -> TreeNode | None:  # @10
        dummy = Solution.TreeNode(0)  # @11
        dummy.left = root  # @12
        stack = []  # @13
        closing = []  # @14
        stack.append(dummy)  # @15
        closing.append(False)  # @16
        while len(stack) > 0:  # @17
            node = stack[-1]  # @18
            stack.pop()  # @19
            ready = closing[-1]  # @20
            closing.pop()  # @21
            left = node.left  # @22
            right = node.right  # @23
            if not ready:  # @24
                stack.append(node)  # @25
                closing.append(True)  # @26
                if right is not None:  # @27
                    stack.append(right)  # @28
                    closing.append(False)  # @29
                if left is not None:  # @31
                    stack.append(left)  # @32
                    closing.append(False)  # @33
            else:  # @35
                if left is not None and left.val == target and left.left is None and left.right is None:  # @36
                    node.left = None  # @37
                if right is not None and right.val == target and right.left is None and right.right is None:  # @39
                    node.right = None  # @40
        return dummy.left  # @44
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
