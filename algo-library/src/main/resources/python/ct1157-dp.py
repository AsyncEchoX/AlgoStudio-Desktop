class Solution:  # @4 封装解法，每次处理一组独立输入。
    def longestLine(self, a: list[list[int]]) -> int:  # @5
        m = len(a)  # @6
        n = len(a[0])  # @7
        dr = [0,1,1,1]  # @8
        dc = [1,0,1,-1]  # @9
        best = 0  # @10
        for d in range(0, 4):  # @11
            dp = [[0] * (n) for _ in range(m)]  # @12
            for r in range(0, m):  # @13
                for c in range(0, n):  # @14
                    if a[r][c] == 1:  # @15
                        u = r - dr[d]  # @16
                        v = c - dc[d]  # @17
                        dp[r][c] = 1  # @18
                        if u >= 0 and u < m and v >= 0 and v < n:  # @19
                            dp[r][c] += dp[u][v]  # @20
                        best = max(best, dp[r][c])  # @22
        return best  # @27
# %%
def solve(data, s):
    a = data.grid()
    data.check(1 <= len(a) <= 8 and len(a[0]) <= 8, "网格尺寸无效。")
    for row in a:
        for x in row:
            data.range(x, 0, 1)
    return s.longestLine(a)
