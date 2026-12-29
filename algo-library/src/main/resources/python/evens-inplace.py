class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def sortArrayByParity(self, nums: list[int]) -> list[int]:  # @5
        left = 0  # @6
        right = len(nums) - 1  # @7
        while left < right:  # @8
            while left < right and nums[left] % 2 == 0:  # @9
                left += 1  # @10
            while left < right and nums[right] % 2 != 0:  # @12
                right -= 1  # @13
            if left < right:  # @15
                saved = nums[left]  # @16
                nums[left] = nums[right]  # @17
                nums[right] = saved  # @18
                left += 1  # @19
                right -= 1  # @20
        return nums  # @23
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 64, "nums 长度应在 0 到 64 之间。")
    for item in nums:
        data.check(0 <= item and item <= 1000000, "nums 每个值应在 0 至 1000000 之间。")
    return s.sortArrayByParity(nums)
