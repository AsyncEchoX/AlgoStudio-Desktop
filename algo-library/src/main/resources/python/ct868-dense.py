class Solution:  # @4 封装解法，每次处理一组独立输入。
    def printKMoves(self, k: int) -> list[str]:  # @5
        size = 2 * k + 1  # @6
        r = k  # @7
        c = k  # @8
        d = 0  # @9
        dirs = "RDLU"  # @10
        dr = [0,1,0,-1]  # @11
        dc = [1,0,-1,0]  # @12
        board = [[0] * (size) for _ in range(size)]  # @13
        rows = [0] * (k + 1)  # @14
        cols = [0] * (k + 1)  # @15
        rows[0] = r  # @16
        cols[0] = c  # @17
        for i in range(0, k):  # @18
            if board[r][c] == 1:  # @19
                board[r][c] = 0  # @20
                d = (d + 3) % 4  # @21
            else:  # @23
                board[r][c] = 1  # @24
                d = (d + 1) % 4  # @25
            r += dr[d]  # @27
            c += dc[d]  # @28
            rows[i + 1] = r  # @29
            cols[i + 1] = c  # @30
        top = k  # @32
        bottom = k  # @33
        left = k  # @34
        right = k  # @35
        for i in range(0, k + 1):  # @36
            top = min(top, rows[i])  # @37
            bottom = max(bottom, rows[i])  # @38
            left = min(left, cols[i])  # @39
            right = max(right, cols[i])  # @40
        out = []  # @42
        for x in range(top, bottom + 1):  # @43
            row = []  # @44
            for y in range(left, right + 1):  # @45
                ch = '_'  # @46
                if x == r and y == c:  # @47
                    ch = dirs[d]  # @48
                else:  # @50
                    if board[x][y] == 1:  # @51
                        ch = 'X'  # @52
                row.append(ch)  # @55
            out.append("".join(row))  # @57
        return out  # @59
# %%
def solve(data, s):
    k=data.range(data.num(),0,32)
    return s.printKMoves(k)
