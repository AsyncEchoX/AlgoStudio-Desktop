class Solution:  # @4 封装本题解法。
    def isGoodArray(self, nums: list[int]) -> bool:  # @5
        n = len(nums)  # @6
        g = 0  # @7
        for i in range(0, n):  # @8
            x = nums[i]  # @9
            while x != 0:  # @10
                r = g % x  # @11
                g = x  # @12
                x = r  # @13
            if g == 1:  # @15
                return True  # @16
        return False  # @19
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,64)
    for z in a:
        data.range(z,1,1000000000)
    return s.isGoodArray(a)
