from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def numDistinctIslands(self, grid: list[list[int]]) -> int:  # @5
        shapes = set()  # @6
        dirs = [1, 0, -1, 0, 1]  # @7
        m = len(grid)  # @8
        n = len(grid[0])  # @9
        for r in range(m):  # @10
            for c in range(n):  # @11
                if grid[r][c] == 0:  # @12
                    continue  # @13
                queue = deque()  # @15
                queue.append(r * n + c)  # @16
                grid[r][c] = 0  # @17
                code = []  # @18
                while len(queue) > 0:  # @19
                    pos = queue[0]  # @20
                    queue.popleft()  # @21
                    x = pos // n  # @22
                    y = pos % n  # @23
                    code.extend(str(x - r) + "," + str(y - c) + ";")  # @24
                    for d in range(4):  # @25
                        nr = x + dirs[d]  # @26
                        nc = y + dirs[d + 1]  # @27
                        if (0 <= nr and nr < m) and (0 <= nc and nc < n) and grid[nr][nc] == 1:  # @28
                            grid[nr][nc] = 0  # @29
                            queue.append(nr * n + nc)  # @30
                shapes.add(''.join(code))  # @34
        return len(shapes)  # @37
# %%
def solve(data, s):
    grid = data.grid()
    data.check(1 <= len(grid) and len(grid) <= 7, "矩阵行数超出范围。")
    for rowCheck in grid:
        data.check(1 <= len(rowCheck) and len(rowCheck) <= 7, "矩阵列数超出范围。")
        for cell in rowCheck:
            data.check(0 <= cell and cell <= 1, "请检查矩阵中的值。")
    return s.numDistinctIslands(grid)
