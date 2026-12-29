class Solution:  # @4 封装解法，每次处理一组独立输入。
    def knightProbability(self, n: int, k: int, row: int, column: int) -> float:  # @5
        cells = n * n  # @6
        dr = [1, 1, -1, -1, 2, 2, -2, -2]  # @7
        dc = [2, -2, 2, -2, 1, -1, 1, -1]  # @8
        ways = [0] * (cells)  # @9
        ways[row * n + column] = 1  # @10
        all = 1  # @11
        for t in range(0, k):  # @12
            next = [0] * (cells)  # @13
            for pos in range(0, cells):  # @14
                r = pos // n  # @15
                c = pos % n  # @16
                for d in range(0, 8):  # @17
                    a = r + dr[d]  # @18
                    b = c + dc[d]  # @19
                    if a >= 0 and a < n and b >= 0 and b < n:  # @20
                        next[a * n + b] += ways[pos]  # @21
            ways = next  # @25
            all *= 8  # @26
        valid = 0  # @28
        for i in range(0, cells):  # @29
            valid += ways[i]  # @30
        return valid / all  # @32
# %%
def solve(data, s):
    n=data.range(data.num(),1,6)
    k=data.range(data.num(),0,5)
    row=data.range(data.num(),0,n-1)
    column=data.range(data.num(),0,n-1)
    return s.knightProbability(n,k,row,column)
