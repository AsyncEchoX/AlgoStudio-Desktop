class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findCriticalAndPseudoCriticalEdges(self, n: int, edges: list[list[int]]) -> list[list[int]]:  # @5
        m = len(edges)  # @6
        critical = []  # @7
        optional = []  # @8
        inf = 100000000000  # @9
        best = inf  # @10
        common = 0  # @11
        either = 0  # @12
        for mask in range(0, 1 << m):  # @13
            if mask.bit_count() == n - 1:  # @14
                parent = [0] * (n)  # @15
                for i in range(0, n):  # @16
                    parent[i] = i  # @17
                used = 0  # @19
                cost = 0  # @20
                for id in range(0, m):  # @21
                    if (mask & (1 << id)) != 0:  # @22
                        u = edges[id][0]  # @23
                        while parent[u] != u:  # @24
                            u = parent[u]  # @25
                        v = edges[id][1]  # @27
                        while parent[v] != v:  # @28
                            v = parent[v]  # @29
                        if u != v:  # @31
                            parent[u] = v  # @32
                            used += 1  # @33
                            cost += edges[id][2]  # @34
                if used == n - 1:  # @38
                    if cost < best:  # @39
                        best = cost  # @40
                        common = mask  # @41
                        either = mask  # @42
                    if cost == best:  # @44
                        common &= mask  # @45
                        either |= mask  # @46
        for i in range(0, m):  # @51
            if (common & (1 << i)) != 0:  # @52
                critical.append(i)  # @53
            else:  # @55
                if (either & (1 << i)) != 0:  # @56
                    optional.append(i)  # @57
        return [critical, optional]  # @61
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
