class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maxSumDivThree(self, nums: list[int]) -> int:  # @5
        dp = [0, -1, -1]  # @6
        for x in nums:  # @7
            following = dp.copy()  # @8
            for r in range(3):  # @9
                if dp[r] < 0:  # @10
                    continue  # @11
                value = dp[r] + x  # @13
                pos = value % 3  # @14
                following[pos] = max(following[pos], value)  # @15
            dp = following  # @17
        return dp[0]  # @19
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 64, "nums 长度应在 0 到 64 之间。")
    for item in nums:
        data.check(1 <= item and item <= 10000, "nums 每个值应在 1 至 10000 之间。")
    return s.maxSumDivThree(nums)
