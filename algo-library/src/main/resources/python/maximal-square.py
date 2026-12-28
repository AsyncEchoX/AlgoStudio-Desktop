class Solution:  # @4 把解法和辅助方法放在同一类中。
    def maximalSquare(self, a: list[list[str]]) -> int:  # @5
        m = len(a)  # @6
        n = 0 if m == 0 else len(a[0])  # @- 没有任何行时列数为 0，先检查行数再读取第一行。
        flip = n > m  # @7
        dp = [0] * (min(m, n) + 1)  # @8
        best = 0  # @9
        for i in range(max(m, n)):  # @10
            diag = 0  # @11
            for j in range(1, len(dp)):  # @12
                r = j - 1 if flip else i  # @13
                c = i if flip else j - 1  # @14
                old = dp[j]  # @15
                if a[r][c] == '1':  # @16
                    dp[j] = 1 + min(diag, min(old, dp[j - 1]))  # @17
                else:  # @18
                    dp[j] = 0  # @19
                best = max(best, dp[j])  # @21
                diag = old  # @22
        return best * best  # @25
# %%
def solve(data, s):
    a = data.chars()
    data.check(len(a) <= 16, '最多 16 行')
    for row in a:
        data.check(len(row) <= 16 and re.fullmatch('[01]+', ''.join(row)), '每行最多 16 位，只能是 0 或 1')
    return s.maximalSquare(a)
