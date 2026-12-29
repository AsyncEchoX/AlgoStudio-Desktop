class Solution:  # @4 封装本题解法。
    def smallestRangeII(self, nums: list[int], k: int) -> int:  # @5
        n = len(nums)  # @6
        a = nums.copy()  # @7
        a.sort()  # @8
        best = a[n - 1] - a[0]  # @9
        for i in range(1, n):  # @10
            low = min(a[0] + k, a[i] - k)  # @11
            high = max(a[i - 1] + k, a[n - 1] - k)  # @12
            best = min(best, high - low)  # @13
        return best  # @15
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,10)
    for z in a:
        data.range(z,0,10000)
    b = data.range(data.num(),0,10000)
    return s.smallestRangeII(a, b)
