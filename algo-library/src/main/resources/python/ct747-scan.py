class Solution:  # @4 封装本题解法。
    def hammingDistance(self, x: int, y: int) -> int:  # @5
        total = 0  # @6
        while x != 0 or y != 0:  # @7
            if x % 2 != y % 2:  # @8
                total += 1  # @9
            x >>= 1  # @11
            y >>= 1  # @12
        return total  # @14
# %%
def solve(data, s):
    a = data.range(data.num(),0,2147483647)
    b = data.range(data.num(),0,2147483647)
    return s.hammingDistance(a, b)
