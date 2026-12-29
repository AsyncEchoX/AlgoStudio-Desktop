class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def longestSubarray(self, nums: list[int]) -> int:  # @5
        zeros = 0  # @6
        left = 0  # @7
        best = 0  # @8
        for right in range(len(nums)):  # @9
            if nums[right] == 0:  # @10
                zeros += 1  # @11
            while zeros > 1:  # @13
                if nums[left] == 0:  # @14
                    zeros -= 1  # @15
                left += 1  # @17
            best = max(best, right - left)  # @19
        return best  # @21
# %%
def solve(data, s):
    nums = data.ints()
    data.check(1 <= len(nums) and len(nums) <= 64, "nums 长度应在 1 到 64 之间。")
    for item in nums:
        data.check(0 <= item and item <= 1, "nums 每个值应在 0 至 1 之间。")
    return s.longestSubarray(nums)
