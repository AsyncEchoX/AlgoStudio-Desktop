class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def lastRemaining(self, n: int, m: int) -> int:  # @5
        survivor = 0  # @6
        for size in range(2, n + 1):  # @7
            survivor = (survivor + m) % size  # @8
        return survivor  # @10
# %%
def solve(data, s):
    n = data.num()
    m = data.num()
    data.check(1 <= n and n <= 96, "n 取值为 1 至 96。")
    data.check(1 <= m and m <= 10000000, "m 取值为 1 至 10000000。")
    return s.lastRemaining(n, m)
