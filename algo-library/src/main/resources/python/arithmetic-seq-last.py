class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def longestArithSeqLength(self, nums: list[int]) -> int:  # @5
        dp = []  # @6
        best = min(1, len(nums))  # @7
        for right in range(len(nums)):  # @8
            dp.append({})  # @9
            for left in range(right):  # @10
                diff = nums[right] - nums[left]  # @11
                size = dp[left].get(diff, 1) + 1  # @12
                dp[right][diff] = max(dp[right].get(diff, 0), size)  # @13
                best = max(best, size)  # @14
        return best  # @17
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 17, "nums 长度应在 0 到 17 之间。")
    for item in nums:
        data.check(-2147483648 <= item and item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。")
    return s.longestArithSeqLength(nums)
