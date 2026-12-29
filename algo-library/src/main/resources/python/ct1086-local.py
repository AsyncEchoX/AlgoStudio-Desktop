class Solution:  # @4 封装解法，每次处理一组独立输入。
    def closestDistance(self, points: list[list[int]]) -> str:  # @5
        n = len(points)  # @6
        order = [0] * n  # @7
        for i in range(0, n):  # @8
            order[i] = i  # @9
        order.sort(key=lambda i: points[i][0])  # @11
        best = 800000001  # @12
        for p in range(0, n):  # @13
            i = order[p]  # @14
            for q in range(p + 1, n):  # @15
                j = order[q]  # @16
                dx = points[j][0] - points[i][0]  # @17
                if dx * dx >= best:  # @18
                    break  # @19
                dy = points[j][1] - points[i][1]  # @21
                best = min(best, dx * dx + dy * dy)  # @22
        scaled = int(best ** 0.5 * 100 + 0.5)  # @25
        frac = str(100 + scaled % 100)[1:]  # @26
        return str(scaled // 100) + "." + frac  # @27
# %%
def solve(data, s):
    a=data.grid()
    data.check(len(a)>=2 and len(a)<=32 and (len(a)==0 or len(a[0])==2),"数据尺寸无效。")
    for row in a:
        for x in row: data.range(x,-10000,10000)
    data.check(len(set(map(tuple,a)))==len(a),"点不能重复。")
    return s.closestDistance(a)
