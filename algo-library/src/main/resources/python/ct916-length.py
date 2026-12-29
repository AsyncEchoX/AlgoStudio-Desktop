class Solution:  # @4 封装本题解法。
    def minSubarray(self, nums: list[int], p: int) -> int:  # @5
        n = len(nums)  # @6
        sum = 0  # @7
        for i in range(0, n):  # @8
            sum += nums[i]  # @9
        if sum % p == 0:  # @11
            return 0  # @12
        for width in range(1, n):  # @14
            removed = 0  # @15
            for i in range(0, width):  # @16
                removed += nums[i]  # @17
            for left in range(0, n - width + 1):  # @19
                if left > 0:  # @20
                    removed += nums[left + width - 1] - nums[left - 1]  # @21
                if (sum - removed) % p == 0:  # @23
                    return width  # @24
        return -1  # @28
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,64)
    for z in a:
        data.range(z,1,1000000000)
    b = data.range(data.num(),1,1000000000)
    return s.minSubarray(a, b)
