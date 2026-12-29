from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def inorderSuccessor(self,root,p):  # @10
        st=[]  # @11
        prev=None  # @12
        while root or st:  # @13
            while root:  # @14
                st.append(root)  # @15
                root=root.left  # @16
            root=st.pop()  # @18
            if prev is p:  # @19
                return root  # @20
            prev=root  # @22
            root=root.right  # @23
        return None  # @25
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
    orig=[]
    rootOrdered = []
    while rootScan is not None or len(rootTodo) > 0:
        while rootScan is not None:
            rootTodo.append(rootScan)
            rootScan = rootScan.left
        rootScan = rootTodo[-1]
        rootTodo.pop()
        data.check(len(rootOrdered) == 0 or rootOrdered[-1] < rootScan.val, "请输入中序严格递增的二叉搜索树。")
        rootOrdered.append(rootScan.val)
        orig.append(rootScan)
        rootScan = rootScan.right
    target=data.num()
    data.check(target in rootOrdered,"目标节点必须存在。")
    result=s.inorderSuccessor(root,orig[rootOrdered.index(target)])
    data.check(result is None or result in orig,"返回值必须是树中的节点。")
    return str(result.val) if result else "null"
