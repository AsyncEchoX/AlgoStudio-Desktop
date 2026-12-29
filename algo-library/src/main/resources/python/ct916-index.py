class Solution:  # @4 封装本题解法。
    def minSubarray(self, nums: list[int], p: int) -> int:  # @5
        n = len(nums)  # @6
        sum = 0  # @7
        for i in range(0, n):  # @8
            sum += nums[i]  # @9
        rem = sum % p  # @11
        if rem == 0:  # @12
            return 0  # @13
        last = {}  # @15
        last[0] = 0  # @16
        cur = 0  # @17
        best = n  # @18
        for end in range(1, n + 1):  # @19
            cur = (cur + nums[end - 1]) % p  # @20
            need = (cur - rem + p) % p  # @21
            if need in last:  # @22
                start = last[need]  # @23
                best = min(best, end - start)  # @24
            last[cur] = end  # @26
        return -1 if best == n else best  # @28
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,64)
    for z in a:
        data.range(z,1,1000000000)
    b = data.range(data.num(),1,1000000000)
    return s.minSubarray(a, b)
