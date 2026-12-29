class Solution:  # @4 封装解法，每次处理一组独立输入。
    def numRookCaptures(self, board: list[list[str]]) -> int:  # @5
        m = len(board)  # @6
        n = len(board[0])  # @7
        ans = 0  # @8
        for axis in range(0, 2):  # @9
            for i in range(0, 8):  # @10
                prev = '.'  # @11
                for j in range(0, 8):  # @12
                    cur = board[i][j] if axis == 0 else board[j][i]  # @13
                    if cur != '.':  # @14
                        if (prev == 'R' and cur == 'p') or (prev == 'p' and cur == 'R'):  # @15
                            ans += 1  # @16
                        prev = cur  # @18
        return ans  # @23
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
