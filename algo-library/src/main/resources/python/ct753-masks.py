from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def getMaximumGold(self, grid: list[list[int]]) -> int:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        pos = [0] * (m * n)  # @8
        gold = [0] * (m * n)  # @9
        k = 0  # @10
        for r in range(0, m):  # @11
            for c in range(0, n):  # @12
                if grid[r][c] > 0:  # @13
                    pos[k] = r * n + c  # @14
                    gold[k] = grid[r][c]  # @15
                    k += 1  # @16
        best = 0  # @20
        size = k * (1 << k)  # @21
        value = [0] * (size)  # @22
        q = deque()  # @23
        for i in range(0, k):  # @24
            seed = (1 << i) * k + i  # @25
            value[seed] = gold[i]  # @26
            q.append(seed)  # @27
        while q:  # @29
            id = q.popleft()  # @30
            u = id % k  # @31
            mask = id // k  # @32
            best = max(best, value[id])  # @33
            for v in range(0, k):  # @34
                gap = abs(pos[u] // n - pos[v] // n) + abs(pos[u] % n - pos[v] % n)  # @35
                if gap == 1 and (mask & (1 << v)) == 0:  # @36
                    child = (mask | (1 << v)) * k + v  # @37
                    if value[child] == 0:  # @38
                        value[child] = value[id] + gold[v]  # @39
                        q.append(child)  # @40
        return best  # @45
# %%
def solve(data, s):
    a=data.grid()
    data.check(len(a)>=1 and len(a)<=5,"数据尺寸无效。")
    for row in a:
        for x in row: data.range(x,0,100)
    data.check(len(a[0])<=5 and sum(x>0 for row in a for x in row)<=7,"网格过大。")
    return s.getMaximumGold(a)
