from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def solve(self, board: list[list[str]]) -> list[str]:  # @5
        ans = []  # @6
        if len(board) == 0:  # @7
            return ans  # @8
        m = len(board)  # @10
        n = len(board[0])  # @11
        queue = deque()  # @12
        for i in range(m):  # @13
            for j in range(n):  # @14
                if (i == 0 or j == 0 or i == m - 1 or j == n - 1) and board[i][j] == 'O':  # @15
                    board[i][j] = '#'  # @16
                    queue.append(i * n + j)  # @17
        step = [-1, 0, 1, 0, -1]  # @21
        while len(queue) > 0:  # @22
            idValue = queue[0]  # @23
            queue.popleft()  # @24
            for d in range(4):  # @25
                r = idValue // n + step[d]  # @26
                c = idValue % n + step[d + 1]  # @27
                if (0 <= r and r < m) and (0 <= c and c < n) and board[r][c] == 'O':  # @28
                    board[r][c] = '#'  # @29
                    queue.append(r * n + c)  # @30
        for i in range(m):  # @34
            for j in range(n):  # @35
                board[i][j] = 'O' if board[i][j] == '#' else 'X'  # @36
            ans.append(''.join(board[i]))  # @38
        return ans  # @40
# %%
def solve(data, s):
    board = data.chars()
    data.check(len(board) <= 8, "棋盘最多 8 行。")
    for rowIn in board:
        data.check(1 <= len(rowIn) and len(rowIn) <= 8, "棋盘最多 8 列。")
        for valueIn in rowIn:
            data.check(valueIn == 'X' or valueIn == 'O', "只能用 X 和 O 表示棋盘。")
    return s.solve(board)
