class Solution:  # @4 封装本题解法。
    def isPowerOfThree(self, n):  # @5
        if n <= 0:  # @6
            return False  # @7
        limit = 1162261467  # @9
        rest = limit % n  # @10
        return rest == 0  # @11
# %%
def solve(data, s):
    return s.isPowerOfThree(data.num())
