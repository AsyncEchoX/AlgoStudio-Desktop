class Solution:  # @4 把解法和辅助方法放在同一类中。
    def sum(self, a: list[list[int]], r1: int, c1: int, r2: int, c2: int) -> int:  # @5
        m = len(a)  # @6
        n = 0 if m == 0 else len(a[0])  # @- 没有任何行时列数为 0，先检查行数再读取第一行。
        s = [[0] * (n + 1) for _ in range(m + 1)]  # @7
        for i in range(1, m + 1):  # @8
            for j in range(1, n + 1):  # @9
                overlap = s[i - 1][j - 1]  # @10
                s[i][j] = s[i - 1][j] + s[i][j - 1] - overlap + a[i - 1][j - 1]  # @11
        return s[r2][c2] - s[r1][c2] - s[r2][c1] + s[r1][c1]  # @14
# %%
def solve(data, s):
    a = data.grid()
    p = data.ints()
    m = len(a)
    n = 0 if m == 0 else len(a[0])
    data.check(m <= 16 and n <= 16 and len(p) == 4 and p[0] >= 0 and p[0] <= p[2] and p[2] <= m and p[1] >= 0 and p[1] <= p[3] and p[3] <= n, '矩阵限制 16×16，检查矩形上下界')
    return s.sum(a, p[0], p[1], p[2], p[3])
