class Solution:  # @4 封装本题解法。
    def numSubarraysWithSum(self, nums: list[int], goal: int) -> int:  # @5
        n = len(nums)  # @6
        lo = 0  # @7
        hi = 0  # @8
        a = 0  # @9
        b = 0  # @10
        total = 0  # @11
        for r in range(0, n):  # @12
            a += nums[r]  # @13
            b += nums[r]  # @14
            while lo <= r and a > goal:  # @15
                a -= nums[lo]  # @16
                lo += 1  # @17
            while hi <= r and b >= goal:  # @19
                b -= nums[hi]  # @20
                hi += 1  # @21
            total += hi - lo  # @23
        return total  # @25
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,100)
    for z in a:
        data.range(z,0,1)
    b = data.range(data.num(),0,100)
    data.range(b,0,len(a))
    return s.numSubarraysWithSum(a, b)
