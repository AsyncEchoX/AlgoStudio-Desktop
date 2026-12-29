class Solution:  # @4 封装本题解法。
    def largestTriangleArea(self, points: list[list[int]]) -> float:  # @5
        n = len(points)  # @6
        dist = [[0] * (n) for _ in range(n)]  # @7
        for i in range(0, n):  # @8
            for j in range(i + 1, n):  # @9
                dx = points[i][0] - points[j][0]  # @10
                dy = points[i][1] - points[j][1]  # @11
                dist[i][j] = dx * dx + dy * dy  # @12
        best = 0  # @15
        for i in range(0, n - 2):  # @16
            for j in range(i + 1, n - 1):  # @17
                for k in range(j + 1, n):  # @18
                    a = dist[i][j]  # @19
                    b = dist[i][k]  # @20
                    c = dist[j][k]  # @21
                    term = a + b - c  # @22
                    best = max(best, 4 * a * b - term * term)  # @23
        return best ** 0.5 / 4.0  # @27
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
