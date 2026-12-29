class Solution:  # @4 封装本题解法。
    def numSubmat(self, mat: list[list[int]]) -> int:  # @5
        m = len(mat)  # @6
        n = len(mat[0])  # @7
        total = 0  # @8
        width = [[0] * (n) for _ in range(m)]  # @9
        for i in range(0, m):  # @10
            run = 0  # @11
            for j in range(0, n):  # @12
                run = (run + 1) * mat[i][j]  # @13
                width[i][j] = run  # @14
                limit = run  # @15
                for k in range(i, 0 - 1, -1):  # @16
                    limit = min(limit, width[k][j])  # @17
                    total += limit  # @18
        return total  # @22
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,20)
    data.range(len(a[0]),1,20)
    for row in a:
        for v in row:
            data.range(v,0,1)
    return s.numSubmat(a)
