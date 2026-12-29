class Solution:  # @4 封装本题解法。
    def numWays(self, n: int, k: int) -> int:  # @5
        single = k  # @6
        pair = 0  # @7
        for i in range(2, n + 1):  # @8
            changed = (single + pair) * (k - 1)  # @9
            pair = single  # @10
            single = changed  # @11
        return single + pair  # @13
# %%
def solve(data, s):
    a = data.range(data.num(),1,10)
    b = data.range(data.num(),1,8)
    return s.numWays(a, b)
