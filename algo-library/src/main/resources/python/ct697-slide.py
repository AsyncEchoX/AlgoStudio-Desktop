class Solution:  # @4 封装本题解法。
    def numOfSubarrays(self, nums: list[int], k: int, threshold: int) -> int:  # @5
        n = len(nums)  # @6
        limit = k * threshold  # @7
        total = 0  # @8
        sum = 0  # @9
        for i in range(0, n):  # @10
            sum += nums[i]  # @11
            if i >= k:  # @12
                sum -= nums[i - k]  # @13
            if i + 1 >= k:  # @15
                if sum >= limit:  # @16
                    total += 1  # @17
        return total  # @21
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
