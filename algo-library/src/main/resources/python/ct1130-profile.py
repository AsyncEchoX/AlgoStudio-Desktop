class Solution:  # @4 封装解法，每次处理一组独立输入。
    def domino(self, m: int, n: int, broken: list[list[int]]) -> int:  # @5
        size = m * n  # @6
        bad = [0] * (size)  # @7
        for p in broken:  # @8
            bad[p[0] * n + p[1]] = 1  # @9
        states = 1 << n  # @11
        dp = [0] * (states)  # @12
        for i in range(1, states):  # @13
            dp[i] = -1  # @14
        for pos in range(0, size):  # @16
            next = [0] * (states)  # @17
            next = [-1] * states  # @18
            for mask in range(0, states):  # @19
                if dp[mask] >= 0:  # @20
                    rest = mask >> 1  # @21
                    next[rest] = max(next[rest], dp[mask])  # @22
                    if bad[pos] == 0 and (mask & 1) == 0:  # @23
                        if pos % n + 1 < n and bad[pos + 1] == 0 and (mask & 2) == 0:  # @24
                            h = rest | 1  # @25
                            next[h] = max(next[h], dp[mask] + 1)  # @26
                        if pos + n < size and bad[pos + n] == 0:  # @28
                            v = rest | (1 << (n - 1))  # @29
                            next[v] = max(next[v], dp[mask] + 1)  # @30
            dp = next  # @35
        return dp[0]  # @37
# %%
def solve(data, s):
    m=data.range(data.num(),1,6)
    n=data.range(data.num(),1,6)
    b=data.grid()
    data.check(len(b)>=0 and len(b)<=36 and (len(b)==0 or len(b[0])==2),"数据尺寸无效。")
    for row in b:
        for x in row: data.range(x,0,5)
    data.check(len(set(map(tuple,b)))==len(b) and all(i<m and j<n for i,j in b),"坐标越界或重复。")
    return s.domino(m,n,b)
