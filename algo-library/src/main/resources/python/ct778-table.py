class Solution:  # @4 封装本题解法。
    def canCross(self, stones: list[int]) -> bool:  # @5
        n = len(stones)  # @6
        dp = [[0] * (n + 2) for _ in range(n)]  # @7
        dp[0][0] = 1  # @8
        for i in range(1, n):  # @9
            for j in range(0, i):  # @10
                d = stones[i] - stones[j]  # @11
                if d <= i:  # @12
                    dp[i][d] = dp[j][d - 1] | dp[j][d] | dp[j][d + 1]  # @13
        for d in range(1, n):  # @17
            if dp[n - 1][d] == 1:  # @18
                return True  # @19
        return False  # @22
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),2,32)
    data.check(a[0]==0 and all(x<y for x,y in zip(a,a[1:])),"从零开始且严格递增。")
    return s.canCross(a)
