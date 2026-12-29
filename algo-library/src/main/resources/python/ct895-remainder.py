class Solution:  # @4 封装本题解法。
    def minDays(self, n: int) -> int:  # @5
        days = 0  # @6
        values = set()  # @7
        a = n  # @8
        while a > 1:  # @9
            b = a  # @10
            while b > 1:  # @11
                values.add(b)  # @12
                b //= 3  # @13
            a //= 2  # @15
        dp = {}  # @17
        dp[0] = 0  # @18
        dp[1] = 1  # @19
        for x in sorted(values):  # @20
            two = x % 2 + 1 + dp[x // 2]  # @21
            three = x  # @22
            if x >= 3:  # @23
                three = x % 3 + 1 + dp[x // 3]  # @24
            days = min(two, three)  # @26
            dp[x] = days  # @27
        return dp[n]  # @29
# %%
def solve(data, s):
    a = data.range(data.num(),1,2000000000)
    return s.minDays(a)
