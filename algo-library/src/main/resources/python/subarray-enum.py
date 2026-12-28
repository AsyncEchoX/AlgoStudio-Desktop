class Solution:  # @4 把解法和辅助方法放在同一类中。
    def subarraySum(self, a: list[int], k: int) -> int:  # @5
        ans = 0  # @6
        for l in range(len(a)):  # @7
            subtotal = 0  # @8
            for r in range(l, len(a)):  # @9
                subtotal += a[r]  # @10
                if subtotal == k:  # @11
                    ans += 1  # @12
        return ans  # @16
# %%
def solve(data, s):
    return s.subarraySum(data.ints(), data.num())
