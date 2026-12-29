from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def swimInWater(self, grid: list[list[int]]) -> int:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        delta = [-1, 0, 1, 0, -1]  # @8
        size = m * n  # @9
        lo = max(grid[0][0], grid[m - 1][n - 1])  # @10
        hi = size - 1  # @11
        while lo < hi:  # @12
            mid = (lo + hi) // 2  # @13
            seen = [0] * (size)  # @14
            seen[0] = 1  # @15
            q = deque()  # @16
            q.append(0)  # @17
            while q:  # @18
                id = q.popleft()  # @19
                r = id // n  # @20
                c = id % n  # @21
                for d in range(0, 4):  # @22
                    u = r + delta[d]  # @23
                    v = c + delta[d + 1]  # @24
                    if u >= 0 and u < m and v >= 0 and v < n:  # @25
                        next = u * n + v  # @26
                        if seen[next] == 0 and grid[u][v] <= mid:  # @27
                            seen[next] = 1  # @28
                            q.append(next)  # @29
            if seen[size - 1] == 1:  # @34
                hi = mid  # @35
            else:  # @37
                lo = mid + 1  # @38
        return lo  # @41
# %%
def solve(data, s):
    a=data.grid()
    data.check(len(a)>=1 and len(a)<=5,"数据尺寸无效。")
    for row in a:
        for x in row: data.range(x,0,24)
    data.check(len(a) == len(a[0]),"矩阵必须为方阵。")
    data.check(sorted(x for row in a for x in row)==list(range(len(a)**2)),"高度必须组成排列。")
    return s.swimInWater(a)
