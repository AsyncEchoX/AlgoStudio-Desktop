class Solution:  # @4 把解法和辅助方法放在同一类中。
    def search(self, a: list[int], target: int) -> int:  # @5
        for i in range(len(a)):  # @6
            if a[i] == target:  # @7
                return i  # @8
        return -1  # @11
# %%
def solve(data, s):
    return s.search(data.ints(), data.num())
