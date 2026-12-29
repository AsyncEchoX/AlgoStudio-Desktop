class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findCriticalAndPseudoCriticalEdges(self, n: int, edges: list[list[int]]) -> list[list[int]]:  # @5
        m = len(edges)  # @6
        critical = []  # @7
        optional = []  # @8
        inf = 100000000000  # @9
        order = [0] * m  # @10
        for i in range(0, m):  # @11
            order[i] = i  # @12
        order.sort(key=lambda i: edges[i][2])  # @14
        base = 0  # @15
        avoid = [0] * m  # @16
        force = [0] * m  # @17
        for trial in range(0, 2 * m + 1):  # @18
            ban = trial - 1 if trial <= m else -1  # @19
            fix = trial - m - 1 if trial > m else -1  # @20
            parent = [0] * (n)  # @21
            for i in range(0, n):  # @22
                parent[i] = i  # @23
            used = 0  # @25
            cost = 0  # @26
            if fix >= 0:  # @27
                parent[edges[fix][0]] = edges[fix][1]  # @28
                used = 1  # @29
                cost = edges[fix][2]  # @30
            for id in order:  # @32
                if id != ban and id != fix:  # @33
                    u = edges[id][0]  # @34
                    while parent[u] != u:  # @35
                        u = parent[u]  # @36
                    v = edges[id][1]  # @38
                    while parent[v] != v:  # @39
                        v = parent[v]  # @40
                    if u != v:  # @42
                        parent[u] = v  # @43
                        used += 1  # @44
                        cost += edges[id][2]  # @45
            if used != n - 1:  # @49
                cost = inf  # @50
            if trial == 0:  # @52
                base = cost  # @53
            else:  # @55
                if ban >= 0:  # @56
                    avoid[ban] = cost  # @57
                else:  # @59
                    force[fix] = cost  # @60
        for i in range(0, m):  # @64
            if avoid[i] > base:  # @65
                critical.append(i)  # @66
            else:  # @68
                if force[i] == base:  # @69
                    optional.append(i)  # @70
        return [critical, optional]  # @74
# %%
def solve(data, s):
    n=data.range(data.num(),2,6)
    a=data.grid()
    data.check(len(a)>=1 and len(a)<=9 and (len(a)==0 or len(a[0])==3),"数据尺寸无效。")
    for row in a:
        for x in row: data.range(x,0,2147483647)
    seen=[True]+[False]*(n-1)
    for x,y,w in a:data.check(x<n and y<n and x!=y and w>0,"无效的边。")
    for i in range(n):
        for x,y,w in a:seen[x]=seen[y]=seen[x] or seen[y]
    data.check(all(seen),"图不连通。")
    return s.findCriticalAndPseudoCriticalEdges(n,a)
