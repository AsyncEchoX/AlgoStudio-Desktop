class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:  # @5
        result = []  # @6
        dirs = [1, 0, -1, 0, 1]  # @7
        for word in words:  # @8
            found = False  # @9
            for r in range(len(board)):  # @10
                for c in range(len(board[0])):  # @11
                    if board[r][c] == word[0]:  # @12
                        found = self.search(board, r, c, word, 0, dirs)  # @13
                        if found:  # @14
                            break  # @15
                if found:  # @19
                    break  # @20
            if found:  # @23
                result.append(word)  # @24
        return result  # @27

    def search(self, board: list[list[str]], r: int, c: int, word: str, pos: int, dirs: list[int]) -> bool:  # @30
        if pos + 1 == len(word):  # @31
            return True  # @32
        board[r][c] = '*'  # @34
        found = False  # @35
        for d in range(4):  # @36
            x = r + dirs[d]  # @37
            y = c + dirs[d + 1]  # @38
            if (0 <= x and x < len(board)) and (0 <= y and y < len(board[0])) and board[x][y] == word[pos + 1]:  # @39
                found = self.search(board, x, y, word, pos + 1, dirs)  # @40
                if found:  # @41
                    break  # @42
        board[r][c] = word[pos]  # @46
        return found  # @47
# %%
def solve(data, s):
    board = data.chars()
    words = data.words()
    data.check((1 <= len(board) and len(board) <= 5) and (1 <= len(board[0]) and len(board[0]) <= 5), "网格宽高均为 1 至 5。")
    for rowIn in board:
        for cIn in rowIn:
            data.check('a' <= cIn and cIn <= 'z', "网格仅限小写字母。")
    data.check(len(words) <= 8, "至多给出八个单词。")
    seenIn = set()
    totalIn = 0
    for wordIn in words:
        totalIn += len(wordIn)
        data.check((1 <= len(wordIn) and len(wordIn) <= 7) and totalIn <= 36 and wordIn not in seenIn, "单词非空且不重复，每词最多七个字母，总长至多 36。")
        seenIn.add(wordIn)
        for chIn in wordIn:
            data.check('a' <= chIn and chIn <= 'z', "单词只含小写字母。")
    return s.findWords(board, words)
