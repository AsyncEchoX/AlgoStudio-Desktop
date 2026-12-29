class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def isPowerOfTwo(self, n: int) -> bool:  # @5
        if n <= 0:  # @6
            return False  # @7
        while n % 2 == 0:  # @9
            n = n // 2  # @10
        return n == 1  # @12
# %%
def solve(data, s):
    n = data.num()
    data.check(-2147483648 <= n and n <= 2147483647, "n 取值为 -2147483648 至 2147483647。")
    return s.isPowerOfTwo(n)
