class Solution:  # @4 封装本题解法。
    def maxTurbulenceSize(self, arr: list[int]) -> int:  # @5
        n = len(arr)  # @6
        best = 1  # @7
        left = 0  # @8
        prev = 0  # @9
        for i in range(1, n):  # @10
            sign = (arr[i] > arr[i - 1]) - (arr[i] < arr[i - 1])  # @11
            if sign == 0:  # @12
                left = i  # @13
            else:  # @14
                if sign == prev:  # @15
                    left = i - 1  # @16
            prev = sign  # @19
            best = max(best, i - left + 1)  # @20
        return best  # @22
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,64)
    for z in a:
        data.range(z,0,1000000000)
    return s.maxTurbulenceSize(a)
