class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findInMountainArray(self, nums: list[int], target: int) -> int:  # @5
        left = 0  # @6
        right = len(nums) - 1  # @7
        while left < right:  # @8
            mid = (left + right) // 2  # @9
            if nums[mid] < nums[mid + 1]:  # @10
                left = mid + 1  # @11
            else:  # @12
                right = mid  # @13
        peak = left  # @16
        first = self.find(nums, target, 0, peak + 1, True)  # @17
        if first >= 0:  # @18
            return first  # @19
        second = self.find(nums, target, peak + 1, len(nums), False)  # @21
        return second  # @22

    def find(self, nums: list[int], target: int, left: int, right: int, rising: bool) -> int:  # @25
        while left < right:  # @26
            mid = (left + right) // 2  # @27
            value = nums[mid]  # @28
            if value == target:  # @29
                return mid  # @30
            if (value < target) == rising:  # @32
                left = mid + 1  # @33
            else:  # @34
                right = mid  # @35
        return -1  # @38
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
