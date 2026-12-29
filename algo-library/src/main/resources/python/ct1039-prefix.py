class Solution:  # @4 封装本题解法。
    def getSumAbsoluteDifferences(self, nums: list[int]) -> list[int]:  # @5
        n = len(nums)  # @6
        ans = [0] * (n)  # @7
        left = 0  # @8
        right = 0  # @9
        for i in range(0, n):  # @10
            right += nums[i]  # @11
        for i in range(0, n):  # @13
            right -= nums[i]  # @14
            a = nums[i] * i - left  # @15
            b = right - nums[i] * (n - i - 1)  # @16
            ans[i] = a + b  # @17
            left += nums[i]  # @18
        return ans  # @20
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,100)
    for z in a:
        data.range(z,1,10000)
    data.check(a==sorted(a),"数组应非递减。")
    return s.getSumAbsoluteDifferences(a)
