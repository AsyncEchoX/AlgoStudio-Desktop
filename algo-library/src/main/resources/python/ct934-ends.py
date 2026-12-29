class Solution:  # @4 封装本题解法。
    def maxTurbulenceSize(self, arr: list[int]) -> int:  # @5
        n = len(arr)  # @6
        best = 1  # @7
        up = 1  # @8
        down = 1  # @9
        for i in range(1, n):  # @10
            if arr[i] > arr[i - 1]:  # @11
                up = down + 1  # @12
                down = 1  # @13
            else:  # @14
                if arr[i] < arr[i - 1]:  # @15
                    down = up + 1  # @16
                else:  # @17
                    down = 1  # @18
                up = 1  # @20
            best = max(best, max(up, down))  # @22
        return best  # @24
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,64)
    for z in a:
        data.range(z,0,1000000000)
    return s.maxTurbulenceSize(a)
