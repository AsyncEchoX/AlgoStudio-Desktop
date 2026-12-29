from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def largestBSTSubtree(self,root):  # @10
        best = 0  # @11
        roots = []  # @12
        if root:  # @13
            roots.append(root)  # @14
        while roots:  # @16
            cur = roots.pop()  # @17
            if cur.right:  # @18
                roots.append(cur.right)  # @19
            if cur.left:  # @21
                roots.append(cur.left)  # @22
            stack = []  # @24
            prev, total = -10001, 0  # @25
            ok = True  # @26
            while cur or stack:  # @27
                while cur:  # @28
                    stack.append(cur)  # @29
                    cur = cur.left  # @30
                cur = stack.pop()  # @32
                if cur.val<=prev:  # @33
                    ok = False  # @34
                prev = cur.val  # @36
                total += 1  # @37
                cur = cur.right  # @38
            if ok:  # @40
                best = max(best,total)  # @41
        return best  # @44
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
    for token in rootTokens:
        if token != "null":
            data.range(data.integer(token), -10000, 10000)
    return s.largestBSTSubtree(root)
