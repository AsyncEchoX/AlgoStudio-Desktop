class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def validSquare(self, points: list[list[int]]) -> bool:  # @5
        dist = []  # @6
        for i in range(4):  # @7
            for j in range(i + 1, 4):  # @8
                dx = (points[i][0]) - points[j][0]  # @9
                dy = (points[i][1]) - points[j][1]  # @10
                dist.append(dx * dx + dy * dy)  # @11
        dist.sort()  # @14
        side = dist[0]  # @15
        return side > 0 and dist[3] == side and dist[4] == 2 * side and dist[5] == 2 * side  # @16
# %%
def solve(data, s):
    points = data.grid()
    data.check(1 <= len(points) and len(points) <= 4, "矩阵行数超出范围。")
    for rowCheck in points:
        data.check(1 <= len(rowCheck) and len(rowCheck) <= 2, "矩阵列数超出范围。")
        for cell in rowCheck:
            data.check(-100000000 <= cell and cell <= 100000000, "请检查矩阵中的值。")
    data.check(len(points) == 4 and len(points[0]) == 2, "请输入四行两列坐标。")
    return s.validSquare(points)
