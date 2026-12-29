class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def isUgly(self, n: int) -> bool:  # @5
        if n <= 0:  # @6
            return False  # @7
        primes = [2, 3, 5]  # @9
        for prime in primes:  # @10
            while n % prime == 0:  # @11
                n = n // prime  # @12
        return n == 1  # @15
# %%
def solve(data, s):
    n = data.num()
    data.check(-2147483648 <= n and n <= 2147483647, "n 取值为 -2147483648 至 2147483647。")
    return s.isUgly(n)
