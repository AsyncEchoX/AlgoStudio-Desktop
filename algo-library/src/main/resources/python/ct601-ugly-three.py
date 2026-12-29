class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def nthUglyNumber(self, n: int) -> int:  # @5
        dp = [0] * n  # @6
        dp[0] = 1  # @7
        p2 = 0  # @8
        p3 = 0  # @9
        p5 = 0  # @10
        for i in range(1, n):  # @11
            a = dp[p2] * 2  # @12
            b = dp[p3] * 3  # @13
            c = dp[p5] * 5  # @14
            dp[i] = min(a, min(b, c))  # @15
            if dp[i] == a:  # @16
                p2 += 1  # @17
            if dp[i] == b:  # @19
                p3 += 1  # @20
            if dp[i] == c:  # @22
                p5 += 1  # @23
        return dp[n - 1]  # @26
# %%
def solve(data, s):
    n = data.num()
    data.check(1 <= n and n <= 180, "n 取值为 1 至 180。")
    return s.nthUglyNumber(n)
