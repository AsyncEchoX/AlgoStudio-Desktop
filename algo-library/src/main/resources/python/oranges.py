from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def orangesRotting(self, grid: list[list[int]]) -> int:  # @5
        rows = len(grid)  # @6
        cols = 0 if rows == 0 else len(grid[0])  # @7
        fresh, minutes = 0, 0  # @8
        q = deque()  # @9
        for r in range(rows):  # @10
            for c in range(cols):  # @11
                if grid[r][c] == 1:  # @12
                    fresh += 1  # @13
                if grid[r][c] == 2:  # @15
                    q.append(r * cols + c)  # @16
        d = [-1, 0, 1, 0, -1]  # @20
        while fresh > 0 and q:  # @21
            size = len(q)  # @22
            for i in range(size):  # @23
                p = q.popleft()  # @24
                r, c = p // cols, p % cols  # @25
                for j in range(4):  # @26
                    x, y = r + d[j], c + d[j + 1]  # @27
                    if x < 0 or x >= rows or y < 0 or y >= cols or grid[x][y] != 1:  # @28
                        continue  # @- 跳过本轮剩余代码，进入下一轮。
                    grid[x][y] = 2  # @29
                    fresh -= 1  # @30
                    q.append(x * cols + y)  # @31
            minutes += 1  # @34
        return minutes if fresh == 0 else -1  # @36
# %%
def solve(data, s):
    g = data.grid()
    data.check(len(g) <= 8 and (len(g) == 0 or len(g[0]) <= 8), '最多 8 × 8 格')
    for row in g:
        for x in row:
            data.range(x, 0, 2)
    return s.orangesRotting(g)
