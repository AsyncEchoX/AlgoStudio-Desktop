from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def movingCount(self, m: int, n: int, k: int) -> int:  # @5
        board = [[0] * n for _ in range(m)]  # @6
        for r in range(0, m):  # @7
            for c in range(0, n):  # @8
                sum = r // 10 + r % 10 + c // 10 + c % 10  # @9
                board[r][c] = -1 if sum > k else 0  # @10
        delta = [-1, 0, 1, 0, -1]  # @13
        q = deque()  # @14
        board[0][0] = 1  # @15
        q.append(0)  # @16
        total = 1  # @17
        while q:  # @18
            id = q.popleft()  # @19
            for p in range(0, 4):  # @20
                r = id // n + delta[p]  # @21
                c = id % n + delta[p+1]  # @22
                if 0 <= r < m and 0 <= c < n and board[r][c] == 0:  # @23
                    board[r][c] = 1  # @24
                    q.append(r * n + c)  # @25
                    total += 1  # @26
        return total  # @30
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) == 3, "请输入行数、列数和数位和上限。")
    return s.movingCount(data.range(a[0], 1, 12), data.range(a[1], 1, 12), data.range(a[2], 0, 20))
