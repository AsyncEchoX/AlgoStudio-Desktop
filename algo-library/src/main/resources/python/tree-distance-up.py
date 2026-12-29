from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def distanceK(self, root: TreeNode | None, target: int, k: int) -> list[int]:  # @10
        ans = []  # @11
        depth = self.locate(root, target, k, ans)  # @12
        return ans  # @13

    def locate(self, node: TreeNode | None, target: int, k: int, ans: list[int]) -> int:  # @16
        if node is None:  # @17
            return -1  # @18
        if node.val == target:  # @20
            self.collect(node, k, ans)  # @21
            return 0  # @22
        distance = self.locate(node.left, target, k, ans)  # @24
        other = node.right  # @25
        if distance < 0:  # @26
            distance = self.locate(node.right, target, k, ans)  # @27
            other = node.left  # @28
        if distance < 0:  # @30
            return -1  # @31
        distance += 1  # @33
        if distance == k:  # @34
            ans.append(node.val)  # @35
        else:  # @36
            self.collect(other, k - distance - 1, ans)  # @37
        return distance  # @39

    def collect(self, node: TreeNode | None, remain: int, ans: list[int]) -> None:  # @42
        if node is None or remain < 0:  # @43
            return  # @44
        if remain == 0:  # @46
            ans.append(node.val)  # @47
            return  # @48
        self.collect(node.left, remain - 1, ans)  # @50
        self.collect(node.right, remain - 1, ans)  # @51
        return  # @52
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
    target = data.num()
    k = data.num()
    data.check(0 <= k and k <= 100, "k 取值为 0 至 100。")
    data.check(root is not None, "目标节点所在的树不能为空。")
    allValues = set()
    todo = []
    todo.append(root)
    while len(todo) > 0:
        nodeIn = todo[-1]
        todo.pop()
        data.check(nodeIn.val not in allValues, "每个节点的值必须唯一。")
        allValues.add(nodeIn.val)
        if nodeIn.left is not None:
            todo.append(nodeIn.left)
        if nodeIn.right is not None:
            todo.append(nodeIn.right)
    data.check(target in allValues, "目标节点必须在输入树中。")
    return sorted(s.distanceK(root, target, k))
