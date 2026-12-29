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
        q=deque()  # @16
        if root:  # @17
            q.append(root)  # @18
            if root.val not in cut:  # @19
                out.append(root)  # @20
        while q:  # @23
            node=q.popleft()  # @24
            gone=node.val in cut  # @25
            if node.left:  # @26
                q.append(node.left)  # @27
                if node.left.val in cut:  # @28
                    node.left=None  # @29
                elif gone:  # @30
                    out.append(node.left)  # @31
            if node.right:  # @34
                q.append(node.right)  # @35
                if node.right.val in cut:  # @36
                    node.right=None  # @37
                elif gone:  # @38
                    out.append(node.right)  # @39
        return out  # @43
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
