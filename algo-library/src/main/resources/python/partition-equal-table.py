class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def canPartition(self, nums: list[int]) -> bool:  # @5
        total = 0  # @6
        for value in nums:  # @7
            total += value  # @8
        if total % 2 != 0:  # @10
            return False  # @11
        n = len(nums)  # @13
        goal = total // 2  # @14
        dp = [[False] * (goal + 1) for _ in range(n + 1)]  # @15
        dp[0][0] = True  # @16
        for i in range(1, n + 1):  # @17
            value = nums[i - 1]  # @18
            for j in range(goal + 1):  # @19
                dp[i][j] = dp[i - 1][j]  # @20
                if j >= value:  # @21
                    dp[i][j] = dp[i][j] or dp[i - 1][j - value]  # @22
        return dp[n][goal]  # @26
# %%
def solve(data, s):
    nums = data.ints()
    data.check(1 <= len(nums) and len(nums) <= 32, "nums 长度应在 1 到 32 之间。")
    for item in nums:
        data.check(1 <= item and item <= 160, "nums 每个值应在 1 至 160 之间。")
    cap = 0
    for value in nums:
        cap += value
    data.check(cap <= 160, "本课总和最多 160。")
    return s.canPartition(nums)
