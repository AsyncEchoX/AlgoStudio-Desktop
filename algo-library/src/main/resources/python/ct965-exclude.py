class Solution:  # @4 封装本题解法。
    def findDerangement(self, n: int) -> int:  # @5
        mod = 1000000007  # @6
        total = 0  # @7
        term = 1  # @8
        for k in range(n, 0 - 1, -1):  # @9
            if k % 2 == 0:  # @10
                total = (total + term) % mod  # @11
            else:  # @12
                total = (total + mod - term) % mod  # @13
            term = term * k % mod  # @15
        return total  # @17
# %%
def solve(data, s):
    a = data.range(data.num(),1,4000)
    return s.findDerangement(a)
