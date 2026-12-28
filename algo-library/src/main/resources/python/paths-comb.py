class Solution:  # @4 把解法和辅助方法放在同一类中。
    def uniquePaths(self, m: int, n: int) -> int:  # @5
        steps = m + n - 2  # @6
        k = min(m - 1, n - 1)  # @7
        value = 1  # @8
        for i in range(1, k + 1):  # @9
            factor = steps - k + i  # @10
            value = value * factor // i  # @11 先乘分子再做整除，每轮都能得到精确的组合数。
        return value  # @13
# %%
def solve(data, s):
    return s.uniquePaths(data.range(data.num(), 1, 17), data.range(data.num(), 1, 17))
