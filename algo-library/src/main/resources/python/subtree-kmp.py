from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def isSubtree(self, root: TreeNode | None, target: TreeNode | None) -> bool:  # @10
        text = []  # @11
        pattern = []  # @12
        self.encode(root, text)  # @13
        self.encode(target, pattern)  # @14
        prefix = [0] * (len(pattern))  # @15
        j = 0  # @16
        for i in range(1, len(pattern)):  # @17
            while j > 0 and pattern[j] != pattern[i]:  # @18
                j = prefix[j - 1]  # @19
            if pattern[i] == pattern[j]:  # @21
                j += 1  # @22
            prefix[i] = j  # @24
        j = 0  # @26
        for token in text:  # @27
            while j > 0 and token != pattern[j]:  # @28
                j = prefix[j - 1]  # @29
            if token == pattern[j]:  # @31
                j += 1  # @32
            if j == len(pattern):  # @34
                return True  # @35
        return False  # @38

    def encode(self, node: TreeNode | None, out: list[str]) -> None:  # @41
        if node is None:  # @42
            out.append("#")  # @43
            return  # @44
        out.append(str(node.val))  # @46
        self.encode(node.left, out)  # @47
        self.encode(node.right, out)  # @48
        return  # @49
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
