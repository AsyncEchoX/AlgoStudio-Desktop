class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def searchInsert(self, nums: list[int], target: int) -> int:  # @5
        step = 1  # @6
        while step <= len(nums) and nums[step - 1] < target:  # @7
            step *= 2  # @8
        pos = 0  # @10
        while step > 0:  # @11
            end = pos + step  # @12
            if end <= len(nums) and nums[end - 1] < target:  # @13
                pos = end  # @14
            step = step // 2  # @16
        return pos  # @18
# %%
def solve(data, s):
    nums = data.ints()
    target = data.num()
    data.check(0 <= len(nums) and len(nums) <= 64, "nums 长度应在 0 到 64 之间。")
    for item in nums:
        data.check(-2147483648 <= item and item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。")
    for z in range(1, len(nums)):
        data.check(nums[z - 1] < nums[z], "输入需要严格递增。")
    return s.searchInsert(nums, target)
