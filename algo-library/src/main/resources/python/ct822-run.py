class Solution:  # @4 封装本题解法。
    def largest1BorderedSquare(self, grid: list[list[int]]) -> int:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        west = [[0] * (n + 1) for _ in range(m + 1)]  # @8
        north = [[0] * (n + 1) for _ in range(m + 1)]  # @9
        best = 0  # @10
        for i in range(1, m + 1):  # @11
            for j in range(1, n + 1):  # @12
                if grid[i - 1][j - 1] == 1:  # @13
                    west[i][j] = west[i][j - 1] + 1  # @14
                    north[i][j] = north[i - 1][j] + 1  # @15
                    limit = min(west[i][j], north[i][j])  # @16
                    for side in range(limit, best, -1):  # @17
                        ok = west[i - side + 1][j] >= side and north[i][j - side + 1] >= side  # @18
                        if ok:  # @19
                            best = side  # @20
                            break  # @21
        return best * best  # @27
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,16)
    data.range(len(a[0]),1,16)
    for row in a:
        for v in row:
            data.range(v,0,1)
    return s.largest1BorderedSquare(a)
