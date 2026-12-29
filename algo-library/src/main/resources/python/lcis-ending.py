class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findLengthOfLCIS(self, nums: list[int]) -> int:  # @5
        dp = [0] * (len(nums))  # @6
        best = 0  # @7
        for i in range(len(nums)):  # @8
            dp[i] = 1  # @9
            if i > 0 and nums[i] > nums[i - 1]:  # @10
                dp[i] = dp[i - 1] + 1  # @11
            best = max(best, dp[i])  # @13
        return best  # @15
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 64, "nums 长度应在 0 到 64 之间。")
    for item in nums:
        data.check(-1000000 <= item and item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。")
    return s.findLengthOfLCIS(nums)
