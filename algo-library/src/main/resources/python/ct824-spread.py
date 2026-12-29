class Solution:  # @4 封装解法，每次处理一组独立输入。
    def updateBoard(self, board: list[list[str]], click: list[int]) -> list[list[str]]:  # @5
        m = len(board)  # @6
        n = len(board[0])  # @7
        x = click[0]  # @8
        y = click[1]  # @9
        if board[x][y] == 'M':  # @10
            board[x][y] = 'X'  # @11
            return board  # @12
        mines = [[0] * (n) for _ in range(m)]  # @14
        for r in range(0, m):  # @15
            for c in range(0, n):  # @16
                if board[r][c] == 'M':  # @17
                    for a in range(r - 1, r + 2):  # @18
                        for b in range(c - 1, c + 2):  # @19
                            if a >= 0 and a < m and b >= 0 and b < n and (a != r or b != c):  # @20
                                mines[a][b] += 1  # @21
        open = [[0] * (n) for _ in range(m)]  # @28
        open[x][y] = 1  # @29
        changed = True  # @30
        while changed:  # @31
            changed = False  # @32
            for r in range(0, m):  # @33
                for c in range(0, n):  # @34
                    if open[r][c] == 1 and board[r][c] == 'E':  # @35
                        changed = True  # @36
                        count = mines[r][c]  # @37
                        if count > 0:  # @38
                            board[r][c] = str(count)  # @39
                        else:  # @41
                            board[r][c] = 'B'  # @42
                            for a in range(r - 1, r + 2):  # @43
                                for b in range(c - 1, c + 2):  # @44
                                    if a >= 0 and a < m and b >= 0 and b < n and (a != r or b != c):  # @45
                                        if board[a][b] == 'E':  # @46
                                            open[a][b] = 1  # @47
        return board  # @57
# %%
def solve(data, s):
    a,c=data.chars(),data.ints()
    data.check(len(a) >= 1 and len(a) <= 6 and len(a[0]) <= 6 and len(c) == 2,"棋盘尺寸或点击格式无效。")
    for row in a: data.check(all(x in "MEB12345678" for x in row),"棋盘字符无效。")
    r,k=data.range(c[0],0,len(a)-1),data.range(c[1],0,len(a[0])-1)
    data.check(a[r][k] == 'E' or a[r][k] == 'M',"只能点击未揭示的位置。")
    return s.updateBoard(a,c)
