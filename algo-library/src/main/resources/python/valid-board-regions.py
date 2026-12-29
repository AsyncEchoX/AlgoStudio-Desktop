class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def isValidSudoku(self, board: list[list[str]]) -> bool:  # @5
        for region in range(27):  # @6
            seen = [False] * 10  # @7
            for k in range(9):  # @8
                r = region  # @9
                c = k  # @10
                if 9 <= region and region < 18:  # @11
                    r = k  # @12
                    c = region - 9  # @13
                if region >= 18:  # @15
                    r = (region - 18) // 3 * 3 + k // 3  # @16
                    c = (region - 18) % 3 * 3 + k % 3  # @17
                if board[r][c] == '.':  # @19
                    continue  # @20
                value = int(board[r][c])  # @22
                if seen[value]:  # @23
                    return False  # @24
                seen[value] = True  # @26
        return True  # @29
# %%
def solve(data, s):
    board = data.chars()
    data.check(len(board) == 9, "必须输入九行。")
    for row in board:
        data.check(len(row) == 9, "每行必须包含九个位置。")
        for ch in row:
            data.check(ch in "123456789.", "输入只能包含数字一到九和点号。")
    return s.isValidSudoku(board)
