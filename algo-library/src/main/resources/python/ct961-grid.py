class Solution:  # @4 封装本题解法。
    def findPaths(self, m: int, n: int, maxMove: int, startRow: int, startColumn: int) -> int:  # @5
        mod = 1000000007  # @6
        prev = [[0] * (n) for _ in range(m)]  # @7
        dr = [-1, 1, 0, 0]  # @8
        dc = [0, 0, -1, 1]  # @9
        for d in range(1, maxMove + 1):  # @10
            next = [[0] * (n) for _ in range(m)]  # @11
            for i in range(0, m):  # @12
                for j in range(0, n):  # @13
                    ways = 0  # @14
                    for dir in range(0, 4):  # @15
                        r = i + dr[dir]  # @16
                        c = j + dc[dir]  # @17
                        if r < 0 or r >= m or c < 0 or c >= n:  # @18
                            ways = (ways + 1) % mod  # @19
                        else:  # @20
                            ways = (ways + prev[r][c]) % mod  # @21
                    next[i][j] = ways  # @24
            prev = next  # @27
        return prev[startRow][startColumn]  # @29
# %%
def solve(data, s):
    a = data.range(data.num(),1,50)
    b = data.range(data.num(),1,50)
    c = data.range(data.num(),0,50)
    d = data.range(data.num(),0,49)
    e = data.range(data.num(),0,49)
    data.range(d,0,a-1)
    data.range(e,0,b-1)
    return s.findPaths(a, b, c, d, e)
