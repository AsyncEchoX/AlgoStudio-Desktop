class Solution:  # @4 封装解法，每次处理一组独立输入。
    def shortestDistance(self, maze: list[list[int]], start: list[int], end: list[int]) -> int:  # @5
        m = len(maze)  # @6
        n = len(maze[0])  # @7
        size = m * n  # @8
        source = start[0] * n + start[1]  # @9
        goal = end[0] * n + end[1]  # @10
        delta = [-1, 0, 1, 0, -1]  # @11
        done = [0] * (size)  # @12
        best = [0] * size  # @13
        best = [1000000] * size  # @14
        best[source] = 0  # @15
        for settled in range(size):  # @16
            id = -1  # @17
            for i in range(0, size):  # @18
                if done[i] == 0 and best[i] < 1000000 and (id < 0 or best[i] < best[id]):  # @19
                    id = i  # @20
            if id < 0:  # @23
                break  # @24
            done[id] = 1  # @26
            if id == goal:  # @27
                return best[id]  # @28
            r = id // n  # @30
            c = id % n  # @31
            for d in range(0, 4):  # @32
                u = r  # @33
                v = c  # @34
                for moved in range(max(m, n)):  # @35
                    a = u + delta[d]  # @36
                    b = v + delta[d + 1]  # @37
                    blocked = a < 0 or a >= m or b < 0 or b >= n or maze[a][b] == 1  # @38
                    if blocked:  # @39
                        break  # @40
                    u = a  # @42
                    v = b  # @43
                to = u * n + v  # @45
                cost = abs(u - r) + abs(v - c)  # @46
                if best[id] + cost < best[to]:  # @47
                    best[to] = best[id] + cost  # @48
        return -1  # @52
# %%
def solve(data, s):
    a = data.grid()
    data.check(1 <= len(a) <= 5 and len(a[0]) <= 5, "网格尺寸无效。")
    for row in a:
        for x in row:
            data.range(x, 0, 1)
    b, e = data.ints(), data.ints()
    for t in (b,e):
        data.check(len(t)==2 and 0<=t[0]<len(a) and 0<=t[1]<len(a[0]) and a[t[0]][t[1]]==0, "端点必须是空地。")
    return s.shortestDistance(a, b, e)
