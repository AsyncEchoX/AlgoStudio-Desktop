from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def largestIsland(self, grid: list[list[int]]) -> int:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        delta = [-1, 0, 1, 0, -1]  # @8
        best = 0  # @9
        label = [[0] * (n) for _ in range(m)]  # @10
        area = [0] * (m * n + 1)  # @11
        island = 0  # @12
        for i in range(0, m):  # @13
            for j in range(0, n):  # @14
                if grid[i][j] == 1 and label[i][j] == 0:  # @15
                    island += 1  # @16
                    label[i][j] = island  # @17
                    size = 0  # @18
                    q = deque()  # @19
                    q.append(i * n + j)  # @20
                    while q:  # @21
                        id = q.popleft()  # @22
                        size += 1  # @23
                        r = id // n  # @24
                        c = id % n  # @25
                        for d in range(0, 4):  # @26
                            u = r + delta[d]  # @27
                            v = c + delta[d + 1]  # @28
                            if u >= 0 and u < m and v >= 0 and v < n:  # @29
                                if grid[u][v] == 1 and label[u][v] == 0:  # @30
                                    label[u][v] = island  # @31
                                    q.append(u * n + v)  # @32
                    area[island] = size  # @37
                    best = max(best, size)  # @38
        for r in range(0, m):  # @42
            for c in range(0, n):  # @43
                if grid[r][c] == 0:  # @44
                    seen = set()  # @45
                    size = 1  # @46
                    for d in range(0, 4):  # @47
                        u = r + delta[d]  # @48
                        v = c + delta[d + 1]  # @49
                        if u >= 0 and u < m and v >= 0 and v < n:  # @50
                            id = label[u][v]  # @51
                            if id > 0 and id not in seen:  # @52
                                seen.add(id)  # @53
                                size += area[id]  # @54
                    best = max(best, size)  # @58
        return best  # @62
# %%
def solve(data, s):
    a = data.grid()
    data.check(1 <= len(a) <= 4 and len(a[0]) <= 4 and len(a) == len(a[0]), "网格尺寸无效。")
    for row in a:
        for x in row:
            data.range(x, 0, 1)
    return s.largestIsland(a)
