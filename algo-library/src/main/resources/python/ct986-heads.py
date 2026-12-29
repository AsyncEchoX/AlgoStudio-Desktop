class Solution:  # @4 封装解法，每次处理一组独立输入。
    def countBattleships(self, board: list[list[str]]) -> int:  # @5
        m = len(board)  # @6
        n = len(board[0])  # @7
        ans = 0  # @8
        for r in range(0, m):  # @9
            for c in range(0, n):  # @10
                if board[r][c] == 'X':  # @11
                    above = r > 0 and board[r - 1][c] == 'X'  # @12
                    left = c > 0 and board[r][c - 1] == 'X'  # @13
                    if above == False and left == False:  # @14
                        ans += 1  # @15
        return ans  # @20
# %%
def solve(data, s):
    a=data.chars()
    data.check(len(a) >= 1 and len(a) <= 8 and len(a[0]) <= 8,"甲板尺寸无效。")
    m,n=len(a),len(a[0])
    for i,row in enumerate(a):
        for j,c in enumerate(row):
            data.check(c in "X.","甲板标志无效。")
            h=(j>0 and a[i][j-1]=='X') or (j+1<n and a[i][j+1]=='X')
            v=(i>0 and a[i-1][j]=='X') or (i+1<m and a[i+1][j]=='X')
            data.check(c!="X" or not (h and v),"战舰不能弯折。")
    return s.countBattleships(a)
