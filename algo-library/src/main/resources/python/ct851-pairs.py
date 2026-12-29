class Solution:  # @4 封装本题解法。
    def maxAbsValExpr(self, arr1: list[int], arr2: list[int]) -> int:  # @5
        n = len(arr1)  # @6
        best = 0  # @7
        for i in range(0, n - 1):  # @8
            for j in range(i + 1, n):  # @9
                a = abs(arr1[i] - arr1[j])  # @10
                b = abs(arr2[i] - arr2[j])  # @11
                score = a + b + j - i  # @12
                best = max(best, score)  # @13
        return best  # @16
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
