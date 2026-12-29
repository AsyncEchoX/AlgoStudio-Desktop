class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def solveSudoku(self, board: list[list[str]]) -> list[str]:  # @5
        rows = [0] * 9  # @6
        cols = [0] * 9  # @7
        boxes = [0] * 9  # @8
        cells = []  # @9
        for r in range(9):  # @10
            for c in range(9):  # @11
                if board[r][c] == '.':  # @12
                    cells.append(9 * r + c)  # @13
                    continue  # @14
                group = r // 3 * 3 + c // 3  # @16
                bit = 1 << int(board[r][c]) - 1  # @17
                rows[r] |= bit  # @18
                cols[c] |= bit  # @19
                boxes[group] |= bit  # @20
        options = [0] * 81  # @23
        for cell in cells:  # @24
            r = cell // 9  # @25
            c = cell % 9  # @26
            options[cell] = 511 & ~((rows[r] | cols[c]) | boxes[r // 3 * 3 + c // 3])  # @27
        solved = self.propagate(board, cells, options)  # @29
        ans = []  # @30
        if solved:  # @31
            for row in board:  # @32
                ans.append(''.join(row))  # @33
        return ans  # @36

    def propagate(self, board: list[list[str]], cells: list[int], options: list[int]) -> bool:  # @39
        chosen = -1  # @40
        for cell in cells:  # @41
            if board[cell // 9][cell % 9] != '.':  # @42
                continue  # @43
            if options[cell] == 0:  # @45
                return False  # @46
            chosen = cell  # @48
            if (options[cell] & options[cell] - 1) == 0:  # @49
                break  # @50
        if chosen < 0:  # @53
            return True  # @54
        r = chosen // 9  # @56
        c = chosen % 9  # @57
        boxStart = r // 3 * 27 + c // 3 * 3  # @58
        choices = options[chosen]  # @59
        while choices > 0:  # @60
            bit = choices & -choices  # @61
            choices -= bit  # @62
            board[r][c] = chr(49 + (bit - 1).bit_count())  # @63
            following = options.copy()  # @64
            for i in range(9):  # @65
                following[r * 9 + i] &= ~bit  # @66
                following[i * 9 + c] &= ~bit  # @67
                following[boxStart + i // 3 * 9 + i % 3] &= ~bit  # @68
            solved = self.propagate(board, cells, following)  # @70
            if solved:  # @71
                return True  # @72
            board[r][c] = '.'  # @74
        return False  # @76
# %%
def solve(data, s):
    board = data.chars()
    data.check(len(board) == 9 and len(board[0]) == 9, "需要九个长度为 9 的字符串。")
    rowsIn = [0] * 9
    colsIn = [0] * 9
    boxesIn = [0] * 9
    for r in range(9):
        for c in range(9):
            ch = board[r][c]
            if ch == '.':
                continue
            data.check('1' <= ch and ch <= '9', "盘面只允许 1 至 9 和点号。")
            groupIn = r // 3 * 3 + c // 3
            mark = 1 << int(ch)
            data.check((((rowsIn[r] | colsIn[c]) | boxesIn[groupIn]) & mark) == 0, "初始行、列或宫内已有重复数字。")
            rowsIn[r] |= mark
            colsIn[c] |= mark
            boxesIn[groupIn] |= mark
    return s.solveSudoku(board)
