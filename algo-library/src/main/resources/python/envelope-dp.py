class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maxEnvelopes(self, envelopes: list[list[int]]) -> int:  # @5
        envelopes.sort(key=lambda row: row[0])  # @6
        dp = [0] * (len(envelopes))  # @7
        best = 0  # @8
        for i in range(len(envelopes)):  # @9
            dp[i] = 1  # @10
            for j in range(i):  # @11
                if envelopes[j][0] < envelopes[i][0] and envelopes[j][1] < envelopes[i][1]:  # @12
                    dp[i] = max(dp[i], dp[j] + 1)  # @13
            best = max(best, dp[i])  # @16
        return best  # @18
# %%
def solve(data, s):
    envelopes = data.grid()
    data.check(len(envelopes) <= 40, "最多 40 个信封。")
    for entryIn in envelopes:
        data.check(len(entryIn) == 2 and (1 <= entryIn[0] and entryIn[0] <= 1000000) and (1 <= entryIn[1] and entryIn[1] <= 1000000), "每个信封需要正整数宽度和高度，各不超过一百万。")
    return s.maxEnvelopes(envelopes)
