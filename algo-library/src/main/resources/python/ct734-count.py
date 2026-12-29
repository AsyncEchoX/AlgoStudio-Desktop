class Solution:  # @4 封装本题解法。
    def numberOfSubarrays(self, nums: list[int], k: int) -> int:  # @5
        n = len(nums)  # @6
        freq = [0] * (n + 1)  # @7
        freq[0] = 1  # @8
        odd = 0  # @9
        total = 0  # @10
        for i in range(0, n):  # @11
            odd += nums[i] % 2  # @12
            if odd >= k:  # @13
                total += freq[odd - k]  # @14
            freq[odd] += 1  # @16
        return total  # @18
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,64)
    for z in a:
        data.range(z,1,1000000)
    b = data.range(data.num(),1,64)
    data.range(b,1,len(a))
    return s.numberOfSubarrays(a, b)
