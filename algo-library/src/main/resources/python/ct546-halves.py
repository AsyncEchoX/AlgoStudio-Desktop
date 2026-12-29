class Solution:  # @4 封装本题解法。
    def splitArraySameAverage(self, nums: list[int]) -> bool:  # @5
        n = len(nums)  # @6
        total = 0  # @7
        for i in range(n):  # @8
            total += nums[i]  # @9
        mid = (n - 1) // 2  # @11
        left = set()  # @12
        for side in range(2):  # @13
            offset = 0 if side == 0 else mid  # @14
            width = mid if side == 0 else n - 1 - mid  # @15
            for mask in range(1, 1 << width):  # @16
                sum = 0  # @17
                for j in range(width):  # @18
                    if (mask & (1 << j)) != 0:  # @19
                        sum += n * nums[offset + j] - total  # @20
                if sum == 0 or (side == 1 and -sum in left):  # @23
                    return True  # @24
                if side == 0:  # @26
                    left.add(sum)  # @27
        return False  # @31
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,14)
    for x in a:
        data.range(x,0,10000)
    return s.splitArraySameAverage(a)
