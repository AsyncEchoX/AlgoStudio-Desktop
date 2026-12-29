from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
            self.next = None  # @- 同一层的后继初始为空。
    def connect(self, root: TreeNode | None) -> TreeNode | None:  # @10
        queue = deque()  # @11
        if root is not None:  # @12
            queue.append(root)  # @13
        while len(queue) > 0:  # @15
            size = len(queue)  # @16
            prev = None  # @17
            for i in range(size):  # @18
                cur = queue[0]  # @19
                queue.popleft()  # @20
                if prev is not None:  # @21
                    prev.next = cur  # @22
                prev = cur  # @24
                if cur.left is not None:  # @25
                    queue.append(cur.left)  # @26
                    queue.append(cur.right)  # @27
        return root  # @31
# %%
def solve(data, s):
    rootTokens = data.words()
    data.check(len(rootTokens) & (len(rootTokens)+1) == 0 and "null" not in rootTokens, "请输入完美二叉树的完整层序。")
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
    treeResult=s.connect(root)
    result=[]
    levelOut=[] if treeResult is None else [treeResult]
    while levelOut:
        childrenOut=[]
        for j, u in enumerate(levelOut):
            data.check(u.next is (levelOut[j+1] if j+1<len(levelOut) else None),"同层指针指向有误。")
            result.append(str(u.val))
            if u.left is not None:
                childrenOut.append(u.left)
            if u.right is not None:
                childrenOut.append(u.right)
        result.append("#")
        levelOut=childrenOut
    return result
