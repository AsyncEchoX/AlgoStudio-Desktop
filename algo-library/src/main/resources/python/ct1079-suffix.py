class Solution:  # @4 封装本题解法。
    def maxChunksToSorted(self, arr: list[int]) -> int:  # @5
        n = len(arr)  # @6
        low = [0] * (n)  # @7
        low[n - 1] = arr[n - 1]  # @8
        for i in range(n - 2, 0 - 1, -1):  # @9
            low[i] = min(arr[i], low[i + 1])  # @10
        high = arr[0]  # @12
        count = 1  # @13
        for i in range(1, n):  # @14
            if high <= low[i]:  # @15
                count += 1  # @16
            high = max(high, arr[i])  # @18
        return count  # @20
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,100)
    for z in a:
        data.range(z,0,100000000)
    return s.maxChunksToSorted(a)
