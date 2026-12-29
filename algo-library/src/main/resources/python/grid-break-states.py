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
        seen = [[0] * (k + 1) for _ in range(m * n)]  # @14
        seen[0][k] = 1  # @15
        moves = 0  # @16
        while len(queue) > 0:  # @17
            size = len(queue)  # @18
            for step in range(size):  # @19
                state = queue[0]  # @20
                queue.popleft()  # @21
                x = state[0]  # @22
                y = state[1]  # @23
                if x == m - 1 and y == n - 1:  # @24
                    return moves  # @25
                for d in range(4):  # @27
                    r = x + dirs[d]  # @28
                    c = y + dirs[d + 1]  # @29
                    outside = r < 0 or r >= m or c < 0 or c >= n  # @30
                    if outside:  # @31
                        continue  # @32
                    remain = state[2] - grid[r][c]  # @34
                    code = r * n + c  # @35
                    rejected = remain < 0 or seen[code][remain] != 0  # @36
                    if rejected:  # @37
                        continue  # @38
                    seen[code][remain] = 1  # @40
                    queue.append([r, c, remain])  # @41
            moves += 1  # @44
        return -1  # @46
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
