from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def bstFromPreorder(self,a):  # @10
        pos = [0]  # @11
        tree = self.visit(a,pos,2**31-1)  # @12
        return tree  # @13
    def visit(self,a,pos,limit):  # @15
        i = pos[0]  # @16
        if i==len(a) or a[i]>=limit:  # @17
            return None  # @18
        root = self.TreeNode(a[i])  # @20
        pos[0] += 1  # @21
        root.left = self.visit(a,pos,a[i])  # @22
        root.right = self.visit(a,pos,limit)  # @23
        return root  # @24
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
