class Solution:  # @4 封装本题解法。
    def numberOfSubarrays(self, nums: list[int], k: int) -> int:  # @5
        n = len(nums)  # @6
        pos = [0] * (n + 2)  # @7
        pos[0] = -1  # @8
        count = 0  # @9
        for i in range(0, n):  # @10
            if nums[i] % 2 == 1:  # @11
                count += 1  # @12
                pos[count] = i  # @13
        pos[count + 1] = n  # @16
        total = 0  # @17
        for i in range(1, count - k + 1 + 1):  # @18
            left = pos[i] - pos[i - 1]  # @19
            right = pos[i + k] - pos[i + k - 1]  # @20
            total += left * right  # @21
        return total  # @23
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,64)
    for z in a:
        data.range(z,1,1000000)
    b = data.range(data.num(),1,64)
    data.range(b,1,len(a))
    return s.numberOfSubarrays(a, b)
