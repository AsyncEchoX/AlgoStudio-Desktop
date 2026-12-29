class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def trailingZeroes(self, n: int) -> int:  # @5
        rest = n  # @6
        digits = 0  # @7
        while rest > 0:  # @8
            digits += rest % 5  # @9
            rest = rest // 5  # @10
        return (n - digits) // 4  # @12
# %%
def solve(data, s):
    n = data.num()
    data.check(0 <= n and n <= 1000000000, "n 取值为 0 至 1000000000。")
    return s.trailingZeroes(n)
