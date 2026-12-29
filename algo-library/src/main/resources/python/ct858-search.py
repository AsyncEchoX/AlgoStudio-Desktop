class Solution:  # @4 封装本题解法。
    def preimageSizeFZF(self, k: int) -> int:  # @5
        target = k  # @6
        lo = 0  # @7
        hi = target  # @8
        while lo <= hi:  # @9
            mid = (lo + hi) // 2  # @10
            q = mid  # @11
            zeros = 0  # @12
            while q > 0:  # @13
                zeros += q  # @14
                q //= 5  # @15
            if zeros == target:  # @17
                return 5  # @18
            if zeros < target:  # @20
                lo = mid + 1  # @21
            else:  # @22
                hi = mid - 1  # @23
        return 0  # @26
# %%
def solve(data, s):
    a = data.range(data.num(),0,1000000000)
    return s.preimageSizeFZF(a)
