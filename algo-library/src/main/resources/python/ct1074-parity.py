class Solution:  # @4 封装本题解法。
    def numOfSubarrays(self, arr: list[int]) -> int:  # @5
        n = len(arr)  # @6
        mod = 1000000007  # @7
        bit = 0  # @8
        odd = 0  # @9
        for i in range(0, n):  # @10
            bit ^= arr[i] & 1  # @11
            odd += bit  # @12
        even = n + 1 - odd  # @14
        return even * odd % mod  # @15
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,100)
    for z in a:
        data.range(z,1,100)
    return s.numOfSubarrays(a)
