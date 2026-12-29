from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def generateTrees(self,n):  # @10
        trees = []  # @11
        trees.append(self.TreeNode(1))  # @12
        for k in range(2,n+1):  # @13
            next = []  # @14
            for old in trees:  # @15
                top = self.TreeNode(k)  # @16
                top.left = old  # @17
                next.append(top)  # @18
                path = []  # @19
                cur = old  # @20
                while cur:  # @21
                    path.append(cur)  # @22
                    branch = self.TreeNode(k)  # @23
                    branch.left = cur.right  # @24
                    for i in range(len(path)-1,-1,-1):  # @25
                        src = path[i]  # @26
                        copy = self.TreeNode(src.val)  # @27
                        copy.left = src.left  # @28
                        copy.right = branch  # @29
                        branch = copy  # @30
                    next.append(branch)  # @32
                    cur = cur.right  # @33
            trees = next  # @36
        return trees  # @38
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
