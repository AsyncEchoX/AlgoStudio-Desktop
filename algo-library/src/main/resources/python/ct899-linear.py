class Solution:  # @4 封装本题解法。
    def kthFactor(self, n: int, k: int) -> int:  # @5
        d = 1  # @6
        count = 0  # @7
        while d <= n:  # @8
            remainder = n % d  # @9
            if remainder == 0:  # @10
                count += 1  # @11
                if count == k:  # @12
                    return d  # @13
            d += 1  # @16
        return -1  # @18
# %%
def solve(data, s):
    a = data.range(data.num(),1,1000)
    b = data.range(data.num(),1,1000)
    return s.kthFactor(a, b)
