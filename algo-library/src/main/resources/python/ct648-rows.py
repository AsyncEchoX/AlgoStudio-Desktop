class Solution:  # @4 封装本题解法。
    def sumRegions(self, matrix: list[list[int]], queries: list[list[int]]) -> list[int]:  # @5
        m = len(matrix)  # @6
        n = len(matrix[0])  # @7
        count = len(queries)  # @8
        ans = [0] * (count)  # @9
        prefix = [[0] * (n + 1) for _ in range(m)]  # @10
        for i in range(0, m):  # @11
            for j in range(0, n):  # @12
                prefix[i][j + 1] = prefix[i][j] + matrix[i][j]  # @13
        for k in range(0, count):  # @16
            top = queries[k][0]  # @17
            left = queries[k][1]  # @18
            bottom = queries[k][2] + 1  # @19
            right = queries[k][3] + 1  # @20
            for i in range(top, bottom):  # @21
                strip = prefix[i][right] - prefix[i][left]  # @22
                ans[k] += strip  # @23
        return ans  # @26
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
