class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def longestSubarray(self, nums: list[int]) -> int:  # @5
        previous = 0  # @6
        current = 0  # @7
        best = 0  # @8
        for value in nums:  # @9
            if value == 0:  # @10
                previous = current  # @11
                current = 0  # @12
            else:  # @13
                current += 1  # @14
            best = max(best, previous + current)  # @16
        return min(best, len(nums) - 1)  # @18
# %%
def solve(data, s):
    nums = data.ints()
    data.check(1 <= len(nums) and len(nums) <= 64, "nums 长度应在 1 到 64 之间。")
    for item in nums:
        data.check(0 <= item and item <= 1, "nums 每个值应在 0 至 1 之间。")
    return s.longestSubarray(nums)
