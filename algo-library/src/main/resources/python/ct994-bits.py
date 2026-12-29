class Solution:  # @4 封装解法，每次处理一组独立输入。
    def gameOfLife(self, board: list[list[int]]) -> list[list[int]]:  # @5
        m = len(board)  # @6
        n = len(board[0])  # @7
        for r in range(0, m):  # @8
            for c in range(0, n):  # @9
                live = 0  # @10
                for u in range(r - 1, r + 2):  # @11
                    for v in range(c - 1, c + 2):  # @12
                        if u >= 0 and u < m and v >= 0 and v < n and (u != r or v != c):  # @13
                            live += board[u][v] & 1  # @14
                if live == 3 or (live == 2 and board[r][c] == 1):  # @18
                    board[r][c] |= 2  # @19
        for r in range(0, m):  # @23
            for c in range(0, n):  # @24
                board[r][c] >>= 1  # @25
        return board  # @28
# %%
def solve(data, s):
    a = data.grid()
    data.check(1 <= len(a) <= 6 and len(a[0]) <= 6, "网格尺寸无效。")
    for row in a:
        for x in row:
            data.range(x, 0, 1)
    return s.gameOfLife(a)
