class Solution:  # @4 把解法和辅助方法放在同一类中。
    def search(self, a: list[int], target: int) -> int:  # @5
        pos = self.lower(a, target, 0, len(a))  # @6
        return pos if pos < len(a) and a[pos] == target else -1  # @7

    def lower(self, a: list[int], target: int, lo: int, hi: int) -> int:  # @9
        if lo == hi:  # @10
            return lo  # @11
        mid = lo + (hi - lo) // 2  # @13
        if a[mid] < target:  # @15
            pos = self.lower(a, target, mid + 1, hi)  # @16
        else:  # @17
            pos = self.lower(a, target, lo, mid)  # @18
        return pos  # @20
# %%
def solve(data, s):
    a = data.ints()
    for i in range(1, len(a)):
        data.check(a[i - 1] <= a[i], '二分查找要求数组按非递减顺序排列。')
    return s.search(a, data.num())
