class Solution:  # @4 封装本题解法。
    def findMaxAverage(self, nums: list[int], k: int) -> float:  # @5
        n = len(nums)  # @6
        prefix = [0] * (n + 1)  # @7
        for i in range(0, n):  # @8
            prefix[i + 1] = prefix[i] + nums[i]  # @9
        best = prefix[k]  # @11
        for r in range(k + 1, n + 1):  # @12
            sum = prefix[r] - prefix[r - k]  # @13
            best = max(best, sum)  # @14
        return float(best) / k  # @16
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) > 0, '数组必须非空')
    return s.findMaxAverage(a, data.range(data.num(), 1, len(a)))
