class Solution:  # @4 封装本题解法。
    def getSumAbsoluteDifferences(self, nums: list[int]) -> list[int]:  # @5
        n = len(nums)  # @6
        ans = [0] * (n)  # @7
        for i in range(1, n):  # @8
            ans[0] += nums[i] - nums[0]  # @9
        for i in range(1, n):  # @11
            gap = nums[i] - nums[i - 1]  # @12
            delta = (2 * i - n) * gap  # @13
            ans[i] = ans[i - 1] + delta  # @14
        return ans  # @16
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,100)
    for z in a:
        data.range(z,1,10000)
    data.check(a==sorted(a),"数组应非递减。")
    return s.getSumAbsoluteDifferences(a)
