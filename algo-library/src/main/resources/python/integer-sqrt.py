class Solution:  # @4 把解法和辅助方法放在同一类中。
    def mySqrt(self, x: int) -> int:  # @5
        if x == 0:  # @6
            return 0  # @7
        bits = x.bit_length()  # @9
        r = 1 << ((bits + 1) // 2)  # @10
        q = x // r  # @11 取 x 除以当前估值的整数商，为下一次平均作准备。
        while r > q:  # @12
            r = (r + q) // 2  # @13
            q = x // r  # @14
        return r  # @16
# %%
def solve(data, s):
    return s.mySqrt(data.range(data.num(), 0, (2**31 - 1)))
