class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findTheCity(self, n: int, edges: list[list[int]], threshold: int) -> int:  # @5
        fewest = n  # @6
        answer = -1  # @7
        dist = [[0] * (n) for _ in range(n)]  # @8
        for i in range(0, n):  # @9
            dist[i] = [10000] * n  # @10
            dist[i][i] = 0  # @11
        for e in edges:  # @13
            dist[e[0]][e[1]] = e[2]  # @14
            dist[e[1]][e[0]] = e[2]  # @15
        for k in range(0, n):  # @17
            for i in range(0, n):  # @18
                for j in range(0, n):  # @19
                    dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])  # @20
        for src in range(0, n):  # @24
            count = 0  # @25
            for j in range(0, n):  # @26
                if j != src and dist[src][j] <= threshold:  # @27
                    count += 1  # @28
            if count <= fewest:  # @31
                fewest = count  # @32
                answer = src  # @33
        return answer  # @36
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
