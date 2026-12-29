class Solution:  # @4 封装本题解法。
    def validMountainArray(self, arr: list[int]) -> bool:  # @5
        n = len(arr)  # @6
        i = 0  # @7
        while i + 1 < n and arr[i] < arr[i + 1]:  # @8
            i += 1  # @9
        if i == 0 or i == n - 1:  # @11
            return False  # @12
        while i + 1 < n and arr[i] > arr[i + 1]:  # @14
            i += 1  # @15
        return i == n - 1  # @17
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,100)
    for z in a:
        data.range(z,0,10000)
    return s.validMountainArray(a)
