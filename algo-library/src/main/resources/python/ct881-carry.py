class Solution:  # @4 封装解法，每次处理一组独立输入。
    def getSum(self, a: int, b: int) -> int:  # @5
        x = a & 0xffffffff  # @6
        y = b & 0xffffffff  # @7
        while y != 0:  # @8
            carry = ((x & y) << 1) & 0xffffffff  # @9
            x ^= y  # @10
            y = carry  # @11
        return x if x < 0x80000000 else (x ^ 0xffffffff).__invert__()  # @13
# %%
def solve(data, s):
    x,y=data.num(),data.num()
    return s.getSum(x,y)
