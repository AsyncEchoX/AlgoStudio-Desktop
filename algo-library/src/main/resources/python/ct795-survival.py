class Solution:  # @4 封装解法，每次处理一组独立输入。
    def knightProbability(self, n: int, k: int, row: int, column: int) -> float:  # @5
        cells = n * n  # @6
        dr = [1, 1, -1, -1, 2, 2, -2, -2]  # @7
        dc = [2, -2, 2, -2, 1, -1, 1, -1]  # @8
        prob = [0.0] * cells  # @9
        prob = [1.0] * cells  # @10
        for t in range(0, k):  # @11
            next = [0.0] * cells  # @12
            for pos in range(0, cells):  # @13
                r = pos // n  # @14
                c = pos % n  # @15
                for d in range(0, 8):  # @16
                    a = r + dr[d]  # @17
                    b = c + dc[d]  # @18
                    if a >= 0 and a < n and b >= 0 and b < n:  # @19
                        next[pos] += prob[a * n + b] / 8.0  # @20
            prob = next  # @24
        return prob[row * n + column]  # @26
# %%
def solve(data, s):
    n=data.range(data.num(),1,6)
    k=data.range(data.num(),0,5)
    row=data.range(data.num(),0,n-1)
    column=data.range(data.num(),0,n-1)
    return s.knightProbability(n,k,row,column)
