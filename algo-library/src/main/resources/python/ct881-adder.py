class Solution:  # @4 封装解法，每次处理一组独立输入。
    def getSum(self, a: int, b: int) -> int:  # @5
        x = a & 0xffffffff  # @6
        y = b & 0xffffffff  # @7
        mask = 1  # @8
        carry = 0  # @9
        bits = 0  # @10
        while mask != 0:  # @11
            p = x & mask  # @12
            q = y & mask  # @13
            bits |= p ^ q ^ carry  # @14
            two = (p & q) | (p & carry) | (q & carry)  # @15
            carry = (two << 1) & 0xffffffff  # @16
            mask = (mask << 1) & 0xffffffff  # @17
        return bits if bits < 0x80000000 else (bits ^ 0xffffffff).__invert__()  # @19
# %%
def solve(data, s):
    x,y=data.num(),data.num()
    return s.getSum(x,y)
