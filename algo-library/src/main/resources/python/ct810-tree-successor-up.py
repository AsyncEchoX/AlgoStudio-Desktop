from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
            self.parent = None  # @- 父节点指针初始为空。
    def inorderSuccessor(self, node: TreeNode | None) -> TreeNode | None:  # @10
        if node.right is not None:  # @11
            cur = node.right  # @12
            while cur.left is not None:  # @13
                cur = cur.left  # @14
            return cur  # @16
        cur = node  # @18
        parent = cur.parent  # @19
        while parent is not None and parent.right == cur:  # @20
            cur = parent  # @21
            parent = cur.parent  # @22
        return parent  # @24
# %%
def solve(data, s):
    nodeTokens = data.words()
    data.check(len(nodeTokens) <= 63, "每棵树最多 63 个位置。")
    node = None if not nodeTokens or nodeTokens[0] == "null" else Solution.TreeNode(data.integer(nodeTokens[0]))
    nodeQueue = deque([node]) if node else deque()
    nodeIndex = 1
    while nodeIndex < len(nodeTokens) and nodeQueue:
        nodeParent = nodeQueue.popleft()
        for nodeSide in range(2):
            if nodeIndex == len(nodeTokens):
                break
            nodeToken = nodeTokens[nodeIndex]
            nodeIndex += 1
            if nodeToken == "null":
                continue
            nodeChild = Solution.TreeNode(data.integer(nodeToken))
            if nodeSide == 0:
                nodeParent.left = nodeChild
            else:
                nodeParent.right = nodeChild
            nodeQueue.append(nodeChild)
    data.check(all(v == "null" for v in nodeTokens[nodeIndex:]), "树中有节点缺少父节点。")
    pathIn=[]
    probe=node
    last=-2**63
    while probe or pathIn:
        while probe:
            pathIn.append(probe)
            probe=probe.left
        probe=pathIn.pop()
        data.check(last<probe.val,"须为严格二叉搜索树。")
        last=probe.val
        probe=probe.right
    keyIn=data.num()
    levelIn=[] if node is None else [node]
    selectedIn=None
    valuesIn=set()
    for currentIn in levelIn:
        data.check(currentIn.val not in valuesIn,"节点值不能重复。")
        valuesIn.add(currentIn.val)
        if currentIn.val==keyIn:
            selectedIn=currentIn
        for childIn in (currentIn.left,currentIn.right):
            if childIn is not None:
                childIn.parent=currentIn
                levelIn.append(childIn)
    data.check(selectedIn is not None,"给出的节点不在树中。")
    node=selectedIn
    resultOut=s.inorderSuccessor(node)
    return "null" if resultOut is None else str(resultOut.val)
