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
        queue = []  # @17
        queue.append(root)  # @18
        parts = []  # @19
        head = 0  # @20
        while head < len(queue):  # @21
            node = queue[head]  # @22
            head += 1  # @23
            if node is None:  # @24
                parts.append("#")  # @25
            else:  # @26
                parts.append(str(node.val))  # @27
                queue.append(node.left)  # @28
                queue.append(node.right)  # @29
        return ",".join(parts)  # @32

    def deserialize(self, encoded: str) -> TreeNode | None:  # @35
        parts = encoded.split(",")  # @36
        if parts[0] == "#":  # @37
            return None  # @38
        root = Solution.TreeNode(int(parts[0]))  # @40
        queue = deque()  # @41
        queue.append(root)  # @42
        pos = 1  # @43
        while len(queue) > 0:  # @44
            node = queue[0]  # @45
            queue.popleft()  # @46
            if parts[pos] != "#":  # @47
                node.left = Solution.TreeNode(int(parts[pos]))  # @48
                queue.append(node.left)  # @49
            pos += 1  # @51
            if parts[pos] != "#":  # @52
                node.right = Solution.TreeNode(int(parts[pos]))  # @53
                queue.append(node.right)  # @54
            pos += 1  # @56
        return root  # @58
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
