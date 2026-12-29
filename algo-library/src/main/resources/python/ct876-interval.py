class Solution:  # @4 封装本题解法。
    def encode(self, s: str) -> str:  # @5
        n = len(s)  # @6
        dp = [[""] * (n + 1) for _ in range(n + 1)]  # @7
        for width in range(1, n + 1):  # @8
            for l in range(0, n - width + 1):  # @9
                r = l + width  # @10
                best = s[l:r]  # @11
                for mid in range(l + 1, r):  # @12
                    joined = dp[l][mid] + dp[mid][r]  # @13
                    if len(joined) < len(best):  # @14
                        best = joined  # @15
                for period in range(1, width // 2 + 1):  # @18
                    if width % period == 0:  # @19
                        j = l + period  # @20
                        while j < r and s[j] == s[j - period]:  # @21
                            j += 1  # @22
                        if j == r:  # @24
                            count = width // period  # @25
                            repeated = str(count) + "[" + dp[l][l + period] + "]"  # @26
                            if len(repeated) < len(best):  # @27
                                best = repeated  # @28
                dp[l][r] = best  # @33
        return dp[0][n]  # @36
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,32)
    data.check(all('a' <= ch <= 'z' for ch in a),"请检查字符串字符。")
    return s.encode(a)
