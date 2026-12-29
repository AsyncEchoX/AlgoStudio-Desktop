class Solution:  # @4 封装解法，每次处理一组独立输入。
    def maximum(self, a: int, b: int) -> int:  # @5
        delta = a - b  # @6
        bit = (delta >> 63) & 1  # @7
        value = a * (1 - bit) + b * bit  # @8
        return value  # @9
# %%
def solve(data, s):
    a,b=data.num(),data.num()
    return s.maximum(a,b)
