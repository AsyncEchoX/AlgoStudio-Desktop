class Solution:  # @4 封装本题解法。
    def profitableSchemes(self, n: int, minProfit: int, group: list[int], profit: list[int]) -> int:  # @5
        mod = 1000000007  # @6
        m = len(group)  # @7
        dp = [[0] * (minProfit + 1) for _ in range(n + 1)]  # @8
        for u in range(0, n + 1):  # @9
            dp[u][0] = 1  # @10
        for i in range(0, m):  # @12
            cost = group[i]  # @13
            for u in range(n, cost - 1, -1):  # @14
                for p in range(0, minProfit + 1):  # @15
                    need = max(0, p - profit[i])  # @16
                    dp[u][p] = (dp[u][p] + dp[u - cost][need]) % mod  # @17
            current = dp[n][minProfit]  # @20
        return dp[n][minProfit]  # @22
# %%
def solve(data, s):
    a = data.range(data.num(),1,100)
    b = data.range(data.num(),0,50)
    c = data.ints()
    data.range(len(c),1,40)
    for z in c:
        data.range(z,1,100)
    d = data.ints()
    data.range(len(d),1,40)
    for z in d:
        data.range(z,0,100)
    data.check(len(c)==len(d),"项目人数和利润应一一对应。")
    return s.profitableSchemes(a, b, c, d)
