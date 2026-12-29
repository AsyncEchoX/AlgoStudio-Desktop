class Solution:  # @4 封装解法，每次处理一组独立输入。
    def getSkyline(self, buildings: list[list[int]]) -> list[list[int]]:  # @5
        n = len(buildings)  # @6
        m = 2 * n  # @7
        xs = [0] * (m)  # @8
        for i in range(0, n):  # @9
            xs[2 * i] = buildings[i][0]  # @10
            xs[2 * i + 1] = buildings[i][1]  # @11
        xs.sort()  # @13
        height = [0] * (m)  # @14
        for b in buildings:  # @15
            for i in range(0, m):  # @16
                if b[0] <= xs[i] and xs[i] < b[1]:  # @17
                    height[i] = max(height[i], b[2])  # @18
        out = []  # @22
        prev = 0  # @23
        for i in range(0, m):  # @24
            x = xs[i]  # @25
            h = height[i]  # @26
            if h != prev:  # @27
                out.append([x,h])  # @28
                prev = h  # @29
        return out  # @32
# %%
def solve(data, s):
    a=data.grid()
    data.check(len(a)>=1 and len(a)<=18 and (len(a)==0 or len(a[0])==3),"数据尺寸无效。")
    for row in a:
        for x in row: data.range(x,0,2147483647)
    data.check(all(l<r and h>0 for l,r,h in a),"建筑宽高必须为正。")
    return s.getSkyline(a)
