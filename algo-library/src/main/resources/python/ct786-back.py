class Solution:  # @4 封装本题解法。
    def brokenCalc(self, startValue: int, target: int) -> int:  # @5
        steps = 0  # @6
        while target > startValue:  # @7
            if target % 2 == 0:  # @8
                target //= 2  # @9
            else:  # @10
                target += 1  # @11
            steps += 1  # @13
        return steps + startValue - target  # @15
# %%
def solve(data, s):
    a = data.range(data.num(),1,1000000000)
    b = data.range(data.num(),1,1000000000)
    return s.brokenCalc(a, b)
