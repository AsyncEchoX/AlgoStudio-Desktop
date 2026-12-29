class Solution:  # @4 封装解法，每次处理一组独立输入。
    def isPowerOfFour(self, n: int) -> bool:  # @5
        positive = n > 0  # @6
        if positive == False:  # @7
            return False  # @8
        rest = n & (n - 1)  # @10
        if rest != 0:  # @11
            return False  # @12
        mask = 0x55555555  # @14
        return (n & mask) != 0  # @15
# %%
def solve(data, s):
    x=data.num()
    return s.isPowerOfFour(x)
