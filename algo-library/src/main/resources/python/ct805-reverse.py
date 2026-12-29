from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def leadsToDestination(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:  # @5
        m = len(edges)  # @6
        remain = [0] * (n)  # @7
        safe = [0] * (n)  # @8
        for i in range(0, m):  # @9
            remain[edges[i][0]] += 1  # @10
        if remain[destination] > 0:  # @12
            return False  # @13
        q = deque()  # @15
        safe[destination] = 1  # @16
        q.append(destination)  # @17
        while q:  # @18
            v = q.popleft()  # @19
            for i in range(0, m):  # @20
                if edges[i][1] == v:  # @21
                    u = edges[i][0]  # @22
                    remain[u] -= 1  # @23
                    if remain[u] == 0:  # @24
                        safe[u] = 1  # @25
                        q.append(u)  # @26
        return safe[source] == 1  # @31
# %%
def solve(data, s):
    n=data.range(data.num(),1,9)
    e=data.grid()
    data.check(len(e)>=0 and len(e)<=24 and (len(e)==0 or len(e[0])==2),"数据尺寸无效。")
    for row in e:
        for x in row: data.range(x,0,n-1)
    a=data.range(data.num(),0,n-1)
    b=data.range(data.num(),0,n-1)
    return s.leadsToDestination(n,e,a,b)
