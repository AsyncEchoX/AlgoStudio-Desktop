class Solution:  # @4 封装本题解法。
    def checkPerfectNumber(self, num: int) -> bool:  # @5
        rest = num  # @6
        sigma = 1  # @7
        for p in range(2, int(num ** 0.5) + 1):  # @8
            if rest % p == 0:  # @9
                power = 1  # @10
                part = 1  # @11
                while rest % p == 0:  # @12
                    rest //= p  # @13
                    power *= p  # @14
                    part += power  # @15
                sigma *= part  # @17
        if rest > 1:  # @20
            sigma *= rest + 1  # @21
        return sigma == 2 * num  # @23
# %%
def solve(data, s):
    return s.checkPerfectNumber(data.range(data.num(),1,10000000))
