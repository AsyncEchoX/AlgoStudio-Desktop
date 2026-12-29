class Solution:  # @4 封装本题解法。
    def maxSideLength(self, mat: list[list[int]], threshold: int) -> int:  # @5
        m = len(mat)  # @6
        n = len(mat[0])  # @7
        sum = [[0] * (n + 1) for _ in range(m + 1)]  # @8
        best = 0  # @9
        for i in range(1, m + 1):  # @10
            for j in range(1, n + 1):  # @11
                sum[i][j] = mat[i - 1][j - 1] + sum[i - 1][j] + sum[i][j - 1] - sum[i - 1][j - 1]  # @12
                side = best + 1  # @13
                if side <= i and side <= j:  # @14
                    value = sum[i][j] - sum[i - side][j] - sum[i][j - side] + sum[i - side][j - side]  # @15
                    if value <= threshold:  # @16
                        best = side  # @17
        return best  # @22
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,16)
    data.range(len(a[0]),1,16)
    for row in a:
        for v in row:
            data.range(v,0,10000)
    k = data.range(data.num(), 0, 100000)
    return s.maxSideLength(a, k)
