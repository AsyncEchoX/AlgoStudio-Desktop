class Solution:  # @4 封装本题解法。
    def maxValueAfterReverse(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        original = 0  # @7
        if n == 1:  # @8
            return 0  # @9
        low = -100000  # @11
        high = 100000  # @12
        gain = 0  # @13
        for i in range(1, n):  # @14
            a = nums[i - 1]  # @15
            b = nums[i]  # @16
            cost = abs(a - b)  # @17
            original += cost  # @18
            gain = max(gain, abs(nums[0] - b) - cost)  # @19
            gain = max(gain, abs(nums[n - 1] - a) - cost)  # @20
            low = max(low, min(a, b))  # @21
            high = min(high, max(a, b))  # @22
        gain = max(gain, 2 * (low - high))  # @24
        return original + gain  # @25
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,48)
    for z in a:
        data.range(z,-100000,100000)
    return s.maxValueAfterReverse(a)
