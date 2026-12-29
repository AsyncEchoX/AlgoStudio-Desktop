from collections import deque  # @- 导入本题使用的标准库工具。
import heapq  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class TreeNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.left = None  # @8
            self.right = None  # @- 另一个方向也从空连接开始。
    def sortedArrayToBST(self, nums: list[int]) -> TreeNode | None:  # @10
        n = len(nums)  # @11
        if n == 0:  # @12
            return None  # @13
        root = Solution.TreeNode(nums[n // 2])  # @15
        queue = deque()  # @16
        lo = deque()  # @17
        hi = deque()  # @18
        queue.append(root)  # @19
        lo.append(0)  # @20
        hi.append(n)  # @21
        while len(queue) > 0:  # @22
            node = queue[0]  # @23
            queue.popleft()  # @24
            left = lo[0]  # @25
            lo.popleft()  # @26
            right = hi[0]  # @27
            hi.popleft()  # @28
            mid = (left + right) // 2  # @29
            if left < mid:  # @30
                node.left = Solution.TreeNode(nums[(left + mid) // 2])  # @31
                queue.append(node.left)  # @32
                lo.append(left)  # @33
                hi.append(mid)  # @34
            if mid + 1 < right:  # @36
                node.right = Solution.TreeNode(nums[(mid + 1 + right) // 2])  # @37
                queue.append(node.right)  # @38
                lo.append(mid + 1)  # @39
                hi.append(right)  # @40
        return root  # @43
# %%
def solve(data, s):
    nums = data.ints()
    for z in range(1, len(nums)):
        data.check(nums[z - 1] < nums[z], "输入需要严格递增。")
    data.check(len(nums) <= 31, "最多 31 个数。")
    result = []
    level = deque([s.sortedArrayToBST(nums)])
    while level:
        node = level.popleft()
        if not node:
            result.append("null")
        else:
            data.check(len(result) <= 512, "返回的结构不是树。")
            result.append(str(node.val))
            level.extend((node.left, node.right))
    while result and result[-1] == "null":
        result.pop()
    return result
