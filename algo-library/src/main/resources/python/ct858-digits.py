class Solution:  # @4 封装本题解法。
    def preimageSizeFZF(self, k: int) -> int:  # @5
        target = k  # @6
        weight = 1  # @7
        while weight * 5 + 1 <= target:  # @8
            weight = weight * 5 + 1  # @9
        while weight > 0:  # @11
            digit = target // weight  # @12
            if digit >= 5:  # @13
                return 0  # @14
            target %= weight  # @16
            weight = (weight - 1) // 5  # @17
        return 5  # @19
# %%
def solve(data, s):
    a = data.range(data.num(),0,1000000000)
    return s.preimageSizeFZF(a)
