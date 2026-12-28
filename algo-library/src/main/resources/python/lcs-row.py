class Solution:  # @4 把解法和辅助方法放在同一类中。
    def longestCommonSubsequence(self, a: str, b: str) -> int:  # @5
        x = a if len(a) >= len(b) else b  # @6
        y = b if len(a) >= len(b) else a  # @7
        n = len(y)  # @8
        dp = [0] * (n + 1)  # @9
        for i in range(1, len(x) + 1):  # @10
            diag = dp[0]  # @11
            for j in range(1, n + 1):  # @12
                up = dp[j]  # @13
                same = x[i - 1] == y[j - 1]  # @14
                dp[j] = diag + 1 if same else max(up, dp[j - 1])  # @15
                diag = up  # @16
        return dp[n]  # @19
# %%
def solve(data, s):
    a = data.line()
    b = data.line()
    for x in [a, b]:
        data.check(len(x) <= 15 and len(x.encode('utf-16-le')) // 2 == len(x), '每行最多 15 个单 UTF-16 单元字符')
    return s.longestCommonSubsequence(a, b)
