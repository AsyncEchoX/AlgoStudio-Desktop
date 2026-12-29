class Solution:  # @4 封装本题解法。
    def constructArr(self, a: list[int]) -> list[int]:  # @5
        n = len(a)  # @6
        ans = [0] * (n)  # @7
        left = 1  # @8
        for i in range(0, n):  # @9
            ans[i] = left  # @10
            left *= a[i]  # @11
        right = 1  # @13
        for i in range(n - 1, 0 - 1, -1):  # @14
            ans[i] *= right  # @15
            right *= a[i]  # @16
        return ans  # @18
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),0,18)
    for z in a:
        data.range(z,-9,9)
    return s.constructArr(a)
