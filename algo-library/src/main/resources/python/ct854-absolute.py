class Solution:  # @4 封装解法，每次处理一组独立输入。
    def maximum(self, a: int, b: int) -> int:  # @5
        delta = a - b  # @6
        total = a + b  # @7
        distance = abs(delta)  # @8
        return (total + distance) // 2  # @9
# %%
def solve(data, s):
    a,b=data.num(),data.num()
    return s.maximum(a,b)
