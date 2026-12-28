class Solution:  # @4 把解法和辅助方法放在同一类中。
    def longestConsecutive(self, a: list[int]) -> int:  # @5
        best, span = 0, 0  # @6
        a.sort()  # @7
        for i in range(len(a)):  # @8
            if i > 0 and a[i] == a[i - 1]:  # @9
                continue  # @10
            span = span + 1 if i > 0 and a[i] - a[i - 1] == 1 else 1  # @12
            best = max(best, span)  # @13
        return best  # @15
# %%
def solve(data, s):
    return s.longestConsecutive(data.ints())
