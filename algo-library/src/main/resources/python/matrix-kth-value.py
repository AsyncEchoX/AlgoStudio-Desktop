class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def kthSmallest(self, grid: list[list[int]], k: int) -> int:  # @5
        n = len(grid)  # @6
        low = grid[0][0]  # @7
        high = grid[n - 1][n - 1]  # @8
        while low < high:  # @9
            mid = low + (high - low) // 2  # @10
            i = n - 1  # @11
            j = 0  # @12
            count = 0  # @13
            while i >= 0 and j < n:  # @14
                if grid[i][j] <= mid:  # @15
                    count += i + 1  # @16
                    j += 1  # @17
                else:  # @18
                    i -= 1  # @19
            if count < k:  # @22
                low = mid + 1  # @23
            else:  # @24
                high = mid  # @25
        return low  # @28
# %%
def solve(data, s):
    grid = data.grid()
    k = data.num()
    data.check(1 <= len(grid) and len(grid) <= 9, "矩阵行数超出范围。")
    for rowCheck in grid:
        data.check(1 <= len(rowCheck) and len(rowCheck) <= 9, "矩阵列数超出范围。")
        for cell in rowCheck:
            data.check(-1000000000 <= cell and cell <= 1000000000, "请检查矩阵中的值。")
    sizeIn = len(grid)
    data.check(1 <= k and k <= sizeIn * sizeIn, "排名超出了格子总数。")
    for r in range(sizeIn):
        data.check(len(grid[r]) == sizeIn, "矩阵必须为方阵。")
        for c in range(sizeIn):
            data.check((r == 0 or grid[r - 1][c] <= grid[r][c]) and (c == 0 or grid[r][c - 1] <= grid[r][c]), "矩阵各行各列需非递减。")
    return s.kthSmallest(grid, k)
