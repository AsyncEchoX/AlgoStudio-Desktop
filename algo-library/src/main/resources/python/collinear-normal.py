class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maxPoints(self, points: list[list[int]]) -> int:  # @5
        best = 1  # @6
        for i in range(len(points)):  # @7
            counts = {}  # @8
            for j in range(i + 1, len(points)):  # @9
                dx = points[j][0] - points[i][0]  # @10
                dy = points[j][1] - points[i][1]  # @11
                a = abs(dx)  # @12
                b = abs(dy)  # @13
                while b != 0:  # @14
                    rest = a % b  # @15
                    a = b  # @16
                    b = rest  # @17
                if dx < 0 or dx == 0 and dy < 0:  # @19
                    a = -a  # @20
                dx = int(dx / a)  # @22
                dy = int(dy / a)  # @23
                key = str(dx) + "/" + str(dy)  # @24
                counts[key] = counts.get(key, 0) + 1  # @25
                best = max(best, counts[key] + 1)  # @26
        return best  # @29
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
