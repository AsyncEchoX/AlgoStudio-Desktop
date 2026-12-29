from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def countComponents(self, n: int, edges: list[list[int]]) -> int:  # @5
        groups = 0  # @6
        adj = []  # @7
        for i in range(0, n):  # @8
            adj.append([])  # @9
        for e in edges:  # @11
            adj[e[0]].append(e[1])  # @12
            adj[e[1]].append(e[0])  # @13
        seen = [0] * (n)  # @15
        q = deque()  # @16
        for s in range(0, n):  # @17
            if seen[s] == 0:  # @18
                groups += 1  # @19
                seen[s] = 1  # @20
                q.append(s)  # @21
                while q:  # @22
                    u = q.popleft()  # @23
                    for v in adj[u]:  # @24
                        if seen[v] == 0:  # @25
                            seen[v] = 1  # @26
                            q.append(v)  # @27
        return groups  # @33
# %%
def solve(data, s):
    n=data.range(data.num(),1,16)
    e=data.grid()
    data.check(len(e)>=0 and len(e)<=48 and (len(e)==0 or len(e[0])==2),"数据尺寸无效。")
    for row in e:
        for x in row: data.range(x,0,n-1)
    return s.countComponents(n,e)
