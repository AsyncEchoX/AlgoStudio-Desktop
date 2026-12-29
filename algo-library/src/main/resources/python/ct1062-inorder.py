from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def rangeSumBST(self,root,low,high):  # @10
        st=[]  # @11
        node=root  # @12
        sum=0  # @13
        while node or st:  # @14
            while node:  # @15
                if node.val<low:  # @16
                    node=node.right  # @17
                else:  # @18
                    st.append(node)  # @19
                    node=node.left  # @20
            if not st:  # @23
                break  # @24
            node=st.pop()  # @26
            if node.val>high:  # @27
                break  # @28
            sum+=node.val  # @30
            node=node.right  # @31
        return sum  # @33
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
    rootTodo = []
    rootScan = root
    rootOrdered = []
    while rootScan is not None or len(rootTodo) > 0:
        while rootScan is not None:
            rootTodo.append(rootScan)
            rootScan = rootScan.left
        rootScan = rootTodo[-1]
        rootTodo.pop()
        data.check(len(rootOrdered) == 0 or rootOrdered[-1] < rootScan.val, "请输入中序严格递增的二叉搜索树。")
        rootOrdered.append(rootScan.val)
        rootScan = rootScan.right
    for x in rootOrdered:
        data.range(x,1,100000)
    low=data.range(data.num(),1,100000)
    return s.rangeSumBST(root,low,data.range(data.num(),low,100000))
