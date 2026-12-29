class Solution:  # @4 把解法和辅助方法放在同一类中。
    def __init__(self):  # @- 初始化当前实例的独立状态。
        self.dir = [-1, 0, 1, 0, -1]  # @5

    def exist(self, board: list[list[str]], word: str) -> bool:  # @7
        if not word:  # @8
            return True  # @9
        if len(board) == 0 or len(word) > len(board) * len(board[0]):  # @11
            return False  # @12
        remaining = {}  # @14
        for row in board:  # @15
            for ch in row:  # @16
                remaining[ch] = remaining.get(ch, 0) + 1  # @- 把右侧计算结果保存到 remaining[ch]。
        for i in range(len(word)):  # @18
            ch = word[i]  # @19
            left = remaining.get(ch, 0) - 1  # @20
            if left < 0:  # @21
                return False  # @22
            remaining[ch] = left  # @24
        used = [[False] * len(board[0]) for _ in range(len(board))]  # @26
        for r in range(len(board)):  # @27
            for c in range(len(board[0])):  # @28
                if board[r][c] == word[0] and self.dfs(board, word, used, r, c, 0):  # @29
                    return True  # @30
        return False  # @34

    def dfs(self, a: list[list[str]], s: str, used: list[list[bool]], r: int, c: int, k: int) -> bool:  # @37
        used[r][c] = True  # @38
        found = k + 1 == len(s)  # @39
        d = 0  # @- 把右侧计算结果保存到 d。
        while d < 4 and not found:  # @40
            x, y = r + self.dir[d], c + self.dir[d + 1]  # @41
            if x < 0 or x >= len(a) or y < 0 or y >= len(a[0]):  # @42
                d += 1  # @- 更新 d，供下一步使用。
                continue  # @- 跳过本轮剩余代码，进入下一轮。
            if not used[x][y] and a[x][y] == s[k + 1]:  # @43
                found = self.dfs(a, s, used, x, y, k + 1)  # @44
            d += 1  # @- 更新 d，供下一步使用。
        used[r][c] = False  # @47
        return found  # @48
# %%
def solve(data, s):
    g = data.chars()
    word = data.line()
    data.check(len(g) <= 5 and (len(g) == 0 or len(g[0]) <= 5) and re.fullmatch('[a-zA-Z]{0,7}', word), '网格最多 5 × 5，目标请用至多 7 个英文字母')
    for r in g:
        data.check(re.fullmatch('[a-zA-Z]+', ''.join(r)), '网格只接受英文字母')
    return s.exist(g, word)
