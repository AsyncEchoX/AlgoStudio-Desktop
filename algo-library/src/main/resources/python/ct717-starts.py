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
        stack = []  # @21
        if root:  # @22
            stack.append(root)  # @23
        while stack:  # @25
            node = stack.pop()  # @26
            if self.visit(node,a,0):  # @27
                return True  # @28
            if node.right:  # @30
                stack.append(node.right)  # @31
            if node.left:  # @33
                stack.append(node.left)  # @34
        return False  # @37
    def visit(self,node,a,i):  # @39
        if not node or node.val != a[i]:  # @40
            return False  # @41
        if i+1 == len(a):  # @43
            return True  # @44
        ok = self.visit(node.left,a,i+1) or self.visit(node.right,a,i+1)  # @46
        return ok  # @47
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
