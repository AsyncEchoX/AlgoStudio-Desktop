class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def lastRemaining(self, n: int, m: int) -> int:  # @5
        if n == 1:  # @6
            return 0  # @7
        circle = []  # @9
        for i in range(n):  # @10
            circle.append(i)  # @11
        pos = 0  # @13
        while len(circle) > 1:  # @14
            pos = (pos + m - 1) % len(circle)  # @15
            circle.pop(pos)  # @16
        return circle[0]  # @18
# %%
def solve(data, s):
    n = data.num()
    m = data.num()
    data.check(1 <= n and n <= 96, "n 取值为 1 至 96。")
    data.check(1 <= m and m <= 10000000, "m 取值为 1 至 10000000。")
    return s.lastRemaining(n, m)
