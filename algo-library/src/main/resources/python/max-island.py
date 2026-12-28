class Solution:  # @4 把解法和辅助方法放在同一类中。
    def maxAreaOfIsland(self, a: list[list[int]]) -> int:  # @5
        m = len(a)  # @6
        n = 0 if m == 0 else len(a[0])  # @- 没有任何行时列数为 0，先检查行数再读取第一行。
        dr = [-1, 0, 1, 0]  # @7
        dc = [0, 1, 0, -1]  # @8
        best = 0  # @9
        for i in range(m):  # @10
            for j in range(n):  # @11
                if a[i][j] == 1:  # @12
                    r, c, area = i, j, 1  # @13
                    a[r][c] = -1  # @14
                    while True:  # @15
                        d = 0  # @16
                        while d < 4:  # @17
                            x, y = r + dr[d], c + dc[d]  # @18
                            if x >= 0 and x < m and y >= 0 and y < n and a[x][y] == 1:  # @19
                                break  # @- 结束当前循环，转到循环之后。
                            d += 1  # @20
                        if d < 4:  # @22
                            r += dr[d]  # @23
                            c += dc[d]  # @24
                            a[r][c] = -2 - d  # @25
                            area += 1  # @26
                        else:  # @27
                            mark = a[r][c]  # @28
                            a[r][c] = 0  # @29
                            if mark == -1:  # @30
                                break  # @- 结束当前循环，转到循环之后。
                            startAt = -2 - mark  # @31
                            r -= dr[startAt]  # @32
                            c -= dc[startAt]  # @33
                    best = max(best, area)  # @36
        return best  # @40
# %%
def solve(data, s):
    a = data.grid()
    data.check(len(a) <= 16, '最多 16 行')
    for row in a:
        data.check(len(row) <= 16, '最多 16 列')
        for x in row:
            data.check(x == 0 or x == 1, '地图只允许填写 0 或 1')
    return s.maxAreaOfIsland(a)
