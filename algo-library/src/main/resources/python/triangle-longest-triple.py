class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def largestPerimeter(self, nums: list[int]) -> int:  # @5
        nums.sort()  # @6
        for i in range(len(nums) - 1, 1, -1):  # @7
            shorter = nums[i - 2] + nums[i - 1]  # @8
            if shorter > nums[i]:  # @9
                return shorter + nums[i]  # @10
        return 0  # @13
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 20, "nums 长度应在 0 到 20 之间。")
    for item in nums:
        data.check(1 <= item and item <= 1000000000, "nums 每个值应在 1 至 1000000000 之间。")
    return s.largestPerimeter(nums)
