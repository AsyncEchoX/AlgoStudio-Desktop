class Solution:  # @4 封装本题解法。
    def maxRotateFunction(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        best = 0  # @7
        for k in range(0, n):  # @8
            score = 0  # @9
            for i in range(0, n):  # @10
                pos = (i + k) % n  # @11
                score += nums[i] * pos  # @12
            if k == 0 or score > best:  # @14
                best = score  # @15
        return best  # @18
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,48)
    for z in a:
        data.range(z,-100,100)
    return s.maxRotateFunction(a)
