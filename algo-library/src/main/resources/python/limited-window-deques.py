from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def longestSubarray(self, nums: list[int], limit: int) -> int:  # @5
        high = deque()  # @6
        low = deque()  # @7
        left = 0  # @8
        best = 0  # @9
        for right in range(len(nums)):  # @10
            while len(high) > 0 and nums[high[-1]] <= nums[right]:  # @11
                high.pop()  # @12
            while len(low) > 0 and nums[low[-1]] >= nums[right]:  # @14
                low.pop()  # @15
            high.append(right)  # @17
            low.append(right)  # @18
            while (nums[high[0]]) - nums[low[0]] > limit:  # @19
                if high[0] == left:  # @20
                    high.popleft()  # @21
                if low[0] == left:  # @23
                    low.popleft()  # @24
                left += 1  # @26
            best = max(best, right - left + 1)  # @28
        return best  # @30
# %%
def solve(data, s):
    nums = data.ints()
    limit = data.num()
    data.check(1 <= len(nums) and len(nums) <= 48, "nums 长度应在 1 到 48 之间。")
    for item in nums:
        data.check(-2147483648 <= item and item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。")
    data.check(0 <= limit and limit <= 2147483647, "limit 取值为 0 至 2147483647。")
    return s.longestSubarray(nums, limit)
