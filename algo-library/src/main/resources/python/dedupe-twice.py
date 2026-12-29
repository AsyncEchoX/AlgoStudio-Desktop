class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def removeDuplicates(self, nums: list[int]) -> int:  # @5
        write = 0  # @6
        for read in range(len(nums)):  # @7
            if write < 2 or nums[read] != nums[write - 2]:  # @8
                nums[write] = nums[read]  # @9
                write += 1  # @10
        return write  # @13
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 64, "nums 长度应在 0 到 64 之间。")
    for item in nums:
        data.check(-100000 <= item and item <= 100000, "nums 每个值应在 -100000 至 100000 之间。")
    for z in range(1, len(nums)):
        data.check(nums[z - 1] <= nums[z], "输入需要非递减。")
    size=s.removeDuplicates(nums)
    return nums[:size]
