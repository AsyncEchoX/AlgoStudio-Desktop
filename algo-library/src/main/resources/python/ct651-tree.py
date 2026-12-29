class Solution:  # @4 封装本题解法。
    def constructArr(self, a: list[int]) -> list[int]:  # @5
        n = len(a)  # @6
        ans = [0] * (n)  # @7
        base = 1  # @8
        while base < n:  # @9
            base *= 2  # @10
        inside = [0] * (2 * base)  # @12
        outside = [0] * (2 * base)  # @13
        for i in range(0, base):  # @14
            inside[base + i] = a[i] if i < n else 1  # @15
        for p in range(base - 1, 1 - 1, -1):  # @17
            inside[p] = inside[2 * p] * inside[2 * p + 1]  # @18
        outside[1] = 1  # @20
        for p in range(1, base):  # @21
            outside[2 * p] = outside[p] * inside[2 * p + 1]  # @22
            outside[2 * p + 1] = outside[p] * inside[2 * p]  # @23
        for i in range(0, n):  # @25
            ans[i] = outside[base + i]  # @26
        return ans  # @28
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),0,18)
    for z in a:
        data.range(z,-9,9)
    return s.constructArr(a)
