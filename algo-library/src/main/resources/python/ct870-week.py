class Solution:  # @4 封装本题解法。
    def maxVacationDays(self, flights: list[list[int]], days: list[list[int]]) -> int:  # @5
        n = len(flights)  # @6
        weeks = len(days[0])  # @7
        prev = [0] * (n)  # @8
        prev = [-1] * n  # @9
        prev[0] = 0  # @10
        for w in range(0, weeks):  # @11
            next = [0] * (n)  # @12
            next = [-1] * n  # @13
            for i in range(0, n):  # @14
                if prev[i] >= 0:  # @15
                    for j in range(0, n):  # @16
                        if i == j or flights[i][j] == 1:  # @17
                            next[j] = max(next[j], prev[i] + days[j][w])  # @18
            prev = next  # @23
        best = 0  # @25
        for i in range(0, n):  # @26
            best = max(best, prev[i])  # @27
        return best  # @29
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
