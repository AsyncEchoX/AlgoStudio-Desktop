class Solution:  # @4 封装解法，每次处理一组独立输入。
    def isPowerOfFour(self, n: int) -> bool:  # @5
        positive = n > 0  # @6
        if positive == False:  # @7
            return False  # @8
        while n % 4 == 0:  # @10
            n = n // 4  # @11
        return n == 1  # @13
# %%
def solve(data, s):
    x=data.num()
    return s.isPowerOfFour(x)
