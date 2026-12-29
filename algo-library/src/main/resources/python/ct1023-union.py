from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def btreeGameWinningMove(self,root,n,x):  # @10
        parent=[0]*(n+1)  # @11
        size=[0]*(n+1)  # @12
        for i in range(1,n+1):  # @13
            parent[i]=i  # @14
            size[i]=1  # @15
        best=1 if n>1 else 0  # @17
        q=deque()  # @18
        q.append(root)  # @19
        while q:  # @20
            node=q.popleft()  # @21
            children=[node.left,node.right]  # @22
            for child in children:  # @23
                if child:  # @24
                    q.append(child)  # @25
                    a=node.val  # @26
                    b=child.val  # @27
                    if a!=x and b!=x:  # @28
                        while parent[a]!=a:  # @29
                            a=parent[a]  # @30
                        while parent[b]!=b:  # @32
                            b=parent[b]  # @33
                        if size[a]<size[b]:  # @35
                            temp=a  # @36
                            a=b  # @37
                            b=temp  # @38
                        parent[b]=a  # @40
                        size[a]+=size[b]  # @41
                        best=max(best,size[a])  # @42
        return 2*best>n  # @47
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
    for token in rootTokens:
        if token != "null":
            data.range(data.integer(token), 1, 63)
    vals=[data.integer(tok) for tok in rootTokens if tok!="null"]
    n=len(vals)
    data.check(n%2==1 and set(vals)==set(range(1,n+1)),"节点数须为奇数，编号为 1 至节点数且无重复。")
    return s.btreeGameWinningMove(root,n,data.range(data.num(),1,n))
