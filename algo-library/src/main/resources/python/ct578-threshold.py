from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def minimumEffortPath(self, heights: list[list[int]]) -> int:  # @5
        m = len(heights)  # @6
        n = len(heights[0])  # @7
        delta = [-1, 0, 1, 0, -1]  # @8
        low = 0  # @9
        high = 0  # @10
        for r in range(0, m):  # @11
            for c in range(0, n):  # @12
                high = max(high, heights[r][c])  # @13
        while low < high:  # @16
            mid = (low + high) // 2  # @17
            seen = [[0] * (n) for _ in range(m)]  # @18
            seen[0][0] = 1  # @19
            q = deque()  # @20
            q.append(0)  # @21
            while q:  # @22
                id = q.popleft()  # @23
                r = id // n  # @24
                c = id % n  # @25
                for d in range(0, 4):  # @26
                    u = r + delta[d]  # @27
                    v = c + delta[d + 1]  # @28
                    if u >= 0 and u < m and v >= 0 and v < n:  # @29
                        diff = abs(heights[r][c] - heights[u][v])  # @30
                        if diff <= mid and seen[u][v] == 0:  # @31
                            seen[u][v] = 1  # @32
                            q.append(u * n + v)  # @33
            if seen[m-1][n-1] == 1:  # @38
                high = mid  # @39
            else:  # @41
                low = mid + 1  # @42
        return low  # @45
# %%
def solve(data, s):
    a = data.grid()
    data.check(1 <= len(a) <= 5 and len(a[0]) <= 5, "网格尺寸无效。")
    for row in a:
        for x in row:
            data.range(x, 1, 100)
    return s.minimumEffortPath(a)
