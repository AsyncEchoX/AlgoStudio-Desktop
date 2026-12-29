import heapq  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def trapRainWater(self, grid: list[list[int]]) -> int:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        seen = [[False] * n for _ in range(m)]  # @8
        heap = []  # @9
        for i in range(m):  # @10
            for j in range(n):  # @11
                if i == 0 or j == 0 or i == m - 1 or j == n - 1:  # @12
                    heapq.heappush(heap, [grid[i][j], i, j])  # @13
                    seen[i][j] = True  # @14
        dirs = [-1, 0, 1, 0, -1]  # @18
        answer = 0  # @19
        while len(heap) > 0:  # @20
            edge = heap[0]  # @21
            heapq.heappop(heap)  # @22
            height = edge[0]  # @23
            for d in range(4):  # @24
                r = edge[1] + dirs[d]  # @25
                c = edge[2] + dirs[d + 1]  # @26
                invalid = r < 0 or r >= m or c < 0 or c >= n or seen[r][c]  # @27
                if invalid:  # @28
                    continue  # @29
                seen[r][c] = True  # @31
                answer += max(0, height - grid[r][c])  # @32
                level = max(height, grid[r][c])  # @33
                heapq.heappush(heap, [level, r, c])  # @34
        return answer  # @37
# %%
def solve(data, s):
    grid = data.grid()
    data.check(1 <= len(grid) and len(grid) <= 7, "矩阵行数超出范围。")
    for rowCheck in grid:
        data.check(1 <= len(rowCheck) and len(rowCheck) <= 7, "矩阵列数超出范围。")
        for cell in rowCheck:
            data.check(0 <= cell and cell <= 20000, "请检查矩阵中的值。")
    return s.trapRainWater(grid)
