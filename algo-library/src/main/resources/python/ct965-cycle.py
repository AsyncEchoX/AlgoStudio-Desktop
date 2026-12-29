class Solution:  # @4 封装本题解法。
    def findDerangement(self, n: int) -> int:  # @5
        mod = 1000000007  # @6
        a = 1  # @7
        b = 0  # @8
        for i in range(2, n + 1):  # @9
            next = (i - 1) * (a + b) % mod  # @10
            a = b  # @11
            b = next  # @12
        return b  # @14
# %%
def solve(data, s):
    a = data.range(data.num(),1,4000)
    return s.findDerangement(a)
