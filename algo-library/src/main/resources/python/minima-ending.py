class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def sumSubarrayMins(self, nums: list[int]) -> int:  # @5
        stack = []  # @6
        dp = [0] * (len(nums))  # @7
        total = 0  # @8
        for i in range(len(nums)):  # @9
            while len(stack) > 0 and nums[stack[-1]] >= nums[i]:  # @10
                stack.pop()  # @11
            prev = stack[-1] if len(stack) > 0 else -1  # @13
            dp[i] = nums[i] * (i - prev)  # @14
            if prev >= 0:  # @15
                dp[i] += dp[prev]  # @16
            stack.append(i)  # @18
            total = (total + dp[i]) % 1000000007  # @19
        return total  # @21
# %%
def solve(data, s):
    nums = data.ints()
    data.check(1 <= len(nums) and len(nums) <= 56, "nums 长度应在 1 到 56 之间。")
    for item in nums:
        data.check(1 <= item and item <= 1000000000, "nums 每个值应在 1 至 1000000000 之间。")
    return s.sumSubarrayMins(nums)
