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
        stack = []  # @14
        cur = root  # @15
        head = None  # @16
        prev = None  # @17
        while cur is not None or len(stack) > 0:  # @18
            while cur is not None:  # @19
                stack.append(cur)  # @20
                cur = cur.left  # @21
            cur = stack[-1]  # @23
            stack.pop()  # @24
            if prev is None:  # @25
                head = cur  # @26
            else:  # @27
                prev.right = cur  # @28
                cur.left = prev  # @29
            prev = cur  # @31
            cur = cur.right  # @32
        head.left = prev  # @34
        prev.right = head  # @35
        return head  # @36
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
