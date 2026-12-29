class Solution:  # @4 封装本题解法。
    def findLHS(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        best = 0  # @7
        count = {}  # @8
        for i in range(0, n):  # @9
            x = nums[i]  # @10
            count[x] = count.get(x, 0) + 1  # @11
        for x in nums:  # @13
            next = count.get(x + 1, 0)  # @14
            if next > 0:  # @15
                best = max(best, count[x] + next)  # @16
        return best  # @19
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,60)
    for z in a:
        data.range(z,-1000000000,1000000000)
    return s.findLHS(a)
