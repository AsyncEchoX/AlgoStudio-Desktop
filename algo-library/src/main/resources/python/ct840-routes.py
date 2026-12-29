from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def numBusesToDestination(self, routes: list[list[int]], source: int, target: int) -> int:  # @5
        n = len(routes)  # @6
        if source == target:  # @7
            return 0  # @8
        link = [[0] * (n) for _ in range(n)]  # @10
        for i in range(0, n):  # @11
            for j in range(i + 1, n):  # @12
                for a in routes[i]:  # @13
                    for b in routes[j]:  # @14
                        if a == b:  # @15
                            link[i][j] = 1  # @16
                            link[j][i] = 1  # @17
        dist = [0] * (n)  # @23
        q = deque()  # @24
        for i in range(0, n):  # @25
            for x in routes[i]:  # @26
                if x == source and dist[i] == 0:  # @27
                    dist[i] = 1  # @28
                    q.append(i)  # @29
        while q:  # @33
            u = q.popleft()  # @34
            for x in routes[u]:  # @35
                if x == target:  # @36
                    return dist[u]  # @37
            for v in range(0, n):  # @40
                if link[u][v] == 1 and dist[v] == 0:  # @41
                    dist[v] = dist[u] + 1  # @42
                    q.append(v)  # @43
        return -1  # @47
# %%
def solve(data, s):
    l,a=data.ints(),data.ints()
    data.check(len(l) <= 8,"线路过多。")
    total=sum(data.range(x,1,7) for x in l)
    data.check(len(a)==total,"站号数量不匹配。")
    for x in a:data.range(x,0,2147483647)
    routes,p=[],0
    for size in l:
        routes.append(a[p:p+size])
        p+=size
    s0,t=data.range(data.num(),0,2147483647),data.range(data.num(),0,2147483647)
    return s.numBusesToDestination(routes,s0,t)
