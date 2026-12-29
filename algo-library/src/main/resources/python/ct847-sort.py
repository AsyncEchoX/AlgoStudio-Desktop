class Solution:  # @4 封装本题解法。
    def minDifference(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        if n <= 4:  # @7
            return 0  # @8
        best = 2000000000  # @10
        a = nums.copy()  # @11
        a.sort()  # @12
        for left in range(0, 3 + 1):  # @13
            right = n - 4 + left  # @14
            gap = a[right] - a[left]  # @15
            best = min(best, gap)  # @16
        return best  # @18
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,64)
    for z in a:
        data.range(z,-1000000000,1000000000)
    return s.minDifference(a)
