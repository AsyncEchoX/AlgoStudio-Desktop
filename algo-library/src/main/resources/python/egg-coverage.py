class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def superEggDrop(self, k: int, n: int) -> int:  # @5
        if k == 1:  # @6
            return n  # @7
        dp = [0] * (k + 1)  # @9
        moves = 0  # @10
        while dp[k] < n:  # @11
            moves += 1  # @12
            for eggs in range(k, 0, -1):  # @13
                dp[eggs] = min(n, dp[eggs] + dp[eggs - 1] + 1)  # @14
        return moves  # @17
# %%
def solve(data, s):
    k = data.num()
    n = data.num()
    data.check(1 <= k and k <= 20, "k 取值为 1 至 20。")
    data.check(0 <= n and n <= 100000, "n 取值为 0 至 100000。")
    return s.superEggDrop(k, n)
