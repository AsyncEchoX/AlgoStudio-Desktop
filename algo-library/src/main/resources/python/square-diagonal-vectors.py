class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def validSquare(self, points: list[list[int]]) -> bool:  # @5
        for i in range(1, 4):  # @6
            j = i % 3 + 1  # @7
            k = j % 3 + 1  # @8
            if points[0][0] + points[i][0] != points[j][0] + points[k][0]:  # @9
                continue  # @10
            if points[0][1] + points[i][1] != points[j][1] + points[k][1]:  # @12
                continue  # @13
            ax = (points[i][0]) - points[0][0]  # @15
            ay = (points[i][1]) - points[0][1]  # @16
            bx = (points[k][0]) - points[j][0]  # @17
            by = (points[k][1]) - points[j][1]  # @18
            length = ax * ax + ay * ay  # @19
            if length > 0 and length == bx * bx + by * by and ax * bx + ay * by == 0:  # @20
                return True  # @21
        return False  # @24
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
