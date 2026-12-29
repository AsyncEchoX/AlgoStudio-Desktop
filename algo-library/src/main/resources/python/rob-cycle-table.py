class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def rob(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        if n == 1:  # @7
            return nums[0]  # @8
        dp = [[0] * 2 for _ in range(n + 2)]  # @10
        for i in range(n):  # @11
            dp[i + 2][0] = dp[i + 1][0]  # @12
            dp[i + 2][1] = dp[i + 1][1]  # @13
            if i > 0:  # @14
                dp[i + 2][0] = max(dp[i + 2][0], dp[i][0] + nums[i])  # @15
            if i < n - 1:  # @17
                dp[i + 2][1] = max(dp[i + 2][1], dp[i][1] + nums[i])  # @18
        return max(dp[n + 1][0], dp[n + 1][1])  # @21
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 60, "nums 长度应在 0 到 60 之间。")
    for item in nums:
        data.check(0 <= item and item <= 10000000, "nums 每个值应在 0 至 10000000 之间。")
    return s.rob(nums)
