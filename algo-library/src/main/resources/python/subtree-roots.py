from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def isSubtree(self, root: TreeNode | None, target: TreeNode | None) -> bool:  # @10
        result = self.isSubtreeRec(root, target)  # @11
        return result  # @12

    def isSubtreeRec(self, root: TreeNode | None, target: TreeNode | None) -> bool:  # @15
        if root is None:  # @16
            return False  # @17
        matched = self.same(root, target)  # @19
        if matched:  # @20
            return True  # @21
        left = self.isSubtreeRec(root.left, target)  # @23
        if left:  # @24
            return True  # @25
        right = self.isSubtreeRec(root.right, target)  # @27
        return right  # @28

    def same(self, a: TreeNode | None, b: TreeNode | None) -> bool:  # @31
        if a is None or b is None:  # @32
            return a == b  # @33
        if a.val != b.val:  # @35
            return False  # @36
        left = self.same(a.left, b.left)  # @38
        if not left:  # @39
            return False  # @40
        right = self.same(a.right, b.right)  # @42
        return right  # @43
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
    targetTokens = data.words()
    data.check(len(targetTokens) <= 63, "每棵树最多 63 个位置。")
    target = None if not targetTokens or targetTokens[0] == "null" else Solution.TreeNode(data.integer(targetTokens[0]))
    targetQueue = deque([target]) if target else deque()
    targetIndex = 1
    while targetIndex < len(targetTokens) and targetQueue:
        targetParent = targetQueue.popleft()
        for targetSide in range(2):
            if targetIndex == len(targetTokens):
                break
            targetToken = targetTokens[targetIndex]
            targetIndex += 1
            if targetToken == "null":
                continue
            targetChild = Solution.TreeNode(data.integer(targetToken))
            if targetSide == 0:
                targetParent.left = targetChild
            else:
                targetParent.right = targetChild
            targetQueue.append(targetChild)
    data.check(all(v == "null" for v in targetTokens[targetIndex:]), "树中有节点缺少父节点。")
    data.check(target is not None, "目标树不能为空。")
    return s.isSubtree(root, target)
