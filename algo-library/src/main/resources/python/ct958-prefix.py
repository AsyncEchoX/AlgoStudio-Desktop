class Solution:  # @4 封装解法，每次处理一组独立输入。
    def maxSumSubmatrix(self, grid: list[list[int]], k: int) -> int | None:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        best = -1000000  # @8
        pref = [[0] * (n + 1) for _ in range(m + 1)]  # @9
        for i in range(0, m):  # @10
            for j in range(0, n):  # @11
                pref[i+1][j+1] = grid[i][j] + pref[i][j+1] + pref[i+1][j] - pref[i][j]  # @12
        for top in range(0, m):  # @15
            for bottom in range(top + 1, m + 1):  # @16
                for left in range(0, n):  # @17
                    for right in range(left + 1, n + 1):  # @18
                        sum = pref[bottom][right] - pref[top][right] - pref[bottom][left] + pref[top][left]  # @19
                        if sum <= k and sum > best:  # @20
                            best = sum  # @21
        if best == -1000000:  # @27
            return None  # @28
        return best  # @30
# %%
def solve(data, s):
    a=data.grid()
    data.check(len(a) > 0 and len(a) <= 6 and len(a[0]) <= 6,"矩阵尺寸无效。")
    for row in a:
        for x in row:data.range(x,-100,100)
    k=data.range(data.num(),-100000,100000)
    return s.maxSumSubmatrix(a,k)
