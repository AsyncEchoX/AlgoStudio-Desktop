class Solution:  # @4 封装解法，每次处理一组独立输入。
    def maxKilledEnemies(self, board: list[list[str]]) -> int:  # @5
        m = len(board)  # @6
        n = len(board[0])  # @7
        best = 0  # @8
        col = [0] * (n)  # @9
        for r in range(0, m):  # @10
            row = 0  # @11
            for c in range(0, n):  # @12
                if c == 0 or board[r][c - 1] == 'W':  # @13
                    row = 0  # @14
                    j = c  # @15
                    while j < n and board[r][j] != 'W':  # @16
                        if board[r][j] == 'E':  # @17
                            row += 1  # @18
                        j += 1  # @20
                if r == 0 or board[r - 1][c] == 'W':  # @23
                    col[c] = 0  # @24
                    i = r  # @25
                    while i < m and board[i][c] != 'W':  # @26
                        if board[i][c] == 'E':  # @27
                            col[c] += 1  # @28
                        i += 1  # @30
                if board[r][c] == '0':  # @33
                    best = max(best, row + col[c])  # @34
        return best  # @38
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
