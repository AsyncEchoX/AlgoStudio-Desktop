class Solution:  # @4 封装本题解法。
    def sumOddLengthSubarrays(self, arr: list[int]) -> int:  # @5
        n = len(arr)  # @6
        total = 0  # @7
        count = [0] * (2)  # @8
        sums = [0] * (2)  # @9
        count[0] = 1  # @10
        prefix = 0  # @11
        for end in range(1, n + 1):  # @12
            prefix += arr[end - 1]  # @13
            side = end % 2  # @14
            other = 1 - side  # @15
            total += prefix * count[other] - sums[other]  # @16
            count[side] += 1  # @17
            sums[side] += prefix  # @18
        return total  # @20
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,100)
    for z in a:
        data.range(z,1,1000)
    return s.sumOddLengthSubarrays(a)
