from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def roundTrip(self, root: TreeNode | None) -> TreeNode | None:  # @10
        encoded = self.serialize(root)  # @11
        result = self.deserialize(encoded)  # @12
        return result  # @13

    def serialize(self, root: TreeNode | None) -> str:  # @16
        parts = []  # @17
        self.emit(root, parts)  # @18
        return ",".join(parts)  # @19

    def emit(self, node: TreeNode | None, parts: list[str]) -> None:  # @22
        if node is None:  # @23
            parts.append("#")  # @24
            return  # @25
        parts.append(str(node.val))  # @27
        self.emit(node.left, parts)  # @28
        self.emit(node.right, parts)  # @29
        return  # @30

    def deserialize(self, encoded: str) -> TreeNode | None:  # @33
        parts = encoded.split(",")  # @34
        pos = [0] * 1  # @35
        root = self.readNode(parts, pos)  # @36
        return root  # @37

    def readNode(self, parts: list[str], pos: list[int]) -> TreeNode | None:  # @40
        token = parts[pos[0]]  # @41
        pos[0] += 1  # @42
        if token == "#":  # @43
            return None  # @44
        node = Solution.TreeNode(int(token))  # @46
        node.left = self.readNode(parts, pos)  # @47
        node.right = self.readNode(parts, pos)  # @48
        return node  # @49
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
    result = []
    level = deque([s.roundTrip(root)])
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
