from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def roundTrip(self, root):  # @10
        encoded = self.serialize(root)  # @11
        result = self.deserialize(encoded)  # @12
        return result  # @13

    def serialize(self, root):  # @16
        parts = []  # @17
        todo = []  # @18
        if root:  # @19
            todo.append(root)  # @20
        while todo:  # @22
            node = todo.pop()  # @23
            parts.append(str(node.val))  # @24
            if node.right:  # @25
                todo.append(node.right)  # @26
            if node.left:  # @28
                todo.append(node.left)  # @29
        return " ".join(parts)  # @32

    def deserialize(self, encoded):  # @35
        if not encoded:  # @36
            return None  # @37
        parts = encoded.split()  # @39
        pos = [0]  # @40
        root = self.build(parts, pos, -1, 10001)  # @41
        return root  # @42

    def build(self, parts, pos, low, high):  # @45
        if pos[0] == len(parts):  # @46
            return None  # @47
        key = int(parts[pos[0]])  # @49
        if key <= low or key >= high:  # @50
            return None  # @51
        pos[0] += 1  # @53
        node = Solution.TreeNode(key)  # @54
        node.left = self.build(parts, pos, low, key)  # @55
        node.right = self.build(parts, pos, key, high)  # @56
        return node  # @57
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
    path = []
    cur = root
    prev = -1
    while cur or path:
        while cur:
            path.append(cur)
            cur = cur.left
        cur = path.pop()
        data.check(prev < cur.val <= 10000, "要求键在 0 至 10000 之间且中序严格递增。")
        prev = cur.val
        cur = cur.right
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
