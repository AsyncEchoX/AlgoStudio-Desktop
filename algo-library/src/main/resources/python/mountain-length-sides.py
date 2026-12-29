class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def longestMountain(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        left = [0] * n  # @7
        right = [0] * n  # @8
        for i in range(1, n):  # @9
            if nums[i] > nums[i - 1]:  # @10
                left[i] = left[i - 1] + 1  # @11
        for i in range(n - 2, -1, -1):  # @14
            if nums[i] > nums[i + 1]:  # @15
                right[i] = right[i + 1] + 1  # @16
        best = 0  # @19
        for i in range(n):  # @20
            if left[i] > 0 and right[i] > 0:  # @21
                best = max(best, left[i] + right[i] + 1)  # @22
        return best  # @25
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 64, "nums 长度应在 0 到 64 之间。")
    for item in nums:
        data.check(0 <= item and item <= 1000000, "nums 每个值应在 0 至 1000000 之间。")
    return s.longestMountain(nums)
