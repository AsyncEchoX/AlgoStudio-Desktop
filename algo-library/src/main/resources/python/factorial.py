class Solution:  # @4 把解法和辅助方法放在同一类中。
    def factorial(self, n: int) -> int:  # @5
        if n == 0:  # @6
            return 1  # @7
        smaller = self.factorial(n - 1)  # @9
        result = n * smaller  # @10
        return result  # @11
# %%
def solve(data, s):
    return s.factorial(data.range(data.num(), 0, 20))
