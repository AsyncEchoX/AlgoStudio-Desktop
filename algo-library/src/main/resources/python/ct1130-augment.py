from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def domino(self, m: int, n: int, broken: list[list[int]]) -> int:  # @5
        size = m * n  # @6
        bad = [0] * (size)  # @7
        for p in broken:  # @8
            bad[p[0] * n + p[1]] = 1  # @9
        delta = [-1, 0, 1, 0, -1]  # @11
        mate = [0] * (size)  # @12
        ans = 0  # @13
        for s in range(0, size):  # @14
            if bad[s] == 0 and (s // n + s % n) % 2 == 0:  # @15
                prev = [0] * (size)  # @16
                free = -1  # @17
                q = deque()  # @18
                q.append(s)  # @19
                while q and free < 0:  # @20
                    u = q.popleft()  # @21
                    for d in range(0, 4):  # @22
                        r = u // n + delta[d]  # @23
                        c = u % n + delta[d + 1]  # @24
                        if r >= 0 and r < m and c >= 0 and c < n:  # @25
                            v = r * n + c  # @26
                            if bad[v] == 0 and prev[v] == 0:  # @27
                                prev[v] = u + 1  # @28
                                if mate[v] == 0:  # @29
                                    free = v  # @30
                                    break  # @31
                                q.append(mate[v] - 1)  # @33
                if free >= 0:  # @38
                    while free >= 0:  # @39
                        u = prev[free] - 1  # @40
                        old = mate[u] - 1  # @41
                        mate[u] = free + 1  # @42
                        mate[free] = u + 1  # @43
                        free = old  # @44
                    ans += 1  # @46
        return ans  # @50
# %%
def solve(data, s):
    m=data.range(data.num(),1,6)
    n=data.range(data.num(),1,6)
    b=data.grid()
    data.check(len(b)>=0 and len(b)<=36 and (len(b)==0 or len(b[0])==2),"数据尺寸无效。")
    for row in b:
        for x in row: data.range(x,0,5)
    data.check(len(set(map(tuple,b)))==len(b) and all(i<m and j<n for i,j in b),"坐标越界或重复。")
    return s.domino(m,n,b)
