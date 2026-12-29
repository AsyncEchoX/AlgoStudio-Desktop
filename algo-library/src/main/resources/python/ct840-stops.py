from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def numBusesToDestination(self, routes: list[list[int]], source: int, target: int) -> int:  # @5
        n = len(routes)  # @6
        if source == target:  # @7
            return 0  # @8
        index = {}  # @10
        for i in range(0, n):  # @11
            for x in routes[i]:  # @12
                index.setdefault(x, []).append(i)  # @13
        used = [0] * (n)  # @16
        dist = {}  # @17
        dist[source] = 0  # @18
        q = deque()  # @19
        q.append(source)  # @20
        while q:  # @21
            u = q.popleft()  # @22
            count = dist[u]  # @23
            if u == target:  # @24
                return count  # @25
            for i in index.get(u, []):  # @27
                if used[i] == 0:  # @28
                    used[i] = 1  # @29
                    for v in routes[i]:  # @30
                        if v not in dist:  # @31
                            dist[v] = count + 1  # @32
                            q.append(v)  # @33
        return -1  # @39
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
