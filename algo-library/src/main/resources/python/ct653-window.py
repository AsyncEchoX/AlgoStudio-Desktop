class Solution:  # @4 封装本题解法。
    def numRollsToTarget(self, n: int, k: int, target: int) -> int:  # @5
        mod = 1000000007  # @6
        prev = [0] * (target + 1)  # @7
        prev[0] = 1  # @8
        for dice in range(1, n + 1):  # @9
            next = [0] * (target + 1)  # @10
            window = 0  # @11
            for s in range(1, target + 1):  # @12
                window += prev[s - 1]  # @13
                if s > k:  # @14
                    window -= prev[s - k - 1]  # @15
                window = (window + mod) % mod  # @17
                next[s] = window  # @18
            prev = next  # @20
        return prev[target]  # @22
# %%
def solve(data, s):
    a = data.range(data.num(),1,20)
    b = data.range(data.num(),1,30)
    c = data.range(data.num(),1,50)
    return s.numRollsToTarget(a, b, c)
