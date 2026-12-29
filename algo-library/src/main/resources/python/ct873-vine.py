from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def balanceBST(self,root):  # @10
        head = self.TreeNode(0)  # @11
        head.right = root  # @12
        tail = head  # @13
        n = 0  # @14
        while tail.right:  # @15
            x = tail.right  # @16
            if not x.left:  # @17
                tail = x  # @18
                n += 1  # @19
            else:  # @20
                y = x.left  # @21
                x.left = y.right  # @22
                y.right = x  # @23
                tail.right = y  # @24
        answer = self.visit(head,n)  # @27
        return answer  # @28
    def visit(self,head,n):  # @30
        if n==0:  # @31
            return None  # @32
        half = n//2  # @34
        left = self.visit(head,half)  # @35
        node = head.right  # @36
        head.right = node.right  # @37
        node.left = left  # @38
        node.right = self.visit(head,n-half-1)  # @39
        return node  # @40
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
    path = []
    cur = root
    prev = -10001
    while cur or path:
        while cur:
            path.append(cur)
            cur = cur.left
        cur = path.pop()
        data.check(prev < cur.val <= 10000, "要求键在 -10000 至 10000 之间且中序严格递增。")
        prev = cur.val
        cur = cur.right
    result = []
    level = deque([s.balanceBST(root)])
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
