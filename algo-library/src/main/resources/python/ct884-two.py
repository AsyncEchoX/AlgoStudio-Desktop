class Solution:  # @4 封装本题解法。
    def kConcatenationMaxSum(self, arr: list[int], k: int) -> int:  # @5
        n = len(arr)  # @6
        mod = 1000000007  # @7
        copies = min(2, k)  # @8
        sum = 0  # @9
        ending = 0  # @10
        best = 0  # @11
        for p in range(0, copies):  # @12
            for i in range(0, n):  # @13
                if p == 0:  # @14
                    sum += arr[i]  # @15
                ending = max(0, ending + arr[i])  # @17
                best = max(best, ending)  # @18
        if k > 2 and sum > 0:  # @21
            best += (k - 2) * sum  # @22
        return best % mod  # @24
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,64)
    for z in a:
        data.range(z,-10000,10000)
    b = data.range(data.num(),1,100000)
    return s.kConcatenationMaxSum(a, b)
