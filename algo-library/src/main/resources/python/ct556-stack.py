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
        stack = []  # @24
        stack.append(first)  # @25
        while stack:  # @26
            state = stack.pop()  # @27
            mask = state // size  # @28
            id = state % size  # @29
            r = id // n  # @30
            c = id % n  # @31
            if grid[r][c] == 2:  # @32
                complete = mask == full  # @33
                gain = 1 if complete else 0  # @34
                total += gain  # @35
                continue  # @36
            for d in range(0, 4):  # @38
                u = r + delta[d]  # @39
                v = c + delta[d + 1]  # @40
                if u >= 0 and u < m and v >= 0 and v < n:  # @41
                    to = u * n + v  # @42
                    if grid[u][v] != -1 and (mask & (1 << to)) == 0:  # @43
                        next = (mask | (1 << to)) * size + to  # @44
                        stack.append(next)  # @45
        return total  # @50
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
