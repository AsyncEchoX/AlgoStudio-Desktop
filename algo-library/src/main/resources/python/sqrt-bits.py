class Solution:  # @4 把解法和辅助方法放在同一类中。
    def mySqrt(self, x: int) -> int:  # @5
        root = 0  # @6
        bit = 1 << 15  # @- 把右侧计算结果保存到 bit。
        while bit > 0:  # @7
            trial = root | bit  # @8
            square = trial * trial  # @9
            if square <= x:  # @10
                root = trial  # @11
            bit >>= 1  # @- 右移一位，下轮尝试更低的二进制位。
        return root  # @14
# %%
def solve(data, s):
    return s.mySqrt(data.range(data.num(), 0, (2**31 - 1)))
