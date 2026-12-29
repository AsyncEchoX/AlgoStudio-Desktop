from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def trimBST(self,root,low,high):  # @10
        result=self.visit(root,low,high)  # @11
        return result  # @12
    def visit(self,node,low,high):  # @14
        if not node:  # @15
            return None  # @16
        x=node.val  # @18
        result=node  # @19
        if x<low:  # @20
            result=self.visit(node.right,low,high)  # @21
        elif x>high:  # @22
            result=self.visit(node.left,low,high)  # @23
        else:  # @24
            node.left=self.visit(node.left,low,high)  # @25
            node.right=self.visit(node.right,low,high)  # @26
        return result  # @28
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
    prev = -1
    while cur or path:
        while cur:
            path.append(cur)
            cur = cur.left
        cur = path.pop()
        data.check(prev < cur.val <= 10000, "要求键在 0 至 10000 之间且中序严格递增。")
        prev = cur.val
        cur = cur.right
    low=data.range(data.num(),0,10000)
    high=data.range(data.num(),low,10000)
    result = []
    level = deque([s.trimBST(root,low,high)])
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
