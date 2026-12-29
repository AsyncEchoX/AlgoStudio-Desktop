from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def treeToDoublyList(self, root: TreeNode | None) -> TreeNode | None:  # @10
        if root is None:  # @11
            return None  # @12
        cur = root  # @14
        prev = None  # @15
        while cur is not None:  # @16
            if cur.left is not None:  # @17
                pred = cur.left  # @18
                while pred.right is not None and pred.right != cur:  # @19
                    pred = pred.right  # @20
                if pred.right is None:  # @22
                    pred.right = cur  # @23
                    cur = cur.left  # @24
                    continue  # @25
                pred.right = None  # @27
            cur.left = prev  # @29
            prev = cur  # @30
            cur = cur.right  # @31
        tail = prev  # @33
        while prev.left is not None:  # @34
            prev.left.right = prev  # @35
            prev = prev.left  # @36
        prev.left = tail  # @38
        tail.right = prev  # @39
        return prev  # @40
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
    firstNode = s.treeToDoublyList(root)
    nodeOut = firstNode
    valuesOut = []
    if firstNode:
        while True:
            data.check(nodeOut.right is not None and nodeOut.right.left is nodeOut and len(valuesOut)<len(ordered),"双向连接不完整。")
            valuesOut.append(nodeOut.val)
            nodeOut = nodeOut.right
            if nodeOut is firstNode:
                break
    data.check(ordered==valuesOut,"循环链表没有按中序覆盖全部节点。")
    return valuesOut
