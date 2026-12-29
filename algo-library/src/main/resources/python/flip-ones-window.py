class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def longestOnes(self, nums: list[int], k: int) -> int:  # @5
        left = 0  # @6
        zeros = 0  # @7
        best = 0  # @8
        for right in range(len(nums)):  # @9
            if nums[right] == 0:  # @10
                zeros += 1  # @11
            while zeros > k:  # @13
                if nums[left] == 0:  # @14
                    zeros -= 1  # @15
                left += 1  # @17
            best = max(best, right - left + 1)  # @19
        return best  # @21
# %%
def solve(data, s):
    nums = data.ints()
    k = data.num()
    data.check(0 <= len(nums) and len(nums) <= 80, "nums 长度应在 0 到 80 之间。")
    for item in nums:
        data.check(0 <= item and item <= 1, "nums 每个值应在 0 至 1 之间。")
    data.check(0 <= k and k <= len(nums), "可改次数不能超过数组长度。")
    return s.longestOnes(nums, k)
