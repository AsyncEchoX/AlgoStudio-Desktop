class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def jump(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        if n == 0:  # @7
            return -1  # @8
        dp = [0] * n  # @10
        dp[:] = [n] * len(dp)  # @11
        dp[0] = 0  # @12
        for i in range(n):  # @13
            if dp[i] == n:  # @14
                continue  # @15
            last = i + min(nums[i], n - 1 - i)  # @17
            for j in range(i + 1, last + 1):  # @18
                dp[j] = min(dp[j], dp[i] + 1)  # @19
        return -1 if dp[n - 1] == n else dp[n - 1]  # @22
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 128, "nums 长度应在 0 到 128 之间。")
    for item in nums:
        data.check(0 <= item and item <= 1000000000, "nums 每个值应在 0 至 1000000000 之间。")
    return s.jump(nums)
