from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def bstFromPreorder(self,a):  # @10
        root = self.TreeNode(a[0])  # @11
        stack = []  # @12
        stack.append(root)  # @13
        for i in range(1,len(a)):  # @14
            node = self.TreeNode(a[i])  # @15
            parent = None  # @16
            while stack and stack[-1].val<a[i]:  # @17
                parent = stack.pop()  # @18
            if not parent:  # @20
                stack[-1].left = node  # @21
            else:  # @22
                parent.right = node  # @23
            stack.append(node)  # @25
        return root  # @27
# %%
def solve(data,s):
    a=data.ints()
    data.check(len(a)<=32 and len(set(a))==len(a),"最多 32 项且不重复。")
    for x in a:
        data.range(x,0,1000)
    data.check(a,"不能为空。")
    low=0
    ancestors=[]
    for x in a:
        data.check(x>low,"非法先序。")
        while ancestors and ancestors[-1]<x:
            low=ancestors.pop()
        ancestors.append(x)
    result = []
    level = deque([s.bstFromPreorder(a)])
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
