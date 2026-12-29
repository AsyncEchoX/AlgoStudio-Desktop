class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def searchInsert(self, nums: list[int], target: int) -> int:  # @5
        low = 0  # @6
        high = len(nums)  # @7
        while low < high:  # @8
            mid = low + (high - low) // 2  # @9
            if nums[mid] < target:  # @10
                low = mid + 1  # @11
            else:  # @12
                high = mid  # @13
        return low  # @16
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
