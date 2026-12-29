class Solution:  # @4 封装本题解法。
    def nthPersonGetsNthSeat(self, n: int) -> float:  # @5
        single = n == 1  # @6
        p = 1.0 if single else 0.5  # @7
        return p  # @8
# %%
def solve(data, s):
    return s.nthPersonGetsNthSeat(data.range(data.num(),1,120))
