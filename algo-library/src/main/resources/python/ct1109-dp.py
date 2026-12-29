class Solution:  # @4 封装本题解法。
    def findLongestChain(self, pairs: list[list[int]]) -> int:  # @5
        n = len(pairs)  # @6
        a = pairs.copy()  # @7
        a.sort(key=lambda x: x[0])  # @8
        dp = [0] * (n)  # @9
        best = 0  # @10
        for i in range(0, n):  # @11
            dp[i] = 1  # @12
            for j in range(0, i):  # @13
                if a[j][1] < a[i][0]:  # @14
                    dp[i] = max(dp[i], dp[j] + 1)  # @15
            best = max(best, dp[i])  # @18
        return best  # @20
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,40)
    data.range(len(a[0]),2,2)
    for row in a:
        for v in row:
            data.range(v,-1000,1000)
    for row in a: data.check(row[0]<row[1],"数对必须严格递增。")
    return s.findLongestChain(a)
