from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def deleteNode(self, root: TreeNode | None, key: int) -> TreeNode | None:  # @10
        parent = None  # @11
        cur = root  # @12
        while cur is not None and cur.val != key:  # @13
            parent = cur  # @14
            cur = cur.left if key < cur.val else cur.right  # @15
        if cur is None:  # @17
            return root  # @18
        if cur.left is not None and cur.right is not None:  # @20
            target = cur  # @21
            parent = cur  # @22
            cur = cur.right  # @23
            while cur.left is not None:  # @24
                parent = cur  # @25
                cur = cur.left  # @26
            target.val = cur.val  # @28
        child = cur.left if cur.left is not None else cur.right  # @30
        if parent is None:  # @31
            return child  # @32
        if parent.left == cur:  # @34
            parent.left = child  # @35
        else:  # @36
            parent.right = child  # @37
        return root  # @39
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
    key = data.num()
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
    result = []
    level = deque([s.deleteNode(root, key)])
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
