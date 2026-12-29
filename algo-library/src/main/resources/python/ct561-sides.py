class Solution:  # @4 封装解法，每次处理一组独立输入。
    def containsPoint(self, p: list[list[int]]) -> bool:  # @5
        area = (p[1][0] - p[0][0]) * (p[2][1] - p[0][1]) - (p[1][1] - p[0][1]) * (p[2][0] - p[0][0])  # @6
        if area == 0:  # @7
            return False  # @8
        for i in range(0, 3):  # @10
            j = (i + 1) % 3  # @11
            dx = p[j][0] - p[i][0]  # @12
            dy = p[j][1] - p[i][1]  # @13
            cross = dx * (p[3][1] - p[i][1]) - dy * (p[3][0] - p[i][0])  # @14
            if cross != 0 and (cross > 0) != (area > 0):  # @15
                return False  # @16
        return True  # @19
# %%
def solve(data, s):
    a = data.grid()
    data.check(1 <= len(a) <= 4 and len(a[0]) <= 4, "网格尺寸无效。")
    for row in a:
        for x in row:
            data.range(x, -10000, 10000)
    data.check(len(a) == 4 and len(a[0]) == 2, "请输入四对坐标。")
    return s.containsPoint(a)
