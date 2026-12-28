class Solution:  # @4 把解法和辅助方法放在同一类中。
    def minPathSum(self, a: list[list[int]]) -> int:  # @5
        m, n = len(a), len(a[0])  # @6
        trans = n > m  # @7
        rows, cols = max(m, n), min(m, n)  # @8
        dp = [0] * cols  # @9
        for i in range(rows):  # @10
            for j in range(cols):  # @11
                cost = a[j][i] if trans else a[i][j]  # @12
                prev = dp[j] if j == 0 else dp[j - 1] if i == 0 else min(dp[j - 1], dp[j])  # @13
                dp[j] = cost + prev  # @14
        return dp[cols - 1]  # @17
# %%
def solve(data, s):
    a = data.grid()
    data.check(len(a) > 0 and len(a) <= 10 and len(a[0]) <= 10, '需要 1 × 1 到 10 × 10 的非空网格')
    for row in a:
        for x in row:
            data.range(x, 0, 10000000)
    return s.minPathSum(a)
