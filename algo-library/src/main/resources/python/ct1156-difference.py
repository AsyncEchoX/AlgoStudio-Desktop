class Solution:  # @4 封装本题解法。
    def tallestBillboard(self, rods: list[int]) -> int:  # @5
        n = len(rods)  # @6
        sum = 0  # @7
        for i in range(0, n):  # @8
            sum += rods[i]  # @9
        dp = [0] * (sum + 1)  # @11
        for d in range(1, sum + 1):  # @12
            dp[d] = -1  # @13
        used = 0  # @15
        for i in range(0, n):  # @16
            x = rods[i]  # @17
            next = dp.copy()  # @18
            for d in range(0, used + 1):  # @19
                if dp[d] >= 0:  # @20
                    next[d + x] = max(next[d + x], dp[d])  # @21
                    gap = abs(d - x)  # @22
                    height = dp[d] + min(d, x)  # @23
                    next[gap] = max(next[gap], height)  # @24
            used += x  # @27
            dp = next  # @28
        return dp[0]  # @30
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,14)
    for z in a:
        data.range(z,1,1000)
    data.check(sum(a)<=5000,"总长度不超过五千。")
    return s.tallestBillboard(a)
