from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    class ListNode:  # @10
        def __init__(self, val: int):  # @11
            self.val = val  # @12
            self.next = None  # @13
    def isSubPath(self,head,root):  # @15
        a = []  # @16
        while head:  # @17
            a.append(head.val)  # @18
            head = head.next  # @19
        m = len(a)  # @21
        pi = [0]*m  # @22
        for i in range(1,m):  # @23
            j = pi[i-1]  # @24
            while j > 0 and a[i]!=a[j]:  # @25
                j = pi[j-1]  # @26
            if a[i]==a[j]:  # @28
                j += 1  # @29
            pi[i] = j  # @31
        ok = self.visit(root,a,pi,0)  # @33
        return ok  # @34
    def visit(self,node,a,pi,j):  # @36
        if not node:  # @37
            return False  # @38
        while j>0 and node.val != a[j]:  # @40
            j = pi[j-1]  # @41
        if node.val == a[j]:  # @43
            j += 1  # @44
        if j == len(a):  # @46
            return True  # @47
        ok = self.visit(node.left,a,pi,j) or self.visit(node.right,a,pi,j)  # @49
        return ok  # @50
# %%
def solve(data, s):
    headValues = data.ints()
    data.check(len(headValues) <= 100, "链表最多 100 项。")
    head = None
    for headValue in reversed(headValues):
        headChild = Solution.ListNode(headValue)
        headChild.next = head
        head = headChild
    data.check(1<=len(headValues)<=30,"链表长度为 1 至 30。")
    for x in headValues:
        data.range(x,1,100)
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
            data.range(data.integer(token), 1, 100)
    return s.isSubPath(head,root)
