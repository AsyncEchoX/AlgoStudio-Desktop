class Solution:  # @4 封装本题解法。
    def countNumbersWithUniqueDigits(self, n: int) -> int:  # @5
        total = 1  # @6
        fact = [0] * (n + 1)  # @7
        fact[0] = 1  # @8
        for i in range(1, n + 1):  # @9
            fact[i] = fact[i - 1] * i  # @10
        for mask in range(1, 1024):  # @12
            size = mask.bit_count()  # @13
            if size <= n:  # @14
                ways = fact[size]  # @15
                if (mask & 1) != 0:  # @16
                    ways -= fact[size - 1]  # @17
                total += ways  # @19
        return total  # @22
# %%
def solve(data, s):
    a = data.range(data.num(),0,8)
    return s.countNumbersWithUniqueDigits(a)
