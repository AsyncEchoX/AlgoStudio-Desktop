class Solution:  # @4 封装本题解法。
    def cherryPickup(self, grid: list[list[int]]) -> int:  # @5
        n = len(grid)  # @6
        steps = 2 * n - 2  # @7
        best = 0  # @8
        size = 1 << steps  # @9
        for mask in range(0, size):  # @10
            down = mask.bit_count()  # @11
            if down == n - 1:  # @12
                used = [[0] * (n) for _ in range(n)]  # @13
                r = 0  # @14
                c = 0  # @15
                first = grid[0][0]  # @16
                used[0][0] = 1  # @17
                ok = True  # @18
                for i in range(0, steps):  # @19
                    if (mask & (1 << i)) != 0:  # @20
                        r += 1  # @21
                    else:  # @22
                        c += 1  # @23
                    if grid[r][c] == -1:  # @25
                        ok = False  # @26
                    first += grid[r][c]  # @28
                    used[r][c] = 1  # @29
                if ok:  # @31
                    dp = [[0] * (n) for _ in range(n)]  # @32
                    for i in range(0, n):  # @33
                        for j in range(0, n):  # @34
                            prev = -1  # @35
                            if i + j == 0:  # @36
                                prev = 0  # @37
                            if i > 0:  # @39
                                prev = max(prev, dp[i - 1][j])  # @40
                            if j > 0:  # @42
                                prev = max(prev, dp[i][j - 1])  # @43
                            dp[i][j] = -1  # @45
                            if prev >= 0 and grid[i][j] >= 0:  # @46
                                dp[i][j] = prev + grid[i][j] * (1 - used[i][j])  # @47
                    best = max(best, first + dp[n - 1][n - 1])  # @51
        return best  # @55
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
