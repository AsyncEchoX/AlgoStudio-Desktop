from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def countNodes(self, root: TreeNode | None) -> int:  # @10
        if root is None:  # @11
            return 0  # @12
        first = 1  # @14
        node = root  # @15
        while node.left is not None:  # @16
            first *= 2  # @17
            node = node.left  # @18
        low = first  # @20
        high = first * 2  # @21
        while low < high:  # @22
            mid = low + (high - low) // 2  # @23
            mask = first // 2  # @24
            cur = root  # @25
            while mask > 0 and cur is not None:  # @26
                cur = cur.left if (mid & mask) == 0 else cur.right  # @27
                mask //= 2  # @28
            if cur is None:  # @30
                high = mid  # @31
            else:  # @32
                low = mid + 1  # @33
        return low - 1  # @36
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
    pending = deque()
    if root is not None:
        pending.append(root)
    gapIn = False
    while len(pending) > 0:
        nodeIn = pending[0]
        pending.popleft()
        for sideIn in range(2):
            itemIn = nodeIn.left if sideIn == 0 else nodeIn.right
            if itemIn is None:
                gapIn = True
            else:
                data.check(not gapIn, "输入必须是完全二叉树，层序不能有空洞。")
                pending.append(itemIn)
    return s.countNodes(root)
