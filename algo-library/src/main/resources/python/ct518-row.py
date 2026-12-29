class Solution:  # @4 封装本题解法。
    def maxUncrossedLines(self, a: list[int], b: list[int]) -> int:  # @5
        n = len(b)  # @6
        dp = [0] * (n + 1)  # @7
        for x in a:  # @8
            diag = 0  # @9
            for j in range(1, n + 1):  # @10
                above = dp[j]  # @11
                if x == b[j - 1]:  # @12
                    dp[j] = diag + 1  # @13
                else:  # @14
                    dp[j] = max(above, dp[j - 1])  # @15
                diag = above  # @17
        return dp[n]  # @20
# %%
def solve(data, s):
    a = data.ints()
    b = data.ints()
    for v in (a, b):
        data.check(1 <= len(v) <= 24 and all(1 <= x <= 2000 for x in v), "每行须有 1 至 24 个不超过 2000 的正整数。")
    return s.maxUncrossedLines(a, b)
