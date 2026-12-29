class Solution:  # @4 封装本题解法。
    def isPowerOfThree(self, n):  # @5
        if n <= 0:  # @6
            return False  # @7
        while n % 3 == 0:  # @9
            n //= 3  # @10
        return n == 1  # @12
# %%
def solve(data, s):
    return s.isPowerOfThree(data.num())
