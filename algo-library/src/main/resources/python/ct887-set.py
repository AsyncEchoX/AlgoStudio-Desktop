from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = self.parent = None  # @- 另一个方向也从空连接开始。
    def lowestCommonAncestor(self,p,q):  # @10
        seen = set()  # @11
        while p:  # @12
            seen.add(p)  # @13
            p = p.parent  # @14
        while q not in seen:  # @16
            q = q.parent  # @17
        return q  # @19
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
    keys=data.ints()
    data.check(len(keys)==2,"目标数量不合要求。")
    byvalue={}
    nodes=[node] if node else []
    for v in nodes:
        data.check(v.val not in byvalue,"节点值须唯一。")
        byvalue[v.val]=v
        for child in (v.left,v.right):
            if child:
                nodes.append(child)
                child.parent=v
    data.check(len(keys)==len(set(keys)),"目标互不相同。")
    selected=[]
    for k in keys:
        data.check(k in byvalue,"目标必须存在。")
        selected.append(byvalue[k])
    result=s.lowestCommonAncestor(selected[0],selected[1])
    return str(result.val) if result else "null"
