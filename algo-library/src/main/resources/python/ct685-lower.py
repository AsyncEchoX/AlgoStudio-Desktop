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
        for r in range(0, n):  # @16
            lo = 0  # @17
            hi = r + 1  # @18
            while lo < hi:  # @19
                mid = (lo + hi) // 2  # @20
                if a[mid] + a[r] <= target:  # @21
                    lo = mid + 1  # @22
                else:  # @23
                    hi = mid  # @24
            ways = power[r]  # @27
            if lo <= r:  # @28
                ways = (ways - power[r - lo] + mod) % mod  # @29
            total = (total + ways) % mod  # @31
        return total  # @33
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,60)
    for z in a:
        data.range(z,1,1000000)
    b = data.range(data.num(),1,2000000)
    return s.numSubseq(a, b)
