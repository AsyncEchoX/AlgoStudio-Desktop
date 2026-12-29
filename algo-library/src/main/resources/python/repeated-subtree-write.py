from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def findDuplicateSubtrees(self, root: TreeNode | None) -> list[TreeNode | None]:  # @10
        freq = {}  # @11
        result = []  # @12
        shape = self.serialize(root, freq, result)  # @13
        return result  # @14

    def serialize(self, node: TreeNode | None, freq: dict[str, int], result: list[TreeNode | None]) -> str:  # @17
        if node is None:  # @18
            return "#"  # @19
        left = self.serialize(node.left, freq, result)  # @21
        right = self.serialize(node.right, freq, result)  # @22
        key = str(node.val) + "(" + left + ")(" + right + ")"  # @23
        freq[key] = freq.get(key, 0) + 1  # @24
        if freq[key] == 2:  # @25
            result.append(node)  # @26
        return key  # @28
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
    nodesOut=s.findDuplicateSubtrees(root)
    valuesOut=[]
    for startOut in nodesOut:
        nextOut=[startOut]
        partOut=[]
        for curOut in nextOut:
            if curOut is None:
                partOut.append("null")
                continue
            partOut.append(str(curOut.val))
            nextOut.extend([curOut.left,curOut.right])
        while partOut and partOut[-1]=="null":
            partOut.pop()
        valuesOut.append(partOut)
    return valuesOut
