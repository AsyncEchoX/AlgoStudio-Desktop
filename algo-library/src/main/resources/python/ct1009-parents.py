from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def smallestFromLeaf(self,root):  # @10
        best = ""  # @11
        parent = {}  # @12
        q = deque()  # @13
        if root:  # @14
            parent[root] = None  # @15
            q.append(root)  # @16
        while q:  # @18
            node = q.popleft()  # @19
            if not node.left and not node.right:  # @20
                cur = node  # @21
                text = []  # @22
                while cur:  # @23
                    text.append(chr(ord("a")+cur.val))  # @24
                    cur = parent[cur]  # @25
                candidate = "".join(text)  # @27
                if not best or candidate<best:  # @28
                    best = candidate  # @29
            if node.left:  # @32
                parent[node.left] = node  # @33
                q.append(node.left)  # @34
            if node.right:  # @36
                parent[node.right] = node  # @37
                q.append(node.right)  # @38
        return best  # @41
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
            data.range(data.integer(token), 0, 25)
    return s.smallestFromLeaf(root)
