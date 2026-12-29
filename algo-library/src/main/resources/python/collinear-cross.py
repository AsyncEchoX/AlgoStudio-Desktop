class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maxPoints(self, points: list[list[int]]) -> int:  # @5
        best = 1  # @6
        for i in range(len(points)):  # @7
            for j in range(i + 1, len(points)):  # @8
                dx = points[j][0] - points[i][0]  # @9
                dy = points[j][1] - points[i][1]  # @10
                count = 2  # @11
                for k in range(j + 1, len(points)):  # @12
                    x = points[k][0] - points[i][0]  # @13
                    y = points[k][1] - points[i][1]  # @14
                    if dx * y == dy * x:  # @15
                        count += 1  # @16
                best = max(best, count)  # @19
        return best  # @22
# %%
def solve(data, s):
    points = data.grid()
    data.check(1 <= len(points) and len(points) <= 18, "矩阵行数超出范围。")
    for rowCheck in points:
        data.check(1 <= len(rowCheck) and len(rowCheck) <= 2, "矩阵列数超出范围。")
        for cell in rowCheck:
            data.check(-10000 <= cell and cell <= 10000, "请检查矩阵中的值。")
    for iIn in range(len(points)):
        data.check(len(points[iIn]) == 2, "每个点需要两个坐标。")
        for jIn in range(iIn):
            data.check(points[jIn][0] != points[iIn][0] or points[jIn][1] != points[iIn][1], "坐标不能重复。")
    return s.maxPoints(points)
