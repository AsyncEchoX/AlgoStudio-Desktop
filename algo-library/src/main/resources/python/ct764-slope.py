class Solution:  # @4 封装本题解法。
    def minMoves2(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        lo = nums[0]  # @7
        hi = nums[0]  # @8
        for x in nums:  # @9
            lo = min(lo, x)  # @10
            hi = max(hi, x)  # @11
        while lo < hi:  # @13
            mid = lo + (hi - lo) // 2  # @14
            count = 0  # @15
            for x in nums:  # @16
                if x <= mid:  # @17
                    count += 1  # @18
            if 2 * count >= n:  # @21
                hi = mid  # @22
            else:  # @23
                lo = mid + 1  # @24
        total = 0  # @27
        for i in range(0, n):  # @28
            total += abs(lo - nums[i])  # @29
        return total  # @31
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,48)
    return s.minMoves2(a)
