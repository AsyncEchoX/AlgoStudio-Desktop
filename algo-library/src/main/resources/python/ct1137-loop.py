class Solution:  # @4 封装本题解法。
    def addDigits(self, num: int) -> int:  # @5
        value = num  # @6
        while value >= 10:  # @7
            sum = 0  # @8
            while value > 0:  # @9
                digit = value % 10  # @10
                sum += digit  # @11
                value //= 10  # @12
            value = sum  # @14
        return value  # @16
# %%
def solve(data, s):
    a = data.range(data.num(),0,2147483647)
    return s.addDigits(a)
