class Solution:  # @4 封装解法，每次处理一组独立输入。
    def numRookCaptures(self, board: list[list[str]]) -> int:  # @5
        m = len(board)  # @6
        n = len(board[0])  # @7
        ans = 0  # @8
        r = 0  # @9
        c = 0  # @10
        for i in range(0, m):  # @11
            for j in range(0, n):  # @12
                if board[i][j] == 'R':  # @13
                    r = i  # @14
                    c = j  # @15
        delta = [-1, 0, 1, 0, -1]  # @19
        for d in range(0, 4):  # @20
            u = r + delta[d]  # @21
            v = c + delta[d + 1]  # @22
            while u >= 0 and u < m and v >= 0 and v < n:  # @23
                if board[u][v] == 'p':  # @24
                    ans += 1  # @25
                if board[u][v] != '.':  # @27
                    break  # @28
                u += delta[d]  # @30
                v += delta[d + 1]  # @31
        return ans  # @34
# %%
def solve(data, s):
    a=data.chars()
    data.check(len(a) >= 1 and len(a) <= 8 and len(a[0]) <= 8,"地图尺寸无效。")
    counts=[0]*128
    for row in a:
        for c in row:
            data.check(c in ".RBp", "地图字符无效。")
            counts[ord(c)] += 1
    data.check(counts[82] == 1,"特殊位置必须各有一个。")
    data.check(len(a) == 8 and len(a[0]) == 8,"棋盘尺寸须为八行八列。")
    return s.numRookCaptures(a)
