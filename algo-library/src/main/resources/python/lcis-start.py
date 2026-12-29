class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findLengthOfLCIS(self, nums: list[int]) -> int:  # @5
        start = 0  # @6
        best = 0  # @7
        for i in range(len(nums)):  # @8
            if i > 0 and nums[i] <= nums[i - 1]:  # @9
                start = i  # @10
            best = max(best, i - start + 1)  # @12
        return best  # @14
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 64, "nums 长度应在 0 到 64 之间。")
    for item in nums:
        data.check(-1000000 <= item and item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。")
    return s.findLengthOfLCIS(nums)
