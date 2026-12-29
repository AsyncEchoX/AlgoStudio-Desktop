class Solution:  # @4 封装本题解法。
    def waysToChange(self, n: int) -> int:  # @5
        ways = 0  # @6
        for r in range(n, -1, -25):  # @7
            d = r // 10  # @8
            group = (d + 1) * (r // 5 + 1 - d)  # @9
            ways = (ways + group) % 1000000007  # @10
        return ways  # @12
# %%
def solve(data, s):
    return s.waysToChange(data.range(data.num(),0,300))
