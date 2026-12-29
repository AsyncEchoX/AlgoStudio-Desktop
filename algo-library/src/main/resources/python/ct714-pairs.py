class Solution:  # @4 封装本题解法。
    def totalHammingDistance(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        total = 0  # @7
        for i in range(0, n):  # @8
            for j in range(i + 1, n):  # @9
                diff = nums[i] ^ nums[j]  # @10
                while diff != 0:  # @11
                    diff &= diff - 1  # @12
                    total += 1  # @13
        return total  # @17
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,48)
    for z in a:
        data.range(z,0,1000000000)
    return s.totalHammingDistance(a)
