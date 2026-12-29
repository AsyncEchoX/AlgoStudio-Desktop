class Solution:  # @4 封装本题解法。
    def brokenCalc(self, startValue: int, target: int) -> int:  # @5
        steps = 0  # @6
        peak = startValue  # @7
        unit = 1  # @8
        while peak < target:  # @9
            peak *= 2  # @10
            unit *= 2  # @11
            steps += 1  # @12
        gap = peak - target  # @14
        while unit > 0:  # @15
            count = gap // unit  # @16
            steps += count  # @17
            gap %= unit  # @18
            unit //= 2  # @19
        return steps  # @21
# %%
def solve(data, s):
    a = data.range(data.num(),1,1000000000)
    b = data.range(data.num(),1,1000000000)
    return s.brokenCalc(a, b)
