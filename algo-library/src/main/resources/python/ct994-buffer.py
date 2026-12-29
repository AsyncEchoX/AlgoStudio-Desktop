class Solution:  # @4 封装解法，每次处理一组独立输入。
    def gameOfLife(self, board: list[list[int]]) -> list[list[int]]:  # @5
        m = len(board)  # @6
        n = len(board[0])  # @7
        after = [[0] * (n) for _ in range(m)]  # @8
        for r in range(0, m):  # @9
            for c in range(0, n):  # @10
                live = 0  # @11
                for u in range(r - 1, r + 2):  # @12
                    for v in range(c - 1, c + 2):  # @13
                        if u >= 0 and u < m and v >= 0 and v < n and (u != r or v != c):  # @14
                            live += board[u][v]  # @15
                if live == 3 or (live == 2 and board[r][c] == 1):  # @19
                    after[r][c] = 1  # @20
        for r in range(0, m):  # @24
            for c in range(0, n):  # @25
                board[r][c] = after[r][c]  # @26
        return board  # @29
# %%
def solve(data, s):
    a = data.grid()
    data.check(1 <= len(a) <= 6 and len(a[0]) <= 6, "网格尺寸无效。")
    for row in a:
        for x in row:
            data.range(x, 0, 1)
    return s.gameOfLife(a)
