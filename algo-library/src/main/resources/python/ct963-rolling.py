class Solution:  # @4 封装解法，每次处理一组独立输入。
    def pathsWithMaxScore(self, board: list[list[str]]) -> list[int]:  # @5
        n = len(board)  # @6
        mod = 1000000007  # @7
        old = [0] * (n + 1)  # @8
        old = [-1] * (n + 1)  # @9
        ways = [0] * (n + 1)  # @10
        for r in range(0, n):  # @11
            cur = [0] * (n + 1)  # @12
            cur = [-1] * (n + 1)  # @13
            count = [0] * (n + 1)  # @14
            for j in range(1, n + 1):  # @15
                ch = board[r][j - 1]  # @16
                if ch == 'E':  # @17
                    cur[j] = 0  # @18
                    count[j] = 1  # @19
                else:  # @21
                    best = max(cur[j - 1], max(old[j - 1], old[j]))  # @22
                    if ch != 'X' and best >= 0:  # @23
                        value = 0 if ch == 'S' else int(ch)  # @24
                        cur[j] = best + value  # @25
                        if cur[j - 1] == best:  # @26
                            count[j] = count[j - 1]  # @27
                        if old[j - 1] == best:  # @29
                            count[j] = (count[j] + ways[j - 1]) % mod  # @30
                        if old[j] == best:  # @32
                            count[j] = (count[j] + ways[j]) % mod  # @33
            old = cur  # @38
            ways = count  # @39
        return [max(0, old[n]), ways[n]]  # @41
# %%
def solve(data, s):
    a=data.chars()
    data.check(len(a) >= 2 and len(a) <= 7 and len(a) == len(a[0]),"棋盘应为方阵。")
    n=len(a)
    for i,row in enumerate(a):
        for j,c in enumerate(row):data.check(c=='E' if i+j==0 else c=='S' if i+j==2*n-2 else c in "X123456789","棋盘标记错误。")
    return s.pathsWithMaxScore(a)
