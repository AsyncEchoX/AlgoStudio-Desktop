from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def recoverTree(self, root: TreeNode | None) -> TreeNode | None:  # @10
        first = None  # @11
        second = None  # @12
        prev = None  # @13
        cur = root  # @14
        while cur is not None:  # @15
            if cur.left is not None:  # @16
                pred = cur.left  # @17
                while pred.right is not None and pred.right != cur:  # @18
                    pred = pred.right  # @19
                if pred.right is None:  # @21
                    pred.right = cur  # @22
                    cur = cur.left  # @23
                    continue  # @24
                pred.right = None  # @26
            if prev is not None and prev.val > cur.val:  # @28
                if first is None:  # @29
                    first = prev  # @30
                second = cur  # @32
            prev = cur  # @34
            cur = cur.right  # @35
        tmp = first.val  # @37
        first.val = second.val  # @38
        second.val = tmp  # @39
        return root  # @40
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
    pending = []
    scan = root
    values = []
    while scan is not None or len(pending) > 0:
        while scan is not None:
            pending.append(scan)
            scan = scan.left
        scan = pending[-1]
        pending.pop()
        values.append(scan.val)
        scan = scan.right
    sortedValues = values.copy()
    sortedValues.sort()
    bad = 0
    for idx in range(len(values)):
        if idx > 0:
            data.check(sortedValues[idx] > sortedValues[idx - 1], "节点值不能重复。")
        if values[idx] != sortedValues[idx]:
            bad += 1
    data.check(bad == 2, "必须恰好有两个节点交换了数值。")
    result = []
    level = deque([s.recoverTree(root)])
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
