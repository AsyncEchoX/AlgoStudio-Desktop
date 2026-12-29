class Solution:  # @4 封装本题解法。
    def minTime(self, time: list[int], m: int) -> int:  # @5
        n = len(time)  # @6
        if m >= n:  # @7
            return 0  # @8
        inf = 1000000000  # @10
        prev = [0] * (n + 1)  # @11
        prev = [inf] * (n + 1)  # @12
        prev[0] = 0  # @13
        for d in range(1, m + 1):  # @14
            cur = [0] * (n + 1)  # @15
            cur = [inf] * (n + 1)  # @16
            for i in range(d, n + 1):  # @17
                sum = 0  # @18
                peak = 0  # @19
                for j in range(i - 1, d - 1 - 1, -1):  # @20
                    sum += time[j]  # @21
                    peak = max(peak, time[j])  # @22
                    cost = max(prev[j], sum - peak)  # @23
                    cur[i] = min(cur[i], cost)  # @24
            prev = cur  # @27
        return prev[n]  # @29
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,32)
    for z in a:
        data.range(z,1,10000)
    b = data.range(data.num(),1,1000)
    return s.minTime(a, b)
