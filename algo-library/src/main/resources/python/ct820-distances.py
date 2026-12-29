from collections import deque  # @- 引入支持首尾常数时间操作的队列。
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
        for root in range(0, n):  # @18
            dist = [0] * (n)  # @19
            dist[root] = 1  # @20
            q = deque()  # @21
            q.append(root)  # @22
            while q:  # @23
                u = q.popleft()  # @24
                for v in adj[u]:  # @25
                    if dist[v] == 0:  # @26
                        dist[v] = dist[u] + 1  # @27
                        ans[root] += dist[v] - 1  # @28
                        q.append(v)  # @29
        return ans  # @34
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
