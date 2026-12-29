class Solution:  # @4 封装本题解法。
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:  # @5
        n = len(nums)  # @6
        ans = [0] * (n)  # @7
        less = [0] * (102)  # @8
        for i in range(0, n):  # @9
            p = nums[i] + 1  # @10
            less[p] += 1  # @11
        for x in range(1, 101 + 1):  # @13
            less[x] += less[x - 1]  # @14
        for i in range(0, n):  # @16
            ans[i] = less[nums[i]]  # @17
        return ans  # @19
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),2,64)
    for z in a:
        data.range(z,0,100)
    return s.smallerNumbersThanCurrent(a)
