from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def shortestBridge(self, grid: list[list[int]]) -> int:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        dist = [[0] * (n) for _ in range(m)]  # @8
        q = deque()  # @9
        for r in range(0, m):  # @10
            for c in range(0, n):  # @11
                dist[r][c] = -1  # @12
                if grid[r][c] == 1 and not q:  # @13
                    dist[r][c] = 0  # @14
                    q.append(r * n + c)  # @15
        delta = [-1, 0, 1, 0, -1]  # @19
        while q:  # @20
            id = q.popleft()  # @21
            r = id // n  # @22
            c = id % n  # @23
            for d in range(0, 4):  # @24
                u = r + delta[d]  # @25
                v = c + delta[d + 1]  # @26
                if u >= 0 and u < m and v >= 0 and v < n:  # @27
                    if grid[u][v] == 1 and dist[u][v] == -1:  # @28
                        dist[u][v] = 0  # @29
                        q.append(u * n + v)  # @30
        best = m + n  # @35
        for i in range(0, m):  # @36
            for j in range(0, n):  # @37
                if dist[i][j] == 0:  # @38
                    for u in range(0, m):  # @39
                        for v in range(0, n):  # @40
                            if grid[u][v] == 1 and dist[u][v] == -1:  # @41
                                water = abs(i - u) + abs(j - v) - 1  # @42
                                best = min(best, water)  # @43
        return best  # @50
# %%
def solve(data, s):
    a = data.grid()
    data.check(1 <= len(a) <= 5 and len(a[0]) <= 5 and len(a) == len(a[0]), "网格尺寸无效。")
    for row in a:
        for x in row:
            data.range(x, 0, 1)
    land = {(r, c) for r, row in enumerate(a) for c, x in enumerate(row) if x}
    parts = 0
    while land:
        parts += 1
        todo = [land.pop()]
        while todo:
            r, c = todo.pop()
            for cell in ((r-1, c), (r+1, c), (r, c-1), (r, c+1)):
                if cell in land:
                    land.remove(cell)
                    todo.append(cell)
    data.check(parts == 2, "网格中必须恰有两座岛。")
    return s.shortestBridge(a)
