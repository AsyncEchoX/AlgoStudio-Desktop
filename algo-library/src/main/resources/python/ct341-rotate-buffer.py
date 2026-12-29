class Solution:  # @4 把解法和辅助方法放在同一类中。
    def rotate(self, a: list[list[int]]) -> None:  # @5
        n = len(a)  # @6
        b = [[0] * n for _ in range(n)]  # @7
        for r in range(n):  # @8
            for c in range(n):  # @9
                b[c][n - 1 - r] = a[r][c]  # @10
        for r in range(n):  # @13
            for c in range(n):  # @14
                a[r][c] = b[r][c]  # @15
        return  # @18
# %%
def solve(data, s):
    a = data.grid()
    data.check(len(a) <= 16 and (len(a) == 0 or len(a) == len(a[0])), '顺时针原地旋转需要不超过 16 阶的方阵')
    s.rotate(a)
    return a
