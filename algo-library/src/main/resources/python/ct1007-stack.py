class Solution:  # @4 封装本题解法。
    def maxWidthRamp(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        stack = [0] * (n)  # @7
        top = 0  # @8
        for i in range(0, n):  # @9
            if top == 0 or nums[i] < nums[stack[top - 1]]:  # @10
                stack[top] = i  # @11
                top += 1  # @12
        best = 0  # @15
        for j in range(n - 1, 0 - 1, -1):  # @16
            while top > 0 and nums[stack[top - 1]] <= nums[j]:  # @17
                top -= 1  # @18
                i = stack[top]  # @19
                best = max(best, j - i)  # @20
        return best  # @23
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),2,100)
    for z in a:
        data.range(z,0,50000)
    return s.maxWidthRamp(a)
