class Solution:  # @4 封装本题解法。
    def minMoves2(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        a = nums.copy()  # @7
        a.sort()  # @8
        left = 0  # @9
        right = n - 1  # @10
        total = 0  # @11
        while left < right:  # @12
            gap = a[right] - a[left]  # @13
            total += gap  # @14
            left += 1  # @15
            right -= 1  # @16
        return total  # @18
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,48)
    return s.minMoves2(a)
