class Solution:  # @4 封装本题解法。
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:  # @5
        n = len(matrix)  # @6
        below = matrix[n - 1].copy()  # @7
        for i in range(n - 2, 0 - 1, -1):  # @8
            cur = [0] * (n)  # @9
            for j in range(0, n):  # @10
                cost = below[j]  # @11
                if j > 0:  # @12
                    cost = min(cost, below[j - 1])  # @13
                if j + 1 < n:  # @15
                    cost = min(cost, below[j + 1])  # @16
                cur[j] = matrix[i][j] + cost  # @18
            below = cur  # @20
        best = below[0]  # @22
        for j in range(1, n):  # @23
            best = min(best, below[j])  # @24
        return best  # @26
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,16)
    data.range(len(a[0]),1,16)
    for row in a:
        for v in row:
            data.range(v,-100,100)
    data.check(len(a)==len(a[0]),"需要方阵。")
    return s.minFallingPathSum(a)
