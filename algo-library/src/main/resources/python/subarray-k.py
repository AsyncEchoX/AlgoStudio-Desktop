class Solution:  # @4 把解法和辅助方法放在同一类中。
    def subarraySum(self, a: list[int], k: int) -> int:  # @5
        freq = {}  # @6
        freq[0] = 1  # @7
        subtotal = 0  # @8
        ans = 0  # @9
        for i in range(len(a)):  # @10
            subtotal += a[i]  # @11
            hits = freq.get(subtotal - k, 0)  # @12
            ans += hits  # @13
            freq[subtotal] = freq.get(subtotal, 0) + 1  # @14
        return ans  # @16
# %%
def solve(data, s):
    return s.subarraySum(data.ints(), data.num())
