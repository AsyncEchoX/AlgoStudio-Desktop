class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def fib(self, n: int) -> int:  # @5
        a = 0  # @6
        b = 1  # @7
        bit = 1  # @8
        while bit <= n // 2:  # @9
            bit *= 2  # @10
        while bit > 0:  # @12
            even = a * (2 * b - a)  # @13
            odd = a * a + b * b  # @14
            if (n & bit) == 0:  # @15
                a = even  # @16
                b = odd  # @17
            else:  # @18
                a = odd  # @19
                b = even + odd  # @20
            bit //= 2  # @22
        return a  # @24
# %%
def solve(data, s):
    n = data.num()
    data.check(0 <= n and n <= 30, "n 取值为 0 至 30。")
    return s.fib(n)
