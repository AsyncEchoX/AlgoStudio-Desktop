class Solution:  # @4 封装解法，每次处理一组独立输入。
    def minDays(self, bloom: list[int], m: int, k: int) -> int:  # @5
        n = len(bloom)  # @6
        if m * k > n:  # @7
            return -1  # @8
        dp = [[0] * (m + 1) for _ in range(n + 1)]  # @10
        for j in range(1, m + 1):  # @11
            dp[0][j] = 1001  # @12
        for i in range(1, n + 1):  # @14
            latest = 0  # @15
            if i >= k:  # @16
                for p in range(i - k, i):  # @17
                    latest = max(latest, bloom[p])  # @18
            for j in range(1, m + 1):  # @21
                dp[i][j] = dp[i - 1][j]  # @22
                if i >= k:  # @23
                    take = max(latest, dp[i - k][j - 1])  # @24
                    dp[i][j] = min(dp[i][j], take)  # @25
        return dp[n][m]  # @29
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=18,"数据尺寸无效。")
    for x in a: data.range(x,1,1000)
    m=data.range(data.num(),1,18)
    k=data.range(data.num(),1,18)
    return s.minDays(a,m,k)
