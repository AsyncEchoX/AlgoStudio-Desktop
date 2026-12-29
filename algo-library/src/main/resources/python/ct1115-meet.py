class Solution:  # @4 封装本题解法。
    def validMountainArray(self, arr: list[int]) -> bool:  # @5
        n = len(arr)  # @6
        l = 0  # @7
        r = n - 1  # @8
        while l + 1 < n and arr[l + 1] > arr[l]:  # @9
            l += 1  # @10
        while r > 0 and arr[r - 1] > arr[r]:  # @12
            r -= 1  # @13
        moved = l > 0 and r < n - 1  # @15
        return moved and l == r  # @16
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,100)
    for z in a:
        data.range(z,0,10000)
    return s.validMountainArray(a)
