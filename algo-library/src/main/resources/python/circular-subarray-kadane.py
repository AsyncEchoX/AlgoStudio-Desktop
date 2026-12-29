class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maxSubarraySumCircular(self, nums: list[int]) -> int:  # @5
        total = nums[0]  # @6
        high = nums[0]  # @7
        low = nums[0]  # @8
        best = nums[0]  # @9
        worst = nums[0]  # @10
        for i in range(1, len(nums)):  # @11
            x = nums[i]  # @12
            total += x  # @13
            high = max(x, high + x)  # @14
            low = min(x, low + x)  # @15
            best = max(best, high)  # @16
            worst = min(worst, low)  # @17
        if best < 0:  # @19
            return best  # @20
        return max(best, total - worst)  # @22
# %%
def solve(data, s):
    nums = data.ints()
    data.check(1 <= len(nums) and len(nums) <= 48, "nums 长度应在 1 到 48 之间。")
    for item in nums:
        data.check(-1000000 <= item and item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。")
    return s.maxSubarraySumCircular(nums)
