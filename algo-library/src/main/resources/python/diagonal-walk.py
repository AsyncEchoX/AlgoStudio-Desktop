class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findDiagonalOrder(self, grid: list[list[int]]) -> list[int]:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        i = 0  # @8
        j = 0  # @9
        up = True  # @10
        ans = [0] * (m * n)  # @11
        for p in range(m * n):  # @12
            ans[p] = grid[i][j]  # @13
            if p + 1 == m * n:  # @14
                break  # @15
            if up:  # @17
                if j == n - 1:  # @18
                    i += 1  # @19
                    up = False  # @20
                else:  # @21
                    if i == 0:  # @22
                        j += 1  # @23
                        up = False  # @24
                    else:  # @25
                        i -= 1  # @26
                        j += 1  # @27
            else:  # @30
                if i == m - 1:  # @31
                    j += 1  # @32
                    up = True  # @33
                else:  # @34
                    if j == 0:  # @35
                        i += 1  # @36
                        up = True  # @37
                    else:  # @38
                        i += 1  # @39
                        j -= 1  # @40
        return ans  # @45
# %%
def solve(data, s):
    grid = data.grid()
    data.check(1 <= len(grid) and len(grid) <= 8, "矩阵行数超出范围。")
    for rowCheck in grid:
        data.check(1 <= len(rowCheck) and len(rowCheck) <= 8, "矩阵列数超出范围。")
        for cell in rowCheck:
            data.check(-1000 <= cell and cell <= 1000, "请检查矩阵中的值。")
    return s.findDiagonalOrder(grid)
