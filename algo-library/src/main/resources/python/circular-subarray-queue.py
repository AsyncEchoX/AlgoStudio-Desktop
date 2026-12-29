from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maxSubarraySumCircular(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        prefix = [0] * (2 * n + 1)  # @7
        queue = deque()  # @8
        queue.append(0)  # @9
        best = nums[0]  # @10
        for i in range(1, 2 * n + 1):  # @11
            prefix[i] = prefix[i - 1] + nums[(i - 1) % n]  # @12
            while queue[0] < i - n:  # @13
                queue.popleft()  # @14
            best = max(best, prefix[i] - prefix[queue[0]])  # @16
            while len(queue) > 0 and prefix[queue[-1]] >= prefix[i]:  # @17
                queue.pop()  # @18
            queue.append(i)  # @20
        return best  # @22
# %%
def solve(data, s):
    nums = data.ints()
    data.check(1 <= len(nums) and len(nums) <= 48, "nums 长度应在 1 到 48 之间。")
    for item in nums:
        data.check(-1000000 <= item and item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。")
    return s.maxSubarraySumCircular(nums)
