class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findNumberOfLIS(self, nums: list[int]) -> int:  # @5
        dp = [0] * (len(nums))  # @6
        ways = [0] * (len(nums))  # @7
        best = 0  # @8
        for i in range(len(nums)):  # @9
            dp[i] = 1  # @10
            ways[i] = 1  # @11
            for j in range(i):  # @12
                if nums[j] >= nums[i]:  # @13
                    continue  # @14
                if dp[j] + 1 > dp[i]:  # @16
                    dp[i] = dp[j] + 1  # @17
                    ways[i] = ways[j]  # @18
                else:  # @19
                    if dp[j] + 1 == dp[i]:  # @20
                        ways[i] += ways[j]  # @21
            best = max(best, dp[i])  # @25
        ans = 0  # @27
        for i in range(len(nums)):  # @28
            if dp[i] == best:  # @29
                ans += ways[i]  # @30
        return ans  # @33
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 32, "nums 长度应在 0 到 32 之间。")
    for item in nums:
        data.check(-1000000 <= item and item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。")
    return s.findNumberOfLIS(nums)
