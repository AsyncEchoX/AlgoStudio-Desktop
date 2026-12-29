from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def countNodes(self, root: TreeNode | None) -> int:  # @10
        total = 0  # @11
        cur = root  # @12
        while cur is not None:  # @13
            a = self.leftHeight(cur.left)  # @14
            b = self.leftHeight(cur.right)  # @15
            if a == b:  # @16
                total += 1 << a  # @17
                cur = cur.right  # @18
            else:  # @19
                total += 1 << b  # @20
                cur = cur.left  # @21
        return total  # @24

    def leftHeight(self, node: TreeNode | None) -> int:  # @27
        height = 0  # @28
        while node is not None:  # @29
            height += 1  # @30
            node = node.left  # @31
        return height  # @33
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
