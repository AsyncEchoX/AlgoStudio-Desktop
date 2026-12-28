class Solution:  # @4 把解法和辅助方法放在同一类中。
    def climbStairs(self, n: int) -> int:  # @5
        memo = [0] * (n + 1)  # @6
        ways = self.count(n, memo)  # @7
        return ways  # @8

    def count(self, i: int, memo: list[int]) -> int:  # @10
        if i <= 1:  # @11
            memo[i] = 1  # @12
        elif memo[i] == 0:  # @13
            left = self.count(i - 1, memo)  # @14
            right = self.count(i - 2, memo)  # @15
            memo[i] = left + right  # @16
        return memo[i]  # @18
# %%
def solve(data, s):
    return s.climbStairs(data.range(data.num(), 0, 45))
