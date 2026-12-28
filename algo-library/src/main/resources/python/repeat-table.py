class Solution:  # @4 把解法和辅助方法放在同一类中。
    def findLength(self, a: list[int], b: list[int]) -> int:  # @5
        m, n = len(a), len(b)  # @6
        best = 0  # @7
        dp = [0] * (n + 1)  # @8
        for i in range(1, m + 1):  # @9
            for j in range(n, 0, -1):  # @10
                dp[j] = dp[j - 1] + 1 if a[i - 1] == b[j - 1] else 0  # @11
                if dp[j] > best:  # @12
                    best = dp[j]  # @13
        return best  # @17
# %%
def solve(data, s):
    a = data.ints()
    b = data.ints()
    for x in [a, b]:
        data.check(len(x) <= 64, '每行最多 64 项')
        for v in x:
            data.range(v, 0, 100)
    return s.findLength(a, b)
