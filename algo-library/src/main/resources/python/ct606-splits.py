class Solution:  # @4 封装本题解法。
    def largestSumOfAverages(self, nums: list[int], k: int) -> float:  # @5
        n = len(nums)  # @6
        best = 0.0  # @7
        for mask in range(0, (1 << (n - 1))):  # @8
            if mask.bit_count() < k:  # @9
                left = 0  # @10
                score = 0.0  # @11
                sum = 0.0  # @12
                for i in range(0, n):  # @13
                    sum += nums[i]  # @14
                    if i == n - 1 or (mask & (1 << i)) != 0:  # @15
                        score += sum / (i - left + 1)  # @16
                        left = i + 1  # @17
                        sum = 0.0  # @18
                best = max(best, score)  # @21
        return best  # @24
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,10)
    for z in a:
        data.range(z,1,10000)
    b = data.range(data.num(),1,10)
    data.range(b,1,len(a))
    return s.largestSumOfAverages(a, b)
