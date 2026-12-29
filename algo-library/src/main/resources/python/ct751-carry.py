class Solution:  # @4 封装本题解法。
    def minIncrementForUnique(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        size = 100 + n  # @7
        freq = [0] * (size)  # @8
        total = 0  # @9
        for i in range(0, n):  # @10
            freq[nums[i]] += 1  # @11
        for v in range(0, size - 1):  # @13
            if freq[v] > 1:  # @14
                extra = freq[v] - 1  # @15
                freq[v] = 1  # @16
                freq[v + 1] += extra  # @17
                total += extra  # @18
        return total  # @21
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,48)
    for z in a:
        data.range(z,0,100)
    return s.minIncrementForUnique(a)
