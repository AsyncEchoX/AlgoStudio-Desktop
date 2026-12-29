class Solution:  # @4 封装本题解法。
    def minIncrementForUnique(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        a = nums.copy()  # @7
        a.sort()  # @8
        next = 0  # @9
        total = 0  # @10
        for i in range(0, n):  # @11
            value = max(a[i], next)  # @12
            total += value - a[i]  # @13
            next = value + 1  # @14
        return total  # @16
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,48)
    for z in a:
        data.range(z,0,100)
    return s.minIncrementForUnique(a)
