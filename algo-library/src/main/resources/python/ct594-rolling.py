class Solution:  # @4 封装本题解法。
    def countSquares(self, matrix: list[list[int]]) -> int:  # @5
        m, n = len(matrix), len(matrix[0])  # @6
        total = 0  # @7
        dp = [0] * (n + 1)  # @8
        for i in range(m):  # @9
            diagonal = 0  # @10
            for j in range(1, n + 1):  # @11
                above = dp[j]  # @12
                if matrix[i][j - 1] == 0:  # @13
                    dp[j] = 0  # @14
                else:  # @15
                    dp[j] = 1 + min(diagonal, above, dp[j - 1])  # @16
                total += dp[j]  # @18
                diagonal = above  # @19
        return total  # @22
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,10)
    data.range(len(a[0]),1,10)
    for row in a:
        for v in row:
            data.range(v,0,1)
    return s.countSquares(a)
