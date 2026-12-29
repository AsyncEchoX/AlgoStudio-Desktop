class Solution:  # @4 封装本题解法。
    def countSquares(self, matrix: list[list[int]]) -> int:  # @5
        m, n = len(matrix), len(matrix[0])  # @6
        total = 0  # @7
        prefix = [[0] * (n + 1) for _ in range(m + 1)]  # @8
        for i in range(1, m + 1):  # @9
            for j in range(1, n + 1):  # @10
                prefix[i][j] = matrix[i - 1][j - 1] + prefix[i - 1][j] + prefix[i][j - 1] - prefix[i - 1][j - 1]  # @11
        for r in range(m):  # @14
            for c in range(n):  # @15
                for side in range(1, min(m - r, n - c) + 1):  # @16
                    x, y = r + side, c + side  # @17
                    area = prefix[x][y] - prefix[r][y] - prefix[x][c] + prefix[r][c]  # @18
                    if area != side * side:  # @19
                        break  # @20
                    total += 1  # @22
        return total  # @26
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,10)
    data.range(len(a[0]),1,10)
    for row in a:
        for v in row:
            data.range(v,0,1)
    return s.countSquares(a)
