class Solution:  # @4 封装本题解法。
    def missingNumber(self, nums: list[int]) -> int:  # @5
        gap = len(nums)  # @6
        for i in range(len(nums)):  # @7
            gap ^= i  # @8
            gap ^= nums[i]  # @9
        return gap  # @11
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 80, "最多输入 80 个数。")
    for i in range(len(a)):
        data.range(a[i], 0, len(a))
        data.check(i == 0 or a[i - 1] < a[i], "编号应严格递增。")
    return s.missingNumber(a)
