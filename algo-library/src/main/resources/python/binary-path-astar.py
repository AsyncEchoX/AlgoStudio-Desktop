import heapq  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:  # @5
        n = len(grid)  # @6
        if grid[0][0] == 1 or grid[n - 1][n - 1] == 1:  # @7
            return -1  # @8
        dr = [-1, -1, -1, 0, 0, 1, 1, 1]  # @10
        dc = [-1, 0, 1, -1, 1, -1, 0, 1]  # @11
        dist = [[0] * n for _ in range(n)]  # @12
        dist[0][0] = 1  # @13
        heap = []  # @14
        heapq.heappush(heap, [n, 1, 0, 0])  # @15
        while len(heap) > 0:  # @16
            state = heap[0]  # @17
            heapq.heappop(heap)  # @18
            length = state[1]  # @19
            r = state[2]  # @20
            c = state[3]  # @21
            if length != dist[r][c]:  # @22
                continue  # @23
            if r == n - 1 and c == n - 1:  # @25
                return length  # @26
            for d in range(8):  # @28
                x = r + dr[d]  # @29
                y = c + dc[d]  # @30
                blocked = x < 0 or y < 0 or x >= n or y >= n or grid[x][y] != 0  # @31
                if blocked:  # @32
                    continue  # @33
                nextLength = length + 1  # @35
                if dist[x][y] == 0 or nextLength < dist[x][y]:  # @36
                    dist[x][y] = nextLength  # @37
                    estimate = nextLength + max(n - 1 - x, n - 1 - y)  # @38
                    heapq.heappush(heap, [estimate, nextLength, x, y])  # @39
        return -1  # @43
# %%
def solve(data, s):
    grid = data.grid()
    data.check(1 <= len(grid) and len(grid) <= 8, "矩阵行数超出范围。")
    for rowCheck in grid:
        data.check(1 <= len(rowCheck) and len(rowCheck) <= 8, "矩阵列数超出范围。")
        for cell in rowCheck:
            data.check(0 <= cell and cell <= 1, "请检查矩阵中的值。")
    data.check(len(grid) == len(grid[0]), "请输入行列数相等的网格。")
    return s.shortestPathBinaryMatrix(grid)
