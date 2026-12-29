from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def findDuplicateSubtrees(self, root: TreeNode | None) -> list[TreeNode | None]:  # @10
        ids = {}  # @11
        freq = {}  # @12
        result = []  # @13
        rootId = self.identify(root, ids, freq, result)  # @14
        return result  # @15

    def identify(self, node: TreeNode | None, ids: dict[str, int], freq: dict[int, int], result: list[TreeNode | None]) -> int:  # @18
        if node is None:  # @19
            return 0  # @20
        left = self.identify(node.left, ids, freq, result)  # @22
        right = self.identify(node.right, ids, freq, result)  # @23
        key = str(node.val) + "," + str(left) + "," + str(right)  # @24
        if key not in ids:  # @25
            ids[key] = len(ids) + 1  # @26
        code = ids[key]  # @28
        freq[code] = freq.get(code, 0) + 1  # @29
        if freq[code] == 2:  # @30
            result.append(node)  # @31
        return code  # @33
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
