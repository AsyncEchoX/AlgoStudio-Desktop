class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def search(self, nums: list[int], target: int) -> int:  # @5
        splitAt = len(nums)  # @6
        for i in range(1, len(nums)):  # @7
            if nums[i] < nums[i - 1]:  # @8
                splitAt = i  # @9
                break  # @10
        first = self.lowerSearch(nums, 0, splitAt, target)  # @13
        if first >= 0:  # @14
            return first  # @15
        second = self.lowerSearch(nums, splitAt, len(nums), target)  # @17
        return second  # @18

    def lowerSearch(self, nums: list[int], start: int, end: int, target: int) -> int:  # @21
        low = start  # @22
        high = end  # @23
        while low < high:  # @24
            mid = (low + high) // 2  # @25
            if nums[mid] < target:  # @26
                low = mid + 1  # @27
            else:  # @28
                high = mid  # @29
        return low if low < end and nums[low] == target else -1  # @32
# %%
def solve(data, s):
    nums = data.ints()
    target = data.num()
    data.check(0 <= len(nums) and len(nums) <= 80, "nums 长度应在 0 到 80 之间。")
    for item in nums:
        data.check(-1000000 <= item and item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。")
    drops = 0
    for iIn in range(len(nums)):
        if nums[iIn] > nums[(iIn + 1) % len(nums)]:
            drops += 1
    data.check(drops <= 1, "数组必须由非递减序列循环旋转而成。")
    return s.search(nums, target)
