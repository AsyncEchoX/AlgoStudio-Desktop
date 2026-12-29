class Solution:  # @4 封装解法，每次处理一组独立输入。
    def rectangleArea(self, rects: list[list[int]]) -> int:  # @5
        n = len(rects)  # @6
        mod = 1000000007  # @7
        area = 0  # @8
        limit = 1 << n  # @9
        for mask in range(1, limit):  # @10
            x1 = 0  # @11
            y1 = 0  # @12
            x2 = 1000000000  # @13
            y2 = 1000000000  # @14
            count = 0  # @15
            for i in range(0, n):  # @16
                if (mask & (1 << i)) != 0:  # @17
                    count += 1  # @18
                    x1 = max(x1, rects[i][0])  # @19
                    y1 = max(y1, rects[i][1])  # @20
                    x2 = min(x2, rects[i][2])  # @21
                    y2 = min(y2, rects[i][3])  # @22
            if x1 < x2 and y1 < y2:  # @25
                term = (x2 - x1) * (y2 - y1) % mod  # @26
                area = (area + (term if count % 2 == 1 else mod - term)) % mod  # @27
        return area  # @30
# %%
def solve(data, s):
    a=data.grid()
    data.check(len(a)>=1 and len(a)<=8 and (len(a)==0 or len(a[0])==4),"数据尺寸无效。")
    for row in a:
        for x in row: data.range(x,0,1000000000)
    data.check(all(x<u and y<v for x,y,u,v in a),"矩形无效。")
    return s.rectangleArea(a)
