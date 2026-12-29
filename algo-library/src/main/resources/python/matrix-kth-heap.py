import heapq  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def kthSmallest(self, grid: list[list[int]], k: int) -> int:  # @5
        heap = []  # @6
        for i in range(len(grid)):  # @7
            heapq.heappush(heap, [grid[i][0], i, 0])  # @8
        for step in range(k - 1):  # @10
            top = heap[0]  # @11
            heapq.heappop(heap)  # @12
            i = top[1]  # @13
            j = top[2] + 1  # @14
            if j < len(grid):  # @15
                heapq.heappush(heap, [grid[i][j], i, j])  # @16
        item = heap[0]  # @19
        return item[0]  # @20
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
