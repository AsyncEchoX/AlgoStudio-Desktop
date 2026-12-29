class Solution:  # @4 封装本题解法。
    def numRollsToTarget(self, n: int, k: int, target: int) -> int:  # @5
        mod = 1000000007  # @6
        choose = 1  # @7
        ans = 0  # @8
        for j in range(0, n + 1):  # @9
            top = target - 1 - j * k  # @10
            if top >= n - 1:  # @11
                ways = 1  # @12
                for i in range(1, n):  # @13
                    ways = ways * (top - i + 1) // i  # @14
                term = (ways % mod) * choose % mod  # @16
                if j % 2 == 0:  # @17
                    ans = (ans + term) % mod  # @18
                else:  # @19
                    ans = (ans - term + mod) % mod  # @20
            choose = choose * (n - j) // (j + 1)  # @23
        return ans  # @25
# %%
def solve(data, s):
    a = data.range(data.num(),1,20)
    b = data.range(data.num(),1,30)
    c = data.range(data.num(),1,50)
    return s.numRollsToTarget(a, b, c)
