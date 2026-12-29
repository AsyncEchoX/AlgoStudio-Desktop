class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def returnWays(self, n: int) -> int:  # @5
        choose = 1  # @6
        total = 0  # @7
        for r in range(n + 1):  # @8
            if (2 * r - n) % 10 == 0:  # @9
                total += choose  # @10
            if r < n:  # @12
                choose = choose * (n - r) // (r + 1)  # @13
        return total  # @16
# %%
def solve(data, s):
    n = data.num()
    data.check(0 <= n and n <= 50, "n 取值为 0 至 50。")
    return s.returnWays(n)
