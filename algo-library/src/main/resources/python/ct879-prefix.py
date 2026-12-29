class Solution:  # @4 封装解法，每次处理一组独立输入。
    def sampleStats(self, data: list[list[int]]) -> list[float]:  # @5
        n = len(data)  # @6
        low = 256  # @7
        high = -1  # @8
        mode = 0  # @9
        peak = 0  # @10
        total = 0  # @11
        sum = 0  # @12
        freq = [0] * (256)  # @13
        for p in data:  # @14
            x = p[0]  # @15
            weight = p[1]  # @16
            low = min(low, x)  # @17
            high = max(high, x)  # @18
            total += weight  # @19
            sum += x * weight  # @20
            if weight > peak:  # @21
                peak = weight  # @22
                mode = x  # @23
            freq[x] = weight  # @25
        mean = 1.0 * sum / total  # @27
        left = (total - 1) // 2  # @28
        right = total // 2  # @29
        seen = 0  # @30
        a = 0  # @31
        b = 0  # @32
        for x in range(low, high + 1):  # @33
            end = seen + freq[x]  # @34
            if seen <= left and left < end:  # @35
                a = x  # @36
            if seen <= right and right < end:  # @38
                b = x  # @39
            seen = end  # @41
        median = (a + b) / 2.0  # @43
        return [float(low), float(high), mean, median, float(mode)]  # @44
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
