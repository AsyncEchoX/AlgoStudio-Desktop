class Solution:  # @4 封装本题解法。
    def findLengthOfShortestSubarray(self, arr: list[int]) -> int:  # @5
        n = len(arr)  # @6
        right = n - 1  # @7
        while right > 0 and arr[right - 1] <= arr[right]:  # @8
            right -= 1  # @9
        if right == 0:  # @11
            return 0  # @12
        best = right  # @14
        for left in range(0, n):  # @15
            if left > 0 and arr[left] < arr[left - 1]:  # @16
                break  # @17
            while right < n and arr[right] < arr[left]:  # @19
                right += 1  # @20
            removed = right - left - 1  # @22
            best = min(best, removed)  # @23
        return best  # @25
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,64)
    for z in a:
        data.range(z,0,1000000000)
    return s.findLengthOfShortestSubarray(a)
