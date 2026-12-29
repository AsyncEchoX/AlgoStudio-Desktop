class Solution:  # @4 封装本题解法。
    def countNumbersWithUniqueDigits(self, n: int) -> int:  # @5
        total = 1  # @6
        ways = 1  # @7
        for width in range(1, n + 1):  # @8
            choices = 11 - width  # @9
            if width == 1:  # @10
                choices = 9  # @11
            ways *= choices  # @13
            total += ways  # @14
        return total  # @16
# %%
def solve(data, s):
    a = data.range(data.num(),0,8)
    return s.countNumbersWithUniqueDigits(a)
