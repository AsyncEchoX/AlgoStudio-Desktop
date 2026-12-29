class Solution:  # @4 封装解法，每次处理一组独立输入。
    def sumOfDistancesInTree(self, n: int, edges: list[list[int]]) -> list[int]:  # @5
        m = len(edges)  # @6
        adj = []  # @7
        for i in range(0, n):  # @8
            adj.append([])  # @9
        for i in range(0, m):  # @11
            a = edges[i][0]  # @12
            b = edges[i][1]  # @13
            adj[a].append(b)  # @14
            adj[b].append(a)  # @15
        ans = [0] * (n)  # @17
        parent = [0] * (n)  # @18
        parent[0] = -1  # @19
        order = [0] * (n)  # @20
        used = 1  # @21
        for i in range(0, n):  # @22
            u = order[i]  # @23
            for v in adj[u]:  # @24
                if v != parent[u]:  # @25
                    parent[v] = u  # @26
                    order[used] = v  # @27
                    used += 1  # @28
        size = [0] * (n)  # @32
        size = [1] * n  # @33
        for i in range(1, n):  # @34
            v = order[n - i]  # @35
            size[parent[v]] += size[v]  # @36
            ans[0] += size[v]  # @37
        for i in range(1, n):  # @39
            v = order[i]  # @40
            ans[v] = ans[parent[v]] + n - 2 * size[v]  # @41
        return ans  # @43
# %%
def solve(data, s):
    n=data.range(data.num(),1,12)
    e=data.grid()
    data.check(len(e)>=0 and len(e)<=11 and (len(e)==0 or len(e[0])==2),"数据尺寸无效。")
    for row in e:
        for x in row: data.range(x,0,n-1)
    data.check(len(e) == n-1,"树的边数不符。")
    seen=[True]+[False]*(n-1)
    for i in range(n):
        for a,b in e: seen[a]=seen[b]=seen[a] or seen[b]
    data.check(all(seen),"树必须连通。")
    return s.sumOfDistancesInTree(n,e)
