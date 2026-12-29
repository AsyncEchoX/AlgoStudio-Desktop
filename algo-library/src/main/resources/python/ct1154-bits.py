from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def simulate(self,root,more):  # @10
        app=self.CBTInserter(root)  # @11
        parents=[]  # @12
        for x in more:  # @13
            value=app.insert(x)  # @14
            parents.append(value)  # @15
        first=app.get_root()  # @17
        level=[]  # @18
        q=deque()  # @19
        q.append(first)  # @20
        while q:  # @21
            node=q.popleft()  # @22
            level.append(node.val)  # @23
            if node.left:  # @24
                q.append(node.left)  # @25
            if node.right:  # @27
                q.append(node.right)  # @28
        return [parents,level]  # @31
    class CBTInserter:  # @33
        origin=None  # @34
        count=0  # @35
        def __init__(self,root):  # @36
            self.origin=root  # @37
            q=deque()  # @38
            q.append(root)  # @39
            while q:  # @40
                node=q.popleft()  # @41
                self.count+=1  # @42
                if node.left:  # @43
                    q.append(node.left)  # @44
                if node.right:  # @46
                    q.append(node.right)  # @47
        def insert(self,x):  # @51
            child=Solution.TreeNode(x)  # @52
            self.count+=1  # @53
            bit=1<<(self.count.bit_length()-2)  # @54
            parent=self.origin  # @55
            while bit>1:  # @56
                parent=parent.left if self.count&bit==0 else parent.right  # @57
                bit>>=1  # @58
            if self.count%2==0:  # @60
                parent.left=child  # @61
            else:  # @62
                parent.right=child  # @63
            return parent.val  # @65
        def get_root(self):  # @67
            return self.origin  # @68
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
            data.range(data.integer(token), 0, 5000)
    data.check(root is not None and len(rootTokens)<=31 and "null" not in rootTokens,"初始层序必须非空、无缺位且至多 31 项。")
    more=data.ints()
    data.check(len(more)<=24,"至多插入 24 次。")
    for x in more:
        data.range(x,0,5000)
    return s.simulate(root,more)
