import heapq  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def longestSubarray(self, nums: list[int], limit: int) -> int:  # @5
        high = []  # @6
        low = []  # @7
        left = 0  # @8
        best = 0  # @9
        for right in range(len(nums)):  # @10
            heapq.heappush(high, [~nums[right], right])  # @11
            heapq.heappush(low, [nums[right], right])  # @12
            while (~high[0][0]) - low[0][0] > limit:  # @13
                left += 1  # @14
                while high[0][1] < left:  # @15
                    heapq.heappop(high)  # @16
                while low[0][1] < left:  # @18
                    heapq.heappop(low)  # @19
            best = max(best, right - left + 1)  # @22
        return best  # @24
# %%
def solve(data, s):
    nums = data.ints()
    limit = data.num()
    data.check(1 <= len(nums) and len(nums) <= 48, "nums 长度应在 1 到 48 之间。")
    for item in nums:
        data.check(-2147483648 <= item and item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。")
    data.check(0 <= limit and limit <= 2147483647, "limit 取值为 0 至 2147483647。")
    return s.longestSubarray(nums, limit)
