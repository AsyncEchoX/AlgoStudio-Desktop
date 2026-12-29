from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def increasingBST(self,root):  # @10
        dummy=self.TreeNode(0)  # @11
        dummy.right=root  # @12
        tail=dummy  # @13
        while tail.right:  # @14
            cur=tail.right  # @15
            if not cur.left:  # @16
                tail=cur  # @17
            else:  # @18
                left=cur.left  # @19
                cur.left=left.right  # @20
                left.right=cur  # @21
                tail.right=left  # @22
        return dummy.right  # @25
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
    orig=[]
    rootOrdered = []
    while rootScan is not None or len(rootTodo) > 0:
        while rootScan is not None:
            rootTodo.append(rootScan)
            rootScan = rootScan.left
        rootScan = rootTodo[-1]
        rootTodo.pop()
        data.check(len(rootOrdered) == 0 or rootOrdered[-1] < rootScan.val, "请输入中序严格递增的二叉搜索树。")
        rootOrdered.append(rootScan.val)
        orig.append(rootScan)
        rootScan = rootScan.right
    h=s.increasingBST(root)
    out=[]
    for v in orig:
        data.check(h is v and h.left is None,"右链须按中序复用全部原节点并清空左边。")
        out.append(h.val)
        h=h.right
    data.check(h is None and out==rootOrdered,"右链值或末尾不正确。")
    return [v for x in out for v in (x,None)][:-1]
