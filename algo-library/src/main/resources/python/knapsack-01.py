class Solution:  # @4 把解法和辅助方法放在同一类中。
    def maxValue(self, weight: list[int], value: list[int], cap: int) -> int:  # @5
        n = len(weight)  # @6
        dp = [[0] * (cap + 1) for _ in range(n + 1)]  # @7
        for i in range(1, n + 1):  # @8
            w, v = weight[i - 1], value[i - 1]  # @9
            for c in range(cap + 1):  # @10
                skip = dp[i - 1][c]  # @11
                if w > c:  # @12
                    dp[i][c] = skip  # @13
                else:  # @14
                    take = dp[i - 1][c - w] + v  # @15
                    dp[i][c] = max(skip, take)  # @16
        chosen = []  # @20
        c = cap  # @21
        i = n  # @22
        while i > 0:  # @23
            if dp[i][c] > dp[i - 1][c]:  # @24
                chosen.append(i - 1)  # @25
                c -= weight[i - 1]  # @26
            i -= 1  # @28
        return dp[n][cap]  # @30
# %%
def solve(data, s):
    w = data.ints()
    value = data.ints()
    cap = data.range(data.num(), 0, 24)
    data.check(len(w) == len(value) and len(w) <= 10, '重量和价值数组应等长，至多 10 项')
    for x in w:
        data.range(x, 1, 10000000)
    for x in value:
        data.range(x, 0, 10000000)
    return s.maxValue(w, value, cap)
