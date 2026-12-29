class Solution:  # @4 封装本题解法。
    def numSubseq(self, nums: list[int], target: int) -> int:  # @5
        n = len(nums)  # @6
        a = nums.copy()  # @7
        a.sort()  # @8
        mod = 1000000007  # @9
        power = [0] * (n + 1)  # @10
        power[0] = 1  # @11
        for i in range(1, n + 1):  # @12
            power[i] = 2 * power[i - 1] % mod  # @13
        total = 0  # @15
        left = 0  # @16
        right = n - 1  # @17
        while left <= right:  # @18
            if a[left] + a[right] <= target:  # @19
                total = (total + power[right - left]) % mod  # @20
                left += 1  # @21
            else:  # @22
                right -= 1  # @23
        return total  # @26
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,60)
    for z in a:
        data.range(z,1,1000000)
    b = data.range(data.num(),1,2000000)
    return s.numSubseq(a, b)
