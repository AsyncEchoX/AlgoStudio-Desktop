class Solution:  # @4 封装本题解法。
    def minCost(self, houses: list[int], cost: list[list[int]], m: int, n: int, target: int) -> int:  # @5
        inf = 1000000000  # @6
        prev = [[0] * (n + 1) for _ in range(m + 1)]  # @7
        for i in range(0, m + 1):  # @8
            prev[i] = [inf] * (n + 1)  # @9
        prev[0][0] = 0  # @11
        for g in range(1, target + 1):  # @12
            cur = [[0] * (n + 1) for _ in range(m + 1)]  # @13
            for i in range(0, m + 1):  # @14
                cur[i] = [inf] * (n + 1)  # @15
            for end in range(g, m + 1):  # @17
                for color in range(1, n + 1):  # @18
                    pay = 0  # @19
                    for start in range(end - 1, g - 1 - 1, -1):  # @20
                        if houses[start] != 0 and houses[start] != color:  # @21
                            break  # @22
                        if houses[start] == 0:  # @24
                            pay += cost[start][color - 1]  # @25
                        for old in range(0, n + 1):  # @27
                            if old != color and prev[start][old] < inf:  # @28
                                cur[end][color] = min(cur[end][color], prev[start][old] + pay)  # @29
            prev = cur  # @35
        best = inf  # @37
        for color in range(1, n + 1):  # @38
            best = min(best, prev[m][color])  # @39
        return -1 if best == inf else best  # @41
# %%
def solve(data, s):
    h=data.ints()
    m=data.range(len(h),1,12)
    c=data.grid()
    data.range(len(c),m,m)
    n=data.range(len(c[0]),1,6)
    for x in h:
        data.range(x,0,n)
    for row in c:
        for v in row:
            data.range(v,1,10000)
    return s.minCost(h,c,m,n,data.range(data.num(),1,m))
