class Solution:  # @4 封装本题解法。
    def numOfSubarrays(self, nums: list[int], k: int, threshold: int) -> int:  # @5
        n = len(nums)  # @6
        limit = k * threshold  # @7
        total = 0  # @8
        prefix = [0] * (n + 1)  # @9
        for i in range(0, n):  # @10
            prefix[i + 1] = prefix[i] + nums[i]  # @11
        for i in range(0, n - k + 1):  # @13
            sum = prefix[i + k] - prefix[i]  # @14
            if sum >= limit:  # @15
                total += 1  # @16
        return total  # @19
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,64)
    for z in a:
        data.range(z,1,1000000000)
    b = data.range(data.num(),1,64)
    c = data.range(data.num(),1,1000000000)
    data.range(b,1,len(a))
    return s.numOfSubarrays(a, b, c)
