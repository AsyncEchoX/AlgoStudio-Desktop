class Solution:  # @4 封装解法，每次处理一组独立输入。
    def isRectangleCover(self, rectangles: list[list[int]]) -> bool:  # @5
        n = len(rectangles)  # @6
        odd = set()  # @7
        x1 = rectangles[0][0]  # @8
        y1 = rectangles[0][1]  # @9
        x2 = rectangles[0][2]  # @10
        y2 = rectangles[0][3]  # @11
        area = 0  # @12
        for i in range(0, n):  # @13
            a = rectangles[i]  # @14
            x1 = min(x1, a[0])  # @15
            y1 = min(y1, a[1])  # @16
            x2 = max(x2, a[2])  # @17
            y2 = max(y2, a[3])  # @18
            area += (a[2] - a[0]) * (a[3] - a[1])  # @19
            for u in range(0, 4):  # @20
                if u % 2 == 0:  # @21
                    for v in (1, 3):  # @22
                        key = str(a[u]) + "," + str(a[v])  # @23
                        if key in odd:  # @24
                            odd.remove(key)  # @25
                        else:  # @27
                            odd.add(key)  # @28
        bound = (x2 - x1) * (y2 - y1)  # @34
        if len(odd) != 4:  # @35
            return False  # @36
        if str(x1) + "," + str(y1) not in odd:  # @38
            return False  # @39
        if str(x1) + "," + str(y2) not in odd:  # @41
            return False  # @42
        if str(x2) + "," + str(y1) not in odd:  # @44
            return False  # @45
        if str(x2) + "," + str(y2) not in odd:  # @47
            return False  # @48
        return area == bound  # @50
# %%
def solve(data, s):
    a = data.grid()
    data.check(1 <= len(a) <= 16 and len(a[0]) <= 16, "网格尺寸无效。")
    for row in a:
        for x in row:
            data.range(x, -30, 30)
    data.check(all(len(r)==4 and r[0]<r[2] and r[1]<r[3] for r in a), "坐标无效。")
    return s.isRectangleCover(a)
