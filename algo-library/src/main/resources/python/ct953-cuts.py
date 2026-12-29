class Solution:  # @4 封装本题解法。
    def maxSumAfterPartitioning(self, arr: list[int], k: int) -> int:  # @5
        n = len(arr)  # @6
        limit = 1 << (n - 1)  # @7
        best = 0  # @8
        for mask in range(0, limit):  # @9
            width = 0  # @10
            peak = 0  # @11
            sum = 0  # @12
            valid = True  # @13
            for i in range(0, n):  # @14
                width += 1  # @15
                if width > k:  # @16
                    valid = False  # @17
                    break  # @18
                peak = max(peak, arr[i])  # @20
                if i == n - 1 or (mask & (1 << i)) != 0:  # @21
                    sum += width * peak  # @22
                    width = 0  # @23
                    peak = 0  # @24
            if valid:  # @27
                best = max(best, sum)  # @28
        return best  # @31
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,12)
    for z in a:
        data.range(z,0,100000000)
    b = data.range(data.num(),1,12)
    data.range(b,1,len(a))
    return s.maxSumAfterPartitioning(a, b)
