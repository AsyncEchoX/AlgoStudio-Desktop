class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def solve(self, board: list[list[str]]) -> list[str]:  # @5
        ans = []  # @6
        if len(board) == 0:  # @7
            return ans  # @8
        m = len(board)  # @10
        n = len(board[0])  # @11
        outside = m * n  # @12
        parent = [0] * (outside + 1)  # @13
        size = [0] * (outside + 1)  # @14
        for i in range(outside + 1):  # @15
            parent[i] = i  # @16
            size[i] = 1  # @17
        for r in range(m):  # @19
            for c in range(n):  # @20
                if board[r][c] != 'O':  # @21
                    continue  # @22
                pos = r * n + c  # @24
                if r == 0 or r == m - 1 or c == 0 or c == n - 1:  # @25
                    self.unite(parent, size, pos, outside)  # @26
                if r > 0 and board[r - 1][c] == 'O':  # @28
                    self.unite(parent, size, pos, pos - n)  # @29
                if c > 0 and board[r][c - 1] == 'O':  # @31
                    self.unite(parent, size, pos, pos - 1)  # @32
        safe = self.findRoot(parent, outside)  # @36
        for i in range(m):  # @37
            for j in range(n):  # @38
                if board[i][j] == 'O':  # @39
                    leader = self.findRoot(parent, i * n + j)  # @40
                    if leader != safe:  # @41
                        board[i][j] = 'X'  # @42
            ans.append(''.join(board[i]))  # @46
        return ans  # @48

    def findRoot(self, parent: list[int], x: int) -> int:  # @51
        while parent[x] != x:  # @52
            parent[x] = parent[parent[x]]  # @53
            x = parent[x]  # @54
        return x  # @56

    def unite(self, parent: list[int], size: list[int], a: int, b: int) -> None:  # @59
        x = self.findRoot(parent, a)  # @60
        y = self.findRoot(parent, b)  # @61
        if x == y:  # @62
            return  # @63
        if size[x] < size[y]:  # @65
            parent[x] = y  # @66
            size[y] += size[x]  # @67
        else:  # @68
            parent[y] = x  # @69
            size[x] += size[y]  # @70
        return  # @72
# %%
def solve(data, s):
    board = data.chars()
    data.check(len(board) <= 8, "棋盘最多 8 行。")
    for rowIn in board:
        data.check(1 <= len(rowIn) and len(rowIn) <= 8, "棋盘最多 8 列。")
        for valueIn in rowIn:
            data.check(valueIn == 'X' or valueIn == 'O', "只能用 X 和 O 表示棋盘。")
    return s.solve(board)
