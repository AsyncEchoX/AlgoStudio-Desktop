class Solution:  # @4 封装本题解法。
    def numSubarraysWithSum(self, nums: list[int], goal: int) -> int:  # @5
        n = len(nums)  # @6
        freq = [0] * (n + 1)  # @7
        freq[0] = 1  # @8
        sum = 0  # @9
        total = 0  # @10
        for i in range(0, n):  # @11
            sum += nums[i]  # @12
            if sum >= goal:  # @13
                total += freq[sum - goal]  # @14
            freq[sum] += 1  # @16
        return total  # @18
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,100)
    for z in a:
        data.range(z,0,1)
    b = data.range(data.num(),0,100)
    data.range(b,0,len(a))
    return s.numSubarraysWithSum(a, b)
