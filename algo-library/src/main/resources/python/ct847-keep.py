class Solution:  # @4 封装本题解法。
    def minDifference(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        if n <= 4:  # @7
            return 0  # @8
        best = 2000000000  # @10
        small = [0] * (4)  # @11
        large = [0] * (4)  # @12
        small = [1000000000] * 4  # @13
        large = [-1000000000] * 4  # @14
        for i in range(0, n):  # @15
            x = nums[i]  # @16
            y = nums[i]  # @17
            for j in range(0, 4):  # @18
                if x < small[j]:  # @19
                    old = small[j]  # @20
                    small[j] = x  # @21
                    x = old  # @22
                if y > large[j]:  # @24
                    old = large[j]  # @25
                    large[j] = y  # @26
                    y = old  # @27
            span = large[0] - small[0]  # @30
        for k in range(0, 3 + 1):  # @32
            gap = large[3 - k] - small[k]  # @33
            best = min(best, gap)  # @34
        return best  # @36
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,64)
    for z in a:
        data.range(z,-1000000000,1000000000)
    return s.minDifference(a)
