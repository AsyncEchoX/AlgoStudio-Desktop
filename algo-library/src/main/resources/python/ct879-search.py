class Solution:  # @4 封装解法，每次处理一组独立输入。
    def sampleStats(self, data: list[list[int]]) -> list[float]:  # @5
        n = len(data)  # @6
        low = 256  # @7
        high = -1  # @8
        mode = 0  # @9
        peak = 0  # @10
        total = 0  # @11
        sum = 0  # @12
        for p in data:  # @13
            x = p[0]  # @14
            weight = p[1]  # @15
            low = min(low, x)  # @16
            high = max(high, x)  # @17
            total += weight  # @18
            sum += x * weight  # @19
            if weight > peak:  # @20
                peak = weight  # @21
                mode = x  # @22
        mean = 1.0 * sum / total  # @25
        middle = 0  # @26
        for i in range(0, 2):  # @27
            rank = (total + 1 + i) // 2  # @28
            lo = low  # @29
            hi = high  # @30
            while lo < hi:  # @31
                mid = (lo + hi) // 2  # @32
                below = 0  # @33
                for p in data:  # @34
                    if p[0] <= mid:  # @35
                        below += p[1]  # @36
                if below >= rank:  # @39
                    hi = mid  # @40
                else:  # @42
                    lo = mid + 1  # @43
            middle += lo  # @46
        median = middle / 2.0  # @48
        return [float(low), float(high), mean, median, float(mode)]  # @49
# %%
def solve(data, s):
    a=data.grid()
    data.check(len(a)>=1 and len(a)<=128 and (len(a)==0 or len(a[0])==2),"数据尺寸无效。")
    for row in a:
        for x in row: data.range(x,0,1000000000)
    total,best,modes,seen=0,0,0,set()
    for x,f in a:
        data.range(x,0,255)
        data.range(f,1,1000000000)
        data.check(x not in seen,"值重复。")
        seen.add(x)
        total+=f
        if f>best: best,modes=f,0
        if f==best: modes+=1
    data.check(total <= 1000000000 and modes == 1,"总频数越界或众数不唯一。")
    return s.sampleStats(a)
