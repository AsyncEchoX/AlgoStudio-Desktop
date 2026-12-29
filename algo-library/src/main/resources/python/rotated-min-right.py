class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findMin(self, nums: list[int]) -> int:  # @5
        left = 0  # @6
        right = len(nums) - 1  # @7
        while left < right:  # @8
            mid = (left + right) // 2  # @9
            if nums[mid] > nums[right]:  # @10
                left = mid + 1  # @11
            else:  # @12
                right = mid  # @13
        return nums[left]  # @16
# %%
def solve(data, s):
    nums = data.ints()
    data.check(len(nums) > 0, "数组不能为空。")
    return s.findMin(nums)
