class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def search(self, nums: list[int], target: int) -> int:  # @5
        left = self.boundary(nums, target, False)  # @6
        right = self.boundary(nums, target, True)  # @7
        return right - left  # @8

    def boundary(self, nums: list[int], target: int, upper: bool) -> int:  # @11
        low = 0  # @12
        high = len(nums)  # @13
        while low < high:  # @14
            mid = low + (high - low) // 2  # @15
            if nums[mid] < target or upper and nums[mid] == target:  # @16
                low = mid + 1  # @17
            else:  # @18
                high = mid  # @19
        return low  # @22
# %%
def solve(data, s):
    nums = data.ints()
    target = data.num()
    data.check(len(nums) <= 80, "数组最多 80 项。")
    for z in range(1, len(nums)):
        data.check(nums[z - 1] <= nums[z], "输入需要非递减。")
    return s.search(nums, target)
