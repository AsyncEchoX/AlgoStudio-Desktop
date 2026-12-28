class Solution:  # @4 把解法和辅助方法放在同一类中。
    def minPathSum(self, a: list[list[int]]) -> int:  # @5
        m, n = len(a), len(a[0])  # @6
        for r in range(m):  # @7
            for c in range(n):  # @8
                prev = 0  # @9
                if r == 0 and c > 0:  # @10
                    prev = a[r][c - 1]  # @11
                elif r > 0 and c == 0:  # @12
                    prev = a[r - 1][c]  # @13
                elif r > 0:  # @14
                    prev = min(a[r - 1][c], a[r][c - 1])  # @15
                a[r][c] += prev  # @17
        return a[m - 1][n - 1]  # @20
# %%
def solve(data, s):
    a = data.grid()
    data.check(len(a) > 0 and len(a) <= 10 and len(a[0]) <= 10, '需要 1 × 1 到 10 × 10 的非空网格')
    for row in a:
        for x in row:
            data.range(x, 0, 10000000)
    return s.minPathSum(a)
