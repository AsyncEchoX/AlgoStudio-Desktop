class Solution:  # @4 封装解法，每次处理一组独立输入。
    def maxKilledEnemies(self, board: list[list[str]]) -> int:  # @5
        m = len(board)  # @6
        n = len(board[0])  # @7
        best = 0  # @8
        delta = [-1, 0, 1, 0, -1]  # @9
        for r in range(0, m):  # @10
            for c in range(0, n):  # @11
                if board[r][c] == '0':  # @12
                    hits = 0  # @13
                    for d in range(0, 4):  # @14
                        u = r + delta[d]  # @15
                        v = c + delta[d + 1]  # @16
                        while u >= 0 and u < m and v >= 0 and v < n and board[u][v] != 'W':  # @17
                            if board[u][v] == 'E':  # @18
                                hits += 1  # @19
                            u += delta[d]  # @21
                            v += delta[d + 1]  # @22
                    best = max(best, hits)  # @25
        return best  # @29
# %%
def solve(data, s):
    a=data.chars()
    data.check(len(a) >= 1 and len(a) <= 8 and len(a[0]) <= 8,"地图尺寸无效。")
    counts=[0]*128
    for row in a:
        for c in row:
            data.check(c in "WE0", "地图字符无效。")
            counts[ord(c)] += 1
    return s.maxKilledEnemies(a)
