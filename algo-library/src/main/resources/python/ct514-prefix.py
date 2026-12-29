class Solution:  # @4 封装本题解法。
    def distinctSubseqII(self, s: str) -> int:  # @5
        mod = 1000000007  # @6
        n = len(s)  # @7
        dp = [0] * (n + 1)  # @8
        last = [0] * 26  # @9
        dp[0] = 1  # @10
        for i in range(1, n + 1):  # @11
            c = ord(s[i - 1]) - ord('a')  # @12
            dp[i] = 2 * dp[i - 1] % mod  # @13
            if last[c] != 0:  # @14
                dp[i] = (dp[i] - dp[last[c] - 1] + mod) % mod  # @15
            last[c] = i  # @17
        return (dp[n] - 1 + mod) % mod  # @19
# %%
def solve(data, s):
    a = data.line()
    data.check(1 <= len(a) <= 80 and all('a' <= ch <= 'z' for ch in a), "请输入 1 至 80 个小写英文字母。")
    return s.distinctSubseqII(a)
