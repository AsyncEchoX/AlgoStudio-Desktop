class Solution:  # @4 封装解法，每次处理一组独立输入。
    def updateMatrix(self, grid: list[list[int]]) -> list[list[int]]:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        dist = [[0] * (n) for _ in range(m)]  # @8
        for r in range(0, m):  # @9
            for c in range(0, n):  # @10
                if grid[r][c] == 0:  # @11
                    dist[r][c] = 0  # @12
                else:  # @14
                    dist[r][c] = m + n  # @15
        for r in range(0, m):  # @19
            for c in range(0, n):  # @20
                if r > 0:  # @21
                    dist[r][c] = min(dist[r][c], dist[r-1][c] + 1)  # @22
                if c > 0:  # @24
                    dist[r][c] = min(dist[r][c], dist[r][c-1] + 1)  # @25
        for r in range(m - 1, -1, -1):  # @29
            for c in range(n - 1, -1, -1):  # @30
                if r + 1 < m:  # @31
                    dist[r][c] = min(dist[r][c], dist[r+1][c] + 1)  # @32
                if c + 1 < n:  # @34
                    dist[r][c] = min(dist[r][c], dist[r][c+1] + 1)  # @35
        return dist  # @39
# %%
def solve(data, s):
    a = data.grid()
    data.check(1 <= len(a) <= 6 and len(a[0]) <= 6, "网格尺寸无效。")
    for row in a:
        for x in row:
            data.range(x, 0, 1)
    data.check(any(0 in row for row in a), "至少有一个零。")
    return s.updateMatrix(a)
