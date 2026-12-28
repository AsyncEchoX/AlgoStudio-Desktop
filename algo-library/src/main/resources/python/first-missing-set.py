class Solution:  # @4 把解法和辅助方法放在同一类中。
    def firstMissingPositive(self, a: list[int]) -> int:  # @5
        seen = set()  # @6
        for i in range(len(a)):  # @7
            if a[i] > 0:  # @8
                seen.add(a[i])  # @9
        x = 1  # @12
        while x in seen:  # @13
            x += 1  # @14
        return x  # @16
# %%
def solve(data, s):
    return s.firstMissingPositive(data.ints())
