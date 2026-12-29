class Solution:  # @4 封装解法，每次处理一组独立输入。
    def colorBorder(self, grid: list[list[int]], row: int, col: int, color: int) -> list[list[int]]:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        size = m * n  # @8
        start = row * n + col  # @9
        delta = [-1, 0, 1, 0, -1]  # @10
        parent = [0] * (size)  # @11
        for i in range(0, size):  # @12
            parent[i] = i  # @13
        for id in range(0, size):  # @15
            r = id // n  # @16
            c = id % n  # @17
            for d in range(0, 4):  # @18
                u = r + delta[d]  # @19
                v = c + delta[d + 1]  # @20
                if u >= 0 and u < m and v >= 0 and v < n:  # @21
                    if u * n + v > id and grid[u][v] == grid[r][c]:  # @22
                        a = id  # @23
                        while parent[a] != a:  # @24
                            a = parent[a]  # @25
                        b = u * n + v  # @27
                        while parent[b] != b:  # @28
                            b = parent[b]  # @29
                        parent[a] = b  # @31
        root = start  # @36
        while parent[root] != root:  # @37
            root = parent[root]  # @38
        inside = [0] * (size)  # @40
        for i in range(0, size):  # @41
            a = i  # @42
            while parent[a] != a:  # @43
                a = parent[a]  # @44
            if a == root:  # @46
                inside[i] = 1  # @47
        for id in range(0, size):  # @50
            if inside[id] == 1:  # @51
                r = id // n  # @52
                c = id % n  # @53
                count = 0  # @54
                for d in range(0, 4):  # @55
                    u = r + delta[d]  # @56
                    v = c + delta[d + 1]  # @57
                    if u >= 0 and u < m and v >= 0 and v < n:  # @58
                        count += inside[u * n + v]  # @59
                if count < 4:  # @62
                    grid[r][c] = color  # @63
        return grid  # @67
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
