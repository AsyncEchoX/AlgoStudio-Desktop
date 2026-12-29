class Solution:  # @4 封装本题解法。
    def longestDecomposition(self, text: str) -> int:  # @5
        n = len(text)  # @6
        lcp = [[0] * (n + 1) for _ in range(n + 1)]  # @7
        for i in range(n - 1, 0 - 1, -1):  # @8
            for j in range(n - 1, i, -1):  # @9
                if text[i] == text[j]:  # @10
                    lcp[i][j] = 1 + lcp[i + 1][j + 1]  # @11
        half = n // 2  # @15
        dp = [0] * (half + 1)  # @16
        for l in range(half, 0 - 1, -1):  # @17
            r = n - l  # @18
            if l < r:  # @19
                dp[l] = 1  # @20
            limit = (r - l) // 2  # @22
            for size in range(1, limit + 1):  # @23
                if lcp[l][r - size] >= size:  # @24
                    dp[l] = max(dp[l], 2 + dp[l + size])  # @25
        return dp[0]  # @29
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,80)
    data.check(all('a' <= ch <= 'z' for ch in a),"请检查字符串字符。")
    return s.longestDecomposition(a)
