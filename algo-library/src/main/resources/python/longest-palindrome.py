class Solution:  # @4 把解法和辅助方法放在同一类中。
    def longestPalindrome(self, s: str) -> str:  # @5
        n = len(s)  # @6
        dp = [[False] * n for _ in range(n)]  # @7
        start, best = 0, 0  # @8
        for span in range(1, n + 1):  # @9
            i = 0  # @- 下标从第一项开始，空输入会直接跳过循环。
            while i + span <= n:  # @10
                j = i + span - 1  # @11
                same = s[i] == s[j]  # @12
                dp[i][j] = same and (span <= 2 or dp[i + 1][j - 1])  # @13
                if dp[i][j] and span > best:  # @14
                    best = span  # @15
                    start = i  # @16
                i += 1  # @- 更新 i，供下一步使用。
        return s[start:start + best]  # @20
# %%
def solve(data, s):
    x = data.line()
    data.check(len(x) <= 18 and len(x.encode('utf-16-le')) // 2 == len(x), '最多 18 个单 UTF-16 单元字符')
    return s.longestPalindrome(x)
