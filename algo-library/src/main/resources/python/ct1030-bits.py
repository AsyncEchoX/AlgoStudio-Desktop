from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def simulate(self,root,targets):  # @10
        index=self.FindElements(root)  # @11
        out=[False]*len(targets)  # @12
        for i in range(len(targets)):  # @13
            out[i]=index.find(targets[i])  # @14
        return out  # @16
    class FindElements:  # @18
        origin=None  # @19
        def __init__(self,root):  # @20
            self.origin=root  # @21
            root.val=0  # @22
            q=deque()  # @23
            q.append(root)  # @24
            while q:  # @25
                node=q.popleft()  # @26
                if node.left:  # @27
                    node.left.val=2*node.val+1  # @28
                    q.append(node.left)  # @29
                if node.right:  # @31
                    node.right.val=2*node.val+2  # @32
                    q.append(node.right)  # @33
        def find(self,target):  # @37
            code=target+1  # @38
            bit=1  # @39
            while bit<=code//2:  # @40
                bit*=2  # @41
            bit//=2  # @43
            node=self.origin  # @44
            while bit>0 and node:  # @45
                node=node.left if (code&bit)==0 else node.right  # @46
                bit//=2  # @47
            return node is not None  # @49
# %%
def solve(data, s):
    rootTokens = data.words()
    data.check(len(rootTokens) <= 41, "每棵树最多 41 个位置。")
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
            data.range(data.integer(token), -1, -1)
    data.check(root is not None,"树不能为空。")
    targets=data.ints()
    data.check(len(targets)<=32,"至多 32 项查询。")
    for x in targets:
        data.range(x,0,1000000)
    return s.simulate(root,targets)
