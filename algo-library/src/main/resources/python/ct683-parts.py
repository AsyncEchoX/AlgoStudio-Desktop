class Solution:  # @4 封装本题解法。
    def isScramble(self, s1: str, s2: str) -> bool:  # @5
        n = len(s1)  # @6
        dp = [[0] * (n * n) for _ in range(n + 1)]  # @7
        for i in range(0, n):  # @8
            for j in range(0, n):  # @9
                if s1[i] == s2[j]:  # @10
                    dp[1][i * n + j] = 1  # @11
        for w in range(2, n + 1):  # @15
            for i in range(0, n - w + 1):  # @16
                for j in range(0, n - w + 1):  # @17
                    key = i * n + j  # @18
                    for p in range(1, w):  # @19
                        q = w - p  # @20
                        same = dp[p][key] == 1 and dp[q][(i + p) * n + j + p] == 1  # @21
                        flip = dp[p][i * n + j + q] == 1 and dp[q][(i + p) * n + j] == 1  # @22
                        if same or flip:  # @23
                            dp[w][key] = 1  # @24
                            break  # @25
        return dp[n][0] == 1  # @31
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,7)
    data.check(all('a' <= ch <= 'z' for ch in a),"请检查字符串字符。")
    b = data.line()
    data.range(len(b),1,7)
    data.check(all('a' <= ch <= 'z' for ch in b),"请检查字符串字符。")
    data.check(len(a)==len(b),"两个字符串应等长。")
    return s.isScramble(a, b)
