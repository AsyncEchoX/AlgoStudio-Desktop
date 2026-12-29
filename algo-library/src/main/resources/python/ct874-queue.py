from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def colorBorder(self, grid: list[list[int]], row: int, col: int, color: int) -> list[list[int]]:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        size = m * n  # @8
        start = row * n + col  # @9
        delta = [-1, 0, 1, 0, -1]  # @10
        seen = [0] * (size)  # @11
        border = [0] * (size)  # @12
        seen[start] = 1  # @13
        q = deque()  # @14
        q.append(start)  # @15
        while q:  # @16
            id = q.popleft()  # @17
            r = id // n  # @18
            c = id % n  # @19
            count = 0  # @20
            for d in range(0, 4):  # @21
                u = r + delta[d]  # @22
                v = c + delta[d + 1]  # @23
                if u >= 0 and u < m and v >= 0 and v < n:  # @24
                    if grid[u][v] == grid[r][c]:  # @25
                        count += 1  # @26
                        next = u * n + v  # @27
                        if seen[next] == 0:  # @28
                            seen[next] = 1  # @29
                            q.append(next)  # @30
            if count < 4:  # @35
                border[id] = 1  # @36
        for id in range(0, size):  # @39
            if border[id] == 1:  # @40
                r = id // n  # @41
                c = id % n  # @42
                grid[r][c] = color  # @43
        return grid  # @46
# %%
def solve(data, s):
    a=data.grid()
    data.check(len(a)>=1 and len(a)<=6,"数据尺寸无效。")
    for row in a:
        for x in row: data.range(x,1,1000)
    r=data.range(data.num(),0,5)
    c=data.range(data.num(),0,5)
    color=data.range(data.num(),1,1000)
    data.check(len(a[0]) <= 6 and r < len(a) and c < len(a[0]),"矩阵尺寸或起点不合法。")
    return s.colorBorder(a,r,c,color)
