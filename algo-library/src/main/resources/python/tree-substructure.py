from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def isSubStructure(self, root: TreeNode | None, pattern: TreeNode | None) -> bool:  # @10
        result = self.isSubStructureRec(root, pattern)  # @11
        return result  # @12

    def isSubStructureRec(self, root: TreeNode | None, pattern: TreeNode | None) -> bool:  # @15
        if root is None or pattern is None:  # @16
            return False  # @17
        ok = self.match(root, pattern)  # @19
        if ok:  # @20
            return True  # @21
        ok = self.isSubStructureRec(root.left, pattern)  # @23
        if ok:  # @24
            return True  # @25
        ok = self.isSubStructureRec(root.right, pattern)  # @27
        return ok  # @28

    def match(self, node: TreeNode | None, pattern: TreeNode | None) -> bool:  # @31
        if pattern is None:  # @32
            return True  # @33
        if node is None or node.val != pattern.val:  # @35
            return False  # @36
        leftOK = self.match(node.left, pattern.left)  # @38
        if not leftOK:  # @39
            return False  # @40
        rightOK = self.match(node.right, pattern.right)  # @42
        return rightOK  # @43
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
    patternTokens = data.words()
    data.check(len(patternTokens) <= 63, "每棵树最多 63 个位置。")
    pattern = None if not patternTokens or patternTokens[0] == "null" else Solution.TreeNode(data.integer(patternTokens[0]))
    patternQueue = deque([pattern]) if pattern else deque()
    patternIndex = 1
    while patternIndex < len(patternTokens) and patternQueue:
        patternParent = patternQueue.popleft()
        for patternSide in range(2):
            if patternIndex == len(patternTokens):
                break
            patternToken = patternTokens[patternIndex]
            patternIndex += 1
            if patternToken == "null":
                continue
            patternChild = Solution.TreeNode(data.integer(patternToken))
            if patternSide == 0:
                patternParent.left = patternChild
            else:
                patternParent.right = patternChild
            patternQueue.append(patternChild)
    data.check(all(v == "null" for v in patternTokens[patternIndex:]), "树中有节点缺少父节点。")
    return s.isSubStructure(root, pattern)
