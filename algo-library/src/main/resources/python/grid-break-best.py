from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def shortestPath(self, grid: list[list[int]], k: int) -> int:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        if k >= m + n - 3:  # @8
            return m + n - 2  # @9
        dirs = [1, 0, -1, 0, 1]  # @11
        queue = deque()  # @12
        queue.append([0, 0, k])  # @13
        best = [[0] * n for _ in range(m)]  # @14
        for row in range(m):  # @15
            best[row][:] = [-1] * len(best[row])  # @16
        best[0][0] = k  # @18
        moves = 0  # @19
        while len(queue) > 0:  # @20
            size = len(queue)  # @21
            for step in range(size):  # @22
                state = queue[0]  # @23
                queue.popleft()  # @24
                x = state[0]  # @25
                y = state[1]  # @26
                if x == m - 1 and y == n - 1:  # @27
                    return moves  # @28
                for d in range(4):  # @30
                    r = x + dirs[d]  # @31
                    c = y + dirs[d + 1]  # @32
                    outside = r < 0 or r >= m or c < 0 or c >= n  # @33
                    if outside:  # @34
                        continue  # @35
                    remain = state[2] - grid[r][c]  # @37
                    if remain <= best[r][c]:  # @38
                        continue  # @39
                    best[r][c] = remain  # @41
                    queue.append([r, c, remain])  # @42
            moves += 1  # @45
        return -1  # @47
# %%
def solve(data, s):
    grid = data.grid()
    k = data.num()
    data.check(1 <= len(grid) and len(grid) <= 6, "矩阵行数超出范围。")
    for rowCheck in grid:
        data.check(1 <= len(rowCheck) and len(rowCheck) <= 6, "矩阵列数超出范围。")
        for cell in rowCheck:
            data.check(0 <= cell and cell <= 1, "请检查矩阵中的值。")
    data.check(0 <= k and k <= 36, "k 取值为 0 至 36。")
    data.check(grid[0][0] == 0 and grid[len(grid) - 1][len(grid[0]) - 1] == 0, "起点和终点都应是空地。")
    return s.shortestPath(grid, k)
