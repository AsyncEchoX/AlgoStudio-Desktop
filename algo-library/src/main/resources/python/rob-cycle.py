class Solution:  # @4 把解法和辅助方法放在同一类中。
    def rob(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        if n == 0:  # @7
            return 0  # @8
        if n == 1:  # @10
            return nums[0]  # @11
        a = self.line(nums, 0, n - 1)  # @13
        b = self.line(nums, 1, n)  # @14
        return max(a, b)  # @15

    def line(self, nums: list[int], left: int, right: int) -> int:  # @18
        prev2, prev1 = 0, 0  # @19
        for i in range(left, right):  # @20
            cur = max(prev1, prev2 + nums[i])  # @21
            prev2 = prev1  # @22
            prev1 = cur  # @23
        return prev1  # @25
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 60, '最多 60 间房')
    for x in a:
        data.range(x, 0, 10000000)
    return s.rob(a)
