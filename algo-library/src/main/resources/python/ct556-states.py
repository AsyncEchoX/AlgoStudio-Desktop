from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def uniquePathsIII(self, grid: list[list[int]]) -> int:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        size = m * n  # @8
        full = 0  # @9
        start = 0  # @10
        for r in range(0, m):  # @11
            for c in range(0, n):  # @12
                if grid[r][c] != -1:  # @13
                    full |= 1 << (r * n + c)  # @14
                if grid[r][c] == 1:  # @16
                    start = r * n + c  # @17
        delta = [-1, 0, 1, 0, -1]  # @21
        first = (1 << start) * size + start  # @22
        total = 0  # @23
        ways = {}  # @24
        ways[first] = 1  # @25
        q = deque()  # @26
        q.append(first)  # @27
        while q:  # @28
            state = q.popleft()  # @29
            count = ways[state]  # @30
            mask = state // size  # @31
            id = state % size  # @32
            r = id // n  # @33
            c = id % n  # @34
            if grid[r][c] == 2:  # @35
                complete = mask == full  # @36
                gain = count if complete else 0  # @37
                total += gain  # @38
                continue  # @39
            for d in range(0, 4):  # @41
                u = r + delta[d]  # @42
                v = c + delta[d + 1]  # @43
                if u >= 0 and u < m and v >= 0 and v < n:  # @44
                    to = u * n + v  # @45
                    if grid[u][v] != -1 and (mask & (1 << to)) == 0:  # @46
                        next = (mask | (1 << to)) * size + to  # @47
                        if next not in ways:  # @48
                            q.append(next)  # @49
                        ways[next] = ways.get(next, 0) + count  # @51
        return total  # @56
# %%
def solve(data, s):
    a = data.grid()
    data.check(1 <= len(a) <= 9 and len(a[0]) <= 9, "网格尺寸无效。")
    for row in a:
        for x in row:
            data.range(x, -1, 2)
    flat = [x for row in a for x in row]
    data.check(len(flat) <= 9 and flat.count(1) == flat.count(2) == 1, "最多九格，起点和终点各一个。")
    return s.uniquePathsIII(a)
