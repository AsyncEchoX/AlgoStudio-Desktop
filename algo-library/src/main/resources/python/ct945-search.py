from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def makeConnected(self, n: int, connections: list[list[int]]) -> int:  # @5
        m = len(connections)  # @6
        adj = [[0] * (n) for _ in range(n)]  # @7
        for p in connections:  # @8
            adj[p[0]][p[1]] = 1  # @9
            adj[p[1]][p[0]] = 1  # @10
        seen = [0] * (n)  # @12
        spare = m  # @13
        groups = 0  # @14
        q = deque()  # @15
        for start in range(0, n):  # @16
            if seen[start] == 0:  # @17
                groups += 1  # @18
                seen[start] = 1  # @19
                q.append(start)  # @20
                while q:  # @21
                    u = q.popleft()  # @22
                    for v in range(0, n):  # @23
                        if adj[u][v] == 1 and seen[v] == 0:  # @24
                            seen[v] = 1  # @25
                            spare -= 1  # @26
                            q.append(v)  # @27
        if spare < groups - 1:  # @33
            return -1  # @34
        return groups - 1  # @36
# %%
def solve(data, s):
    n=data.range(data.num(),1,12)
    a=data.grid()
    data.check(len(a)>=0 and len(a)<=32 and (len(a)==0 or len(a[0])==2),"数据尺寸无效。")
    for row in a:
        for x in row: data.range(x,0,n-1)
    seen=set()
    for u,v in a:
        x,y=sorted((u,v))
        data.check(x<y and (x,y) not in seen,"不能有自环或重复连接。")
        seen.add((x,y))
    return s.makeConnected(n,a)
