class Solution:  # @4 封装本题解法。
    def countTriplets(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        freq = {}  # @7
        for i in range(0, n):  # @8
            for j in range(0, n):  # @9
                mask = nums[i] & nums[j]  # @10
                freq[mask] = freq.get(mask, 0) + 1  # @11
        total = 0  # @14
        for i in range(0, n):  # @15
            add = 0  # @16
            for mask in freq:  # @17
                if (mask & nums[i]) == 0:  # @18
                    add += freq[mask]  # @19
            total += add  # @22
        return total  # @24
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,64)
    for z in a:
        data.range(z,0,65535)
    return s.countTriplets(a)
