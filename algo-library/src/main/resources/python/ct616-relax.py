from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def shortestDistance(self, maze: list[list[int]], start: list[int], end: list[int]) -> int:  # @5
        m = len(maze)  # @6
        n = len(maze[0])  # @7
        size = m * n  # @8
        source = start[0] * n + start[1]  # @9
        goal = end[0] * n + end[1]  # @10
        delta = [-1, 0, 1, 0, -1]  # @11
        queued = [0] * (size)  # @12
        best = [0] * size  # @13
        best = [1000000] * size  # @14
        best[source] = 0  # @15
        q = deque()  # @16
        q.append(source)  # @17
        queued[source] = 1  # @18
        while q:  # @19
            id = q.popleft()  # @20
            queued[id] = 0  # @21
            r = id // n  # @22
            c = id % n  # @23
            for d in range(0, 4):  # @24
                u = r  # @25
                v = c  # @26
                for moved in range(max(m, n)):  # @27
                    a = u + delta[d]  # @28
                    b = v + delta[d + 1]  # @29
                    blocked = a < 0 or a >= m or b < 0 or b >= n or maze[a][b] == 1  # @30
                    if blocked:  # @31
                        break  # @32
                    u = a  # @34
                    v = b  # @35
                to = u * n + v  # @37
                cost = abs(u - r) + abs(v - c)  # @38
                if best[id] + cost < best[to]:  # @39
                    best[to] = best[id] + cost  # @40
                    if queued[to] == 0:  # @41
                        queued[to] = 1  # @42
                        q.append(to)  # @43
        if best[goal] == 1000000:  # @48
            return -1  # @49
        return best[goal]  # @51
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
