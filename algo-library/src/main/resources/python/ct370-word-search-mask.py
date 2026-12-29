class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def exist(self, board: list[list[str]], word: str) -> bool:  # @5
        if len(word) == 0:  # @6
            return True  # @7
        freq = {}  # @9
        for cells in board:  # @10
            for symbol in cells:  # @11
                freq[symbol] = freq.get(symbol, 0) + 1  # @12
        for need in word:  # @15
            if freq.get(need, 0) == 0:  # @16
                return False  # @17
            freq[need] -= 1  # @19
        for row in range(len(board)):  # @21
            for col in range(len(board[row])):  # @22
                found = self.visit(board, word, row, col, 0, 0)  # @23
                if found:  # @24
                    return True  # @25
        return False  # @29

    def visit(self, board: list[list[str]], word: str, r: int, c: int, pos: int, mask: int) -> bool:  # @32
        if r < 0 or r >= len(board) or c < 0 or c >= len(board[0]):  # @33
            return False  # @34
        bit = 1 << r * len(board[0]) + c  # @36
        if (mask & bit) != 0 or board[r][c] != word[pos]:  # @37
            return False  # @38
        if pos + 1 == len(word):  # @40
            return True  # @41
        mask |= bit  # @43
        dr = [1, -1, 0, 0]  # @44
        dc = [0, 0, 1, -1]  # @45
        for k in range(4):  # @46
            found = self.visit(board, word, r + dr[k], c + dc[k], pos + 1, mask)  # @47
            if found:  # @48
                return True  # @49
        return False  # @52
# %%
def solve(data, s):
    board = data.chars()
    word = data.line()
    for line in board:
        for letter in line:
            data.check(65 <= ord(letter) and ord(letter) <= 90 or 97 <= ord(letter) and ord(letter) <= 122, "格子中应为英文字母。")
    data.check(len(board) <= 5 and (len(board) == 0 or len(board[0]) <= 5), "网格最多 5 行 5 列。")
    data.check(0 <= len(word) and len(word) <= 7, "word 长度应在 0 到 7 之间。")
    for symbol in word:
        data.check(32 <= ord(symbol) and ord(symbol) <= 126, "请对照题目限定的字符范围输入。")
    return s.exist(board, word)
