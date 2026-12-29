from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:  # @10
        n = len(inorder)  # @11
        if n == 0:  # @12
            return None  # @13
        root = Solution.TreeNode(postorder[n - 1])  # @15
        stack = []  # @16
        stack.append(root)  # @17
        j = n - 1  # @18
        for i in range(n - 2, -1, -1):  # @19
            node = stack[-1]  # @20
            child = Solution.TreeNode(postorder[i])  # @21
            if node.val != inorder[j]:  # @22
                node.right = child  # @23
            else:  # @24
                while len(stack) > 0 and stack[-1].val == inorder[j]:  # @25
                    node = stack[-1]  # @26
                    stack.pop()  # @27
                    j -= 1  # @28
                node.left = child  # @30
            stack.append(child)  # @32
        return root  # @34
# %%
def solve(data, s):
    inorder = data.ints()
    postorder = data.ints()
    data.check(0 <= len(inorder) and len(inorder) <= 30, "inorder 长度应在 0 到 30 之间。")
    for item in inorder:
        data.check(-1000000 <= item and item <= 1000000, "inorder 每个值应在 -1000000 至 1000000 之间。")
    data.check(len(postorder) == len(inorder), "中序和后序的长度应相同。")
    unique = set()
    for valueIn in inorder:
        unique.add(valueIn)
    data.check(len(unique) == len(inorder), "节点值不能重复。")
    pending = []
    posIn = len(inorder) - 1
    for z in range(len(postorder) - 1, -1, -1):
        pending.append(postorder[z])
        while len(pending) > 0 and posIn >= 0 and pending[-1] == inorder[posIn]:
            pending.pop()
            posIn -= 1
    data.check(posIn < 0, "两组序列无法构成同一棵二叉树。")
    result = []
    level = deque([s.buildTree(inorder, postorder)])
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
