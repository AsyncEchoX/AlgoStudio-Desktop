class Solution:  # @4 封装本题解法。
    def smallestRangeII(self, nums: list[int], k: int) -> int:  # @5
        n = len(nums)  # @6
        best = 30000  # @7
        for mask in range(0, (1 << n)):  # @8
            low = 20000  # @9
            high = -10000  # @10
            for i in range(0, n):  # @11
                v = nums[i] - k  # @12
                if (mask & (1 << i)) != 0:  # @13
                    v = nums[i] + k  # @14
                low = min(low, v)  # @16
                high = max(high, v)  # @17
            best = min(best, high - low)  # @19
        return best  # @21
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,10)
    for z in a:
        data.range(z,0,10000)
    b = data.range(data.num(),0,10000)
    return s.smallestRangeII(a, b)
