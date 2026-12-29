class Solution:  # @4 封装本题解法。
    def totalHammingDistance(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        total = 0  # @7
        for bit in range(0, 30):  # @8
            ones = 0  # @9
            for i in range(0, n):  # @10
                ones += (nums[i] >> bit) & 1  # @11
            zeros = n - ones  # @13
            total += ones * zeros  # @14
        return total  # @16
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,48)
    for z in a:
        data.range(z,0,1000000000)
    return s.totalHammingDistance(a)
