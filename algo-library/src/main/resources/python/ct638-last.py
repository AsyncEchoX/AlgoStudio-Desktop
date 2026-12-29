class Solution:  # @4 封装本题解法。
    def combinationSum4(self, nums: list[int], target: int) -> int:  # @5
        n = len(nums)  # @6
        dp = [0] * (target + 1)  # @7
        dp[0] = 1  # @8
        for s in range(1, target + 1):  # @9
            for i in range(0, n):  # @10
                x = nums[i]  # @11
                if x <= s:  # @12
                    dp[s] += dp[s - x]  # @13
        return dp[target]  # @17
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,8)
    for z in a:
        data.range(z,1,100)
    b = data.range(data.num(),1,25)
    data.check(len(set(a))==len(a),"候选数必须不同。")
    return s.combinationSum4(a, b)
