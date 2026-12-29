class Solution:  # @4 封装本题解法。
    def matrixBlockSum(self, mat: list[list[int]], k: int) -> list[list[int]]:  # @5
        m = len(mat)  # @6
        n = len(mat[0])  # @7
        ans = [[0] * (n) for _ in range(m)]  # @8
        row = [[0] * (n) for _ in range(m)]  # @9
        for i in range(0, m):  # @10
            value = 0  # @11
            for j in range(0, min(k, n)):  # @12
                value += mat[i][j]  # @13
            for j in range(0, n):  # @15
                if j + k < n:  # @16
                    value += mat[i][j + k]  # @17
                if j > k:  # @19
                    value -= mat[i][j - k - 1]  # @20
                row[i][j] = value  # @22
        for j in range(0, n):  # @25
            value = 0  # @26
            for i in range(0, min(k, m)):  # @27
                value += row[i][j]  # @28
            for i in range(0, m):  # @30
                if i + k < m:  # @31
                    value += row[i + k][j]  # @32
                if i > k:  # @34
                    value -= row[i - k - 1][j]  # @35
                ans[i][j] = value  # @37
        return ans  # @40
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
