class Solution:  # @4 封装本题解法。
    def countBits(self, n: int) -> list[int]:  # @5
        ans = [0] * (n + 1)  # @6
        for i in range(1, n + 1):  # @7
            half = i >> 1  # @8
            bit = i & 1  # @9
            ans[i] = ans[half] + bit  # @10
        return ans  # @12
# %%
def solve(data, s):
    a = data.range(data.num(),0,96)
    return s.countBits(a)
