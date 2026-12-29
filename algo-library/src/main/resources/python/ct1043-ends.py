class Solution:  # @4 封装本题解法。
    def sortTransformedArray(self, nums: list[int], a: int, b: int, c: int) -> list[int]:  # @5
        n = len(nums)  # @6
        ans = [0] * (n)  # @7
        l = 0  # @8
        r = n - 1  # @9
        large = a >= 0  # @10
        for i in range(0, n):  # @11
            x = a * nums[l] * nums[l] + b * nums[l] + c  # @12
            y = a * nums[r] * nums[r] + b * nums[r] + c  # @13
            pos = i  # @14
            if large:  # @15
                pos = n - 1 - i  # @16
            if (large and x >= y) or (a < 0 and x <= y):  # @18
                ans[pos] = x  # @19
                l += 1  # @20
            else:  # @21
                ans[pos] = y  # @22
                r -= 1  # @23
        return ans  # @26
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,100)
    for z in a:
        data.range(z,-100,100)
    b = data.range(data.num(),-100,100)
    c = data.range(data.num(),-100,100)
    d = data.range(data.num(),-100,100)
    data.check(a==sorted(a),"数组应非递减。")
    return s.sortTransformedArray(a, b, c, d)
