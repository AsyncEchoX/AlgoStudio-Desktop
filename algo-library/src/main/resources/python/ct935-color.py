class Solution:  # @4 封装本题解法。
    def minCost(self, houses: list[int], cost: list[list[int]], m: int, n: int, target: int) -> int:  # @5
        inf = 1000000000  # @6
        prev = [[0] * (n + 1) for _ in range(target + 1)]  # @7
        for g in range(0, target + 1):  # @8
            prev[g] = [inf] * (n + 1)  # @9
        prev[0][0] = 0  # @11
        for i in range(0, m):  # @12
            next = [[0] * (n + 1) for _ in range(target + 1)]  # @13
            for g in range(0, target + 1):  # @14
                next[g] = [inf] * (n + 1)  # @15
            for color in range(1, n + 1):  # @17
                if houses[i] == 0 or houses[i] == color:  # @18
                    pay = cost[i][color - 1] if houses[i] == 0 else 0  # @19
                    for g in range(0, target + 1):  # @20
                        for old in range(0, n + 1):  # @21
                            groups = g if old == color else g + 1  # @22
                            if groups <= target and prev[g][old] < inf:  # @23
                                next[groups][color] = min(next[groups][color], prev[g][old] + pay)  # @24
            prev = next  # @30
        best = inf  # @32
        for color in range(1, n + 1):  # @33
            best = min(best, prev[target][color])  # @34
        return -1 if best == inf else best  # @36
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
