class Solution:  # @4 封装本题解法。
    def countTriplets(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        limit = 1  # @7
        for v in nums:  # @8
            while limit <= v:  # @9
                limit *= 2  # @10
        sup = [0] * (limit)  # @13
        for i in range(0, n):  # @14
            sup[nums[i]] += 1  # @15
        bit = 1  # @17
        while bit < limit:  # @18
            for mask in range(0, limit):  # @19
                if (mask & bit) == 0:  # @20
                    sup[mask] += sup[mask | bit]  # @21
            covered = sup[0]  # @24
            bit *= 2  # @25
        even = 0  # @27
        odd = 0  # @28
        for mask in range(0, limit):  # @29
            c = sup[mask]  # @30
            ways = c * c * c  # @31
            if mask.bit_count() % 2 == 0:  # @32
                even += ways  # @33
            else:  # @34
                odd += ways  # @35
        return even - odd  # @38
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,64)
    for z in a:
        data.range(z,0,65535)
    return s.countTriplets(a)
