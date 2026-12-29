from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def countBattleships(self, board: list[list[str]]) -> int:  # @5
        m = len(board)  # @6
        n = len(board[0])  # @7
        ans = 0  # @8
        delta = [-1, 0, 1, 0, -1]  # @9
        seen = [[0] * (n) for _ in range(m)]  # @10
        q = deque()  # @11
        for i in range(0, m):  # @12
            for j in range(0, n):  # @13
                if board[i][j] == 'X' and seen[i][j] == 0:  # @14
                    ans += 1  # @15
                    seen[i][j] = 1  # @16
                    q.append(i * n + j)  # @17
                    while q:  # @18
                        id = q.popleft()  # @19
                        r = id // n  # @20
                        c = id % n  # @21
                        for d in range(0, 4):  # @22
                            u = r + delta[d]  # @23
                            v = c + delta[d + 1]  # @24
                            if u >= 0 and u < m and v >= 0 and v < n:  # @25
                                if board[u][v] == 'X' and seen[u][v] == 0:  # @26
                                    seen[u][v] = 1  # @27
                                    q.append(u * n + v)  # @28
        return ans  # @36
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
