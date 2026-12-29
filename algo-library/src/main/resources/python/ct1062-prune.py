from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def rangeSumBST(self,root,low,high):  # @10
        total=self.visit(root,low,high)  # @11
        return total  # @12
    def visit(self,node,low,high):  # @14
        if not node:  # @15
            return 0  # @16
        v=node.val  # @18
        sum=v if low<=v<=high else 0  # @19
        if v>low:  # @20
            sum+=self.visit(node.left,low,high)  # @21
        if v<high:  # @23
            sum+=self.visit(node.right,low,high)  # @24
        return sum  # @26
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
    rootTodo = []
    rootScan = root
    rootOrdered = []
    while rootScan is not None or len(rootTodo) > 0:
        while rootScan is not None:
            rootTodo.append(rootScan)
            rootScan = rootScan.left
        rootScan = rootTodo[-1]
        rootTodo.pop()
        data.check(len(rootOrdered) == 0 or rootOrdered[-1] < rootScan.val, "请输入中序严格递增的二叉搜索树。")
        rootOrdered.append(rootScan.val)
        rootScan = rootScan.right
    for x in rootOrdered:
        data.range(x,1,100000)
    low=data.range(data.num(),1,100000)
    return s.rangeSumBST(root,low,data.range(data.num(),low,100000))
