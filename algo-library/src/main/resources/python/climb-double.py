class Solution:  # @4 把解法和辅助方法放在同一类中。
    def climbStairs(self, n: int) -> int:  # @5
        a, b = 0, 1  # @6
        bit = 1  # @7
        while bit <= n // 2:  # @8
            bit *= 2  # @9
        while bit > 0:  # @11
            c = a * (2 * b - a)  # @12
            d = a * a + b * b  # @13
            if (n & bit) == 0:  # @14
                a = c  # @15
                b = d  # @16
            else:  # @17
                a = d  # @18
                b = c + d  # @19
            bit //= 2  # @21
        return b  # @23
# %%
def solve(data, s):
    return s.climbStairs(data.range(data.num(), 0, 45))
