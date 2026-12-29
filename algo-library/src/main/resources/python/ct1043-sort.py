class Solution:  # @4 封装本题解法。
    def sortTransformedArray(self, nums: list[int], a: int, b: int, c: int) -> list[int]:  # @5
        n = len(nums)  # @6
        ans = [0] * (n)  # @7
        for i in range(0, n):  # @8
            x = nums[i]  # @9
            ans[i] = (a * x + b) * x + c  # @10
        ans.sort()  # @12
        return ans  # @13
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
