from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def constructMaximumBinaryTree(self,a):  # @10
        stack = []  # @11
        root = None  # @12
        for x in a:  # @13
            node = self.TreeNode(x)  # @14
            while stack and stack[-1].val < x:  # @15
                node.left = stack.pop()  # @16
            if not stack:  # @18
                root = node  # @19
            else:  # @20
                stack[-1].right = node  # @21
            stack.append(node)  # @23
        return root  # @25
# %%
def solve(data,s):
    a=data.ints()
    data.check(len(a)<=32 and len(set(a))==len(a),"最多 32 项且不重复。")
    for x in a:
        data.range(x,0,1000)
    result = []
    level = deque([s.constructMaximumBinaryTree(a)])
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
