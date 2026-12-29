from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def subtreeWithAllDeepest(self,root):  # @10
        if root is None:  # @11
            return None  # @12
        parent = {}  # @14
        q = deque()  # @15
        q.append(root)  # @16
        first = last = root  # @17
        while q:  # @18
            width = len(q)  # @19
            first = q[0]  # @20
            last = q[-1]  # @21
            for i in range(width):  # @22
                node = q.popleft()  # @23
                if node.left:  # @24
                    parent[node.left] = node  # @25
                    q.append(node.left)  # @26
                if node.right:  # @28
                    parent[node.right] = node  # @29
                    q.append(node.right)  # @30
        while first is not last:  # @34
            first = parent[first]  # @35
            last = parent[last]  # @36
        return first  # @38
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
    result = []
    level = deque([s.subtreeWithAllDeepest(root)])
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
