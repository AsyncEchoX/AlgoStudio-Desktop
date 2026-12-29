class Solution:  # @4 封装本题解法。
    def findLHS(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        best = 0  # @7
        a = nums.copy()  # @8
        a.sort()  # @9
        left = 0  # @10
        for r in range(0, n):  # @11
            while a[r] - a[left] > 1:  # @12
                left += 1  # @13
            if a[r] - a[left] == 1:  # @15
                best = max(best, r - left + 1)  # @16
        return best  # @19
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,60)
    for z in a:
        data.range(z,-1000000000,1000000000)
    return s.findLHS(a)
