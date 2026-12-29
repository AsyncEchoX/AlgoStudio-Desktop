from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def distanceK(self, root: TreeNode | None, target: int, k: int) -> list[int]:  # @10
        parent = {}  # @11
        parent[root] = None  # @12
        stack = []  # @13
        stack.append(root)  # @14
        start = root  # @15
        while len(stack) > 0:  # @16
            node = stack[-1]  # @17
            stack.pop()  # @18
            if node.val == target:  # @19
                start = node  # @20
            for side in range(2):  # @22
                child = node.left if side == 0 else node.right  # @23
                if child is not None:  # @24
                    parent[child] = node  # @25
                    stack.append(child)  # @26
        queue = deque()  # @30
        seen = set()  # @31
        queue.append(start)  # @32
        seen.add(start)  # @33
        for depth in range(k):  # @34
            size = len(queue)  # @35
            if size == 0:  # @36
                break  # @37
            for i in range(size):  # @39
                node = queue[0]  # @40
                queue.popleft()  # @41
                for side in range(3):  # @42
                    nxt = node.left if side == 0 else node.right if side == 1 else parent[node]  # @43
                    if nxt is not None and nxt not in seen:  # @44
                        seen.add(nxt)  # @45
                        queue.append(nxt)  # @46
        ans = []  # @51
        while len(queue) > 0:  # @52
            ans.append(queue[0].val)  # @53
            queue.popleft()  # @54
        return ans  # @56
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
