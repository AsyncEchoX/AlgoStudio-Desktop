class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findUnsortedSubarray(self, nums: list[int]) -> int:  # @5
        ordered = nums.copy()  # @6
        ordered.sort()  # @7
        left = 0  # @8
        right = len(nums) - 1  # @9
        while left <= right and nums[left] == ordered[left]:  # @10
            left += 1  # @11
        while right >= left and nums[right] == ordered[right]:  # @13
            right -= 1  # @14
        length = right - left + 1  # @16
        return length  # @17
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 64, "nums 长度应在 0 到 64 之间。")
    for item in nums:
        data.check(-2147483648 <= item and item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。")
    return s.findUnsortedSubarray(nums)
