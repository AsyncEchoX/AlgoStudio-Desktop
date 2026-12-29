class Solution:  # @4 封装本题解法。
    def minMoves(self, nums: list[int], limit: int) -> int:  # @5
        n = len(nums)  # @6
        pairs = n // 2  # @7
        best = n  # @8
        delta = [0] * (2 * limit + 2)  # @9
        for i in range(0, pairs):  # @10
            x = nums[i]  # @11
            y = nums[n - 1 - i]  # @12
            lo = min(x, y) + 1  # @13
            hi = max(x, y) + limit  # @14
            sum = x + y  # @15
            delta[lo] -= 1  # @16
            delta[hi + 1] += 1  # @17
            delta[sum] -= 1  # @18
            delta[sum + 1] += 1  # @19
        cost = n  # @21
        for goal in range(2, 2 * limit + 1):  # @22
            cost += delta[goal]  # @23
            best = min(best, cost)  # @24
        return best  # @26
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),2,64)
    for z in a:
        data.range(z,1,64)
    b = data.range(data.num(),1,64)
    data.check(len(a)%2==0 and max(a)<=b,"请输入符合上限的偶数长度数组。")
    return s.minMoves(a, b)
