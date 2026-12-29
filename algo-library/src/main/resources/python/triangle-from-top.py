class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def minimumTotal(self, triangle: list[list[int]]) -> int:  # @5
        n = len(triangle)  # @6
        dp = [0] * n  # @7
        dp[0] = triangle[0][0]  # @8
        for i in range(1, n):  # @9
            for j in range(i, -1, -1):  # @10
                if j == i:  # @11
                    dp[j] = dp[j - 1]  # @12
                else:  # @13
                    if j > 0:  # @14
                        dp[j] = min(dp[j], dp[j - 1])  # @15
                dp[j] += triangle[i][j]  # @18
        best = dp[0]  # @21
        for value in dp:  # @22
            best = min(best, value)  # @23
        return best  # @25
# %%
def solve(data, s):
    rowText = data.line().strip()
    triangle = [] if rowText == '[]' else [data.numbers(row) for row in rowText.replace('；', ';').split(';')]
    data.check(len(triangle) <= 64 and all(1 <= len(row) <= 64 for row in triangle), "每行应有 1 至 64 个整数，最多 64 行。")
    data.check(1 <= len(triangle) and len(triangle) <= 12, "三角形需要 1 至 12 行。")
    for r in range(len(triangle)):
        data.check(len(triangle[r]) == r + 1, "第 i 行必须有 i 项。")
        for valueIn in triangle[r]:
            data.check(-10000 <= valueIn and valueIn <= 10000, "数字绝对值不能超过 10000。")
    return s.minimumTotal(triangle)
