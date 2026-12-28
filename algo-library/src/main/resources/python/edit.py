class Solution:  # @4 把解法和辅助方法放在同一类中。
    def minDistance(self, a: str, b: str) -> int:  # @5
        m, n = len(a), len(b)  # @6
        dp = [[0] * (n + 1) for _ in range(m + 1)]  # @7
        for i in range(1, m + 1):  # @8
            dp[i][0] = dp[i - 1][0] + 1  # @9
        for j in range(1, n + 1):  # @11
            dp[0][j] = dp[0][j - 1] + 1  # @12
        for i in range(1, m + 1):  # @14
            for j in range(1, n + 1):  # @15
                if a[i - 1] == b[j - 1]:  # @16
                    dp[i][j] = dp[i - 1][j - 1]  # @17
                else:  # @18
                    removed = dp[i - 1][j] + 1  # @19
                    ins = dp[i][j - 1] + 1  # @20
                    replace = dp[i - 1][j - 1] + 1  # @21
                    dp[i][j] = min(replace, min(removed, ins))  # @22
        alignment = self.restore(a, b, dp)  # @26
        return dp[m][n]  # @27

    def restore(self, a: str, b: str, dp: list[list[int]]) -> list[str]:  # @30
        steps = []  # @31
        i, j = len(a), len(b)  # @32
        while i > 0 or j > 0:  # @33
            if i > 0 and j > 0 and a[i - 1] == b[j - 1]:  # @34
                steps.append('保留 ' + a[i - 1])  # @35
                i -= 1  # @36
                j -= 1  # @- 更新 j，供下一步使用。
            elif i > 0 and j > 0 and dp[i][j] == dp[i - 1][j - 1] + 1:  # @37
                steps.append(a[i - 1] + '→' + b[j - 1])  # @38
                i -= 1  # @39
                j -= 1  # @- 更新 j，供下一步使用。
            elif i > 0 and dp[i][j] == dp[i - 1][j] + 1:  # @40
                steps.append('删 ' + a[i - 1])  # @41
                i -= 1  # @42
            else:  # @43
                steps.append('插 ' + b[j - 1])  # @44
                j -= 1  # @45
        steps.reverse()  # @48
        return steps  # @49
# %%
def solve(data, s):
    a = data.line()
    b = data.line()
    for x in [a, b]:
        data.check(len(x) <= 15 and len(x.encode('utf-16-le')) // 2 == len(x), '每行最多 15 个单 UTF-16 单元字符')
    return s.minDistance(a, b)
