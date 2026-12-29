class Solution:  # @4 封装本题解法。
    def hammingDistance(self, x: int, y: int) -> int:  # @5
        total = 0  # @6
        diff = x ^ y  # @7
        while diff != 0:  # @8
            diff &= diff - 1  # @9
            total += 1  # @10
        return total  # @12
# %%
def solve(data, s):
    a = data.range(data.num(),0,2147483647)
    b = data.range(data.num(),0,2147483647)
    return s.hammingDistance(a, b)
