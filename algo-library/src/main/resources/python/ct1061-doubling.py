class Solution:  # @4 封装本题解法。
    def runningSum(self, nums: list[int]) -> list[int]:  # @5
        n = len(nums)  # @6
        ans = nums.copy()  # @7
        width = 1  # @8
        while width < n:  # @9
            for i in range(n - 1, width - 1, -1):  # @10
                ans[i] += ans[i - width]  # @11
            width *= 2  # @13
        return ans  # @15
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,100)
    for z in a:
        data.range(z,-1000000,1000000)
    return s.runningSum(a)
