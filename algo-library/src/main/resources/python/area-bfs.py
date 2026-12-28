from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def maxAreaOfIsland(self, a: list[list[int]]) -> int:  # @5
        m = len(a)  # @6
        n = 0 if m == 0 else len(a[0])  # @- 没有任何行时列数为 0，先检查行数再读取第一行。
        d = [-1, 0, 1, 0, -1]  # @7
        ans = 0  # @8
        for i in range(m):  # @9
            for j in range(n):  # @10
                if a[i][j] != 1:  # @11
                    continue  # @- 跳过本轮剩余代码，进入下一轮。
                q = deque()  # @12
                a[i][j] = 0  # @13
                q.append(i * n + j)  # @14
                size = 0  # @15
                while q:  # @16
                    p = q.popleft()  # @17
                    r, c = p // n, p % n  # @18
                    size += 1  # @19
                    for k in range(4):  # @20
                        x, y = r + d[k], c + d[k + 1]  # @21
                        if x >= 0 and x < m and y >= 0 and y < n and a[x][y] == 1:  # @22
                            a[x][y] = 0  # @23
                            q.append(x * n + y)  # @24
                ans = max(ans, size)  # @28
        return ans  # @31
# %%
def solve(data, s):
    a = data.grid()
    data.check(len(a) <= 16, '最多 16 行')
    for row in a:
        data.check(len(row) <= 16, '最多 16 列')
        for x in row:
            data.check(x == 0 or x == 1, '地图只允许填写 0 或 1')
    return s.maxAreaOfIsland(a)
