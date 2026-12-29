class Solution:  # @4 封装本题解法。
    def consecutiveNumbersSum(self, n: int) -> int:  # @5
        ways = 0  # @6
        k = 1  # @7
        while k * (k + 1) <= 2 * n:  # @8
            rest = n - k * (k - 1) // 2  # @9
            if rest % k == 0:  # @10
                ways += 1  # @11
            k += 1  # @13
        return ways  # @15
# %%
def solve(data, s):
    return s.consecutiveNumbersSum(data.range(data.num(),1,1000000))
