from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def iterate(self, root: TreeNode | None, ops: list[str]) -> list[str]:  # @10
        stack = []  # @11
        cur = root  # @12
        while cur is not None:  # @13
            stack.append(cur)  # @14
            cur = cur.left  # @15
        result = []  # @17
        for cmd in ops:  # @18
            if cmd == "hasNext":  # @19
                result.append("true" if len(stack) > 0 else "false")  # @20
            else:  # @21
                node = stack[-1]  # @22
                stack.pop()  # @23
                result.append(str(node.val))  # @24
                cur = node.right  # @25
                while cur is not None:  # @26
                    stack.append(cur)  # @27
                    cur = cur.left  # @28
        return result  # @32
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
