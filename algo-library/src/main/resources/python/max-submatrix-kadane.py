class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def getMaxMatrix(self, grid: list[list[int]]) -> list[int]:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        rows = m <= n  # @8
        shortSide = min(m, n)  # @9
        longSide = max(m, n)  # @10
        best = grid[0][0]  # @11
        ans = [0, 0, 0, 0]  # @12
        bestKey = 0  # @13
        for low in range(shortSide):  # @14
            sums = [0] * longSide  # @15
            for high in range(low, shortSide):  # @16
                total = 0  # @17
                start = 0  # @18
                for end in range(longSide):  # @19
                    sums[end] += grid[high][end] if rows else grid[end][high]  # @20
                    if total < 0:  # @21
                        start = end  # @22
                        total = 0  # @23
                    total += sums[end]  # @25
                    top = low if rows else start  # @26
                    left = start if rows else low  # @27
                    bottom = high if rows else end  # @28
                    right = end if rows else high  # @29
                    key = ((top * n + left) * m + bottom) * n + right  # @30
                    if total > best or total == best and key < bestKey:  # @31
                        best = total  # @32
                        bestKey = key  # @33
                        ans = [top, left, bottom, right]  # @34
        return ans  # @39
# %%
def solve(data, s):
    grid = data.grid()
    data.check(1 <= len(grid) and len(grid) <= 7, "矩阵行数超出范围。")
    for rowCheck in grid:
        data.check(1 <= len(rowCheck) and len(rowCheck) <= 7, "矩阵列数超出范围。")
        for cell in rowCheck:
            data.check(-1000 <= cell and cell <= 1000, "请检查矩阵中的值。")
    return s.getMaxMatrix(grid)
