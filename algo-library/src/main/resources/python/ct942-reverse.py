from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def hitBricks(self, grid: list[list[int]], hits: list[list[int]]) -> list[int]:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        delta = [-1, 0, 1, 0, -1]  # @8
        h = len(hits)  # @9
        ans = [0] * (h)  # @10
        for p in hits:  # @11
            grid[p[0]][p[1]] -= 1  # @12
        stable = [[0] * (n) for _ in range(m)]  # @14
        q = deque()  # @15
        for turn in range(0, h + 1):  # @16
            i = h - turn  # @17
            if i == h:  # @18
                for j in range(0, n):  # @19
                    if grid[0][j] == 1:  # @20
                        stable[0][j] = 1  # @21
                        q.append(j)  # @22
            else:  # @26
                x = hits[i][0]  # @27
                y = hits[i][1]  # @28
                grid[x][y] += 1  # @29
                if grid[x][y] == 1:  # @30
                    fixed = x == 0  # @31
                    for d in range(0, 4):  # @32
                        a = x + delta[d]  # @33
                        b = y + delta[d + 1]  # @34
                        if a >= 0 and a < m and b >= 0 and b < n and stable[a][b] == 1:  # @35
                            fixed = True  # @36
                    if fixed:  # @39
                        stable[x][y] = 1  # @40
                        q.append(x * n + y)  # @41
            gain = 0  # @45
            while q:  # @46
                id = q.popleft()  # @47
                gain += 1  # @48
                r = id // n  # @49
                c = id % n  # @50
                for d in range(0, 4):  # @51
                    u = r + delta[d]  # @52
                    v = c + delta[d + 1]  # @53
                    if u >= 0 and u < m and v >= 0 and v < n and grid[u][v] == 1 and stable[u][v] == 0:  # @54
                        stable[u][v] = 1  # @55
                        q.append(u * n + v)  # @56
            if i < h:  # @60
                ans[i] = max(0, gain - 1)  # @61
        return ans  # @64
# %%
def solve(data, s):
    a=data.grid()
    data.check(len(a)>=1 and len(a)<=5,"数据尺寸无效。")
    for row in a:
        for x in row: data.range(x,0,1)
    h=data.grid()
    data.check(len(h)>=0 and len(h)<=12 and (len(h)==0 or len(h[0])==2),"数据尺寸无效。")
    for row in h:
        for x in row: data.range(x,0,4)
    data.check(len(a[0]) <= 5,"砖墙列数过大。")
    for x,y in h:data.check(x<len(a) and y<len(a[0]),"敲击位置越界。")
    return s.hitBricks(a,h)
