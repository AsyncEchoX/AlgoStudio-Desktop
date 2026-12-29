class Solution:  # @4 封装本题解法。
    def numDupDigitsAtMostN(self, n: int) -> int:  # @5
        digits = str(n)  # @6
        m = len(digits)  # @7
        repeat = 1 << 10  # @8
        dp = [[0] * (2) for _ in range(repeat + 1)]  # @9
        dp[0][1] = 1  # @10
        for i in range(0, m):  # @11
            top = int(digits[i])  # @12
            next = [[0] * (2) for _ in range(repeat + 1)]  # @13
            for mask in range(0, repeat + 1):  # @14
                for tight in range(0, 1 + 1):  # @15
                    count = dp[mask][tight]  # @16
                    if count > 0:  # @17
                        bound = top if tight == 1 else 9  # @18
                        for d in range(0, bound + 1):  # @19
                            dest = mask  # @20
                            if mask != repeat and (mask != 0 or d != 0):  # @21
                                bit = 1 << d  # @22
                                dest = repeat if (mask & bit) != 0 else mask | bit  # @23
                            equal = 1 if tight == 1 and d == top else 0  # @25
                            next[dest][equal] += count  # @26
            dp = next  # @31
        return dp[repeat][0] + dp[repeat][1]  # @33
# %%
def solve(data, s):
    a = data.range(data.num(),1,1000000000)
    return s.numDupDigitsAtMostN(a)
