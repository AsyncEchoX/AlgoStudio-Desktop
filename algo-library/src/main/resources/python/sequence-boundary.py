class Solution:  # @4 把解法和辅助方法放在同一类中。
    def longestConsecutive(self, a: list[int]) -> int:  # @5
        length = {}  # @6
        best = 0  # @7
        for i in range(len(a)):  # @8
            x = a[i]  # @9
            if x in length:  # @10
                continue  # @11
            left = length.get(x - 1, 0)  # @13
            right = length.get(x + 1, 0)  # @14
            size = left + 1 + right  # @15
            length[x] = size  # @16
            length[x - left] = size  # @17
            length[x + right] = size  # @18
            best = max(best, size)  # @19
        return best  # @21
# %%
def solve(data, s):
    return s.longestConsecutive(data.ints())
