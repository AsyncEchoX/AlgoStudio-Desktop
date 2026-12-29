class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:  # @5
        children = []  # @6
        ends = []  # @7
        children.append({})  # @8
        ends.append(-1)  # @9
        for i in range(len(words)):  # @10
            node = 0  # @11
            for ch in words[i]:  # @12
                if ch not in children[node]:  # @13
                    children[node][ch] = len(children)  # @14
                    children.append({})  # @15
                    ends.append(-1)  # @16
                node = children[node][ch]  # @18
            ends[node] = i  # @20
        found = [False] * (len(words))  # @22
        dirs = [1, 0, -1, 0, 1]  # @23
        for r in range(len(board)):  # @24
            for c in range(len(board[0])):  # @25
                if board[r][c] in children[0]:  # @26
                    self.visit(board, r, c, 0, children, ends, found, dirs)  # @27
        result = []  # @31
        for i in range(len(words)):  # @32
            if found[i]:  # @33
                result.append(words[i])  # @34
        return result  # @37

    def visit(self, board: list[list[str]], r: int, c: int, parent: int, children: list[dict[str, int]], ends: list[int], found: list[bool], dirs: list[int]) -> None:  # @40
        ch = board[r][c]  # @41
        node = children[parent][ch]  # @42
        if ends[node] >= 0:  # @43
            found[ends[node]] = True  # @44
            ends[node] = -1  # @45
        board[r][c] = '*'  # @47
        for d in range(4):  # @48
            x = r + dirs[d]  # @49
            y = c + dirs[d + 1]  # @50
            if (0 <= x and x < len(board)) and (0 <= y and y < len(board[0])) and board[x][y] in children[node]:  # @51
                self.visit(board, x, y, node, children, ends, found, dirs)  # @52
        board[r][c] = ch  # @55
        if len(children[node]) == 0:  # @56
            children[parent].pop(ch, None)  # @57
        return  # @59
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
