class Solution:  # @4 封装本题解法。
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:  # @5
        n = len(nums)  # @6
        ans = [0] * (n)  # @7
        a = nums.copy()  # @8
        a.sort()  # @9
        for i in range(0, n):  # @10
            lo = 0  # @11
            hi = n  # @12
            while lo < hi:  # @13
                mid = (lo + hi) // 2  # @14
                if a[mid] < nums[i]:  # @15
                    lo = mid + 1  # @16
                else:  # @17
                    hi = mid  # @18
            ans[i] = lo  # @21
        return ans  # @23
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),2,64)
    for z in a:
        data.range(z,0,100)
    return s.smallerNumbersThanCurrent(a)
