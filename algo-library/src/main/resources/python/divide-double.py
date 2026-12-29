class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def divide(self, dividend: int, divisor: int) -> int:  # @5
        negative = (dividend < 0) != (divisor < 0)  # @6
        rest = abs(dividend)  # @7
        base = abs(divisor)  # @8
        quotient = 0  # @9
        while rest >= base:  # @10
            chunk = base  # @11
            units = 1  # @12
            while chunk + chunk <= rest:  # @13
                chunk += chunk  # @14
                units += units  # @15
            rest -= chunk  # @17
            quotient += units  # @18
        if negative:  # @20
            return -quotient  # @21
        if quotient > 2147483647:  # @23
            return 2147483647  # @24
        return quotient  # @26
# %%
def solve(data, s):
    dividend = data.num()
    divisor = data.num()
    data.check(divisor != 0, "除数不得为零。")
    return s.divide(dividend, divisor)
