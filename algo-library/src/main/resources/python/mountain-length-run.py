class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def longestMountain(self, nums: list[int]) -> int:  # @5
        up = 0  # @6
        down = 0  # @7
        best = 0  # @8
        for i in range(1, len(nums)):  # @9
            if nums[i] == nums[i - 1] or down > 0 and nums[i] > nums[i - 1]:  # @10
                up = 0  # @11
                down = 0  # @12
            if nums[i] > nums[i - 1]:  # @14
                up += 1  # @15
            if nums[i] < nums[i - 1]:  # @17
                down += 1  # @18
            if up > 0 and down > 0:  # @20
                best = max(best, up + down + 1)  # @21
        return best  # @24
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 64, "nums 长度应在 0 到 64 之间。")
    for item in nums:
        data.check(0 <= item and item <= 1000000, "nums 每个值应在 0 至 1000000 之间。")
    return s.longestMountain(nums)
