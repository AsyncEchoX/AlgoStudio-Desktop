class Solution:  # @4 封装解法，每次处理一组独立输入。
    def isRectangleCover(self, rectangles: list[list[int]]) -> bool:  # @5
        n = len(rectangles)  # @6
        x1 = rectangles[0][0]  # @7
        y1 = rectangles[0][1]  # @8
        x2 = rectangles[0][2]  # @9
        y2 = rectangles[0][3]  # @10
        area = 0  # @11
        for i in range(0, n):  # @12
            a = rectangles[i]  # @13
            x1 = min(x1, a[0])  # @14
            y1 = min(y1, a[1])  # @15
            x2 = max(x2, a[2])  # @16
            y2 = max(y2, a[3])  # @17
            area += (a[2] - a[0]) * (a[3] - a[1])  # @18
            for j in range(0, i):  # @19
                b = rectangles[j]  # @20
                w = min(a[2], b[2]) - max(a[0], b[0])  # @21
                h = min(a[3], b[3]) - max(a[1], b[1])  # @22
                if w > 0 and h > 0:  # @23
                    return False  # @24
        bound = (x2 - x1) * (y2 - y1)  # @28
        return area == bound  # @29
# %%
def solve(data, s):
    a = data.grid()
    data.check(1 <= len(a) <= 16 and len(a[0]) <= 16, "网格尺寸无效。")
    for row in a:
        for x in row:
            data.range(x, -30, 30)
    data.check(all(len(r)==4 and r[0]<r[2] and r[1]<r[3] for r in a), "坐标无效。")
    return s.isRectangleCover(a)
