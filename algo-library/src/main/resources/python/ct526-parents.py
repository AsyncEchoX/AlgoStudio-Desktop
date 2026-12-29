from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def flipEquiv(self, a, b):  # @10
        p = self.parents(a)  # @11
        q = self.parents(b)  # @12
        return p == q  # @13

    def parents(self, root):  # @16
        p = [0] * 100  # @17
        p = [-2] * 100  # @18
        todo = []  # @19
        if root:  # @20
            p[root.val] = -1  # @21
            todo.append(root)  # @22
        while todo:  # @24
            node = todo.pop()  # @25
            for child in (node.left, node.right):  # @26
                if child:  # @27
                    p[child.val] = node.val  # @28
                    todo.append(child)  # @29
        return p  # @33
# %%
def solve(data, s):
    aTokens = data.words()
    data.check(len(aTokens) <= 63, "每棵树最多 63 个位置。")
    a = None if not aTokens or aTokens[0] == "null" else Solution.TreeNode(data.integer(aTokens[0]))
    aQueue = deque([a]) if a else deque()
    aIndex = 1
    while aIndex < len(aTokens) and aQueue:
        aParent = aQueue.popleft()
        for aSide in range(2):
            if aIndex == len(aTokens):
                break
            aToken = aTokens[aIndex]
            aIndex += 1
            if aToken == "null":
                continue
            aChild = Solution.TreeNode(data.integer(aToken))
            if aSide == 0:
                aParent.left = aChild
            else:
                aParent.right = aChild
            aQueue.append(aChild)
    data.check(all(v == "null" for v in aTokens[aIndex:]), "树中有节点缺少父节点。")
    bTokens = data.words()
    data.check(len(bTokens) <= 63, "每棵树最多 63 个位置。")
    b = None if not bTokens or bTokens[0] == "null" else Solution.TreeNode(data.integer(bTokens[0]))
    bQueue = deque([b]) if b else deque()
    bIndex = 1
    while bIndex < len(bTokens) and bQueue:
        bParent = bQueue.popleft()
        for bSide in range(2):
            if bIndex == len(bTokens):
                break
            bToken = bTokens[bIndex]
            bIndex += 1
            if bToken == "null":
                continue
            bChild = Solution.TreeNode(data.integer(bToken))
            if bSide == 0:
                bParent.left = bChild
            else:
                bParent.right = bChild
            bQueue.append(bChild)
    data.check(all(v == "null" for v in bTokens[bIndex:]), "树中有节点缺少父节点。")
    keys = [data.range(data.integer(v), 0, 99) for v in aTokens if v != "null"]
    data.check(len(set(keys)) == len(keys), "树内值应互异。")
    keys = [data.range(data.integer(v), 0, 99) for v in bTokens if v != "null"]
    data.check(len(set(keys)) == len(keys), "树内值应互异。")
    return s.flipEquiv(a, b)
