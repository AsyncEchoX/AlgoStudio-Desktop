class Solution:  # @4 封装本题解法。
    def addDigits(self, num: int) -> int:  # @5
        value = num  # @6
        if value == 0:  # @7
            return 0  # @8
        root = (value - 1) % 9 + 1  # @10
        return root  # @11
# %%
def solve(data, s):
    a = data.range(data.num(),0,2147483647)
    return s.addDigits(a)
