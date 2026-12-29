class Solution:  # @4 封装本题解法。
    def numOfSubarrays(self, arr: list[int]) -> int:  # @5
        n = len(arr)  # @6
        mod = 1000000007  # @7
        odd = 0  # @8
        even = 0  # @9
        total = 0  # @10
        for i in range(0, n):  # @11
            if (arr[i] & 1) == 1:  # @12
                old = odd  # @13
                odd = even + 1  # @14
                even = old  # @15
            else:  # @16
                even += 1  # @17
            total = (total + odd) % mod  # @19
        return total  # @21
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,100)
    for z in a:
        data.range(z,1,100)
    return s.numOfSubarrays(a)
