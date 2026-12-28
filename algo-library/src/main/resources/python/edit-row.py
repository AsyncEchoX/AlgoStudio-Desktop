class Solution:  # @4 把解法和辅助方法放在同一类中。
    def minDistance(self, a: str, b: str) -> int:  # @5
        x = a if len(a) >= len(b) else b  # @6
        y = b if len(a) >= len(b) else a  # @7
        n = len(y)  # @8
        dp = [0] * (n + 1)  # @9
        for j in range(n + 1):  # @10
            dp[j] = j  # @- 把右侧计算结果保存到 dp[j]。
        for i in range(1, len(x) + 1):  # @11
            diag = dp[0]  # @12
            dp[0] = i  # @13
            for j in range(1, n + 1):  # @14
                up = dp[j]  # @15
                same = x[i - 1] == y[j - 1]  # @16
                dp[j] = diag if same else 1 + min(diag, min(up, dp[j - 1]))  # @17
                diag = up  # @18
        return dp[n]  # @21
# %%
def solve(data, s):
    a = data.line()
    b = data.line()
    for x in [a, b]:
        data.check(len(x) <= 15 and len(x.encode('utf-16-le')) // 2 == len(x), '每行最多 15 个单 UTF-16 单元字符')
    return s.minDistance(a, b)
