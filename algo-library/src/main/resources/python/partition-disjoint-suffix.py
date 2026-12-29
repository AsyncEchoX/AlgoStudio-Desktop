class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def partitionDisjoint(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        suffix = [0] * n  # @7
        suffix[n - 1] = nums[n - 1]  # @8
        for i in range(n - 2, -1, -1):  # @9
            suffix[i] = min(nums[i], suffix[i + 1])  # @10
        high = nums[0]  # @12
        for i in range(1, n):  # @13
            high = max(high, nums[i - 1])  # @14
            if high <= suffix[i]:  # @15
                return i  # @16
        return -1  # @19
# %%
def solve(data, s):
    nums = data.ints()
    data.check(2 <= len(nums) and len(nums) <= 64, "nums 长度应在 2 到 64 之间。")
    for item in nums:
        data.check(-2147483648 <= item and item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。")
    boundIn = nums[0]
    maxIn = nums[0]
    stopIn = 0
    for iIn in range(1, len(nums)):
        maxIn = max(maxIn, nums[iIn])
        if nums[iIn] < boundIn:
            boundIn = maxIn
            stopIn = iIn
    data.check(stopIn < len(nums) - 1, "需要能切成两个合法的非空部分。")
    return s.partitionDisjoint(nums)
