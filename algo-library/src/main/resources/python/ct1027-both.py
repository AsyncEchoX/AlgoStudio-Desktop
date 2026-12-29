class Solution:  # @4 封装本题解法。
    def countPalindromicSubsequences(self, s: str) -> int:  # @5
        n = len(s)  # @6
        mod = 1000000007  # @7
        dp = [[0] * (n) for _ in range(n)]  # @8
        next = [0] * (n)  # @9
        prev = [0] * (n)  # @10
        seen = [0] * (4)  # @11
        for i in range(0, n):  # @12
            x = ord(s[i]) - ord('a')  # @13
            prev[i] = seen[x] - 1  # @14
            next[i] = n  # @15
            if prev[i] >= 0:  # @16
                next[prev[i]] = i  # @17
            seen[x] = i + 1  # @19
            dp[i][i] = 1  # @20
        for span in range(2, n + 1):  # @22
            for i in range(0, n - span + 1):  # @23
                j = i + span - 1  # @24
                value = 0  # @25
                if s[i] != s[j]:  # @26
                    value = dp[i + 1][j] + dp[i][j - 1] - dp[i + 1][j - 1]  # @27
                else:  # @28
                    value = 2 * dp[i + 1][j - 1]  # @29
                    lo = next[i]  # @30
                    hi = prev[j]  # @31
                    if lo > hi:  # @32
                        value += 2  # @33
                    else:  # @34
                        if lo == hi:  # @35
                            value += 1  # @36
                        else:  # @37
                            value -= dp[lo + 1][hi - 1]  # @38
                dp[i][j] = (value + mod) % mod  # @42
        return dp[0][n - 1]  # @45
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,96)
    data.check(all(ch in "abcd" for ch in a),"请检查字符串字符。")
    return s.countPalindromicSubsequences(a)
