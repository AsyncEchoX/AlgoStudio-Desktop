class Solution:  # @4 封装本题解法。
    def largest1BorderedSquare(self, grid: list[list[int]]) -> int:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        zero = [[0] * (n + 1) for _ in range(m + 1)]  # @8
        for i in range(0, m):  # @9
            for j in range(0, n):  # @10
                zero[i + 1][j + 1] = zero[i + 1][j] + zero[i][j + 1] - zero[i][j] + 1 - grid[i][j]  # @11
        limit = min(m, n)  # @14
        for side in range(limit, 0, -1):  # @15
            for i in range(0, m - side + 1):  # @16
                for j in range(0, n - side + 1):  # @17
                    r = i + side  # @18
                    c = j + side  # @19
                    all = zero[r][c] - zero[i][c] - zero[r][j] + zero[i][j]  # @20
                    inner = 0  # @21
                    if side > 2:  # @22
                        inner = zero[r - 1][c - 1] - zero[i + 1][c - 1] - zero[r - 1][j + 1] + zero[i + 1][j + 1]  # @23
                    if all == inner:  # @25
                        return side * side  # @26
        return 0  # @31
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,16)
    data.range(len(a[0]),1,16)
    for row in a:
        for v in row:
            data.range(v,0,1)
    return s.largest1BorderedSquare(a)
