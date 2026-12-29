from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def twoSumBSTs(self,first,second,target):  # @10
        up=[]  # @11
        down=[]  # @12
        while (first or up) and (second or down):  # @13
            while first:  # @14
                up.append(first)  # @15
                first=first.left  # @16
            while second:  # @18
                down.append(second)  # @19
                second=second.right  # @20
            sum=up[-1].val+down[-1].val  # @22
            if sum==target:  # @23
                return True  # @24
            if sum<target:  # @26
                first=up.pop().right  # @27
            else:  # @28
                second=down.pop().left  # @29
        return False  # @32
# %%
def solve(data, s):
    firstTokens = data.words()
    data.check(len(firstTokens) <= 63, "每棵树最多 63 个位置。")
    first = None if not firstTokens or firstTokens[0] == "null" else Solution.TreeNode(data.integer(firstTokens[0]))
    firstQueue = deque([first]) if first else deque()
    firstIndex = 1
    while firstIndex < len(firstTokens) and firstQueue:
        firstParent = firstQueue.popleft()
        for firstSide in range(2):
            if firstIndex == len(firstTokens):
                break
            firstToken = firstTokens[firstIndex]
            firstIndex += 1
            if firstToken == "null":
                continue
            firstChild = Solution.TreeNode(data.integer(firstToken))
            if firstSide == 0:
                firstParent.left = firstChild
            else:
                firstParent.right = firstChild
            firstQueue.append(firstChild)
    data.check(all(v == "null" for v in firstTokens[firstIndex:]), "树中有节点缺少父节点。")
    firstTodo = []
    firstScan = first
    firstOrdered = []
    while firstScan is not None or len(firstTodo) > 0:
        while firstScan is not None:
            firstTodo.append(firstScan)
            firstScan = firstScan.left
        firstScan = firstTodo[-1]
        firstTodo.pop()
        data.check(len(firstOrdered) == 0 or firstOrdered[-1] < firstScan.val, "请输入中序严格递增的二叉搜索树。")
        firstOrdered.append(firstScan.val)
        firstScan = firstScan.right
    secondTokens = data.words()
    data.check(len(secondTokens) <= 63, "每棵树最多 63 个位置。")
    second = None if not secondTokens or secondTokens[0] == "null" else Solution.TreeNode(data.integer(secondTokens[0]))
    secondQueue = deque([second]) if second else deque()
    secondIndex = 1
    while secondIndex < len(secondTokens) and secondQueue:
        secondParent = secondQueue.popleft()
        for secondSide in range(2):
            if secondIndex == len(secondTokens):
                break
            secondToken = secondTokens[secondIndex]
            secondIndex += 1
            if secondToken == "null":
                continue
            secondChild = Solution.TreeNode(data.integer(secondToken))
            if secondSide == 0:
                secondParent.left = secondChild
            else:
                secondParent.right = secondChild
            secondQueue.append(secondChild)
    data.check(all(v == "null" for v in secondTokens[secondIndex:]), "树中有节点缺少父节点。")
    secondTodo = []
    secondScan = second
    secondOrdered = []
    while secondScan is not None or len(secondTodo) > 0:
        while secondScan is not None:
            secondTodo.append(secondScan)
            secondScan = secondScan.left
        secondScan = secondTodo[-1]
        secondTodo.pop()
        data.check(len(secondOrdered) == 0 or secondOrdered[-1] < secondScan.val, "请输入中序严格递增的二叉搜索树。")
        secondOrdered.append(secondScan.val)
        secondScan = secondScan.right
    return s.twoSumBSTs(first,second,data.num())
