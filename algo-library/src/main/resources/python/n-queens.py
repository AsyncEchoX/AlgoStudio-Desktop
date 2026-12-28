class Solution:  # @4 把解法和辅助方法放在同一类中。
    def solveNQueens(self, n: int) -> list[list[str]]:  # @5
        board = [['\0'] * n for _ in range(n)]  # @6
        for row in board:  # @7
            row[:] = ['.'] * len(row)  # @- 用点号标记当前行的所有空格。
        ans = []  # @8
        self.dfs(0, board, [False] * n, [False] * (2 * n - 1), [False] * (2 * n - 1), ans)  # @9
        return ans  # @10

    def dfs(self, r, board, col, diagonal, diff, ans):  # @13
        n = len(board)  # @15
        if r == n:  # @16
            copy = []  # @17
            for row in board:  # @18
                copy.append(''.join(row))  # @- 将新元素追加到 copy 末尾。
            ans.append(copy)  # @19
            return  # @20
        for c in range(n):  # @22
            u, v = r + c, r - c + n - 1  # @23
            if col[c] or diagonal[u] or diff[v]:  # @24
                continue  # @- 跳过本轮剩余代码，进入下一轮。
            col[c] = diagonal[u] = diff[v] = True  # @25
            board[r][c] = 'Q'  # @26
            self.dfs(r + 1, board, col, diagonal, diff, ans)  # @27
            board[r][c] = '.'  # @28
            col[c] = diagonal[u] = diff[v] = False  # @29
        return  # @31
# %%
def solve(data, s):
    return s.solveNQueens(data.range(data.num(), 1, 6))
