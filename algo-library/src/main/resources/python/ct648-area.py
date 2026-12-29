class Solution:  # @4 封装本题解法。
    def sumRegions(self, matrix: list[list[int]], queries: list[list[int]]) -> list[int]:  # @5
        m = len(matrix)  # @6
        n = len(matrix[0])  # @7
        count = len(queries)  # @8
        ans = [0] * (count)  # @9
        prefix = [[0] * (n + 1) for _ in range(m + 1)]  # @10
        for i in range(1, m + 1):  # @11
            for j in range(1, n + 1):  # @12
                overlap = prefix[i - 1][j - 1]  # @13
                prefix[i][j] = prefix[i - 1][j] + prefix[i][j - 1] - overlap + matrix[i - 1][j - 1]  # @14
        for k in range(0, count):  # @17
            top = queries[k][0]  # @18
            left = queries[k][1]  # @19
            bottom = queries[k][2] + 1  # @20
            right = queries[k][3] + 1  # @21
            ans[k] = prefix[bottom][right] - prefix[top][right] - prefix[bottom][left] + prefix[top][left]  # @22
        return ans  # @24
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,12)
    data.range(len(a[0]),1,12)
    for row in a:
        for v in row:
            data.range(v,-1000000,1000000)
    q = data.grid()
    data.range(len(q),0,24)
    for x in q:
        data.check(len(x)==4 and 0<=x[0]<=x[2]<len(a) and 0<=x[1]<=x[3]<len(a[0]),"请检查矩形查询的行列范围。")
    return s.sumRegions(a,q)
