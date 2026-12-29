class Solution:  # @4 封装解法，每次处理一组独立输入。
    def minmaxGasDist(self, stations: list[int], k: int) -> float:  # @5
        n = len(stations)  # @6
        unit = 10000000  # @7
        lo = 1  # @8
        hi = unit * (stations[n - 1] - stations[0])  # @9
        while lo < hi:  # @10
            mid = (lo + hi) // 2  # @11
            need = 0  # @12
            for i in range(1, n):  # @13
                length = unit * (stations[i] - stations[i - 1])  # @14
                need += (length - 1) // mid  # @15
            if need > k:  # @17
                lo = mid + 1  # @18
            else:  # @20
                hi = mid  # @21
        return lo / 10000000.0  # @24
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=2 and len(a)<=20,"数据尺寸无效。")
    for x in a: data.range(x,0,100000000)
    k=data.range(data.num(),1,60)
    data.check(all(x<y for x,y in zip(a,a[1:])),"位置必须严格递增。")
    return s.minmaxGasDist(a,k)
