class Solution:  # @4 把解法和辅助方法放在同一类中。
    def maximalSquare(self, a: list[list[str]]) -> int:  # @5
        m = len(a)  # @6
        n = 0 if m == 0 else len(a[0])  # @- 没有任何行时列数为 0，先检查行数再读取第一行。
        best = 0  # @7
        dp = [[0] * (n + 1) for _ in range(m + 1)]  # @8
        for i in range(1, m + 1):  # @9
            for j in range(1, n + 1):  # @10
                if a[i - 1][j - 1] == '1':  # @11
                    near = min(dp[i - 1][j], dp[i][j - 1])  # @12
                    dp[i][j] = 1 + min(near, dp[i - 1][j - 1])  # @13
                    if dp[i][j] > best:  # @14
                        best = dp[i][j]  # @15
        return best * best  # @20
# %%
def solve(data, s):
    a = data.chars()
    data.check(len(a) <= 16, '最多 16 行')
    for row in a:
        data.check(len(row) <= 16 and re.fullmatch('[01]+', ''.join(row)), '每行最多 16 位，只能是 0 或 1')
    return s.maximalSquare(a)
