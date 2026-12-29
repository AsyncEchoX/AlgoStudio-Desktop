class Solution:  # @4 封装本题解法。
    def nthPersonGetsNthSeat(self, n: int) -> float:  # @5
        p = [0.0] * (n + 1)  # @6
        p[1] = 1.0  # @7
        sum = 1.0  # @8
        for i in range(2, n + 1):  # @9
            p[i] = sum / i  # @10
            sum += p[i]  # @11
        return p[n]  # @13
# %%
def solve(data, s):
    return s.nthPersonGetsNthSeat(data.range(data.num(),1,120))
