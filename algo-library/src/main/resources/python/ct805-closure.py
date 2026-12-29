class Solution:  # @4 封装解法，每次处理一组独立输入。
    def leadsToDestination(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:  # @5
        m = len(edges)  # @6
        reach = [[0] * (n) for _ in range(n)]  # @7
        out = [0] * (n)  # @8
        for i in range(0, m):  # @9
            u = edges[i][0]  # @10
            v = edges[i][1]  # @11
            reach[u][v] = 1  # @12
            out[u] = 1  # @13
        for mid in range(0, n):  # @15
            for a in range(0, n):  # @16
                for b in range(0, n):  # @17
                    if reach[a][mid] == 1 and reach[mid][b] == 1:  # @18
                        reach[a][b] = 1  # @19
        for x in range(0, n):  # @24
            if x == source or reach[source][x] == 1:  # @25
                if reach[x][x] == 1:  # @26
                    return False  # @27
                if out[x] == 0 and x != destination:  # @29
                    return False  # @30
        return True  # @34
# %%
def solve(data, s):
    n=data.range(data.num(),1,9)
    e=data.grid()
    data.check(len(e)>=0 and len(e)<=24 and (len(e)==0 or len(e[0])==2),"数据尺寸无效。")
    for row in e:
        for x in row: data.range(x,0,n-1)
    a=data.range(data.num(),0,n-1)
    b=data.range(data.num(),0,n-1)
    return s.leadsToDestination(n,e,a,b)
