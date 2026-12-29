class Solution:  # @4 封装本题解法。
    def cherryPickup(self, grid: list[list[int]]) -> int:  # @5
        n = len(grid)  # @6
        steps = 2 * n - 2  # @7
        dp = [[0] * (n) for _ in range(n)]  # @8
        dp[0][0] = grid[0][0]  # @9
        for step in range(1, steps + 1):  # @10
            next = [[0] * (n) for _ in range(n)]  # @11
            lo = max(0, step - n + 1)  # @12
            hi = min(step, n - 1)  # @13
            for a in range(lo, hi + 1):  # @14
                for b in range(lo, hi + 1):  # @15
                    next[a][b] = -1  # @16
                    x = grid[a][step - a]  # @17
                    y = grid[b][step - b]  # @18
                    if x >= 0 and y >= 0:  # @19
                        prev = -1  # @20
                        for i in range(max(0, a - 1), min(a, step - 1) + 1):  # @21
                            for j in range(max(0, b - 1), min(b, step - 1) + 1):  # @22
                                prev = max(prev, dp[i][j])  # @23
                        if prev >= 0:  # @26
                            gain = x  # @27
                            if a != b:  # @28
                                gain += y  # @29
                            next[a][b] = prev + gain  # @31
            dp = next  # @36
        return max(0, dp[n - 1][n - 1])  # @38
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,6)
    data.range(len(a[0]),1,6)
    for row in a:
        for v in row:
            data.range(v,-1,1)
    data.check(len(a)==len(a[0]) and a[0][0]>=0 and a[-1][-1]>=0,"要求方阵且起终点无障碍。")
    return s.cherryPickup(a)
