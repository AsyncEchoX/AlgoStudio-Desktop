class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:  # @5
        nums.sort()  # @6
        result = []  # @7
        result.append([])  # @8
        previous = 0  # @9
        for i in range(len(nums)):  # @10
            size = len(result)  # @11
            start = previous if i > 0 and nums[i] == nums[i - 1] else 0  # @12
            for j in range(start, size):  # @13
                subset = result[j].copy()  # @14
                subset.append(nums[i])  # @15
                result.append(subset)  # @16
            previous = size  # @18
        return result  # @20
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 8, "nums 长度应在 0 到 8 之间。")
    for item in nums:
        data.check(-1000000 <= item and item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。")
    return s.subsetsWithDup(nums)
