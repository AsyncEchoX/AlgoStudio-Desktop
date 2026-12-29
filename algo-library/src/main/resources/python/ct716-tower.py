class Solution:  # @4 封装本题解法。
    def bestSeqAtIndex(self, height: list[int], weight: list[int]) -> int:  # @5
        n = len(height)  # @6
        order = [0] * n  # @7
        for i in range(0, n):  # @8
            order[i] = i  # @9
        order.sort(key=lambda i: height[i])  # @11
        dp = [0] * (n)  # @12
        best = 0  # @13
        for p in range(0, n):  # @14
            i = order[p]  # @15
            dp[p] = 1  # @16
            for q in range(0, p):  # @17
                j = order[q]  # @18
                fits = height[j] < height[i] and weight[j] < weight[i]  # @19
                if fits:  # @20
                    dp[p] = max(dp[p], dp[q] + 1)  # @21
            best = max(best, dp[p])  # @24
        return best  # @26
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,40)
    for z in a:
        data.range(z,1,1000000)
    b = data.ints()
    data.range(len(b),1,40)
    for z in b:
        data.range(z,1,1000000)
    data.check(len(a)==len(b),"身高和体重必须等长。")
    return s.bestSeqAtIndex(a, b)
