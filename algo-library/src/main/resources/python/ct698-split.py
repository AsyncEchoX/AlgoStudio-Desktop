from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def generateTrees(self,n):  # @10
        l = 1  # @11
        trees = self.visit(l,n)  # @12
        return trees  # @13
    def visit(self,l,r):  # @15
        out = []  # @16
        if l > r:  # @17
            out.append(None)  # @18
            return out  # @19
        for key in range(l,r+1):  # @21
            left = self.visit(l,key-1)  # @22
            right = self.visit(key+1,r)  # @23
            for a in left:  # @24
                for b in right:  # @25
                    root = self.TreeNode(key)  # @26
                    root.left = a  # @27
                    root.right = b  # @28
                    out.append(root)  # @29
        return out  # @33
# %%
def solve(data,s):
    n=data.range(data.num(),1,5)
    out=[]
    for root in s.generateTrees(n):
        path=[]
        stack=[root]
        while stack:
            node=stack.pop()
            data.check(node and len(path)<n,"返回树结构有误。")
            path.append(node.val)
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)
        out.append(path)
    return sorted(out)
