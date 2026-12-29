from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def updateBoard(self, board: list[list[str]], click: list[int]) -> list[list[str]]:  # @5
        m = len(board)  # @6
        n = len(board[0])  # @7
        x = click[0]  # @8
        y = click[1]  # @9
        if board[x][y] == 'M':  # @10
            board[x][y] = 'X'  # @11
            return board  # @12
        q = deque()  # @14
        board[x][y] = 'B'  # @15
        q.append(x * n + y)  # @16
        while q:  # @17
            id = q.popleft()  # @18
            r = id // n  # @19
            c = id % n  # @20
            count = 0  # @21
            for a in range(r - 1, r + 2):  # @22
                for b in range(c - 1, c + 2):  # @23
                    if a >= 0 and a < m and b >= 0 and b < n and (a != r or b != c):  # @24
                        if board[a][b] == 'M':  # @25
                            count += 1  # @26
            if count > 0:  # @31
                board[r][c] = str(count)  # @32
            else:  # @34
                for a in range(r - 1, r + 2):  # @35
                    for b in range(c - 1, c + 2):  # @36
                        if a >= 0 and a < m and b >= 0 and b < n and (a != r or b != c):  # @37
                            if board[a][b] == 'E':  # @38
                                board[a][b] = 'B'  # @39
                                q.append(a * n + b)  # @40
        return board  # @47
# %%
def solve(data, s):
    a,c=data.chars(),data.ints()
    data.check(len(a) >= 1 and len(a) <= 6 and len(a[0]) <= 6 and len(c) == 2,"棋盘尺寸或点击格式无效。")
    for row in a: data.check(all(x in "MEB12345678" for x in row),"棋盘字符无效。")
    r,k=data.range(c[0],0,len(a)-1),data.range(c[1],0,len(a[0])-1)
    data.check(a[r][k] == 'E' or a[r][k] == 'M',"只能点击未揭示的位置。")
    return s.updateBoard(a,c)
