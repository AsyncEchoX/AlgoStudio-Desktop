from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def findMode(self,root):  # @10
        out=[]  # @11
        best=0  # @12
        stack=[]  # @13
        prev=run=0  # @14
        cur=root  # @15
        while cur or stack:  # @16
            while cur:  # @17
                stack.append(cur)  # @18
                cur=cur.left  # @19
            cur=stack.pop()  # @21
            run=run+1 if prev==cur.val else 1  # @22
            prev=cur.val  # @23
            if run>best:  # @24
                best=run  # @25
                out.clear()  # @26
            if run == best:  # @28
                out.append(prev)  # @29
            cur=cur.right  # @31
        return out  # @33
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
    prev = -10000
    while cur or path:
        while cur:
            path.append(cur)
            cur = cur.left
        cur = path.pop()
        data.check(prev <= cur.val <= 10000, "要求键在 -10000 至 10000 之间且中序非递减。")
        prev = cur.val
        cur = cur.right
    return s.findMode(root)
