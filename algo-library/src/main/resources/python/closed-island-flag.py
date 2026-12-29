from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def closedIsland(self, grid: list[list[int]]) -> int:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        dirs = [1, 0, -1, 0, 1]  # @8
        count = 0  # @9
        for r in range(m):  # @10
            for c in range(n):  # @11
                if grid[r][c] != 0:  # @12
                    continue  # @13
                closed = True  # @15
                queue = deque()  # @16
                queue.append(r * n + c)  # @17
                grid[r][c] = 1  # @18
                while len(queue) > 0:  # @19
                    pos = queue[0]  # @20
                    queue.popleft()  # @21
                    x = pos // n  # @22
                    y = pos % n  # @23
                    if x == 0 or y == 0 or x == m - 1 or y == n - 1:  # @24
                        closed = False  # @25
                    for d in range(4):  # @27
                        nr = x + dirs[d]  # @28
                        nc = y + dirs[d + 1]  # @29
                        if (0 <= nr and nr < m) and (0 <= nc and nc < n) and grid[nr][nc] == 0:  # @30
                            grid[nr][nc] = 1  # @31
                            queue.append(nr * n + nc)  # @32
                if closed:  # @36
                    count += 1  # @37
        return count  # @41
# %%
def solve(data, s):
    grid = data.grid()
    data.check(1 <= len(grid) and len(grid) <= 7, "矩阵行数超出范围。")
    for rowCheck in grid:
        data.check(1 <= len(rowCheck) and len(rowCheck) <= 7, "矩阵列数超出范围。")
        for cell in rowCheck:
            data.check(0 <= cell and cell <= 1, "请检查矩阵中的值。")
    return s.closedIsland(grid)
