class Solution:  # @4 封装本题解法。
    def minFallingPathSum(self, grid: list[list[int]]) -> int:  # @5
        n = len(grid)  # @6
        inf = 1000000000  # @7
        first = 0  # @8
        second = 0  # @9
        at = -1  # @10
        for i in range(0, n):  # @11
            x = inf  # @12
            y = inf  # @13
            pos = -1  # @14
            for j in range(0, n):  # @15
                cost = second if j == at else first  # @16
                cost += grid[i][j]  # @17
                if cost < x:  # @18
                    y = x  # @19
                    x = cost  # @20
                    pos = j  # @21
                else:  # @22
                    y = min(y, cost)  # @23
            first = x  # @26
            second = y  # @27
            at = pos  # @28
        return first  # @30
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
