class Solution:  # @4 把解法和辅助方法放在同一类中。
    def firstMissingPositive(self, a: list[int]) -> int:  # @5
        n = len(a)  # @6
        for i in range(n):  # @7
            if a[i] <= 0 or a[i] > n:  # @8
                a[i] = n + 1  # @9
        for i in range(n):  # @12
            x = abs(a[i])  # @13
            if x <= n:  # @14
                a[x - 1] = -abs(a[x - 1])  # @15
        for i in range(n):  # @18
            if a[i] > 0:  # @19
                return i + 1  # @20
        return n + 1  # @23
# %%
def solve(data, s):
    return s.firstMissingPositive(data.ints())
