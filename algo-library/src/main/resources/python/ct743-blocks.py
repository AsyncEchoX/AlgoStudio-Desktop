class Solution:  # @4 封装本题解法。
    def countBits(self, n: int) -> list[int]:  # @5
        ans = [0] * (n + 1)  # @6
        base = 1  # @7
        while base <= n:  # @8
            end = min(n, 2 * base - 1)  # @9
            for i in range(base, end + 1):  # @10
                low = i - base  # @11
                ans[i] = ans[low] + 1  # @12
            base *= 2  # @14
        return ans  # @16
# %%
def solve(data, s):
    a = data.range(data.num(),0,96)
    return s.countBits(a)
