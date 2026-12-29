class Solution:  # @4 封装本题解法。
    def maxVacationDays(self, flights: list[list[int]], days: list[list[int]]) -> int:  # @5
        n = len(flights)  # @6
        weeks = len(days[0])  # @7
        states = (weeks + 1) * n  # @8
        seen = [0] * (states)  # @9
        import heapq; queue = []  # @10
        heapq.heappush(queue, 0)  # @11
        while queue:  # @12
            key = heapq.heappop(queue)  # @13
            id = key % states  # @14
            if seen[id] == 0:  # @15
                seen[id] = 1  # @16
                loss = key // states  # @17
                w = id // n  # @18
                i = id % n  # @19
                if w == weeks:  # @20
                    return 7 * weeks - loss  # @21
                for j in range(0, n):  # @23
                    if i == j or flights[i][j] == 1:  # @24
                        cost = loss + 7 - days[j][w]  # @25
                        code = cost * states + (w + 1) * n + j  # @26
                        heapq.heappush(queue, code)  # @27
        return 0  # @32
# %%
def solve(data, s):
    f=data.grid()
    d=data.grid()
    n=data.range(len(f),1,10)
    data.range(len(f[0]),n,n)
    data.range(len(d),n,n)
    data.range(len(d[0]),1,16)
    for i in range(n):
        data.check(f[i][i]==0,"航班对角线应为零。")
        for v in f[i]:
            data.range(v,0,1)
        for v in d[i]:
            data.range(v,0,7)
    return s.maxVacationDays(f,d)
