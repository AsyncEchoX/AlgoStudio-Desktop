from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def iterate(self, root: TreeNode | None, ops: list[str]) -> list[str]:  # @10
        values = []  # @11
        self.inorder(root, values)  # @12
        pos = 0  # @13
        result = []  # @14
        for cmd in ops:  # @15
            if cmd == "hasNext":  # @16
                result.append("true" if pos < len(values) else "false")  # @17
            else:  # @18
                result.append(str(values[pos]))  # @19
                pos += 1  # @20
        return result  # @23

    def inorder(self, node: TreeNode | None, values: list[int]) -> None:  # @26
        if node is None:  # @27
            return  # @28
        self.inorder(node.left, values)  # @30
        values.append(node.val)  # @31
        self.inorder(node.right, values)  # @32
        return  # @33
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
    ops = data.words()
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
    data.check(len(ops) <= 72, "指令数不能超过 72。")
    usedIn = 0
    for cmdIn in ops:
        data.check(cmdIn == "next" or cmdIn == "hasNext", "支持 next 与 hasNext。")
        if cmdIn == "next":
            usedIn += 1
            data.check(usedIn <= len(ordered), "next 之前应有可用节点。")
    return s.iterate(root, ops)
