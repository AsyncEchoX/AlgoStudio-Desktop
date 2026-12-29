class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def peakIndexInMountainArray(self, nums: list[int]) -> int:  # @5
        low = 1  # @6
        high = len(nums) - 2  # @7
        while low < high:  # @8
            mid = (low + high) // 2  # @9
            if nums[mid] < nums[mid + 1]:  # @10
                low = mid + 1  # @11
            else:  # @12
                high = mid  # @13
        return low  # @16
# %%
def solve(data, s):
    nums = data.ints()
    data.check(3 <= len(nums) and len(nums) <= 64, "山脉长度为 3 至 64。")
    peakIn = 1
    while peakIn < len(nums) and nums[peakIn] > nums[peakIn - 1]:
        peakIn += 1
    data.check(1 < peakIn and peakIn < len(nums), "峰点必须位于内部。")
    while peakIn < len(nums):
        data.check(nums[peakIn] < nums[peakIn - 1], "峰后需要严格递减，不能出现平台或第二个峰。")
        peakIn += 1
    return s.peakIndexInMountainArray(nums)
