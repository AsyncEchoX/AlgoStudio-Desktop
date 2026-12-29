from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def numIslands2(self, m: int, n: int, positions: list[list[int]]) -> list[int]:  # @5
        turns = len(positions)  # @6
        out = [0] * (turns)  # @7
        delta = [-1, 0, 1, 0, -1]  # @8
        land = [[0] * (n) for _ in range(m)]  # @9
        q = deque()  # @10
        for t in range(0, turns):  # @11
            land[positions[t][0]][positions[t][1]] = 1  # @12
            seen = [[0] * (n) for _ in range(m)]  # @13
            count = 0  # @14
            for i in range(0, m):  # @15
                for j in range(0, n):  # @16
                    if land[i][j] == 1 and seen[i][j] == 0:  # @17
                        count += 1  # @18
                        seen[i][j] = 1  # @19
                        q.append(i * n + j)  # @20
                        while q:  # @21
                            id = q.popleft()  # @22
                            r = id // n  # @23
                            c = id % n  # @24
                            for d in range(0, 4):  # @25
                                u = r + delta[d]  # @26
                                v = c + delta[d + 1]  # @27
                                if u >= 0 and u < m and v >= 0 and v < n:  # @28
                                    if land[u][v] == 1 and seen[u][v] == 0:  # @29
                                        seen[u][v] = 1  # @30
                                        q.append(u * n + v)  # @31
            out[t] = count  # @39
        return out  # @41
# %%
def solve(data, s):
    m,n=data.range(data.num(),1,5),data.range(data.num(),1,5)
    a=data.grid()
    data.check(1<=len(a)<=12 and len(a[0])==2,"需要坐标对。")
    for r,c in a:
        data.range(r,0,m-1)
        data.range(c,0,n-1)
    return s.numIslands2(m,n,a)
