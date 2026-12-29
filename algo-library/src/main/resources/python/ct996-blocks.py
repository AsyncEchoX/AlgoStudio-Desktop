class Solution:  # @4 封装本题解法。
    def numWays(self, n: int, k: int) -> int:  # @5
        total = 0  # @6
        limit = n // 2  # @7
        for d in range(0, limit + 1):  # @8
            blocks = n - d  # @9
            choose = 1  # @10
            for j in range(1, d + 1):  # @11
                choose = choose * (blocks - j + 1) // j  # @12
            colors = k  # @14
            for j in range(1, blocks):  # @15
                colors *= k - 1  # @16
            total += choose * colors  # @18
        return total  # @20
# %%
def solve(data, s):
    a = data.range(data.num(),1,10)
    b = data.range(data.num(),1,8)
    return s.numWays(a, b)
