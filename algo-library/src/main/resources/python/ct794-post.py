from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def delNodes(self,root,remove):  # @10
        cut=set()  # @11
        for x in remove:  # @12
            cut.add(x)  # @13
        out=[]  # @15
        keep=self.visit(root,cut,out)  # @16
        if keep:  # @17
            out.append(keep)  # @18
        return out  # @20
    def visit(self,node,cut,out):  # @22
        if not node:  # @23
            return None  # @24
        node.left=self.visit(node.left,cut,out)  # @26
        node.right=self.visit(node.right,cut,out)  # @27
        if node.val in cut:  # @28
            if node.left:  # @29
                out.append(node.left)  # @30
            if node.right:  # @32
                out.append(node.right)  # @33
            return None  # @35
        return node  # @37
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
    values=[data.range(data.integer(x),1,1000) for x in rootTokens if x!="null"]
    data.check(len(values)==len(set(values)),"树节点值需互异。")
    remove=data.ints()
    data.check(len(remove)<=40 and len(set(remove))==len(remove),"删除项互异且最多 40 个。")
    for x in remove:
        data.range(x,1,1000)
    forest=[]
    for item in sorted(s.delNodes(root,remove),key=lambda x:x.val):
        result = []
        level = deque([item])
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
        forest.append(result)

    return forest
