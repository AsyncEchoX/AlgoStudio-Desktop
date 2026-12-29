class Solution:  # @4 封装解法，每次处理一组独立输入。
    def minmaxGasDist(self, stations: list[int], k: int) -> float:  # @5
        n = len(stations)  # @6
        unit = 10000000  # @7
        m = n - 1  # @8
        gap = [0] * (m)  # @9
        parts = [0] * (m)  # @10
        for i in range(0, m):  # @11
            gap[i] = stations[i + 1] - stations[i]  # @12
            parts[i] = 1  # @13
        best = 0  # @15
        for step in range(0, k + 1):  # @16
            best = 0  # @17
            for i in range(1, m):  # @18
                if gap[i] * parts[best] > gap[best] * parts[i]:  # @19
                    best = i  # @20
            if step < k:  # @23
                parts[best] += 1  # @24
        ticks = (unit * gap[best] + parts[best] - 1) // parts[best]  # @27
        return ticks / 10000000.0  # @28
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=2 and len(a)<=20,"数据尺寸无效。")
    for x in a: data.range(x,0,100000000)
    k=data.range(data.num(),1,60)
    data.check(all(x<y for x,y in zip(a,a[1:])),"位置必须严格递增。")
    return s.minmaxGasDist(a,k)
