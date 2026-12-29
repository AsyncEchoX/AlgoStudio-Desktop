class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findInMountainArray(self, nums: list[int], target: int) -> int:  # @5
        for i in range(len(nums)):  # @6
            if nums[i] == target:  # @7
                return i  # @8
        return -1  # @11
# %%
def solve(data, s):
    nums = data.ints()
    target = data.num()
    data.check(3 <= len(nums) and len(nums) <= 64, "nums 长度应在 3 到 64 之间。")
    for item in nums:
        data.check(0 <= item and item <= 1000000000, "nums 每个值应在 0 至 1000000000 之间。")
    data.check(0 <= target and target <= 1000000000, "target 取值为 0 至 1000000000。")
    peakCheck = 1
    while peakCheck < len(nums) and nums[peakCheck - 1] < nums[peakCheck]:
        peakCheck += 1
    data.check(1 < peakCheck and peakCheck < len(nums), "峰值不能在端点。")
    for jIn in range(peakCheck, len(nums)):
        data.check(nums[jIn] < nums[jIn - 1], "越过峰值后必须严格下降。")
    return s.findInMountainArray(nums, target)
