class Solution:  # @4 封装本题解法。
    def runningSum(self, nums: list[int]) -> list[int]:  # @5
        n = len(nums)  # @6
        ans = [0] * (n)  # @7
        sum = 0  # @8
        for i in range(0, n):  # @9
            sum += nums[i]  # @10
            ans[i] = sum  # @11
        return ans  # @13
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,100)
    for z in a:
        data.range(z,-1000000,1000000)
    return s.runningSum(a)
