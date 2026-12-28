class Solution:  # @4 把解法和辅助方法放在同一类中。
    def maxValue(self, weight: list[int], value: list[int], cap: int) -> int:  # @5
        dp = [0] * (cap + 1)  # @6
        for i in range(len(weight)):  # @7
            w, v = weight[i], value[i]  # @8
            for c in range(w, cap + 1):  # @9
                keep = dp[c]  # @10
                take = dp[c - w] + v  # @11
                dp[c] = max(keep, take)  # @12
        return dp[cap]  # @15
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
