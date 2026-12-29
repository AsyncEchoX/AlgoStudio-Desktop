from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def flatten(self, root: TreeNode | None) -> list[int]:  # @10
        stack = []  # @11
        ans = []  # @12
        if root is not None:  # @13
            stack.append(root)  # @14
        prev = None  # @16
        while len(stack) > 0:  # @17
            node = stack[-1]  # @18
            stack.pop()  # @19
            if node.right is not None:  # @20
                stack.append(node.right)  # @21
            if node.left is not None:  # @23
                stack.append(node.left)  # @24
            node.left = None  # @26
            node.right = None  # @27
            if prev is not None:  # @28
                prev.right = node  # @29
            prev = node  # @31
        cur = root  # @33
        while cur is not None:  # @34
            ans.append(cur.val)  # @35
            cur = cur.right  # @36
        return ans  # @38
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
    return s.flatten(root)
