class Solution:  # @4 封装本题解法。
    def integerReplacement(self, n: int) -> int:  # @5
        bit = (1 << (n.bit_length() - 1)) >> 1  # @6
        cost = 0  # @7
        after = 1  # @8
        while bit > 0:  # @9
            odd = 2 + min(cost, after)  # @10
            if (n & bit) == 0:  # @11
                cost += 1  # @12
                after = odd  # @13
            else:  # @14
                cost = odd  # @15
                after += 1  # @16
            bit >>= 1  # @18
        return cost  # @20
# %%
def solve(data, s):
    a = data.range(data.num(),1,2147483647)
    return s.integerReplacement(a)
