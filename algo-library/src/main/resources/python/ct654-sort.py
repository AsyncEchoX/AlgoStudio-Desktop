class Solution:  # @4 封装解法，每次处理一组独立输入。
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:  # @5
        n = len(points)  # @6
        keys = []  # @7
        for p in points:  # @8
            d = p[0] * p[0] + p[1] * p[1]  # @9
            keys.append((d,p[0],p[1]))  # @10
        keys.sort()  # @12
        out = [[0] * (2) for _ in range(k)]  # @13
        for i in range(0, k):  # @14
            key = keys[i]  # @15
            out[i][0] = key[1]  # @16
            out[i][1] = key[2]  # @17
        return out  # @19
# %%
def solve(data, s):
    a=data.grid()
    data.check(1<=len(a)<=20 and len(a[0])==2,"坐标格式无效。")
    for p in a:
        for x in p: data.range(x,-100,100)
    return s.kClosest(a,data.range(data.num(),1,len(a)))
