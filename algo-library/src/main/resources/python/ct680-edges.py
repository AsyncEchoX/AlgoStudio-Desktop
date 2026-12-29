class Solution:  # @4 封装本题解法。
    def maxValueAfterReverse(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        original = 0  # @7
        for i in range(1, n):  # @8
            original += abs(nums[i] - nums[i - 1])  # @9
        best = original  # @11
        for l in range(0, n):  # @12
            for r in range(l, n):  # @13
                value = original  # @14
                if l > 0:  # @15
                    value += abs(nums[l - 1] - nums[r]) - abs(nums[l - 1] - nums[l])  # @16
                if r + 1 < n:  # @18
                    value += abs(nums[r + 1] - nums[l]) - abs(nums[r + 1] - nums[r])  # @19
                best = max(best, value)  # @21
        return best  # @24
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,48)
    for z in a:
        data.range(z,-100000,100000)
    return s.maxValueAfterReverse(a)
