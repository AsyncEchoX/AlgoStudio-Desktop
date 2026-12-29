class Solution:  # @4 封装本题解法。
    def matrixBlockSum(self, mat: list[list[int]], k: int) -> list[list[int]]:  # @5
        m = len(mat)  # @6
        n = len(mat[0])  # @7
        ans = [[0] * (n) for _ in range(m)]  # @8
        sum = [[0] * (n + 1) for _ in range(m + 1)]  # @9
        for i in range(1, m + 1):  # @10
            for j in range(1, n + 1):  # @11
                sum[i][j] = mat[i - 1][j - 1] + sum[i - 1][j] + sum[i][j - 1] - sum[i - 1][j - 1]  # @12
        for i in range(0, m):  # @15
            top = max(0, i - k)  # @16
            bottom = min(m, i + k + 1)  # @17
            for j in range(0, n):  # @18
                left = max(0, j - k)  # @19
                right = min(n, j + k + 1)  # @20
                ans[i][j] = sum[bottom][right] - sum[top][right] - sum[bottom][left] + sum[top][left]  # @21
        return ans  # @24
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,16)
    data.range(len(a[0]),1,16)
    for row in a:
        for v in row:
            data.range(v,1,100)
    k = data.range(data.num(), 1, 100)
    return s.matrixBlockSum(a, k)
