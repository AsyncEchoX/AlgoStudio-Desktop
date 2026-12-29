class Solution:  # @4 封装本题解法。
    def consecutiveNumbersSum(self, n: int) -> int:  # @5
        x = n  # @6
        while x % 2 == 0:  # @7
            x //= 2  # @8
        ways = 1  # @10
        p = 3  # @11
        while p * p <= x:  # @12
            power = 0  # @13
            while x % p == 0:  # @14
                x //= p  # @15
                power += 1  # @16
            ways *= power + 1  # @18
            p += 2  # @19
        if x > 1:  # @21
            ways *= 2  # @22
        return ways  # @24
# %%
def solve(data, s):
    return s.consecutiveNumbersSum(data.range(data.num(),1,1000000))
