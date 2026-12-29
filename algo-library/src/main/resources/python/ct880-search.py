class Solution:  # @4 封装本题解法。
    def minTime(self, time: list[int], m: int) -> int:  # @5
        n = len(time)  # @6
        if m >= n:  # @7
            return 0  # @8
        lo = 0  # @10
        hi = 0  # @11
        for x in time:  # @12
            hi += x  # @13
        while lo < hi:  # @15
            mid = (lo + hi) // 2  # @16
            days = 1  # @17
            sum = 0  # @18
            peak = 0  # @19
            for i in range(0, n):  # @20
                sum += time[i]  # @21
                peak = max(peak, time[i])  # @22
                if sum - peak > mid:  # @23
                    days += 1  # @24
                    sum = time[i]  # @25
                    peak = time[i]  # @26
            if days <= m:  # @29
                hi = mid  # @30
            else:  # @31
                lo = mid + 1  # @32
        return lo  # @35
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,32)
    for z in a:
        data.range(z,1,10000)
    b = data.range(data.num(),1,1000)
    return s.minTime(a, b)
