class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def monotoneIncreasingDigits(self, n: int) -> int:  # @5
        unit = 1  # @6
        while n > 0 and unit <= (n - 1) // 10:  # @7
            unit = unit * 10 + 1  # @8
        result = 0  # @10
        for layer in range(9):  # @11
            while unit > n - result:  # @12
                unit = unit // 10  # @13
            result += unit  # @15
        return result  # @17
# %%
def solve(data, s):
    n = data.num()
    data.check(0 <= n and n <= 1000000000, "n 取值为 0 至 1000000000。")
    return s.monotoneIncreasingDigits(n)
