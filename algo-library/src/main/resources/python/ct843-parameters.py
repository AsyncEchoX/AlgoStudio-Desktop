class Solution:  # @4 封装解法，每次处理一组独立输入。
    def intersection(self, p: list[list[int]]) -> list[float]:  # @5
        n = len(p)  # @6
        dx = p[1][0] - p[0][0]  # @7
        dy = p[1][1] - p[0][1]  # @8
        ex = p[3][0] - p[2][0]  # @9
        ey = p[3][1] - p[2][1]  # @10
        den = dx * ey - dy * ex  # @11
        if den != 0:  # @12
            hx = p[2][0] - p[0][0]  # @13
            hy = p[2][1] - p[0][1]  # @14
            t = hx * ey - hy * ex  # @15
            u = hx * dy - hy * dx  # @16
            low = min(0, den)  # @17
            high = max(0, den)  # @18
            if t < low or t > high or u < low or u > high:  # @19
                return []  # @20
            x = (1.0 * p[0][0] * den + 1.0 * dx * t) / den + 0.0  # @22
            y = (1.0 * p[0][1] * den + 1.0 * dy * t) / den + 0.0  # @23
            return [x, y]  # @24
        best = -1  # @26
        for i in range(0, n):  # @27
            j = 2 if i < 2 else 0  # @28
            x = p[i][0]  # @29
            y = p[i][1]  # @30
            cross = (x - p[j][0]) * (p[j+1][1] - p[j][1]) - (y - p[j][1]) * (p[j+1][0] - p[j][0])  # @31
            inX = (x - p[j][0]) * (x - p[j+1][0]) <= 0  # @32
            inY = (y - p[j][1]) * (y - p[j+1][1]) <= 0  # @33
            if cross == 0 and inX and inY:  # @34
                if best < 0 or x < p[best][0] or (x == p[best][0] and y < p[best][1]):  # @35
                    best = i  # @36
        if best < 0:  # @40
            return []  # @41
        return [float(p[best][0]), float(p[best][1])]  # @43
# %%
def solve(data, s):
    p=data.grid()
    data.check(len(p)>=4 and len(p)<=4 and (len(p)==0 or len(p[0])==2),"数据尺寸无效。")
    for row in p:
        for x in row: data.range(x,-10000,10000)
    return s.intersection(p)
