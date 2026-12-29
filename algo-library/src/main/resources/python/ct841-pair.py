class Solution:  # @4 封装本题解法。
    def numOfWays(self, n: int) -> int:  # @5
        mod = 1000000007  # @6
        same = 6  # @7
        diff = 6  # @8
        for i in range(1, n):  # @9
            x = (3 * same + 2 * diff) % mod  # @10
            y = (2 * same + 2 * diff) % mod  # @11
            same = x  # @12
            diff = y  # @13
        return (same + diff) % mod  # @15
# %%
def solve(data, s):
    a = data.range(data.num(),1,5000)
    return s.numOfWays(a)
