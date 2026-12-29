class Solution:  # @4 封装本题解法。
    def countRoutes(self, locations: list[int], start: int, finish: int, fuel: int) -> int:  # @5
        n = len(locations)  # @6
        mod = 1000000007  # @7
        dp = [[0] * (n) for _ in range(fuel + 1)]  # @8
        for f in range(0, fuel + 1):  # @9
            for i in range(0, n):  # @10
                ways = 1 if i == finish else 0  # @11
                for j in range(0, n):  # @12
                    cost = abs(locations[i] - locations[j])  # @13
                    if j != i and cost <= f:  # @14
                        ways = (ways + dp[f - cost][j]) % mod  # @15
                dp[f][i] = ways  # @18
        return dp[fuel][start]  # @21
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),2,20)
    for z in a:
        data.range(z,1,1000000000)
    b = data.range(data.num(),0,19)
    c = data.range(data.num(),0,19)
    d = data.range(data.num(),0,200)
    data.range(b,0,len(a)-1)
    data.range(c,0,len(a)-1)
    data.check(len(set(a))==len(a),"元素不能重复。")
    return s.countRoutes(a, b, c, d)
