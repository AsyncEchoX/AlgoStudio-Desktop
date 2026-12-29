class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def triangleNumber(self, nums: list[int]) -> int:  # @5
        nums.sort()  # @6
        count = 0  # @7
        for k in range(len(nums) - 1, 1, -1):  # @8
            left = 0  # @9
            right = k - 1  # @10
            while left < right:  # @11
                if nums[left] + nums[right] > nums[k]:  # @12
                    count += right - left  # @13
                    right -= 1  # @14
                else:  # @15
                    left += 1  # @16
        return count  # @20
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 32, "nums 长度应在 0 到 32 之间。")
    for item in nums:
        data.check(0 <= item and item <= 100000, "nums 每个值应在 0 至 100000 之间。")
    return s.triangleNumber(nums)
