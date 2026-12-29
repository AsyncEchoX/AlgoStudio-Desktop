class Solution:  # @4 封装解法，每次处理一组独立输入。
    def minCost(self, grid: list[list[int]]) -> int:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        size = m * n  # @8
        dr = [0, 0, 1, -1]  # @9
        dc = [1, -1, 0, 0]  # @10
        dist = [0] * (size)  # @11
        for i in range(1, size):  # @12
            dist[i] = size  # @13
        for round in range(1, size):  # @15
            changed = False  # @16
            for pos in range(0, size):  # @17
                r = pos // n  # @18
                c = pos % n  # @19
                for d in range(0, 4):  # @20
                    u = r + dr[d]  # @21
                    v = c + dc[d]  # @22
                    if u >= 0 and u < m and v >= 0 and v < n:  # @23
                        to = u * n + v  # @24
                        w = 0 if grid[r][c] == d + 1 else 1  # @25
                        if dist[pos] + w < dist[to]:  # @26
                            dist[to] = dist[pos] + w  # @27
                            changed = True  # @28
            if not changed:  # @33
                break  # @34
        return dist[size - 1]  # @37
# %%
def solve(data, s):
    a = data.grid()
    data.check(1 <= len(a) <= 5 and len(a[0]) <= 5, "网格尺寸无效。")
    for row in a:
        for x in row:
            data.range(x, 1, 4)
    return s.minCost(a)
