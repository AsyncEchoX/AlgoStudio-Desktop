from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def isSameTree(self, a: TreeNode | None, b: TreeNode | None) -> bool:  # @10
        if a is None or b is None:  # @11
            return a == b  # @12
        first = deque()  # @14
        second = deque()  # @15
        first.append(a)  # @16
        second.append(b)  # @17
        while len(first) > 0:  # @18
            u = first[0]  # @19
            v = second[0]  # @20
            first.popleft()  # @21
            second.popleft()  # @22
            if u.val != v.val:  # @23
                return False  # @24
            for side in range(2):  # @26
                x = u.left if side == 0 else u.right  # @27
                y = v.left if side == 0 else v.right  # @28
                if x is None or y is None:  # @29
                    if x != y:  # @30
                        return False  # @31
                else:  # @33
                    first.append(x)  # @34
                    second.append(y)  # @35
        return True  # @39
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
    return s.isSameTree(a, b)
