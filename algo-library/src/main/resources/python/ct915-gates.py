from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def wallsAndGates(self, rooms: list[list[int]]) -> list[list[int]]:  # @5
        m = len(rooms)  # @6
        n = len(rooms[0])  # @7
        delta = [-1, 0, 1, 0, -1]  # @8
        q = deque()  # @9
        for r in range(0, m):  # @10
            for c in range(0, n):  # @11
                if rooms[r][c] == 0:  # @12
                    q.append(r * n + c)  # @13
        while q:  # @17
            id = q.popleft()  # @18
            r = id // n  # @19
            c = id % n  # @20
            for d in range(0, 4):  # @21
                u = r + delta[d]  # @22
                v = c + delta[d + 1]  # @23
                if u >= 0 and u < m and v >= 0 and v < n:  # @24
                    if rooms[u][v] == 2147483647:  # @25
                        rooms[u][v] = rooms[r][c] + 1  # @26
                        q.append(u * n + v)  # @27
        return rooms  # @32
# %%
def solve(data, s):
    a=data.grid()
    data.check(len(a)>=1 and len(a)<=6,"数据尺寸无效。")
    for row in a:
        for x in row: data.range(x,-1,2147483647)
    data.check(len(a[0]) <= 6,"列数过多。")
    for row in a:data.check(all(x<=0 or x==2147483647 for x in row),"房间标记无效。")
    return s.wallsAndGates(a)
