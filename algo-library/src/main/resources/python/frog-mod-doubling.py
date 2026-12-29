class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def numWays(self, n: int) -> int:  # @5
        target = n + 1  # @6
        mod = 1000000007  # @7
        a = 0  # @8
        b = 1  # @9
        bit = 1  # @10
        while bit <= target // 2:  # @11
            bit *= 2  # @12
        while bit > 0:  # @14
            even = a * ((2 * b - a + mod) % mod) % mod  # @15
            odd = (a * a + b * b) % mod  # @16
            if (target & bit) == 0:  # @17
                a = even  # @18
                b = odd  # @19
            else:  # @20
                a = odd  # @21
                b = (even + odd) % mod  # @22
            bit //= 2  # @24
        return a  # @26
# %%
def solve(data, s):
    n = data.num()
    data.check(0 <= n and n <= 100, "n 取值为 0 至 100。")
    return s.numWays(n)
