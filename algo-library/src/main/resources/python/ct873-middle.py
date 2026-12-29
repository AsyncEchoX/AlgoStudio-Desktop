from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def balanceBST(self,root):  # @10
        a = []  # @11
        stack = []  # @12
        while root or stack:  # @13
            while root:  # @14
                stack.append(root)  # @15
                root = root.left  # @16
            root = stack.pop()  # @18
            a.append(root.val)  # @19
            root = root.right  # @20
        answer = self.visit(a,0,len(a))  # @22
        return answer  # @23
    def visit(self,a,l,r):  # @25
        if l==r:  # @26
            return None  # @27
        m = (l+r)//2  # @29
        node = self.TreeNode(a[m])  # @30
        node.left = self.visit(a,l,m)  # @31
        node.right = self.visit(a,m+1,r)  # @32
        return node  # @33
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
