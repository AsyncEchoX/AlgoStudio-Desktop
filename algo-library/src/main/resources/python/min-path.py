class Solution:  # @4 把解法和辅助方法放在同一类中。
    def minPathSum(self, grid: list[list[int]]) -> int:  # @5
        m, n = len(grid), len(grid[0])  # @6
        dp = [[0] * n for _ in range(m)]  # @7
        for r in range(m):  # @8
            for c in range(n):  # @9
                if r == 0 and c == 0:  # @11
                    prev = 0  # @- 把右侧计算结果保存到 prev。
                elif r == 0:  # @12
                    prev = dp[r][c - 1]  # @- 把右侧计算结果保存到 prev。
                elif c == 0:  # @13
                    prev = dp[r - 1][c]  # @- 把右侧计算结果保存到 prev。
                else:  # @- 前面的条件都不成立时，进入这个分支。
                    prev = min(dp[r - 1][c], dp[r][c - 1])  # @14
                dp[r][c] = prev + grid[r][c]  # @15
        route = self.restore(dp)  # @18
        return dp[m - 1][n - 1]  # @19

    def restore(self, dp: list[list[int]]) -> list[int]:  # @22
        n = len(dp[0])  # @23
        r, c = len(dp) - 1, n - 1  # @24
        route = []  # @25
        while True:  # @26
            route.append(r * n + c)  # @27
            if r == 0 and c == 0:  # @28
                break  # @- 结束当前循环，转到循环之后。
            if c == 0 or (r > 0 and dp[r - 1][c] <= dp[r][c - 1]):  # @29
                r -= 1  # @30
            else:  # @31
                c -= 1  # @32
        route.reverse()  # @35
        return route  # @36
# %%
def solve(data, s):
    a = data.grid()
    data.check(len(a) > 0 and len(a) <= 10 and len(a[0]) <= 10, '需要 1 × 1 到 10 × 10 的非空网格')
    for row in a:
        for x in row:
            data.range(x, 0, 10000000)
    return s.minPathSum(a)
