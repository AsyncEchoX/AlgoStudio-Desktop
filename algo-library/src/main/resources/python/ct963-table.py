class Solution:  # @4 封装解法，每次处理一组独立输入。
    def pathsWithMaxScore(self, board: list[list[str]]) -> list[int]:  # @5
        n = len(board)  # @6
        mod = 1000000007  # @7
        score = [[0] * (n) for _ in range(n)]  # @8
        ways = [[0] * (n) for _ in range(n)]  # @9
        for i in range(0, n):  # @10
            score[i] = [-1] * n  # @11
        score[n - 1][n - 1] = 0  # @13
        ways[n - 1][n - 1] = 1  # @14
        for i in range(0, n):  # @15
            r = n - 1 - i  # @16
            for j in range(0, n):  # @17
                c = n - 1 - j  # @18
                ch = board[r][c]  # @19
                if ch != 'X' and ch != 'S':  # @20
                    value = 0 if ch == 'E' else int(ch)  # @21
                    for d in range(0, 3):  # @22
                        a = r + (0 if d == 0 else 1)  # @23
                        b = c + (0 if d == 1 else 1)  # @24
                        if a < n and b < n and score[a][b] >= 0:  # @25
                            cand = score[a][b] + value  # @26
                            if cand > score[r][c]:  # @27
                                score[r][c] = cand  # @28
                                ways[r][c] = 0  # @29
                            if cand == score[r][c]:  # @31
                                ways[r][c] = (ways[r][c] + ways[a][b]) % mod  # @32
        return [max(0, score[0][0]), ways[0][0]]  # @39
# %%
def solve(data, s):
    a=data.chars()
    data.check(len(a) >= 2 and len(a) <= 7 and len(a) == len(a[0]),"棋盘应为方阵。")
    n=len(a)
    for i,row in enumerate(a):
        for j,c in enumerate(row):data.check(c=='E' if i+j==0 else c=='S' if i+j==2*n-2 else c in "X123456789","棋盘标记错误。")
    return s.pathsWithMaxScore(a)
