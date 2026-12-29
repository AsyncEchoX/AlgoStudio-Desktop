class Solution:  # @4 封装解法，每次处理一组独立输入。
    def intersection(self, p: list[list[int]]) -> list[float]:  # @5
        n = len(p)  # @6
        a = p[1][1] - p[0][1]  # @7
        b = p[0][0] - p[1][0]  # @8
        c = a * p[0][0] + b * p[0][1]  # @9
        d = p[3][1] - p[2][1]  # @10
        e = p[2][0] - p[3][0]  # @11
        g = d * p[2][0] + e * p[2][1]  # @12
        det = a * e - b * d  # @13
        if det != 0:  # @14
            x = (1.0 * c * e - 1.0 * b * g) / det + 0.0  # @15
            y = (1.0 * a * g - 1.0 * c * d) / det + 0.0  # @16
            for i in range(0, 2):  # @17
                j = i * 2  # @18
                if x < min(p[j][0], p[j + 1][0]) or x > max(p[j][0], p[j + 1][0]):  # @19
                    return []  # @20
                if y < min(p[j][1], p[j + 1][1]) or y > max(p[j][1], p[j + 1][1]):  # @22
                    return []  # @23
            return [x, y]  # @26
        best = -1  # @28
        for i in range(0, n):  # @29
            j = 2 if i < 2 else 0  # @30
            x = p[i][0]  # @31
            y = p[i][1]  # @32
            cross = (x - p[j][0]) * (p[j+1][1] - p[j][1]) - (y - p[j][1]) * (p[j+1][0] - p[j][0])  # @33
            inX = (x - p[j][0]) * (x - p[j+1][0]) <= 0  # @34
            inY = (y - p[j][1]) * (y - p[j+1][1]) <= 0  # @35
            if cross == 0 and inX and inY:  # @36
                if best < 0 or x < p[best][0] or (x == p[best][0] and y < p[best][1]):  # @37
                    best = i  # @38
        if best < 0:  # @42
            return []  # @43
        return [float(p[best][0]), float(p[best][1])]  # @45
# %%
def solve(data, s):
    p=data.grid()
    data.check(len(p)>=4 and len(p)<=4 and (len(p)==0 or len(p[0])==2),"数据尺寸无效。")
    for row in p:
        for x in row: data.range(x,-10000,10000)
    return s.intersection(p)
