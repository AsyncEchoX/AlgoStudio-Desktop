class Solution:  # @4 封装本题解法。
    def maxWidthRamp(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        order = [0] * n  # @7
        for i in range(0, n):  # @8
            order[i] = i  # @9
        order.sort(key=lambda i: (nums[i], i))  # @11
        first = n  # @12
        best = 0  # @13
        for k in range(0, n):  # @14
            j = order[k]  # @15
            if first < j:  # @16
                best = max(best, j - first)  # @17
            first = min(first, j)  # @19
        return best  # @21
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),2,100)
    for z in a:
        data.range(z,0,50000)
    return s.maxWidthRamp(a)
