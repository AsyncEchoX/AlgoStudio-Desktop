from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def minimalSteps(self, maze: list[list[str]]) -> int:  # @5
        m = len(maze)  # @6
        n = len(maze[0])  # @7
        cells = m * n  # @8
        delta = [-1, 0, 1, 0, -1]  # @9
        points = [0] * (3)  # @10
        bit = [0] * (cells)  # @11
        k = 0  # @12
        target = -1  # @13
        for r in range(0, m):  # @14
            for c in range(0, n):  # @15
                id = r * n + c  # @16
                if maze[r][c] == 'S':  # @17
                    points[0] = id  # @18
                if maze[r][c] == 'T':  # @20
                    target = id  # @21
                if maze[r][c] == 'M':  # @23
                    k += 1  # @24
                    points[k] = id  # @25
                    bit[id] = 1 << (k - 1)  # @26
        states = 1 << k  # @30
        q = deque()  # @31
        dist = [0] * (states * 2 * cells)  # @32
        dist[points[0]] = 1  # @33
        q.append(points[0])  # @34
        while q:  # @35
            id = q.popleft()  # @36
            pos = id % cells  # @37
            mask = id // cells // 2  # @38
            carry = id // cells % 2  # @39
            if pos == target and mask == states - 1:  # @40
                return dist[id] - 1  # @41
            for d in range(0, 4):  # @43
                r = pos // n + delta[d]  # @44
                c = pos % n + delta[d + 1]  # @45
                if r >= 0 and r < m and c >= 0 and c < n and maze[r][c] != '#':  # @46
                    to = r * n + c  # @47
                    held = 1 if maze[r][c] == 'O' else carry  # @48
                    can = held == 1 and bit[to] != 0 and (mask & bit[to]) == 0  # @49
                    options = 2 if can else 1  # @50
                    for use in range(0, options):  # @51
                        next = mask | bit[to] if use == 1 else mask  # @52
                        child = (2 * next + held - use) * cells + to  # @53
                        if dist[child] == 0:  # @54
                            dist[child] = dist[id] + 1  # @55
                            q.append(child)  # @56
        return -1  # @62
# %%
def solve(data, s):
    a=data.chars()
    data.check(len(a) >= 1 and len(a) <= 4 and len(a[0]) <= 4,"地图尺寸无效。")
    counts=[0]*128
    for row in a:
        for c in row:
            data.check(c in "SOMT.#", "地图字符无效。")
            counts[ord(c)] += 1
    data.check(counts[83] == 1,"特殊位置必须各有一个。")
    data.check(counts[84] == 1,"特殊位置必须各有一个。")
    data.check(counts[77] <= 2,"机关数量过多。")
    return s.minimalSteps(a)
