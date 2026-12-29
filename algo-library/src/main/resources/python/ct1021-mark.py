from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def sufficientSubset(self,root,limit):  # @10
        if not root:  # @11
            return None  # @12
        order=[]  # @14
        sums=[]  # @15
        keep=set()  # @16
        order.append(root)  # @17
        sums.append(root.val)  # @18
        i=0  # @19
        while i<len(order):  # @20
            node=order[i]  # @21
            total=sums[i]  # @22
            if not node.left and not node.right and total>=limit:  # @23
                keep.add(node)  # @24
            if node.left:  # @26
                order.append(node.left)  # @27
                sums.append(total+node.left.val)  # @28
            if node.right:  # @30
                order.append(node.right)  # @31
                sums.append(total+node.right.val)  # @32
            i+=1  # @34
        while i>0:  # @36
            i-=1  # @37
            node=order[i]  # @38
            if node.left in keep:  # @39
                keep.add(node)  # @40
            else:  # @41
                node.left=None  # @42
            if node.right in keep:  # @44
                keep.add(node)  # @45
            else:  # @46
                node.right=None  # @47
        return root if root in keep else None  # @50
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
            data.range(data.integer(token), -100000, 100000)
    limit=data.range(data.num(),-1000000,1000000)
    result=s.sufficientSubset(root,limit)
    out=[]
    nodes=[result]
    for v in nodes:
        out.append(v.val if v else None)
        if v:
            nodes.extend([v.left,v.right])
    while out and out[-1] is None:
        out.pop()
    return out
