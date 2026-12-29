class Solution:  # @4 封装本题解法。
    def minSumOfLengths(self, arr: list[int], target: int) -> int:  # @5
        n = len(arr)  # @6
        best = n + 1  # @7
        shortest = [0] * (n + 1)  # @8
        shortest[0] = n + 1  # @9
        left = 0  # @10
        sum = 0  # @11
        for right in range(0, n):  # @12
            sum += arr[right]  # @13
            while sum > target:  # @14
                sum -= arr[left]  # @15
                left += 1  # @16
            shortest[right + 1] = shortest[right]  # @18
            if sum == target:  # @19
                width = right - left + 1  # @20
                best = min(best, shortest[left] + width)  # @21
                shortest[right + 1] = min(shortest[right], width)  # @22
        if best > n:  # @25
            return -1  # @26
        return best  # @28
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,64)
    for z in a:
        data.range(z,1,1000)
    b = data.range(data.num(),1,100000000)
    return s.minSumOfLengths(a, b)
