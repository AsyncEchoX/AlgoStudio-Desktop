from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def constructMaximumBinaryTree(self,a):  # @10
        n = len(a)  # @11
        root = self.visit(a, 0, n)  # @12
        return root  # @13
    def visit(self,a,l,r):  # @15
        if l == r:  # @16
            return None  # @17
        m = l  # @19
        for i in range(l+1,r):  # @20
            if a[i] > a[m]:  # @21
                m = i  # @22
        node = self.TreeNode(a[m])  # @25
        node.left = self.visit(a,l,m)  # @26
        node.right = self.visit(a,m+1,r)  # @27
        return node  # @28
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
