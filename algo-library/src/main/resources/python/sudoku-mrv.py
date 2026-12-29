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
        solved = self.fillCells(board, cells, 0, rows, cols, boxes)  # @23
        ans = []  # @24
        if solved:  # @25
            for row in board:  # @26
                ans.append(''.join(row))  # @27
        return ans  # @30

    def fillCells(self, board: list[list[str]], cells: list[int], pos: int, rows: list[int], cols: list[int], boxes: list[int]) -> bool:  # @33
        if pos == len(cells):  # @34
            return True  # @35
        best = pos  # @37
        count = 10  # @38
        mask = 0  # @39
        for i in range(pos, len(cells)):  # @40
            r = cells[i] // 9  # @41
            c = cells[i] % 9  # @42
            available = 511 & ~((rows[r] | cols[c]) | boxes[r // 3 * 3 + c // 3])  # @43
            size = (available).bit_count()  # @44
            if size < count:  # @45
                count = size  # @46
                best = i  # @47
                mask = available  # @48
                if size <= 1:  # @49
                    break  # @50
        cell = cells[best]  # @54
        cells[best] = cells[pos]  # @55
        cells[pos] = cell  # @56
        r = cell // 9  # @57
        c = cell % 9  # @58
        group = r // 3 * 3 + c // 3  # @59
        while mask != 0:  # @60
            bit = mask & -mask  # @61
            mask -= bit  # @62
            board[r][c] = chr(49 + (bit - 1).bit_count())  # @63
            rows[r] |= bit  # @64
            cols[c] |= bit  # @65
            boxes[group] |= bit  # @66
            ok = self.fillCells(board, cells, pos + 1, rows, cols, boxes)  # @67
            if ok:  # @68
                return True  # @69
            rows[r] ^= bit  # @71
            cols[c] ^= bit  # @72
            boxes[group] ^= bit  # @73
            board[r][c] = '.'  # @74
        cells[pos] = cells[best]  # @76
        cells[best] = cell  # @77
        return False  # @78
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
