class Solution:  # @4 封装本题解法。
    def pileBox(self, box: list[list[int]]) -> int:  # @5
        a = box.copy()  # @6
        a.sort(key=lambda v: v[0])  # @7
        dp = [0] * len(a)  # @8
        best = 0  # @9
        for i in range(len(a)):  # @10
            dp[i] = a[i][2]  # @11
            for j in range(i):  # @12
                if all(a[j][k] < a[i][k] for k in range(3)):  # @13
                    dp[i] = max(dp[i], dp[j] + a[i][2])  # @14
            best = max(best, dp[i])  # @17
        return best  # @19
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,14)
    data.range(len(a[0]),3,3)
    for row in a:
        for v in row:
            data.range(v,1,100)
    return s.pileBox(a)
