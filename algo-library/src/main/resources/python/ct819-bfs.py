from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def shortestPathLength(self, n: int, edges: list[list[int]]) -> int:  # @5
        size = 1 << n  # @6
        d = [[0] * (n) for _ in range(n)]  # @7
        for e in edges:  # @8
            a = e[0]  # @9
            b = e[1]  # @10
            if a != b:  # @11
                d[a][b] = 1  # @12
                d[b][a] = 1  # @13
        dist = [[0] * (n) for _ in range(size)]  # @16
        q = deque()  # @17
        for i in range(0, n):  # @18
            dist[1 << i][i] = 1  # @19
            q.append((1 << i) * n + i)  # @20
        while q:  # @22
            id = q.popleft()  # @23
            seen = id // n  # @24
            v = id % n  # @25
            steps = dist[seen][v] - 1  # @26
            if seen == size - 1:  # @27
                return steps  # @28
            for u in range(0, n):  # @30
                if d[v][u] == 1:  # @31
                    next = seen | (1 << u)  # @32
                    if dist[next][u] == 0:  # @33
                        dist[next][u] = steps + 2  # @34
                        q.append(next * n + u)  # @35
        return -1  # @40
# %%
def solve(data, s):
    n=data.range(data.num(),1,6)
    e=data.grid()
    data.check(len(e)>=0 and len(e)<=18 and (len(e)==0 or len(e[0])==2),"数据尺寸无效。")
    for row in e:
        for x in row: data.range(x,0,n-1)
    return s.shortestPathLength(n,e)
