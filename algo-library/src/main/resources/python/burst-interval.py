class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maxCoins(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        a = [0] * (n + 2)  # @7
        a[0] = 1  # @8
        a[n + 1] = 1  # @9
        for i in range(n):  # @10
            a[i + 1] = nums[i]  # @11
        dp = [[0] * (n + 2) for _ in range(n + 2)]  # @13
        for width in range(2, n + 2):  # @14
            for left in range(n + 2 - width):  # @15
                right = left + width  # @16
                for last in range(left + 1, right):  # @17
                    gain = a[left] * a[last] * a[right]  # @18
                    score = dp[left][last] + gain + dp[last][right]  # @19
                    dp[left][right] = max(dp[left][right], score)  # @20
        return dp[0][n + 1]  # @24
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 13, "nums 长度应在 0 到 13 之间。")
    for item in nums:
        data.check(0 <= item and item <= 100, "nums 每个值应在 0 至 100 之间。")
    return s.maxCoins(nums)
