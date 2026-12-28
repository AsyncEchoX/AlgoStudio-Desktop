class Solution:  # @4 把解法和辅助方法放在同一类中。
    def climbStairs(self, n: int) -> int:  # @5
        previous, current = 0, 1  # @6
        for i in range(1, n + 1):  # @7
            next = previous + current  # @8
            previous = current  # @9
            current = next  # @10
        return current  # @12
# %%
def solve(data, s):
    return s.climbStairs(data.range(data.num(), 0, 45))
