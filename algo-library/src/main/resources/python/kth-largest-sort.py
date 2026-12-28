class Solution:  # @4 把解法和辅助方法放在同一类中。
    def findKthLargest(self, a: list[int], k: int) -> int:  # @5
        at = len(a) - k  # @6
        a.sort()  # @7
        return a[at]  # @8
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) > 0, '第 k 大需要非空数组')
    k = data.range(data.num(), 1, len(a))
    return s.findKthLargest(a, k)
