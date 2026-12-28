class Solution:  # @4 把解法和辅助方法放在同一类中。
    def fib(self, n: int) -> int:  # @5
        memo = [0] * (n + 1)  # @6
        memo[:] = [-1] * len(memo)  # @7
        memo[0] = 0  # @8
        if n >= 1:  # @9
            memo[1] = 1  # @10
        result = self.calc(n, memo)  # @12
        return result  # @13

    def calc(self, i: int, memo: list[int]) -> int:  # @16
        if memo[i] >= 0:  # @17
            return memo[i]  # @18
        a = self.calc(i - 1, memo)  # @20
        b = self.calc(i - 2, memo)  # @21
        memo[i] = a + b  # @22
        return memo[i]  # @23
# %%
def solve(data, s):
    return s.fib(data.range(data.num(), 0, 30))
