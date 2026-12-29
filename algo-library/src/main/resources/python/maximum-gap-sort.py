class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maximumGap(self, nums: list[int]) -> int:  # @5
        nums.sort()  # @6
        best = 0  # @7
        for i in range(1, len(nums)):  # @8
            best = max(best, nums[i] - nums[i - 1])  # @9
        return best  # @11
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 64, "nums 长度应在 0 到 64 之间。")
    for item in nums:
        data.check(0 <= item and item <= 1000000000, "nums 每个值应在 0 至 1000000000 之间。")
    return s.maximumGap(nums)
