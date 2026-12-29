class Solution:  # @4 封装解法，每次处理一组独立输入。
    def rectangleArea(self, rects: list[list[int]]) -> int:  # @5
        n = len(rects)  # @6
        mod = 1000000007  # @7
        area = 0  # @8
        xs = [0] * (2 * n)  # @9
        for i in range(0, n):  # @10
            xs[2 * i] = rects[i][0]  # @11
            xs[2 * i + 1] = rects[i][2]  # @12
        xs.sort()  # @14
        rects.sort(key=lambda r:r[1])  # @15
        for i in range(1, 2 * n):  # @16
            width = xs[i] - xs[i - 1]  # @17
            if width > 0:  # @18
                top = 0  # @19
                height = 0  # @20
                for r in rects:  # @21
                    if r[0] <= xs[i - 1] and r[2] >= xs[i]:  # @22
                        height += max(0, r[3] - max(top, r[1]))  # @23
                        top = max(top, r[3])  # @24
                area = (area + width * height) % mod  # @27
        return area  # @30
# %%
def solve(data, s):
    a=data.grid()
    data.check(len(a)>=1 and len(a)<=8 and (len(a)==0 or len(a[0])==4),"数据尺寸无效。")
    for row in a:
        for x in row: data.range(x,0,1000000000)
    data.check(all(x<u and y<v for x,y,u,v in a),"矩形无效。")
    return s.rectangleArea(a)
