class Solution:  # @4 封装本题解法。
    def largestTriangleArea(self, points: list[list[int]]) -> float:  # @5
        n = len(points)  # @6
        best = 0  # @7
        for i in range(0, n - 2):  # @8
            for j in range(i + 1, n - 1):  # @9
                for k in range(j + 1, n):  # @10
                    ax = points[j][0] - points[i][0]  # @11
                    ay = points[j][1] - points[i][1]  # @12
                    bx = points[k][0] - points[i][0]  # @13
                    by = points[k][1] - points[i][1]  # @14
                    cross = ax * by - ay * bx  # @15
                    best = max(best, abs(cross))  # @16
        return best / 2.0  # @20
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),3,16)
    data.range(len(a[0]),2,2)
    for row in a:
        for v in row:
            data.range(v,-50,50)
    data.check(len(set(map(tuple,a)))==len(a),"坐标不能重复。")
    return s.largestTriangleArea(a)
