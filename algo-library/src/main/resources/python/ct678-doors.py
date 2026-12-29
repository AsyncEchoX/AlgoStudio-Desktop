from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def minimalSteps(self, maze: list[list[str]]) -> int:  # @5
        m = len(maze)  # @6
        n = len(maze[0])  # @7
        cells = m * n  # @8
        delta = [-1, 0, 1, 0, -1]  # @9
        points = [0] * (3)  # @10
        k = 0  # @11
        target = -1  # @12
        for r in range(0, m):  # @13
            for c in range(0, n):  # @14
                id = r * n + c  # @15
                if maze[r][c] == 'S':  # @16
                    points[0] = id  # @17
                if maze[r][c] == 'T':  # @19
                    target = id  # @20
                if maze[r][c] == 'M':  # @22
                    k += 1  # @23
                    points[k] = id  # @24
        states = 1 << k  # @28
        q = deque()  # @29
        dist = [[0] * (cells) for _ in range(k + 1)]  # @30
        for i in range(0, k + 1):  # @31
            dist[i] = [10000] * cells  # @32
            dist[i][points[i]] = 0  # @33
            q.append(points[i])  # @34
            while q:  # @35
                pos = q.popleft()  # @36
                for d in range(0, 4):  # @37
                    r = pos // n + delta[d]  # @38
                    c = pos % n + delta[d + 1]  # @39
                    if r >= 0 and r < m and c >= 0 and c < n and maze[r][c] != '#':  # @40
                        to = r * n + c  # @41
                        if dist[i][to] == 10000:  # @42
                            dist[i][to] = dist[i][pos] + 1  # @43
                            q.append(to)  # @44
        dp = [[0] * (k + 1) for _ in range(states)]  # @50
        for i in range(0, states):  # @51
            dp[i] = [10000] * (k+1)  # @52
        dp[0][0] = 0  # @54
        best = 10000  # @55
        for mask in range(0, states):  # @56
            for i in range(0, k + 1):  # @57
                if dp[mask][i] < 10000:  # @58
                    if mask == states - 1:  # @59
                        best = min(best, dp[mask][i] + dist[i][target])  # @60
                    for j in range(1, k + 1):  # @62
                        next = mask | (1 << (j - 1))  # @63
                        if next != mask:  # @64
                            for z in range(0, cells):  # @65
                                if maze[z // n][z % n] == 'O':  # @66
                                    total = dp[mask][i] + dist[i][z] + dist[j][z]  # @67
                                    dp[next][j] = min(dp[next][j], total)  # @68
        if best < 10000:  # @76
            return best  # @77
        return -1  # @79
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
