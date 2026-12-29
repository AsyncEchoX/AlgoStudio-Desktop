from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def minPushBox(self, maze: list[list[str]]) -> int:  # @5
        m = len(maze)  # @6
        n = len(maze[0])  # @7
        cells = m * n  # @8
        delta = [-1, 0, 1, 0, -1]  # @9
        start = -1  # @10
        initial = -1  # @11
        target = -1  # @12
        for i in range(0, m):  # @13
            for j in range(0, n):  # @14
                if maze[i][j] == 'S':  # @15
                    start = i * n + j  # @16
                if maze[i][j] == 'B':  # @18
                    initial = i * n + j  # @19
                if maze[i][j] == 'T':  # @21
                    target = i * n + j  # @22
        q = deque()  # @26
        dist = [0] * (cells * cells)  # @27
        source = initial * cells + start  # @28
        dist[source] = 1  # @29
        q.append(source)  # @30
        while q:  # @31
            id = q.popleft()  # @32
            box = id // cells  # @33
            player = id % cells  # @34
            steps = dist[id] - 1  # @35
            if box == target:  # @36
                return steps  # @37
            reach = [0] * (cells)  # @39
            walk = deque()  # @40
            reach[player] = 1  # @41
            walk.append(player)  # @42
            while walk:  # @43
                pos = walk.popleft()  # @44
                for d in range(0, 4):  # @45
                    r = pos // n + delta[d]  # @46
                    c = pos % n + delta[d + 1]  # @47
                    if r >= 0 and r < m and c >= 0 and c < n and maze[r][c] != '#':  # @48
                        to = r * n + c  # @49
                        if to != box and reach[to] == 0:  # @50
                            reach[to] = 1  # @51
                            walk.append(to)  # @52
            for d in range(0, 4):  # @57
                r = box // n - delta[d]  # @58
                c = box % n - delta[d + 1]  # @59
                if r >= 0 and r < m and c >= 0 and c < n and reach[r * n + c] == 1:  # @60
                    u = box // n + delta[d]  # @61
                    v = box % n + delta[d + 1]  # @62
                    if u >= 0 and u < m and v >= 0 and v < n and maze[u][v] != '#':  # @63
                        child = (u * n + v) * cells + box  # @64
                        if dist[child] == 0:  # @65
                            dist[child] = dist[id] + 1  # @66
                            q.append(child)  # @67
        return -1  # @73
# %%
def solve(data, s):
    a=data.chars()
    data.check(len(a) >= 1 and len(a) <= 4 and len(a[0]) <= 4,"地图尺寸无效。")
    counts=[0]*128
    for row in a:
        for c in row:
            data.check(c in "SBT.#", "地图字符无效。")
            counts[ord(c)] += 1
    data.check(counts[83] == 1,"特殊位置必须各有一个。")
    data.check(counts[66] == 1,"特殊位置必须各有一个。")
    data.check(counts[84] == 1,"特殊位置必须各有一个。")
    return s.minPushBox(a)
