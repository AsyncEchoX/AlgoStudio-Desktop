class Solution:  # @4 把解法和辅助方法放在同一类中。
    def minDistance(self, a: str, b: str) -> int:  # @5
        m, n = len(a), len(b)  # @6
        memo = [[0] * (n + 1) for _ in range(m + 1)]  # @7
        for row in memo:  # @8
            row[:] = [-1] * len(row)  # @- 把该行全部标为尚未计算，避免与合法的 0 混淆。
        return self.solve(a, b, m, n, memo)  # @9

    def solve(self, a: str, b: str, i: int, j: int, memo: list[list[int]]) -> int:  # @11
        if memo[i][j] >= 0:  # @12
            return memo[i][j]  # @13
        if i == 0 or j == 0:  # @16
            ans = i + j  # @17
        elif a[i - 1] == b[j - 1]:  # @18
            ans = self.solve(a, b, i - 1, j - 1, memo)  # @19
        else:  # @20
            up = self.solve(a, b, i - 1, j, memo)  # @21
            left = self.solve(a, b, i, j - 1, memo)  # @22
            diag = self.solve(a, b, i - 1, j - 1, memo)  # @23
            ans = 1 + min(diag, min(up, left))  # @24
        memo[i][j] = ans  # @26
        return ans  # @27
# %%
def solve(data, s):
    a = data.line()
    b = data.line()
    for x in [a, b]:
        data.check(len(x) <= 15 and len(x.encode('utf-16-le')) // 2 == len(x), '每行最多 15 个单 UTF-16 单元字符')
    return s.minDistance(a, b)
