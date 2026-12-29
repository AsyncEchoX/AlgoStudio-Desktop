from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def isSubStructure(self, root: TreeNode | None, pattern: TreeNode | None) -> bool:  # @10
        if root is None or pattern is None:  # @11
            return False  # @12
        queue = deque()  # @14
        queue.append(root)  # @15
        while len(queue) > 0:  # @16
            node = queue[0]  # @17
            queue.popleft()  # @18
            if node.val == pattern.val:  # @19
                ok = self.match(node, pattern)  # @20
                if ok:  # @21
                    return True  # @22
            if node.left is not None:  # @25
                queue.append(node.left)  # @26
            if node.right is not None:  # @28
                queue.append(node.right)  # @29
        return False  # @32

    def match(self, node: TreeNode | None, pattern: TreeNode | None) -> bool:  # @35
        if pattern is None:  # @36
            return True  # @37
        if node is None or node.val != pattern.val:  # @39
            return False  # @40
        leftOK = self.match(node.left, pattern.left)  # @42
        if not leftOK:  # @43
            return False  # @44
        rightOK = self.match(node.right, pattern.right)  # @46
        return rightOK  # @47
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
