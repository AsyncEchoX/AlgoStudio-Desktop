class Solution:  # @4 封装本题解法。
    def reachNumber(self, target: int) -> int:  # @5
        goal = abs(target)  # @6
        import math; steps = math.ceil((math.sqrt(1 + 8 * goal) - 1) / 2)  # @7
        sum = steps * (steps + 1) // 2  # @8
        extra = 0  # @9
        if (sum - goal) % 2 != 0:  # @10
            extra = 1 + steps % 2  # @11
        return steps + extra  # @13
# %%
def solve(data, s):
    a = data.range(data.num(),-1000000000,1000000000)
    data.check(a!=0,"目标不能为零。")
    return s.reachNumber(a)
