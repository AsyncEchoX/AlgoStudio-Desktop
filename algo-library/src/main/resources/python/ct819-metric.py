class Solution:  # @4 封装解法，每次处理一组独立输入。
    def shortestPathLength(self, n: int, edges: list[list[int]]) -> int:  # @5
        size = 1 << n  # @6
        d = [[0] * (n) for _ in range(n)]  # @7
        for i in range(0, n):  # @8
            for j in range(0, n):  # @9
                d[i][j] = 0 if i == j else 1000  # @10
        for e in edges:  # @13
            a = e[0]  # @14
            b = e[1]  # @15
            if a != b:  # @16
                d[a][b] = 1  # @17
                d[b][a] = 1  # @18
        for k in range(0, n):  # @21
            for i in range(0, n):  # @22
                for j in range(0, n):  # @23
                    d[i][j] = min(d[i][j], d[i][k] + d[k][j])  # @24
        cost = [[0] * (n) for _ in range(size)]  # @28
        for s in range(0, size):  # @29
            for x in range(0, n):  # @30
                cost[s][x] = 0 if s == (1 << x) else 1000  # @31
        for mask in range(1, size):  # @34
            for v in range(0, n):  # @35
                if cost[mask][v] < 1000:  # @36
                    for u in range(0, n):  # @37
                        if (mask & (1 << u)) == 0:  # @38
                            next = mask | (1 << u)  # @39
                            alt = cost[mask][v] + d[v][u]  # @40
                            cost[next][u] = min(cost[next][u], alt)  # @41
        best = 1000  # @47
        for x in range(0, n):  # @48
            best = min(best, cost[size - 1][x])  # @49
        if best < 1000:  # @51
            return best  # @52
        return -1  # @54
# %%
def solve(data, s):
    n=data.range(data.num(),1,6)
    e=data.grid()
    data.check(len(e)>=0 and len(e)<=18 and (len(e)==0 or len(e[0])==2),"数据尺寸无效。")
    for row in e:
        for x in row: data.range(x,0,n-1)
    return s.shortestPathLength(n,e)
