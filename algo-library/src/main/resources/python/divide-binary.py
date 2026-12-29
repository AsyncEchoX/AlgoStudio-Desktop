class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def divide(self, dividend: int, divisor: int) -> int:  # @5
        negative = (dividend < 0) != (divisor < 0)  # @6
        rest = abs(dividend)  # @7
        base = abs(divisor)  # @8
        quotient = 0  # @9
        for bit in range(31, -1, -1):  # @10
            chunk = base << bit  # @11
            if rest >= chunk:  # @12
                rest -= chunk  # @13
                quotient += 1 << bit  # @14
        if negative:  # @17
            return -quotient  # @18
        if quotient > 2147483647:  # @20
            return 2147483647  # @21
        return quotient  # @23
# %%
def solve(data, s):
    dividend = data.num()
    divisor = data.num()
    data.check(divisor != 0, "除数不得为零。")
    return s.divide(dividend, divisor)
