class Solution:  # @4 把解法和辅助方法放在同一类中。
    def longestCommonSubsequence(self, a: str, b: str) -> int:  # @5
        m, n = len(a), len(b)  # @6
        dp = [[0] * (n + 1) for _ in range(m + 1)]  # @7
        for i in range(1, m + 1):  # @8
            for j in range(1, n + 1):  # @9
                if a[i - 1] == b[j - 1]:  # @10
                    dp[i][j] = dp[i - 1][j - 1] + 1  # @11
                else:  # @12
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])  # @13
        backward = []  # @17
        i, j = m, n  # @18
        while i > 0 and j > 0:  # @19
            if a[i - 1] == b[j - 1]:  # @20
                backward.append(a[i - 1])  # @21
                i -= 1  # @22
                j -= 1  # @- 更新 j，供下一步使用。
            elif dp[i - 1][j] >= dp[i][j - 1]:  # @23
                i -= 1  # @24
            else:  # @25
                j -= 1  # @26
        sequence = ''.join(reversed(backward))  # @29
        return dp[m][n]  # @30
# %%
def solve(data, s):
    a = data.line()
    b = data.line()
    for x in [a, b]:
        data.check(len(x) <= 15 and len(x.encode('utf-16-le')) // 2 == len(x), '每行最多 15 个单 UTF-16 单元字符')
    return s.longestCommonSubsequence(a, b)
