class Solution:  # @4 封装本题解法。
    def minFallingPathSum(self, grid: list[list[int]]) -> int:  # @5
        n = len(grid)  # @6
        inf = 1000000000  # @7
        prev = grid[0].copy()  # @8
        for i in range(1, n):  # @9
            left = [0] * (n + 1)  # @10
            right = [0] * (n + 1)  # @11
            left[0] = inf  # @12
            right[n] = inf  # @13
            for j in range(0, n):  # @14
                left[j + 1] = min(left[j], prev[j])  # @15
            for j in range(n - 1, 0 - 1, -1):  # @17
                right[j] = min(right[j + 1], prev[j])  # @18
            for j in range(0, n):  # @20
                cost = min(left[j], right[j + 1])  # @21
                prev[j] = grid[i][j] + cost  # @22
        best = prev[0]  # @25
        for j in range(1, n):  # @26
            best = min(best, prev[j])  # @27
        return best  # @29
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,24)
    data.range(len(a[0]),1,24)
    for row in a:
        for v in row:
            data.range(v,-99,99)
    data.check(len(a)==len(a[0]),"需要方阵。")
    return s.minFallingPathSum(a)
