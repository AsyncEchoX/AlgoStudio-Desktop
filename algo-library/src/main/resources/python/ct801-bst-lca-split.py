from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def lowestCommonAncestor(self, root: TreeNode | None, p: int, q: int) -> int:  # @10
        low = min(p, q)  # @11
        high = max(p, q)  # @12
        cur = root  # @13
        while cur is not None:  # @14
            if cur.val < low:  # @15
                cur = cur.right  # @16
            else:  # @17
                if cur.val > high:  # @18
                    cur = cur.left  # @19
                else:  # @20
                    return cur.val  # @21
        return 0  # @25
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
    p = data.num()
    q = data.num()
    todo = []
    scan = root
    ordered = []
    while scan is not None or len(todo) > 0:
        while scan is not None:
            todo.append(scan)
            scan = scan.left
        scan = todo[-1]
        todo.pop()
        data.check(len(ordered) == 0 or ordered[-1] < scan.val, "请输入中序严格递增的二叉搜索树。")
        ordered.append(scan.val)
        scan = scan.right
    hasP = False
    hasQ = False
    for vIn in ordered:
        hasP = hasP or p == vIn
        hasQ = hasQ or q == vIn
    data.check(p != q and hasP and hasQ, "两个目标必须不同且都在树中。")
    return s.lowestCommonAncestor(root, p, q)
