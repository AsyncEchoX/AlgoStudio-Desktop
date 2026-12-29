class Solution:  # @4 封装本题解法。
    def maxAbsValExpr(self, arr1: list[int], arr2: list[int]) -> int:  # @5
        n = len(arr1)  # @6
        best = 0  # @7
        for p in range(0, 4):  # @8
            x = 1 if (p & 1) == 0 else -1  # @9
            y = 1 if (p & 2) == 0 else -1  # @10
            lo = x * arr1[0] + y * arr2[0]  # @11
            hi = lo  # @12
            for i in range(1, n):  # @13
                value = x * arr1[i] + y * arr2[i] + i  # @14
                lo = min(lo, value)  # @15
                hi = max(hi, value)  # @16
            best = max(best, hi - lo)  # @18
        return best  # @20
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),2,64)
    for z in a:
        data.range(z,-1000000,1000000)
    b = data.ints()
    data.range(len(b),2,64)
    for z in b:
        data.range(z,-1000000,1000000)
    data.check(len(a)==len(b),"数组必须等长。")
    return s.maxAbsValExpr(a, b)
