class Solution:  # @4 把解法和辅助方法放在同一类中。
    def rob(self, nums: list[int]) -> int:  # @5
        a, b = 0, 0  # @6
        for i in range(len(nums)):  # @7
            next = max(b, a + nums[i])  # @8
            a = b  # @9
            b = next  # @10
        return b  # @12
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 80, '最多演示 80 项')
    for x in a:
        data.range(x, 0, 10000000)
    return s.rob(a)
