class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findMin(self, nums: list[int]) -> int:  # @5
        left = 0  # @6
        right = len(nums) - 1  # @7
        while left < right:  # @8
            mid = left + (right - left) // 2  # @9
            if nums[mid] > nums[right]:  # @10
                left = mid + 1  # @11
            else:  # @12
                if nums[mid] < nums[right]:  # @13
                    right = mid  # @14
                else:  # @15
                    right -= 1  # @16
        return nums[left]  # @20
# %%
def solve(data, s):
    nums = data.ints()
    data.check(1 <= len(nums) and len(nums) <= 64, "nums 长度应在 1 到 64 之间。")
    for item in nums:
        data.check(-1000000 <= item and item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。")
    drops = 0
    for iIn in range(len(nums)):
        if nums[iIn] > nums[(iIn + 1) % len(nums)]:
            drops += 1
    data.check(drops <= 1, "输入必须由非递减数组旋转得到。")
    return s.findMin(nums)
