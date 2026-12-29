class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def removeDuplicates(self, nums: list[int]) -> int:  # @5
        start = 0  # @6
        write = 0  # @7
        while start < len(nums):  # @8
            value = nums[start]  # @9
            end = start + 1  # @10
            while end < len(nums) and nums[end] == value:  # @11
                end += 1  # @12
            keep = min(2, end - start)  # @14
            for j in range(keep):  # @15
                nums[write] = value  # @16
                write += 1  # @17
            start = end  # @19
        return write  # @21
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
