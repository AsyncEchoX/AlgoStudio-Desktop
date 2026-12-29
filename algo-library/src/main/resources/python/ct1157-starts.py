class Solution:  # @4 封装解法，每次处理一组独立输入。
    def longestLine(self, a: list[list[int]]) -> int:  # @5
        m = len(a)  # @6
        n = len(a[0])  # @7
        dr = [0,1,1,1]  # @8
        dc = [1,0,1,-1]  # @9
        best = 0  # @10
        for d in range(0, 4):  # @11
            for r in range(0, m):  # @12
                for c in range(0, n):  # @13
                    if a[r][c] == 1:  # @14
                        u = r - dr[d]  # @15
                        v = c - dc[d]  # @16
                        if u < 0 or u >= m or v < 0 or v >= n or a[u][v] == 0:  # @17
                            x = r  # @18
                            y = c  # @19
                            length = 0  # @20
                            while x >= 0 and x < m and y >= 0 and y < n and a[x][y] == 1:  # @21
                                length += 1  # @22
                                x += dr[d]  # @23
                                y += dc[d]  # @24
                            best = max(best, length)  # @26
        return best  # @32
# %%
def solve(data, s):
    a = data.grid()
    data.check(1 <= len(a) <= 8 and len(a[0]) <= 8, "网格尺寸无效。")
    for row in a:
        for x in row:
            data.range(x, 0, 1)
    return s.longestLine(a)
