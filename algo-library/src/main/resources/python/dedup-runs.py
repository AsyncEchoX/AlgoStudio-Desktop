class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def removeDuplicates(self, nums: list[int]) -> int:  # @5
        write = 0  # @6
        i = 0  # @7
        while i < len(nums):  # @8
            value = nums[i]  # @9
            nums[write] = value  # @10
            write += 1  # @11
            while i < len(nums) and nums[i] == value:  # @12
                i += 1  # @13
        return write  # @16
# %%
def solve(data, s):
    nums = data.ints()
    for z in range(1, len(nums)):
        data.check(nums[z - 1] <= nums[z], "输入需要非递减。")
    length=s.removeDuplicates(nums)
    return nums[:length]
