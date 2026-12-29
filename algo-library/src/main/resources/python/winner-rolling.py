class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def predictTheWinner(self, nums: list[int]) -> bool:  # @5
        dp = nums.copy()  # @6
        for i in range(len(nums) - 2, -1, -1):  # @7
            for j in range(i + 1, len(nums)):  # @8
                takeLeft = nums[i] - dp[j]  # @9
                takeRight = nums[j] - dp[j - 1]  # @10
                dp[j] = max(takeLeft, takeRight)  # @11
        return dp[len(nums) - 1] >= 0  # @14
# %%
def solve(data, s):
    nums = data.ints()
    data.check(1 <= len(nums) and len(nums) <= 20, "nums 长度应在 1 到 20 之间。")
    for item in nums:
        data.check(0 <= item and item <= 10000000, "nums 每个值应在 0 至 10000000 之间。")
    return s.predictTheWinner(nums)
