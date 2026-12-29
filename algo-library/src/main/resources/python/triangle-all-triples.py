class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def largestPerimeter(self, nums: list[int]) -> int:  # @5
        best = 0  # @6
        for i in range(len(nums)):  # @7
            for j in range(i + 1, len(nums)):  # @8
                for k in range(j + 1, len(nums)):  # @9
                    total = nums[i] + nums[j] + nums[k]  # @10
                    longest = max(nums[i], max(nums[j], nums[k]))  # @11
                    if total - longest > longest:  # @12
                        best = max(best, total)  # @13
        return best  # @18
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 20, "nums 长度应在 0 到 20 之间。")
    for item in nums:
        data.check(1 <= item and item <= 1000000000, "nums 每个值应在 1 至 1000000000 之间。")
    return s.largestPerimeter(nums)
