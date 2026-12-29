from collections import deque  # @- 引入支持首尾常数时间操作的队列。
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
        done = [0] * (size)  # @15
        q = deque()  # @16
        q.append(0)  # @17
        while q:  # @18
            pos = q.popleft()  # @19
            if done[pos] == 0:  # @20
                done[pos] = 1  # @21
                if pos == size - 1:  # @22
                    break  # @23
                r = pos // n  # @25
                c = pos % n  # @26
                for d in range(0, 4):  # @27
                    u = r + dr[d]  # @28
                    v = c + dc[d]  # @29
                    if u >= 0 and u < m and v >= 0 and v < n:  # @30
                        to = u * n + v  # @31
                        w = 0 if grid[r][c] == d + 1 else 1  # @32
                        if dist[pos] + w < dist[to]:  # @33
                            dist[to] = dist[pos] + w  # @34
                            if w == 0:  # @35
                                q.appendleft(to)  # @36
                            else:  # @38
                                q.append(to)  # @39
        return dist[size - 1]  # @46
# %%
def solve(data, s):
    a = data.grid()
    data.check(1 <= len(a) <= 5 and len(a[0]) <= 5, "网格尺寸无效。")
    for row in a:
        for x in row:
            data.range(x, 1, 4)
    return s.minCost(a)
