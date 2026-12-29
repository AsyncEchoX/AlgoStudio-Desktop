class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def search(self, nums: list[int], target: int) -> int:  # @5
        left = 0  # @6
        right = len(nums)  # @7
        best = -1  # @8
        while left < right:  # @9
            if nums[left] == target:  # @10
                return left  # @11
            mid = left + (right - left) // 2  # @13
            if nums[mid] == target:  # @14
                best = mid  # @15
                right = mid  # @16
                continue  # @17
            if nums[left] == nums[mid]:  # @19
                left += 1  # @20
                continue  # @21
            if nums[left] < nums[mid]:  # @23
                if nums[left] < target and target < nums[mid]:  # @24
                    right = mid  # @25
                else:  # @26
                    left = mid + 1  # @27
            else:  # @29
                if nums[mid] < target and target <= nums[right - 1]:  # @30
                    left = mid + 1  # @31
                else:  # @32
                    right = mid  # @33
        return best  # @37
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
