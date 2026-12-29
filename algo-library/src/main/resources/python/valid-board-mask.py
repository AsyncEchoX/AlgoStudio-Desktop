class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def isValidSudoku(self, board: list[list[str]]) -> bool:  # @5
        rows = [0] * 9  # @6
        cols = [0] * 9  # @7
        boxes = [0] * 9  # @8
        for i in range(9):  # @9
            for j in range(9):  # @10
                if board[i][j] == '.':  # @11
                    continue  # @12
                bit = 1 << int(board[i][j]) - 1  # @14
                box = i // 3 * 3 + j // 3  # @15
                used = (rows[i] | cols[j]) | boxes[box]  # @16
                if (used & bit) != 0:  # @17
                    return False  # @18
                rows[i] |= bit  # @20
                cols[j] |= bit  # @21
                boxes[box] |= bit  # @22
        return True  # @25
# %%
def solve(data, s):
    board = data.chars()
    data.check(len(board) == 9, "必须输入九行。")
    for row in board:
        data.check(len(row) == 9, "每行必须包含九个位置。")
        for ch in row:
            data.check(ch in "123456789.", "输入只能包含数字一到九和点号。")
    return s.isValidSudoku(board)
