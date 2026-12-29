class Solution:  # @4 封装本题解法。
    def sumOddLengthSubarrays(self, arr: list[int]) -> int:  # @5
        n = len(arr)  # @6
        total = 0  # @7
        for i in range(0, n):  # @8
            left = i + 1  # @9
            right = n - i  # @10
            times = (left * right + 1) // 2  # @11
            total += arr[i] * times  # @12
        return total  # @14
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,100)
    for z in a:
        data.range(z,1,1000)
    return s.sumOddLengthSubarrays(a)
