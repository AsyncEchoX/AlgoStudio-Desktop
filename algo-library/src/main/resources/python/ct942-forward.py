from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def hitBricks(self, grid: list[list[int]], hits: list[list[int]]) -> list[int]:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        delta = [-1, 0, 1, 0, -1]  # @8
        h = len(hits)  # @9
        ans = [0] * (h)  # @10
        before = 0  # @11
        for i in range(-1, h):  # @12
            removed = 0  # @13
            if i >= 0:  # @14
                x = hits[i][0]  # @15
                y = hits[i][1]  # @16
                removed = grid[x][y]  # @17
                grid[x][y] = 0  # @18
            stable = [[0] * (n) for _ in range(m)]  # @20
            q = deque()  # @21
            for j in range(0, n):  # @22
                if grid[0][j] == 1:  # @23
                    stable[0][j] = 1  # @24
                    q.append(j)  # @25
            after = 0  # @28
            while q:  # @29
                id = q.popleft()  # @30
                after += 1  # @31
                r = id // n  # @32
                c = id % n  # @33
                for d in range(0, 4):  # @34
                    u = r + delta[d]  # @35
                    v = c + delta[d + 1]  # @36
                    if u >= 0 and u < m and v >= 0 and v < n and grid[u][v] == 1 and stable[u][v] == 0:  # @37
                        stable[u][v] = 1  # @38
                        q.append(u * n + v)  # @39
            if i >= 0:  # @43
                ans[i] = before - removed - after  # @44
            before = after  # @46
            grid = stable  # @47
        return ans  # @49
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
