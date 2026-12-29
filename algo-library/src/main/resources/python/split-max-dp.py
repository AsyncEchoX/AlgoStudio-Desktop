class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def splitArray(self, nums: list[int], k: int) -> int:  # @5
        n = len(nums)  # @6
        prefix = [0] * (n + 1)  # @7
        for i in range(n):  # @8
            prefix[i + 1] = prefix[i] + nums[i]  # @9
        dp = [[0] * (n + 1) for _ in range(k + 1)]  # @11
        for i in range(k + 1):  # @12
            dp[i][:] = [prefix[n] + 1] * len(dp[i])  # @13
        dp[0][0] = 0  # @15
        for part in range(1, k + 1):  # @16
            for end in range(part, n + 1):  # @17
                for pos in range(part - 1, end):  # @18
                    cost = max(dp[part - 1][pos], prefix[end] - prefix[pos])  # @19
                    dp[part][end] = min(dp[part][end], cost)  # @20
        return dp[k][n]  # @24
# %%
def solve(data, s):
    nums = data.ints()
    k = data.num()
    data.check(1 <= len(nums) and len(nums) <= 20, "nums 长度应在 1 到 20 之间。")
    for item in nums:
        data.check(0 <= item and item <= 1000000, "nums 每个值应在 0 至 1000000 之间。")
    data.check(1 <= k and k <= len(nums), "段数要在 1 到数组长度之间。")
    return s.splitArray(nums, k)
