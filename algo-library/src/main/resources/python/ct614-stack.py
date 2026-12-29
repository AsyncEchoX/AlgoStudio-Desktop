from collections import deque  # @- 引入双端队列，本题从同一端压入和弹出，作为栈使用。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def hasPath(self, maze: list[list[int]], start: list[int], end: list[int]) -> bool:  # @5
        m = len(maze)  # @6
        n = len(maze[0])  # @7
        size = m * n  # @8
        source = start[0] * n + start[1]  # @9
        goal = end[0] * n + end[1]  # @10
        delta = [-1, 0, 1, 0, -1]  # @11
        seen = [0] * (size)  # @12
        q = deque()  # @13
        q.append(source)  # @14
        seen[source] = 1  # @15
        while q:  # @16
            id = q.pop()  # @17
            if id == goal:  # @18
                return True  # @19
            r = id // n  # @21
            c = id % n  # @22
            for d in range(0, 4):  # @23
                u = r  # @24
                v = c  # @25
                for moved in range(max(m, n)):  # @26
                    a = u + delta[d]  # @27
                    b = v + delta[d + 1]  # @28
                    blocked = a < 0 or a >= m or b < 0 or b >= n or maze[a][b] == 1  # @29
                    if blocked:  # @30
                        break  # @31
                    u = a  # @33
                    v = b  # @34
                to = u * n + v  # @36
                if seen[to] == 0:  # @37
                    seen[to] = 1  # @38
                    q.append(to)  # @39
        return False  # @43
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
    return s.hasPath(a, b, e)
