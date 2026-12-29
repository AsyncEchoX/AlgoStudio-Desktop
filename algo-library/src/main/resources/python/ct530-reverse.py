class Solution:  # @4 封装本题解法。
    def minCostClimbingStairs(self, cost: list[int]) -> int:  # @5
        near, far = 0, 0  # @6
        for i in range(len(cost) - 1, -1, -1):  # @7
            cur = cost[i] + min(near, far)  # @8
            far = near  # @9
            near = cur  # @10
        return min(near, far)  # @12
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 60, '最多 60 个收费台阶')
    for x in a:
        data.range(x, 0, 10000000)
    return s.minCostClimbingStairs(a)
