class Solution:  # @4 封装本题解法。
    def maxRotateFunction(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        sum = 0  # @7
        score = 0  # @8
        for i in range(0, n):  # @9
            sum += nums[i]  # @10
            score += nums[i] * i  # @11
        best = score  # @13
        for k in range(1, n):  # @14
            last = nums[n - k]  # @15
            score += sum - n * last  # @16
            best = max(best, score)  # @17
        return best  # @19
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,48)
    for z in a:
        data.range(z,-100,100)
    return s.maxRotateFunction(a)
