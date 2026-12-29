class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findTheCity(self, n: int, edges: list[list[int]], threshold: int) -> int:  # @5
        fewest = n  # @6
        answer = -1  # @7
        road = [[0] * (n) for _ in range(n)]  # @8
        for i in range(0, n):  # @9
            road[i] = [10000] * n  # @10
            road[i][i] = 0  # @11
        for e in edges:  # @13
            road[e[0]][e[1]] = e[2]  # @14
            road[e[1]][e[0]] = e[2]  # @15
        for src in range(0, n):  # @17
            dist = road[src].copy()  # @18
            done = [0] * (n)  # @19
            for settled in range(n):  # @20
                u = -1  # @21
                for i in range(0, n):  # @22
                    if done[i] == 0 and dist[i] <= threshold and (u < 0 or dist[i] < dist[u]):  # @23
                        u = i  # @24
                if u < 0:  # @27
                    break  # @28
                done[u] = 1  # @30
                for v in range(0, n):  # @31
                    dist[v] = min(dist[v], dist[u] + road[u][v])  # @32
            count = 0  # @35
            for j in range(0, n):  # @36
                if j != src and dist[j] <= threshold:  # @37
                    count += 1  # @38
            if count <= fewest:  # @41
                fewest = count  # @42
                answer = src  # @43
        return answer  # @46
# %%
def solve(data, s):
    n=data.range(data.num(),2,7)
    a=data.grid()
    data.check(len(a)>=0 and len(a)<=16 and (len(a)==0 or len(a[0])==3),"数据尺寸无效。")
    for row in a:
        for x in row: data.range(x,0,100)
    threshold=data.range(data.num(),1,500)
    seen=set()
    for u,v,w in a:
        i,j=sorted((u,v))
        data.check(i<j and j<n+0 and w>0 and (i,j) not in seen,"边无效。")
        seen.add((i,j))
    return s.findTheCity(n,a,threshold)
